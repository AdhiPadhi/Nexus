from nexus.core.schemas import ToolDefinition, ToolCall, ToolResult
from nexus.core.registry import TOOL_DEFINITIONS, TOOLS


def execute_tool_call(tool_call: ToolCall) -> ToolResult:
    tool_name = tool_call.name
    arguments = tool_call.arguments

    if tool_name not in TOOLS:
        return ToolResult(success=False, error=f"Tool '{tool_name}' not found.")

    tool_function = TOOLS[tool_name]
    try:
        result = tool_function(**arguments)
        return ToolResult(success=True, data=result)
    except Exception as e:
        return ToolResult(success=False, error=str(e))



