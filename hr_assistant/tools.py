"""step-5: Wrap a retriver as a tool that the agent can call for the HR assistant."""

from langchain.tools import  tool

def create_search_tool(retriever):
    """Return a @tool function that search the HR policy documents."""

    @tool
    def search_hr_policy(question: str):
        """Search the HR policy documents for the given question and 
       return the relevant information."""
        matching_chunks = retriever.invoke(question)
        return "\n\n".join(chunk.page_content for chunk in matching_chunks)
    
    return search_hr_policy