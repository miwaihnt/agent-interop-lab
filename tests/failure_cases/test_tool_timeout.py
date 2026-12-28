import sqlite3
from contextlib import closing
from pathlib import Path

import anyio
import pytest
from mcp import Client, MCPError
from mcp.server import MCPServer


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
@pytest.mark.parametrize(
    ("commit_before_wait", "expected_quantity"),
    [(False, 10), (True, 9)],
    ids=["before-commit", "after-commit"],
)
async def test_tool_timeout_cancels_handler_at_transaction_boundary(
    tmp_path: Path, commit_before_wait: bool, expected_quantity: int
) -> None:
    mcp = MCPServer("Timeout experiment")
    database = tmp_path / "inventory.sqlite3"
    reached_wait = anyio.Event()
    hold_response = anyio.Event()
    handler_cancelled = anyio.Event()
    handler_exited = anyio.Event()

    with closing(sqlite3.connect(database)) as writer:
        with writer:
            writer.execute("CREATE TABLE inventory (quantity INTEGER NOT NULL)")
            writer.execute("INSERT INTO inventory VALUES (10)")

        @mcp.tool()
        async def reserve_one() -> str:
            try:
                with writer:
                    writer.execute("UPDATE inventory SET quantity = quantity - 1")
                    if not commit_before_wait:
                        reached_wait.set()
                        await hold_response.wait()

                if commit_before_wait:
                    reached_wait.set()
                    await hold_response.wait()

                return "reserved"
            except anyio.get_cancelled_exc_class():
                handler_cancelled.set()
                raise
            finally:
                handler_exited.set()

        with anyio.fail_after(5):
            async with Client(mcp) as client:
                with pytest.raises(MCPError) as exc_info:
                    await client.call_tool("reserve_one", {}, read_timeout_seconds=0.2)

                assert exc_info.value.code == -32001
                assert reached_wait.is_set(), (
                    "Handler must reach the wait before timeout"
                )
                # Observe cancellation before Client context teardown can cause it.
                await handler_exited.wait()
                assert handler_cancelled.is_set()
                assert not writer.in_transaction

                with closing(sqlite3.connect(database)) as reader:
                    row = reader.execute("SELECT quantity FROM inventory").fetchone()
                    assert row == (expected_quantity,)
