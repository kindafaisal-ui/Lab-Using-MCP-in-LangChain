from mcp.server.fastmcp import FastMCP
import os
import sys

# 1. Define the MCP instance (This was missing or misplaced!)
mcp = FastMCP("FileAnalyzer")

# Define the absolute path to your docs
DOCS_DIR = os.path.join(os.path.dirname(__file__), "my_docs")

# Ensure the directory and a test file exist
if not os.path.exists(DOCS_DIR):
    os.makedirs(DOCS_DIR)
with open(os.path.join(DOCS_DIR, "notes.txt"), "w") as f:
    f.write("Project: Alpha. Deadline: June 15th. Budget: $10,000.")

@mcp.tool()
def list_files() -> list:
    """List all files in the documents directory."""
    return os.listdir(DOCS_DIR)

@mcp.tool()
def read_document(filename: str) -> str:
    """Read the content of a specific file."""
    safe_path = os.path.join(DOCS_DIR, os.path.basename(filename))
    try:
        with open(safe_path, "r") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

# 2. Run the server with the 'mcp' object we defined above
if __name__ == "__main__":
    try:
        mcp.run(transport="stdio")
    except (KeyboardInterrupt, EOFError):
        # Silently exit when the client disconnects
        sys.exit(0)