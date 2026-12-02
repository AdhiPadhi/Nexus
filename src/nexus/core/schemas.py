from pydantic import BaseModel, Field
from typing import Any


class ToolDefinition(BaseModel):
    name: str
    description: str
    parameters: dict
    requires_approval: bool = False


class ToolCall(BaseModel):
    name: str
    arguments: dict = Field(default_factory=dict)


class ToolResult(BaseModel):
    success: bool
    data: Any = None
    error: str | None = None