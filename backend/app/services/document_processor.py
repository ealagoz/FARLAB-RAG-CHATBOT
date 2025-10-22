# backend/app/services/document_processor.py

from typing import List
import os
from dotenv import load_dotenv
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Load .env variables
load_dotenv()

def extract_text_from_file(filepath: str) -> str:
    """
    Extracts text content from a file based on its extension.
    Supports .txt, .pdf, .docx, .md files.
    """
    file_extension = os.path.splitext(filepath)[1].lower()
    
    try:
        if file_extension == ".txt" or file_extension == ".md":
            # Plain text files
            with open(filepath, "r", encoding="utf-8") as f:
                return f.read()
        
        elif file_extension == ".pdf":
            # PDF files using unstructured
            from unstructured.partition.pdf import partition_pdf
            elements = partition_pdf(filepath)
            return "\n\n".join([str(el) for el in elements])
        
        elif file_extension == ".docx":
            # DOCX files using unstructured
            from unstructured.partition.docx import partition_docx
            elements = partition_docx(filepath)
            return "\n\n".join([str(el) for el in elements])
        
        else:
            raise ValueError(f"Unsupported file type: {file_extension}")
    
    except Exception as e:
        raise Exception(f"Error extracting text from {filepath}: {str(e)}")


def chunk_text(text: str) -> List[str]:
    """
    Splits text into chunks using LangChain's RecursiveCharacterTextSplitter.
    Uses chunk_size and chunk_overlap from environment variables.
    """
    chunk_size = int(os.getenv("CHUNK_SIZE", 512))
    chunk_overlap = int(os.getenv("CHUNK_OVERLAP", 50))
    
    print(f"--- Chunking text with chunk_size={chunk_size}, overlap={chunk_overlap}... ---")
    
    # Initialize the text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    
    # Split the text into chunks
    chunks = text_splitter.split_text(text)
    
    print(f"--- Created {len(chunks)} chunks. ---")
    
    return chunks
