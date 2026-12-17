"""STEP-8: define the pipeline that connects the LLM, agent, and tools."""

from hr_assistant import config
from hr_assistant.llm import get_llm
from hr_assistant.agent import create_hr_agent
from hr_assistant.tools import create_search_tool
from hr_assistant.splitter import split_into_chunks
from hr_assistant.document_loader import load_document
from hr_assistant.vector_store import (
    build_vector_store,
    get_retriever, 
    load_vector_store,
    save_vector_store,
    vector_store_exists,
    )

def build_vector_store_for_document(file_path:str = config.DATA_FILE_PATH): 
    """load + split + build vector store for the given document."""
    if vector_store_exists():
        print("Vector store already exists.")
        return load_vector_store()

    print("no save vector_store found. Building a new one.")
    documents = load_document(file_path)
    chunks = split_into_chunks(documents)
    print(f"Loaded '{file_path}' and split into {len(chunks)} chunks.")

    vector_store = build_vector_store(chunks)
    save_vector_store(vector_store)
    print("Vector store built and saved.")
    return vector_store


def build_hr_assistant(file_path:str = config.DATA_FILE_PATH):
    """build the HR assistant by creating the vector store, retriever, LLM, tools, and agent."""
    config.check_api_keys()

    vector_store = build_vector_store_for_document(file_path)
    retriever = get_retriever(vector_store)
    search_tool = create_search_tool(retriever)
    llm = get_llm()
    agent = create_hr_agent(llm, [search_tool])
    return agent

def ask_hr_assistant(agent, question: str)->str:
    """ask a question to the HR assistant agent and return the response."""
    response = agent.invoke({"messages": [{"role": "user", "content": question}]})
    return response["messages"][-1].content