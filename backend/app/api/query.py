# backend/app/api/query.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from uuid import UUID
from fastapi.responses import StreamingResponse
import logging

from ..database import get_db
from ..services import rag_service

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()

# Pydantic model to validate the incoming question
class QueryRequest(BaseModel):
    question: str
    document_id: UUID | None = None # Optional document_id 

@router.post("/")
async def perform_query(
    request: QueryRequest,
    db: Session = Depends(get_db)
):
    """
    Accepts a user's question, finds relevant chunks, constructs a prompt,
    and streams the LLM's response.
    """
    logger.info(f"Received query: {request.question}")
    if not request.question.strip():
        logger.warning("Query was empty or contained only whitespace.")
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )
    
    try:
        logger.info("Getting RAG response stram.")
        # Return a streaming response from RAG service
        return StreamingResponse(
            rag_service.get_rag_response_stream(
                question=request.question,
                db=db,
                document_id=request.document_id
            ),
            media_type="text/event-stream"
        )
    except Exception as e:
        logger.error(f"Error getting RAG response stream: {e}", exc_info=True)