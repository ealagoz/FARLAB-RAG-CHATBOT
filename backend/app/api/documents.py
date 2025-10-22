# backend/app/api/documents.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from ..database import get_db
from ..models import db as db_models
from ..models import api as api_models

router = APIRouter()

@router.get("/", response_model=List[api_models.DocumentPublic])
async def list_documents(db: Session = Depends(get_db)):
    """
    Retrieves a list of all uploaded documents.
    """
    documents = db.query(db_models.Document).order_by(
        db_models.Document.upload_date.desc()
    ).all()
    return documents

@router.get("/{document_id}", response_model=api_models.DocumentPublic)
async def get_document(
    document_id: UUID,
    db: Session = Depends(get_db)
):
    """
    Retrieves a single document by its ID.
    """
    document = db.query(db_models.Document).filter(
        db_models.Document.id == document_id
    ).first()
    
    if not document:
        raise HTTPException(
            status_code=404,
            detail=f"Document with id {document_id} not found."
        )
    
    return document

@router.delete("/{document_id}")
async def delete_document(
    document_id: UUID,
    db: Session = Depends(get_db)
):
    """
    Deletes a document and all its associated chunks.
    """
    document = db.query(db_models.Document).filter(
        db_models.Document.id == document_id
    ).first()
    
    if not document:
        raise HTTPException(
            status_code=404,
            detail=f"Document with id {document_id} not found."
        )
    
    # Delete the document (chunks will be automatically deleted due to CASCADE)
    db.delete(document)
    db.commit()
    
    return {
        "message": f"Document '{document.filename}' deleted successfully.",
        "document_id": str(document_id)
    }
