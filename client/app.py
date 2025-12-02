# client/app.py

import streamlit as st
# Import the initialized chain from the orchestrator file
from server.rag_core import RAG_CHAIN 

# --- Streamlit UI ---

st.title("RAG Q&A with Groq + Chroma")

# Check if the chain initialized successfully
if RAG_CHAIN is None:
    st.error("RAG system failed to initialize. Please check your PDF file, API keys, and configuration in the `server` directory.")
else:
    # Get user input
    query = st.chat_input("Ask me anything:")

    if query:
        # Use st.spinner for a better user experience during the query
        with st.spinner(f"Searching for an answer to: '{query}'..."):
            # Invoke the retrieval chain with the user query
            response = RAG_CHAIN.invoke({"input": query})
        
        # Display the result in the chat interface
        st.chat_message("assistant").write(response["answer"])