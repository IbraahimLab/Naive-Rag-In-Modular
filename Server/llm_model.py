# server/llm_model.py

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from .config import LLM_MODEL_NAME, TEMPERATURE, SYSTEM_PROMPT

def get_llm():
    """Initializes and returns the ChatGroq LLM instance."""
    print(f"Initializing LLM: {LLM_MODEL_NAME}...")
    llm = ChatGroq(
        model=LLM_MODEL_NAME,
        temperature=TEMPERATURE,
    )
    return llm

def get_prompt_template():
    """Returns the standardized chat prompt template."""
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("user", "{input}")
    ])
    return prompt