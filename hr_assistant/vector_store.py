"""STEP-4: Store the embeddings in a FAISS vector store for efficient retrieval."""

import os
from langchain_community.vectorstores import FAISS
from hr_assistant import config
from hr_assistant.embeddings import get_embeddings_model

## build vector store

def build_vector_store(chunks):
    """embed the chunks and build a FAISS vector store from the given documents."""
    embeddings_model = get_embeddings_model()
    return FAISS.from_documents(chunks, embeddings_model)

## save vector store

def save_vector_store(vector_store, path=config.VECTOR_STORE_PATH):
    """Save the FAISS vector store to the disk so we dont have to rebuild it every time."""
    vector_store.save_local(path)

def load_vector_store(path=config.VECTOR_STORE_PATH):
    """Load the FAISS vector store from the disk."""
    embeddings_model = get_embeddings_model()
    return FAISS.load_local(path, embeddings_model, allow_dangerous_deserialization=True)

def vector_store_exists(path=config.VECTOR_STORE_PATH)->bool:
    """Check if the FAISS vector store exists at the specified path or disk."""
    return os.path.exists(os.path.join(path, "index.faiss"))

def get_retriever(vector_store, k:int = config.TOP_K_RESULTS):
    """turn a vector store into retriver that returns top-k matching chunks."""
    return vector_store.as_retriever(search_kwargs={"k": k})