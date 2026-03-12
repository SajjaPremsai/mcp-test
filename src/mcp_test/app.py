import os
from mcp.server.fastmcp import FastMCP

port = int(os.environ.get("PORT", 8000))

mcp = FastMCP(
    "demo-mcp-server",
    host="0.0.0.0",
    port=port
)

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    return a + b

@mcp.tool()
def reverse_text(text: str) -> str:
    return text[::-1]

def main():
    mcp.run(
        transport="streamable-http"
    )

if __name__ == "__main__":
    main()