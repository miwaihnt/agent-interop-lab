import pytest
from mcp import Client
from mcp.types import TextContent

from examples.structured_output.server import mcp


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_unkown_tool_call() -> None:
    client = Client(mcp)

    async with client:
        result = await client.call_tool("unkown", {})

        assert result.is_error is True
        assert result.structured_content is None
        (message,) = result.content
        assert isinstance(message, TextContent)
        assert message.text == "Unknown tool: unkown"
