import os
from nexus.core.temp_executor import execute_tool_call
from nexus.core.schemas import ToolCall
APPS = {
    "chrome": "chrome",
    "vs code": "code",
    "vscode": "code",
    "notepad": "notepad",
    "calculator": "calc",
    "file explorer": "explorer",
    "cmd": "cmd",
    "word": "winword",
    "excel": "excel",
    "settings": "ms-settings:",
}

def open_app(name):
    name = name.lower().strip()
    cmd = APPS.get(name, name)
    try:
        os.startfile(cmd)
        return {"opened app": name}
    except FileNotFoundError:
        raise RuntimeError({"error": "App not found"})
    except OSError as e:
        raise RuntimeError({"some error occured": str(e)})


