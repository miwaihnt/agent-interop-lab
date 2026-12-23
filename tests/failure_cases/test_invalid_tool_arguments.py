import pytest
from mcp import Client

from examples.structured_output.server import mcp


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_add_details_rejects_invalid_integer_argument() -> None:
    client = Client(mcp)

    async with client:
        result = await client.call_tool("add_details", {"a": "non-an-integer", "b": 20})

        assert result.is_error is True
        assert result.structured_content is None
