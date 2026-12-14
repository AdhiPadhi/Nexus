from nexus.core.schemas import ToolDefinition
from nexus.tools.display import get_brightness, set_brightness, increase_brightnessby, decrease_brightnessby
from nexus.tools.audio import unmute_volume, mute_volume,get_volume, set_volume, increase_volumeby, decrease_volumeby
from nexus.tools.wifi import connect_wifi, current_wifi, disconnect_wifi, get_availablenetworks
from nexus.tools.application import open_app

TOOL_DEFINITIONS ={
    "set_brightness": ToolDefinition(
        name="set_brightness",
        description="Set the brightness of the device",
        parameters={"type": "object","properties":{"level":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["level"]},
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
        parameters={"type": "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
    ),

    "decrease_brightnessby": ToolDefinition(
        name="decrease_brightnessby",
        description="Decrease the brightness of the device by a specified amount",
        parameters={"type": "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
    ),

    "get_volume": ToolDefinition(
        name="get_volume",
        description="Get the current volume of the device",
        parameters={},
        requires_approval=False
    ),

    "set_volume": ToolDefinition(
        name="set_volume",
        description="Set the volume of the device to an absolute percentage between 0 and 100",
        parameters={"type": "object","properties":{"level":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["level"]},
        requires_approval=False
    ),
    "increase_volumeby": ToolDefinition(
        name="increase_volumeby",
        description="Increase the volume of the device by a specified amount",
        parameters={"type": "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
        
    ),
    "decrease_volumeby": ToolDefinition(
        name="decrease_volumeby",
        description="Decrease the volume of the device by a specified amount",
        parameters={"type": "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
    ),  
    "unmute_volume": ToolDefinition(
        name="unmute_volume",
        description="Unmute the device volume",
        parameters={},
        requires_approval=False
    ),
    "mute_volume": ToolDefinition(
        name="mute_volume",
        description="Mute the device volume",
        parameters={},
        requires_approval=False
    ),
    "connect_wifi": ToolDefinition(
        name="connect_wifi",
        description="Connect to a Wi-Fi network with the given name and optional password",
        parameters={"type": "object","properties":{"wifiname":{"type": "string"},"password":{"type": "string"}},"required":["wifiname"]},
        requires_approval=False
    ),
    "get_availablenetworks": ToolDefinition(
        name="get_availablenetworks",
        description="Get a list of available Wi-Fi networks",
        parameters={},
        requires_approval=False
    ),
    "current_wifi": ToolDefinition(
        name="current_wifi",
        description="Get the name of the currently connected Wi-Fi network",
        parameters={},
        requires_approval=False
    ),
    "disconnect_wifi": ToolDefinition(
        name="disconnect_wifi",
        description="Disconnect from the current Wi-Fi network",
        parameters={},
        requires_approval=False
    ),
    "open_app": ToolDefinition(
        name="open_app",
        description="Open a specified application on the system",
        parameters={"type": "object","properties":{"name":{"type": "string"}},"required":["name"]},
        requires_approval=False
    ),
}

TOOLS={"set_brightness": set_brightness,
       "get_brightness": get_brightness,
       "increase_brightnessby": increase_brightnessby,
       "decrease_brightnessby": decrease_brightnessby,
       "unmute_volume": unmute_volume,
       "mute_volume": mute_volume,
        "get_volume": get_volume,
        "set_volume": set_volume,
        "increase_volumeby": increase_volumeby,
        "decrease_volumeby": decrease_volumeby,
        "connect_wifi": connect_wifi,
        "get_availablenetworks": get_availablenetworks,
        "current_wifi": current_wifi,
        "disconnect_wifi": disconnect_wifi,
        "open_app": open_app
       }