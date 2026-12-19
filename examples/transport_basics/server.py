from mcp.server import MCPServer

mcp = MCPServer("Demo")


@mcp.tool()
def add(a: int, b: int) -> int:
    return a + b


@mcp.resource("greeting://{name}")
def greeting(name: str) -> str:
    return f"Hello {name}!"


@mcp.resource("app/config")
def app_config() -> str:
    return "thema=dark"


if __name__ == "__main__":
    mcp.run(transport="stdio")
