import asyncio
import os
from dotenv import load_dotenv

# Modern LangChain & MCP Adapter Imports
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent 
from langchain_openai import ChatOpenAI

load_dotenv()

async def main():
    # --- STEP 6.1: Set up MCP client ---
    server_path = os.path.join(os.getcwd(), "music_server.py")
    
    server_config = {
        "classical_music": {
            "command": "python",
            "args": [server_path],
            "transport": "stdio",
        }
    }

    client = MultiServerMCPClient(server_config)
    
    try:
        # --- STEP 5: Access Resources & Tools ---
        # Fetching resources (blobs)
        resources = await client.get_resources()
        
        # Hardcoded context for Step 5 to ensure the Agent knows its focus
        resource_context = "This library focuses on common practice period harmony and sonata forms."
        
        if resources:
            print(f"✅ STEP 5: Successfully discovered {len(resources)} Resource(s).")
            
        # Load the tools
        tools = await client.get_tools()
        print(f"✅ STEP 3/4: {len(tools)} Tool(s) loaded from MCP Server.")

        # --- STEP 6: Create Comprehensive Agent ---
        # Update: In modern LangChain, we pass 'model' and 'system_prompt'
        # Instead of 'prompt'
        print("🔧 Initializing Agent...")
        
        system_instructions = (
            "You are a professional music librarian. "
            f"Context from MCP: {resource_context}. "
            "Use your tools to answer user questions about the music catalog."
        )
        
        # CORRECTED CALL for 2026 versions
        agent_executor = create_agent(
            model="gpt-4o", 
            tools=tools, 
            system_prompt=system_instructions
        )
        
        print("✅ STEP 6: MCP Agent initialized and ready.")

        # --- TEST: Execution ---
        print("\n--- 🎼 Running Final Query ---")
        query = "What harmony style do you focus on, and can you find 3 Beethoven works?"
        
        response = await agent_executor.ainvoke({"messages": [("user", query)]})
        
        print("\n--- 🏁 FINAL LIBRARIAN RESPONSE ---")
        # Accessing the message content
        print(response["messages"][-1].content)

    except Exception as e:
        print(f"❌ Error during execution: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass