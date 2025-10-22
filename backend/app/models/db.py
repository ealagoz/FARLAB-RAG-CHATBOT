# backend/app/models/db.py

from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from pgvector.sqlalchemy import Vector
import os
from dotenv import load_dotenv

# Import the Base from database.py
from ..database import Base

# Load .env variables
load_dotenv()

class Document(Base):
    __tablename__ = "documents"

    id = Column(PG_UUID(as_uuid=True), 
                primary_key=True, 
                server_default=func.gen_random_uuid())
    filename = Column(String, nullable=False)
    file_type = Column(String, nullable=False)
    upload_date = Column(DateTime, server_default=func.now())
    total_chunks = Column(Integer, default=0)
    file_metadata = Column(JSON, default={})

    # Crate a link to the DocumentChunk model
    # It allows easily accessing all chunks related to a document
    chunks = relationship("DocumentChunk", 
                          back_populates="document",
                          cascade="all, delete-orphan")
    
class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    id = Column(PG_UUID(as_uuid=True),
                primary_key=True,
                server_default=func.gen_random_uuid())
    document_id = Column(PG_UUID(as_uuid=True), 
                         ForeignKey("documents.id"),
                         nullable=False)
    chunk_index = Column(Integer, nullable=False)
    content = Column(String, nullable=False)
    embedding = Column(Vector(int(os.getenv("EMBEDDING_DIMENSIONS")))) # For vector type
    token_count = Column(Integer)
    created_at = Column(DateTime, server_default=func.now())

    # Link each chunk back to its parent document
    document = relationship("Document", back_populates="chunks")

# Explanation:
#    * Each class (Document, DocumentChunk) represents a table in the database.
#    * __tablename__: This tells SQLAlchemy which table the class maps to.
#    * Column(...): Each attribute defines a column in the table, its data type (String, Integer, Vector, etc.), and its
#      constraints (e.g., primary_key=True).
#    * relationship(...): This is a powerful SQLAlchemy feature. It defines the link between the Document and DocumentChunk
#      tables, so you can easily navigate between a parent document and its children chunks in your Python code.