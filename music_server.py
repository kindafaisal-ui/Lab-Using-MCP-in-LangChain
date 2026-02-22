from mcp.server.fastmcp import FastMCP
from music21 import corpus

mcp = FastMCP("ClassicalLibrarian")

@mcp.tool()
def search_classical_catalog(composer_name: str) -> list:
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

@mcp.resource("music://theory/basics")
def get_music_theory_context() -> str:
    """Provides background music theory context."""
    return "This library focuses on common practice period harmony and sonata forms."

if __name__ == "__main__":
    mcp.run(transport="stdio")