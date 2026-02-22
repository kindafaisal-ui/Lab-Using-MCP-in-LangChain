import asyncio
import os
import sys
from dotenv import load_dotenv

# Modern LangChain & MCP Adapter Imports
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent 
from langchain_openai import ChatOpenAI

load_dotenv()

async def main():
    # --- STEP 8.1: Set up Filesystem MCP server ---
    # We point to your 'file_server.py' which handles the local docs
    server_path = os.path.join(os.getcwd(), "file_server.py")
    
    server_config = {
        "file_manager": {
            "command": "python",
            "args": [server_path],
            "transport": "stdio",
        }
    }

    client = MultiServerMCPClient(server_config)
    
    try:
        # --- STEP 8.2: Load tools ---
        # The agent discovers list_files and read_document from the server
        tools = await client.get_tools()
        print(f"✅ Tools discovered: {[t.name for t in tools]}")

        # --- STEP 8.3: Create Analysis Agent ---
        llm = ChatOpenAI(model="gpt-4o", temperature=0)
        
        system_instructions = (
            "You are a professional Document Assistant. "
            "You have access to a local directory via MCP tools. "
            "Always list the files first to see what is available, "
            "then read the relevant files to answer the user's question."
        )
        
        # Modern create_agent call for 2026 LangChain versions
        agent_executor = create_agent(
            model=llm, 
            tools=tools, 
            system_prompt=system_instructions
        )
        print("🚀 Document Agent initialized.")

        # --- STEP 8.4: Execute Practical Task ---
        print("\n--- 🔍 Starting Analysis ---")
        query = "What is the deadline and budget mentioned in the notes.txt file?"
        
        response = await agent_executor.ainvoke({"messages": [("user", query)]})
        
        print("\n--- 🏁 FINAL AGENT RESPONSE ---")
        print(response["messages"][-1].content)

    except Exception as e:
        print(f"❌ Error during execution: {e}")

# --- THE CRITICAL INDENTATION FIX ---
if __name__ == "__main__":
    try:
        # This starts the main loop
        asyncio.run(main())
    except KeyboardInterrupt:
        # This catches Ctrl+C and exits cleanly
        print("\n👋 Document Assistant shutting down...")
        sys.exit(0)