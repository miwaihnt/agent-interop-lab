import asyncio

from mcp import Client
from mcp.types import TextResourceContents
from server import mcp


async def main() -> None:
    print("1. Clientを生成。まだ接続していない。")
    client = Client(mcp, raise_exceptions=True)

    async with client:
        print("2. in-memory Transportを開いた")

        tools = await client.list_tools()
        print("3. tools", [tool.name for tool in tools.tools])

        result = await client.call_tool("add", {"a": 10, "b": 20})

        print("4.result", result.content)
        print("5. Structerd result", result.structured_content)

        # Resourceの確認
        resources = await client.list_resources()
        print("Resources", [resource.uri for resource in resources.resources])

        templates = await client.list_resource_templates()
        print(
            "Resource templates:",
            [template.uri_template for template in templates.resource_templates],
        )

        result = await client.read_resource("greeting://shuhei")
        for content in result.contents:
            if isinstance(content, TextResourceContents):
                print("Resource content:", content.text)

    print("6. Transportを閉じる")


if __name__ == "__main__":
    asyncio.run(main())
