import pytest
from mcp import Client

from examples.structured_output.server import mcp


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_add_details_publishes_output_schema() -> None:
    client = Client(mcp)
    async with client:
        tools = await client.list_tools()
        tool = next(tool for tool in tools.tools if tool.name == "add_details")

        assert tool.output_schema is not None

        properties = tool.output_schema["properties"]

        assert set(properties) == {
            "operation",
            "left",
            "right",
            "result",
        }

        assert properties["operation"]["type"] == "string"
        assert properties["result"]["type"] == "integer"


@pytest.mark.anyio
async def test_add_details_returns_structured_content() -> None:

    client = Client(mcp)
    async with client:
        result = await client.call_tool("add_details", {"a": 10, "b": 20})

    # 結果がエラーではない
    assert result.is_error is False

    # tool結果の一致
    assert result.structured_content == {
        "operation": "add",
        "left": 10,
        "right": 20,
        "result": 30,
    }


@pytest.mark.anyio
async def test_broken_add_details_returns_tool_error() -> None:
    client = Client(mcp)

    async with client:
        result = await client.call_tool("broken_add_details", {"a": 10, "b": 20})

        assert result.is_error is True
        assert result.structured_content is None
