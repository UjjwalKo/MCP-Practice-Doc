import os
import asyncio
from mcp.client.stdio import stdio_client 
from mcp import ClientSession, StdioServerParameters, client

# Path to the MCP server script
MCP_SERVER_SCRIPT_PATH = os.path.join((os.path.dirname(os.path.abspath(__file__))), '01_First_MCP_Server_Stdio.py')

server_params = StdioServerParameters(
    command="python",
    args=[str(MCP_SERVER_SCRIPT_PATH)],
    env={},
)

# Create a Client Session
async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            # Fetch the tools
            tools = await session.list_tools()
            print("Available tools:", tools)

            # Use the fetch tool
            result = await session.call_tool("process", arguments={"path":"/path/to/data"})
            print("Result: ", result)

if __name__ == "__main__":
    asyncio.run(main())