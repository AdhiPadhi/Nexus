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
        description="Set screen brightness to a target level between 0% and 100%.",
        parameters={"type": "object","properties":{"level":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["level"]},
        requires_approval=False 
    ),

    "get_brightness": ToolDefinition(
        name="get_brightness",
        description="Return the current screen brightness as a percentage.",
        parameters={},
        requires_approval=False
    ),
    "increase_brightnessby": ToolDefinition(
        name="increase_brightnessby",
        description="Increase screen brightness by the specified number of percentage points.",
        parameters={"type": "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
    ),

    "decrease_brightnessby": ToolDefinition(
        name="decrease_brightnessby",
        description="Decrease screen brightness by the specified number of percentage points.",
        parameters={"type": "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
    ),

    "get_volume": ToolDefinition(
        name="get_volume",
        description="Return the current system volume as a percentage.",
        parameters={},
        requires_approval=False
    ),

    "set_volume": ToolDefinition(
        name="set_volume",
        description="Set system volume to a target level between 0% and 100%.",
        parameters={"type": "object","properties":{"level":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["level"]},
        requires_approval=False
    ),
    "increase_volumeby": ToolDefinition(
        name="increase_volumeby",
        description="Increase system volume by the specified number of percentage points.",
        parameters={"type": "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
        
    ),
    "decrease_volumeby": ToolDefinition(
        name="decrease_volumeby",
        description="Decrease system volume by the specified number of percentage points.",
        parameters={"type": "object","properties":{"amount":{"type": "integer", "minimum": 0, "maximum": 100}},"required":["amount"]},
        requires_approval=False
    ),  
    "unmute_volume": ToolDefinition(
        name="unmute_volume",
        description="Unmute system audio without changing the volume level.",
        parameters={},
        requires_approval=False
    ),
    "mute_volume": ToolDefinition(
        name="mute_volume",
        description="Mute system audio without changing the volume level.",
        parameters={},
        requires_approval=False
    ),
    "connect_wifi": ToolDefinition(
        name="connect_wifi",
        description="Connect to a Wi-Fi network by its full name (SSID) using a saved profile or a supplied password.",
        parameters={"type": "object","properties":{"wifiname":{"type": "string"},"password":{"type": "string"}},"required":["wifiname"]},
        requires_approval=False
    ),
    "get_availablenetworks": ToolDefinition(
        name="get_availablenetworks",
        description="Scan for nearby Wi-Fi networks and return their names (SSIDs).",
        parameters={},
        requires_approval=False
    ),
    "current_wifi": ToolDefinition(
        name="current_wifi",
        description="Return the name (SSID) of the connected Wi-Fi network or None if disconnected.",
        parameters={},
        requires_approval=False
    ),
    "disconnect_wifi": ToolDefinition(
        name="disconnect_wifi",
        description="Disconnect from the current Wi-Fi network while keeping Wi-Fi enabled.",
        parameters={},
        requires_approval=False
    ),
    "open_app": ToolDefinition(
        name="open_app",
        description="Launch an installed application by name.",
        parameters={"type": "object","properties":{"name":{"type": "string"}},"required":["name"]},
        requires_approval=False
    ),
    "create_folder": ToolDefinition(
        name="create_folder",
        description="Create a new folder in the specified parent directory.",
        parameters={
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Exact new folder name requested by the user."
                },
                "directory": {
                    "type": "string",
                    "description": "Existing parent directory. Use ~/Desktop for Desktop, ~/Documents for Documents and ~/Downloads for Downloads."
                }
            },
            "required": ["name", "directory"],
            "additionalProperties": False
        },
        requires_approval=True
    ),

    "create_file": ToolDefinition(
        name="create_file",
        description="Create an empty file with the specified filename in an existing directory.",
        parameters={
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "directory": {"type": "string"}
            },
            "required": ["name", "directory"],
            "additionalProperties": False
        },
        requires_approval=True
    ),

    "find_file": ToolDefinition(
        name="find_file",
        description="Search a folder and its subfolders for files matching a full or partial filename, starting in the user's home directory by default.",
        parameters={
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "folder": {"type": "string"},
                "max_results": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 100
                }
            },
            "required": ["name"],
            "additionalProperties": False
        },
        requires_approval=False
    ),

    "find_folder": ToolDefinition(
        name="find_folder",
        description="Search the user's home directory and its subfolders for folders matching a full or partial name.",
        parameters={
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "max_results": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 100
                }
            },
            "required": ["name"],
            "additionalProperties": False
        },
        requires_approval=False
    ),

    "open_path": ToolDefinition(
        name="open_path",
        description="Open an existing file or folder at the specified path.",
        parameters={
            "type": "object",
            "properties": {
                "path": {"type": "string"}
            },
            "required": ["path"],
            "additionalProperties": False
        },
        requires_approval=True
    ),

    "connect_bluetooth": ToolDefinition(
        name="connect_bluetooth",
        description="Connect to a Bluetooth device by its full name.",
        parameters={"type": "object","properties":{"bluetoothname":{"type": "string"}},"required":["bluetoothname"]},
        requires_approval=False
    ),
    "current_bluetooth": ToolDefinition(
        name="current_bluetooth",
        description="List Bluetooth devices currently connected through Nexus.",
        parameters={},
        requires_approval=False
    ),
    "disconnect_bluetooth": ToolDefinition(
        name="disconnect_bluetooth",
        description="Disconnect the named Bluetooth device from Nexus.",
        parameters={"type": "object","properties":{"bluetoothname":{"type": "string"}},"required":["bluetoothname"]},
        requires_approval=False
    ),
    "get_availablebluetooth": ToolDefinition(
        name="get_availablebluetooth",
        description="Scan for nearby Bluetooth devices and return the detected devices.",
        parameters={},
        requires_approval=False
    ),
    "run_command": ToolDefinition(
        name="run_command",
        description="Run a Windows terminal command and return its standard output, error output and exit code.",
        parameters={"type": "object","properties":{"command":{"type": "string"}},"required":["command"]},
        requires_approval=True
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