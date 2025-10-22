# backend/app/api/upload.py

import os
import shutil
import tempfile
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import db as db_models
from ..models import api as api_models
from ..services import document_processor, embedding_service

# App router
router = APIRouter()

@router.post("/", response_model=api_models.DocumentPublic)
async def upload_document(
    db: Session = Depends(get_db),
    file: UploadFile = File(...)
):
    """
    Upload a document (.txt, .pdf, .docx, .md ...) and create its database record.
    """
    # A simple check for allowed file types
    allowed_types = [
        "application/pdf",
        "text/plain",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "text/markdown"
    ]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail=f"File type {file.content_type} not supported."
            )

    # Check if a document with same filename already exists
    existing_document = db.query(db_models.Document).filter(db_models.Document.filename == file.filename).first()
    if existing_document:
        raise HTTPException(
            status_code=409, # 409 Conflict HTTP status
            detail=f"A document with the filename '{file.filename}' already exists."
        )

        # Create a new Document record in the database with the file's metadata
    new_document = db_models.Document(
        filename=file.filename,
        file_type=file.content_type
    )
    db.add(new_document)

    # Use a temporary directory to safely save the uploaded file
    # This directory and its contents are automatically deleted when
    # the "with block" below is exited
    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_filepath = os.path.join(temp_dir, file.filename)

            # Save the uploaded file to the temporary path
            with open(temp_filepath, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

                # Extract text and split into chunks
                extracted_text = document_processor.extract_text_from_file(filepath=temp_filepath)
                text_chunks = document_processor.chunk_text(extracted_text)

            # Generate embeddings for all chunks in one batch
            chunk_embeddings = embedding_service.generate_embeddings(text_chunks)

            # Create DocumentChunk records for each chunk with embeddings
            for i, chunk_content in enumerate(text_chunks):
                chunk = db_models.DocumentChunk(
                    document = new_document, # Links the chunk to the parent document
                    chunk_index = i,
                    content = chunk_content,
                    token_count = len(chunk_content.split()), # A simple word count
                    embedding = chunk_embeddings[i]
                )
                db.add(chunk)
        
        # Update the total_chunks count on the parent document
        new_document.total_chunks = len(text_chunks)

        # Commit all changes to the database in a single transaction
        db.commit()
        db.refresh(new_document)
        print("--- Successfully saved document '{new_document.filename}' with {new_document.total_chunks} chunks. ---")
    except Exception as e:
        db.rollback() # If any step fails, roll back all changes
        raise HTTPException(
            status_code=500,
            detail=f"An error occured during file processing: {e}"
        )
    return new_document

# Explanation:
#    * UploadFile = File(...): This is how FastAPI handles file uploads.
#    * Creates an instance of our SQLAlchemy Document model using the filename and content type from the uploaded file.
#    * db.add(), db.commit(), db.refresh(): This is the standard SQLAlchemy pattern to save the new new_document object as a row
#      in the database table.
#    * Use tempfile.TemporaryDirectory() to create a secure, temporary place to store the file for processing. This is
#      great because Python automatically cleans up the directory and the file for us afterwards.
#    * Save the uploaded file content into this temporary directory.
#    * We create the Document object in memory but don't save it yet.
#    * We extract the text and split it into chunks, just as before.
#    * We loop through the text chunks and create DocumentChunk objects for each one, making sure to link them back to the parent
#       new_document.
#    * We update the total_chunks count on the parent document.
#    * Finally, we call db.commit() only once. This saves the parent document and all of its associated chunks to the database in
#       a single, safe transaction. If any part of the process fails, db.rollback() ensures that nothing is saved.