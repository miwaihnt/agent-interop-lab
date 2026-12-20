from mcp.server import MCPServer
from pydantic import BaseModel, Field


class AdditionResult(BaseModel):
    operation: str
    left: int
    right: int
    result: int = Field(description="Addition result")


mcp = MCPServer("Demo")


@mcp.tool()
def add_details(a: int, b: int) -> AdditionResult:
    return AdditionResult(
        operation="add",
        left=a,
        right=b,
        result=a + b,
    )


@mcp.tool()
def broken_add_details(a: int, b: int) -> AdditionResult:
    # 学習用に、型注釈と異なる不正な値を返す
    return {
        "operation": "add",
        "left": a,
        "right": b,
    }
