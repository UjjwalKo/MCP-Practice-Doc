# MCP Project Study Notes

These are study notes that summarize what I practiced in this repository around the Model Context Protocol (MCP). The focus is on understanding MCP concepts, architecture, transports, and the concrete examples implemented in each chapter.

## About MCP
MCP is a protocol for connecting AI clients to external tools and data sources in a consistent, transport-agnostic way. A server exposes tools (capabilities) and a client discovers and invokes those tools using the MCP message format. The protocol separates the tool implementation from the model or client that calls it.

## Why MCP is used
MCP is useful because it:
1. Standardizes how tools are exposed to AI clients across languages and runtimes.
2. Decouples tool implementations from client frameworks, making tools reusable.
3. Supports multiple transports, so the same tool server can run locally or remotely.
4. Encourages a consistent lifecycle: discover tools, call tools with arguments, return structured results.

## MCP architecture
At a high level, MCP has four layers:
1. **Tool server**: Implements tools and exposes them over an MCP transport.
2. **Transport**: Carries MCP messages (requests, responses, notifications).
3. **Client**: Connects to one or more MCP servers, lists tools, and invokes tools.
4. **AI framework integration**: Optional adapters (such as LangChain) that let models call MCP tools.

The flow is: client connects over a transport, initializes a session, fetches available tools, and calls tools with arguments. The server executes the tool and returns structured data.

## MCP transport layer
MCP is transport-agnostic. In this project I practiced two transports:

### stdio transport
**What it is:** The MCP server is a local process and communication happens through the process stdin/stdout streams.

**Why it matters:** It is simple, fast, and ideal for local development or a single user tool server running alongside a client.

**When to use stdio:**
1. Local tools bundled with a desktop app or IDE.
2. CLI-based workflows where the tool server is spawned on demand.
3. Single-user environments where process-level isolation is sufficient.

### streamable-http transport
**What it is:** The MCP server exposes an HTTP endpoint (for example `/mcp`) and the client exchanges MCP messages over HTTP with streaming support.

**Why it matters:** It enables remote or multi-client access and works well when the server needs to be hosted as a service.

**When to use streamable-http:**
1. Remote tool servers accessed over a network.
2. Multi-client environments where many clients share the same MCP service.
3. When you need an HTTP-friendly deployment model (containers, cloud services).

### Choosing between stdio and streamable-http
Use **stdio** for local, single-user, low-latency setups where the server can be spawned as a child process. Use **streamable-http** when the server is remote, needs to be shared, or must integrate with HTTP infrastructure.

## What I practiced in this project

| Chapter | Files | What I practiced |
| --- | --- | --- |
| CH_1_Create_MCP | `01_First_MCP_Server_Stdio.py` | Built a FastMCP server with two tools (`fetch`, `process`) and ran it over stdio. |
| CH_1_Create_MCP | `02_Python_Client.py` | Used the low-level MCP stdio client to initialize a session, list tools, and call a tool with arguments. |
| CH_1_Create_MCP | `03_langchain_client.py` | Connected to a stdio MCP server using `MultiServerMCPClient` and listed tools via LangChain adapters. |
| CH_2_HTTP_MCP | `01_http_mcp.py` | Created a FastMCP server that runs over the `streamable-http` transport on port 8050. |
| CH_2_HTTP_MCP | `02_langchain_client.py` | Connected to both a stdio server and a streamable-http server in one client configuration. |
| CH_3_3rdParty_MCP | `community_mcp.py` | Used a third-party MCP server (`duckduckgo-mcp-server`) with `uvx` and invoked a tool through LangChain adapters. |

### Notes on the implemented tools
In the local FastMCP examples, the tool functions return simple structured responses to confirm the MCP flow:
- `fetch` and `fetch_http` return a basic payload to represent data retrieval.
- `process` and `process_http` accept a path argument and return a processed result.

This keeps the focus on the MCP lifecycle (discover, invoke, respond) rather than complex business logic.

## Summary of the MCP lifecycle I practiced
1. **Server setup**: Define tools with `@mcp.tool()` and run the server with a chosen transport.
2. **Client setup**: Create a client session (native MCP client or LangChain adapter).
3. **Tool discovery**: List available tools from the server.
4. **Tool invocation**: Call tools with structured arguments and inspect the structured response.

These notes reflect the core MCP ideas and the concrete stdio and streamable-http examples implemented in this repo.
