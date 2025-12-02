# server/data_loader.py

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .config import PDF_PATH, CHUNK_SIZE

def load_and_split_documents():
    """Loads the PDF and splits it into chunks."""
    print(f"Loading and splitting documents from {PDF_PATH}...")
    try:
        loader = PyPDFLoader(PDF_PATH)
        data = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE)
        docs = text_splitter.split_documents(data)
        return docs
    except Exception as e:
        print(f"Error loading PDF: {e}")
        return []