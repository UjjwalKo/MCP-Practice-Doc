from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os

# Create a client instance
async def main():
    # Create the instance of the MultiServerMCPClient
    client = MultiServerMCPClient(
    # MCP server config JSON
    {
        "data_fetch_mcp_stdio":{
            "transport": "stdio",
            "command": "uvx",
            "args": ["duckduckgo-mcp-server"],
        }
    })
    # list the tools
    tools = await client.get_tools()
    print("Available Tools:", tools)

    # result
    fetch_tool = tools[0]
    result = await fetch_tool.ainvoke({"query": "What is the capital of Nepal?"})
    print("Result:", result)

if __name__ == "__main__":
    asyncio.run(main())