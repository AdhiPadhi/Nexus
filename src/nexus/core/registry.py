from nexus.core.schemas import ToolDefinition
from nexus.tools.display import get_brightness, set_brightness, increase_brightnessby, decrease_brightnessby


TOOL_DEFINITIONS ={
    "set_brightness": ToolDefinition(
        name="set_brightness",
        description="Set the brightness of the device",
        parameters={type: "object","properties":{"level":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["level"]},
        requires_approval=False 
    ),

    "get_brightness": ToolDefinition(
        name="get_brightness",
        description="Get the current brightness of the device",
        parameters={},
        requires_approval=False
    ),
    "increase_brightnessby": ToolDefinition(
        name="increase_brightnessby",
        description="Increase the brightness of the device by a specified amount",
        parameters={type: "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
    ),

    "decrease_brightnessby": ToolDefinition(
        name="decrease_brightnessby",
        description="Decrease the brightness of the device by a specified amount",
        parameters={type: "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
    ),

}

TOOLS={"set_brightness": set_brightness,
       "get_brightness": get_brightness,
       "increase_brightnessby": increase_brightnessby,
       "decrease_brightnessby": decrease_brightnessby}