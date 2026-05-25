from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os

# Path to the MCP server script
mcp_server_script = os.path.join((os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),"CH_1_Create_MCP","01_First_MCP_Server_Stdio.py")

# Path to the virtual environment
venv_path = os.path.join((os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),".venv")

# Create a client instance
async def main():
    # Create the instance of the MultiServerMCPClient
    client = MultiServerMCPClient(
    # MCP server config JSON
    {
        "data_fetch_mcp_stdio":{
            "transport": "stdio",
            "command": os.path.join(venv_path, "Scripts", "python.exe"),
            "args": [str(mcp_server_script)],
        },
         "data_fetch_mcp_http":{
            "transport": "streamable-http",
            "url": "http://localhost:8050/mcp"
        },
    })
    # list the tools
    tools = await client.get_tools()
    print("Available Tools:", tools)

if __name__ == "__main__":
    asyncio.run(main())