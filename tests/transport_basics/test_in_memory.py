import pytest
from mcp import Client

from examples.transport_basics.server import mcp


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_add_tool_in_memory() -> None:
    async with Client(mcp, raise_exceptions=True) as client:
        tools = await client.list_tools()
        tool_names = [tool.name for tool in tools.tools]
        assert "add" in tool_names

        result = await client.call_tool("add", {"a": 10, "b": 20})

        assert result.is_error is False
        assert result.structured_content == {"result": 30}
