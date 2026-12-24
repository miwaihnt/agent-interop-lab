import pytest
from mcp import Client, MCPError

from examples.transport_basics.server import mcp


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_reading_unknown_resource_raises_mcp_error() -> None:
    uri = "sales/doc"

    async with Client(mcp) as client:
        with pytest.raises(MCPError) as exc_info:
            await client.read_resource(uri)

    assert exc_info.value.code == -32602
    assert exc_info.value.data == {"uri": uri}
