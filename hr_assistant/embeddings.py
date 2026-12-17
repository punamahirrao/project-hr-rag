"""STEP-3: turn text chunks into numerical embeddings using jina embeddings."""

from langchain_community.embeddings import JinaEmbeddings
from hr_assistant import config

def get_embeddings_model():
    """Return a JinaEmbeddings model. Read JINA_API_KEY from the environment ."""
    return JinaEmbeddings(model_name=config.EMBEDDING_MODEL_NAME)
