from fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool()
def fetch_http():
    '''Use this tool to fetch data from the source.'''
    return {"data": "Hello, MCP!"}

@mcp.tool()
def process_http(path:str):
    '''Use this tool to process the fetched data.'''
    return {"processed_data": "Data has been processed.! at path: " + path}

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8050)