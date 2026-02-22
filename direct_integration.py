import os
from dotenv import load_dotenv
from music21 import corpus
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain.agents import create_agent

load_dotenv()

# --- DIRECT TOOL DEFINITION ---
# No MCP server here. The logic is baked into the client script.
@tool
def search_classical_catalog_direct(composer_name: str) -> list:
    """Search the classical corpus for works by a specific composer."""
    search_results = corpus.search(composer_name)
    titles = []
    for entry in search_results[:5]:
        try:
            title = entry.metadata.title or entry.metadata.bestTitle or "Untitled Work"
            titles.append(str(title))
        except AttributeError:
            titles.append(f"Work in {entry.sourcePath}")
    return titles

def main():
    # Hardcoded context (since there is no MCP Resource to discover)
    resource_context = "This library focuses on common practice period harmony."
    
    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    tools = [search_classical_catalog_direct]
    
    # Initialize Agent
    agent_executor = create_agent(
        model=llm, 
        tools=tools, 
        system_prompt=f"You are a music librarian. Context: {resource_context}"
    )
    
    print("--- 🎼 Running DIRECT API Test ---")
    query = "What is your harmony focus and find 3 Beethoven works?"
    
    # Direct execution
    response = agent_executor.invoke({"messages": [("user", query)]})
    print("\n--- 🏁 DIRECT RESPONSE ---")
    print(response["messages"][-1].content)

if __name__ == "__main__":
    main()