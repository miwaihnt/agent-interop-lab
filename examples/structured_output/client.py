import asyncio

from mcp import Client
from server import mcp


async def main() -> None:
    client = Client(mcp)
    async with client:
        tools = await client.list_tools()
        tool = next(tool for tool in tools.tools if tool.name == "add_details")
        print("output_schema:", tool.output_schema)

        result = await client.call_tool(
            "add_details",
            {"a": 10, "b": 20},
        )
        print("content:", result.content)
        print("structured_content:", result.structured_content)

        broken_result = await client.call_tool("broken_add_details", {"a": 10, "b": 20})

        print("is_error:", broken_result.is_error)
        print("content:", broken_result.content)
        print("structured_content:", broken_result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
