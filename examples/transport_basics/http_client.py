import asyncio

from mcp import Client


async def main() -> None:
    server_url = "http://127.0.0.1:8100/mcp"
    client = Client(server_url)

    print("1. clientの初期化。接続はまだしていない")

    async with client:
        print("2. transport streamable httpで接続")
        tools = await client.list_tools()
        print("3. tools", [tool.name for tool in tools.tools])

        result = await client.call_tool("add", {"a": 10, "b": 20})

        print("4. Result", result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
