import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


async def main() -> None:
    file_path = Path(__file__).with_name("server.py")

    server = StdioServerParameters(
        command=sys.executable,
        args=[str(file_path)],
    )

    client = Client(server)
    print("1. Client作成。まだServerProcessはない")

    async with client:
        print("2. server process起動し、 stdio接続")

        tools = await client.list_tools()

        print("3. Tools", [tool.name for tool in tools.tools])

        result = await client.call_tool("add", {"a": 10, "b": 20})

        print("4. Result", result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
