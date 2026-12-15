from nexus.core.schemas import ToolDefinition
from nexus.tools.display import get_brightness, set_brightness, increase_brightnessby, decrease_brightnessby
from nexus.tools.audio import unmute_volume, mute_volume,get_volume, set_volume, increase_volumeby, decrease_volumeby
from nexus.tools.wifi import connect_wifi, current_wifi, disconnect_wifi, get_availablenetworks
from nexus.tools.application import open_app
from nexus.tools.filesystems import create_folder, create_file, find_file,open_path, find_folder
from nexus.tools.bluetooth import connect_bluetooth, current_bluetooth, disconnect_bluetooth, get_availablebluetooth
from nexus.tools.terminal import run_command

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
    "create_folder": ToolDefinition(
        name="create_folder",
        description="Create a new folder at the specified path",
        parameters={"type": "object","properties":{"path":{"type": "string"}},"required":["path"]},
        requires_approval=False
    ),
    "create_file": ToolDefinition(
        name="create_file",
        description="Create a new file at the specified path",
        parameters={"type": "object","properties":{"path":{"type": "string"}},"required":["path"]},
        requires_approval=False
    ),
    "find_file": ToolDefinition(
        name="find_file",
        description="Find a file by name in the specified directory",
        parameters={"type": "object","properties":{"name":{"type": "string"},"directory":{"type": "string"}},"required":["name","directory"]},
        requires_approval=False
    ),
    "open_path": ToolDefinition(
        name="open_path",
        description="Open a file or directory at the specified path",
        parameters={"type": "object","properties":{"path":{"type": "string"}},"required":["path"]},
        requires_approval=False
    ),
    "find_folder": ToolDefinition(
        name="find_folder",
        description="Find a folder by name in the specified directory",
        parameters={"type": "object","properties":{"name":{"type": "string"},"directory":{"type": "string"}},"required":["name","directory"]},
        requires_approval=False
    ),

    "connect_bluetooth": ToolDefinition(
        name="connect_bluetooth",
        description="Connect to a Bluetooth device with the given name",
        parameters={"type": "object","properties":{"bluetoothname":{"type": "string"}},"required":["bluetoothname"]},
        requires_approval=False
    ),
    "current_bluetooth": ToolDefinition(
        name="current_bluetooth",
        description="Get a list of currently connected Bluetooth devices",
        parameters={},
        requires_approval=False
    ),
    "disconnect_bluetooth": ToolDefinition(
        name="disconnect_bluetooth",
        description="Disconnect from a Bluetooth device with the given name",
        parameters={"type": "object","properties":{"bluetoothname":{"type": "string"}},"required":["bluetoothname"]},
        requires_approval=False
    ),
    "get_availablebluetooth": ToolDefinition(
        name="get_availablebluetooth",
        description="Get a list of available Bluetooth devices",
        parameters={},
        requires_approval=False
    ),
    "run_command": ToolDefinition(
        name="run_command",
        description="Run a command in the terminal and return the output",
        parameters={"type": "object","properties":{"command":{"type": "string"}},"required":["command"]},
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
        "open_app": open_app,
        "create_folder": create_folder,
        "create_file": create_file,
        "find_file": find_file,
        "open_path": open_path,
        "find_folder": find_folder,
        "connect_bluetooth": connect_bluetooth,
        "current_bluetooth": current_bluetooth,
        "disconnect_bluetooth": disconnect_bluetooth,
        "get_availablebluetooth": get_availablebluetooth,
        "run_command": run_command
       }