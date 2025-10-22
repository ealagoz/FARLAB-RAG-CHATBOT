# backend/app/services/rag_service.py

from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List, Dict, AsyncGenerator
from uuid import UUID
import os
import re
import json
from dotenv import load_dotenv

from . import embedding_service
from ..utils import prompts
from ..services import llm_service

# Load .env variables
load_dotenv()

def find_relevant_chunks(
        question: str, 
        db: Session,
        document_id: UUID | None = None
        ) -> List[Dict]:
    """"
    1. Generates an embedding for user's question.
    2. Queries the database to find the most similar document chunks and
    optionally filtering by a specific document
    using the 'match_documents' SQL function created in db(init.sql->db).
    """
    # Generate en embedding for user's question.
    # Get a list with one item, so take the first element
    question_embedding = embedding_service.generate_embeddings([question])[0]

    # Query the database using the match_documents functions in db
    # Use text() for executing a raw SQL function call
    # Parameters (0.7, 5) are the match_threshold and match_count
    params = {
        "query_embedding": str(question_embedding),
        "match_threshold": os.getenv("SIMILARITY_THRESHOLD"),
        "match_count": os.getenv("TOP_K_RESULTS")
    }
    sql_query = """
        SELECT
            filename,
            content,
            similarity,
            document_id
    FROM match_documents(
            :query_embedding,
            :match_threshold,
            :match_count
    )
    """
    if document_id:
        sql_query += " WHERE document_id = :document_id"  # ✅ Use the returned column
        params["document_id"] = document_id

    # Execute the query with all parameters in a dictionary and fetch all results
    query = text(sql_query)
    results = db.execute(query, params).fetchall()

    # Convert the list of Row objects to a list of dictionaries
    return [
        {   
            "filename": row.filename,
            "content": row.content, 
            "similarity": row.similarity
        }
        for row in results
    ]

async def get_rag_response_stream(
        question: str,
        db: Session,
        document_id: UUID | None = None
) -> AsyncGenerator[str, None]:
    """"
    Orchestrates the RAG pipeline:
    1. Finds relevant chunks
    2. Builds a prompt.
    3. Gets a streaming reponse form the LLM.
    """
    # Find relevant chunks
    print("--- Finding relevant chunks... ---")
    relevant_chunks = find_relevant_chunks(question, db, document_id)
    if not relevant_chunks:
        response_piece = {
            "answer": "I could not find any relevant information in the uploaded documents to answer the question.",
            "sources": []
        }
        yield f"data: {json.dumps(response_piece)}\n\n"
        return 
    
    # Get the source filenames from the relevant chunks (preserve order)
    source_filenames = list(dict.fromkeys([c["filename"] for c in relevant_chunks]))
    source_index = {fn: i + 1 for i, fn in enumerate(source_filenames)}

    # Build the prompt
    print("--- Building prompt... ---")
    prompt = prompts.build_prompt(question, relevant_chunks, source_index)

    # Get streaming response from LLM
    print("--- Getting response from LLM... ---")
    full_response = ""
    async for token in llm_service.get_llm_response_stream(prompt):
        if not token:
            continue
        full_response += token
        yield f"data: {json.dumps({'answer': token, 'sources': []})}\n\n"
    
    # Filter sources to only those cited in the response
    # print(f"Full response: {full_response}")
    cited_numbers = set(re.findall(r'\[\^?(\d+)\]', full_response))
    # print(f"Cited numbers: {cited_numbers}")
    filtered_sources = [
        {"filename": fn, "number": idx + 1} 
        for idx, fn in enumerate(source_filenames) 
        if str(idx + 1) in cited_numbers
    ]
    # print(f"Filtered sources: {filtered_sources}")
    
    # Final event: attach only cited sources
    final_piece = {
        "answer": "",
        "sources": filtered_sources,
        "done": True
    }
    yield f"data: {json.dumps(final_piece)}\n\n"
