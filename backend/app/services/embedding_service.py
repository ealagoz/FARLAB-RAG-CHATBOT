# backend/app/services/embedding_service.py

from sentence_transformers import SentenceTransformer
from typing import List
import os
from dotenv import load_dotenv

# Load env
load_dotenv()

# Load the pre-trained model
# The model is downloaded from the web automatically the first time it runs
# It might take time when server starts
print("--- Loading embedding model (this may take a moment on first startup)... ---")
model = SentenceTransformer(os.getenv("EMBEDDING_MODEL"), trust_remote_code=True)
print("--- Embedding model loaded successfully. ---")

def generate_embeddings(texts: List[str]) -> List[List[float]]:
    """
    Generates vector embeddings for a list of text chunks.
    """
    print(f"--- Generating embeddings for {len(texts)} chunks... ---")

    # The model.encode() function does the heavy lifting of converting text to vectors
    embeddings = model.encode(texts, convert_to_tensor=False)

    print("--- Embeddings generated. ---")

    # Covert the resulting numpy arrays to simple lists to store in the database
    return embeddings.tolist()