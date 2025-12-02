from setuptools import setup, find_packages

setup(
    name='rag-qa-project',
    version='0.1.0',
    description='A modular RAG Q&A application using Streamlit, Chroma, and Groq.',
    author='Ibraahim Ahmed Mohamuud', # Replacing with your provided name
    packages=find_packages(),
    install_requires=[
        # Core UI/Utility
        'streamlit>=1.30.0',
        'python-dotenv>=1.0.1',
        
        # LangChain & LLM Components
        'langchain-classic>=0.1.0', # Using the classic version as seen in your imports
        'langchain-core',
        'langchain-text-splitters',
        'langchain-community',
        'langchain-huggingface',
        'langchain-groq', # For using the ChatGroq model
        
        # Data Loading & Vector Store
        'pypdf>=3.0.0', # Dependency for PyPDFLoader
        'langchain-chroma',
        'chromadb>=0.4.24', # The underlying library for Chroma
        
        # Embedding Model
        'sentence-transformers>=2.7.0'
    ],
    # Optional: If you want to run the app directly via 'python -m rag_qa_project'
    entry_points={
        'console_scripts': [
            # Note: This is complex for Streamlit, typically you run 'streamlit run client/app.py'
            # But this is where standard executable scripts would go.
        ],
    },
)