"""Configuration for the HR assistant.
 All settings and parameters related to the HR assistant are defined here."""


import os
from dotenv import load_dotenv

load_dotenv()


## Environment Variables/secrets
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
JINA_API_KEY = os.getenv("JINA_API_KEY")


##DEFINE PATH - DATA / VECTORE STORE
#DATA PATH

DATA_FILE_PATH = os.path.join("data", "hr_policy.txt")

#VECTOR STORE PATH

VECTOR_STORE_PATH = os.path.join("data", "faiss_index")


## MODELS
#LLM AND EMBEDDING MODELS

LLM_MODEL_NAME = "openai/gpt-oss-120b"

EMBEDDING_MODEL_NAME = "jina-embeddings-v2-base-en"


##CHUNK / TEXT SPLITTING CONFIGURATION

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

#RETRIEVAL RESULT
TOP_K_RESULTS = 5

#SYSTEM INSTRUCTIONS
SYSTEM_PROMPT= ("You are an HR assistant. \
    always use the search_hr_policy tool to answer queries, \
    if an answer is not found there, politely inform the user that \
    you don't have the information. Instead of guessing, always refer to the documents.")

def check_api_keys()-> None:
    """Stop early with clear message if the required API keys missing."""
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not set.")
    if not JINA_API_KEY:
        raise ValueError("JINA_API_KEY is not set.")