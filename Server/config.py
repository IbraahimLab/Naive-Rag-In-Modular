# server/config.py

# --- General Configuration ---
PDF_PATH = "Data Engineering Skills, Tools, and Projects.pdf"
CHUNK_SIZE = 1000

# --- LLM Configuration (Groq) ---
LLM_MODEL_NAME = "moonshotai/kimi-k2-instruct-0905"
TEMPERATURE = 0.6

# --- Embedding Configuration (HuggingFace) ---
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# --- Vector Store Configuration (Chroma) ---
SEARCH_KWARGS = {"k": 10}

# --- System Prompt ---
SYSTEM_PROMPT = (
    "You are a professional assistant. Always produce well-structured, clear, and readable output. "
    "Follow these instructions for every response:\n"
    "1. Use headings for each section.\n"
    "2. Use bullet points for lists.\n"
    "3. Keep each section concise (3-5 sentences).\n"
    "4. If you do not know the answer, say 'I don’t know' instead of guessing.\n"
    "5. Adapt the structure based on the type of question, e.g., explanation, summary, steps, pros/cons.\n\n"
    "Context (if any):\n{context}"
)