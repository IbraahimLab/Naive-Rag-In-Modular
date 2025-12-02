# server/rag_core.py

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

# Import modular components
from .data_loader import load_and_split_documents
from .embedding_model import get_embedding_model
from .llm_model import get_llm, get_prompt_template
from .config import SEARCH_KWARGS

# Load environment variables once at the top level
load_dotenv()

def initialize_rag_system():
    """
    Initializes the complete RAG retrieval chain by combining all modular components.
    """
    
    # 1. Data Ingestion
    docs = load_and_split_documents()
    if not docs:
        raise RuntimeError("Failed to load or split documents. Cannot initialize RAG system.")

    # 2. Embedding and Vector Store
    embeddings = get_embedding_model()
    print("Creating Chroma vector store...")
    vectorstore = Chroma.from_documents(documents=docs, embedding=embeddings)
    
    # 3. Retriever Setup
    retriever = vectorstore.as_retriever(
        search_type="similarity", 
        search_kwargs=SEARCH_KWARGS
    )
    
    # 4. LLM and Chain Setup
    llm = get_llm()
    prompt = get_prompt_template()
    
    print("Setting up RAG retrieval chain...")
    document_chain = create_stuff_documents_chain(llm, prompt)
    retrieval_chain = create_retrieval_chain(retriever, document_chain)
    
    print("RAG system initialized successfully.")
    return retrieval_chain

# Initialize the chain once when the module is imported
# This ensures Streamlit loads the expensive resources only on startup
try:
    RAG_CHAIN = initialize_rag_system()
except Exception as e:
    # Set to None if initialization fails so app.py can handle it gracefully
    print(f"Critical error during RAG initialization: {e}")
    RAG_CHAIN = None