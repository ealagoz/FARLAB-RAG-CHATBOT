from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import query, upload, documents
from .database import engine
from .models import db as db_models

# Create database tables
db_models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FARLAB RAG API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(query.router, prefix="/query", tags=["query"])
app.include_router(upload.router, prefix="/upload", tags=["upload"])
app.include_router(documents.router, prefix="/documents", tags=["documents"])

@app.get("/")
def read_root():
    return {"message": "FARLAB RAG API is running"}
