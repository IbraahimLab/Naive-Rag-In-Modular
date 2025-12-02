# server/embedding_model.py

from langchain_huggingface import HuggingFaceEmbeddings
from .config import EMBEDDING_MODEL_NAME

def get_embedding_model():
    """Initializes and returns the HuggingFace embedding model."""
    print(f"Initializing embedding model: {EMBEDDING_MODEL_NAME}...")
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL_NAME)
    return embeddings