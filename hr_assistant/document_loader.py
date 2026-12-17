""" STEP-1: Read the document from the data folder and load it as a list of langchain documents."""
from langchain_community.document_loaders import TextLoader
from hr_assistant import config



def load_document(file_path:str = config.DATA_FILE_PATH):
    """Load the HR policy document from the specified file path and return it as a list of langchain documents."""
    loader = TextLoader(file_path, encoding="utf-8")
    return loader.load()
