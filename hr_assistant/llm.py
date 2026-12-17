"""STEP-6: connect to the llm(the brain of the assistant)."""

from langchain_groq import ChatGroq

from hr_assistant import config

def get_llm():
    """Return Groq chat model. Reads the Groq API key from the config."""
    return ChatGroq(model=config.LLM_MODEL_NAME, temperature=0)