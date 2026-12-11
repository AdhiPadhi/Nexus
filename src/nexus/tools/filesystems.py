import os
from pathlib import Path
import shutil

ROOT = Path(r'C:/Users')

BLOCKED = {".exe", ".bat", ".cmd", ".ps1", ".vbs", ".msi", ".js", ".lnk", ".scr"}

def open_path(path: str):

    try:
        if not path or not path.strip():
            raise ValueError("path cannot be empty")

        target = Path(path.strip()).resolve()

        if not target.exists():
            raise FileNotFoundError(f"Path not found: {target}")
        if ROOT.resolve() not in [target, *target.parents]:
            raise PermissionError(f"Only paths inside {ROOT} can be opened")

        kind = "folder" if target.is_dir() else "file"
        if kind == "file" and target.suffix.lower() in BLOCKED:
            raise PermissionError(f"Opening {target.suffix} files is not allowed")

        os.startfile(target)
        return {"opened": str(target), "type": kind}
    except Exception as e:
        raise RuntimeError(f"Failed to open '{path}': {e}")




def create_folder(name: str, directory: str):

    try:
        if not name or not name.strip():
            raise ValueError("name cannot be empty")
        name = name.strip()
        if Path(name).name != name:
            raise ValueError("name must be a folder name only, not a path")

        if not directory or not directory.strip():
            raise ValueError("directory cannot be empty")
        base = Path(directory.strip()).resolve()
        if not base.is_dir():
            raise FileNotFoundError(f"Directory not found: {base}")

        folder = base / name
        if folder.exists():
            raise FileExistsError(f"A file with this name already exists: {folder}")

        folder.mkdir()
        return {"path": str(folder), "created": True}
    except Exception as e:
        raise RuntimeError(f"Failed to create folder '{name}': {e}")


def create_file(name: str, directory: str):
    try:
        if not name or not name.strip():
            raise ValueError("name cannot be empty")
        name = name.strip()
        if Path(name).name != name:
            raise ValueError("name must be a file name only, not a path")

        if directory.strip():
            base = Path(directory.strip()).resolve()
            if not base.is_dir():
                raise FileNotFoundError(f"Directory not found: {base}")
        else:
            raise ValueError("directory cannot be empty")
        file = base / name

        if file.exists():
            raise FileExistsError(f"File already exists: {file}")

        file.touch() 

        return {"path": str(file)}
    except Exception as e:
        raise RuntimeError(f"Failed to create file '{name}': {e}")



def find_file(name: str, folder: str = "", max_results: int = 1):

    try:
        if not name or not name.strip():
            raise ValueError("name cannot be empty")

        if folder.strip():              
            base = Path(folder).resolve()
        else:                          
            base = ROOT

        if not base.is_dir():
            raise FileNotFoundError(f"Folder not found: {base}")

        target = name.strip().lower()
        matches = []

        for dirpath, _, filenames in os.walk(base):
            for f in filenames:
                f_lower = f.lower()
                if (target in f_lower):
                    matches.append(str(Path(dirpath) / f))
                    if len(matches) >= max_results:
                        return {"matches": matches, "count": len(matches), "truncated": True}

        return {"matches": matches, "count": len(matches), "truncated": False}
    except Exception as e:
        raise RuntimeError(f"Failed to search for file '{name}': {e}")



def find_folder(name: str, max_results: int = 1):
    try:
        if not name or not name.strip():
            raise ValueError("name cannot be empty")
        
        target = name.strip().lower()
        matches = []

        for dirpath, dirnames, _ in os.walk(ROOT):
            for d in dirnames:
                d_lower = d.lower()
                if (target in d_lower):
                    matches.append(str(Path(dirpath) / d))
                    if len(matches) >= max_results:
                        return {"matches": matches, "count": len(matches)}

        return {"matches": matches, "count": len(matches)}
    except Exception as e:
        raise RuntimeError(f"Failed to search for folder '{name}': {e}")



# def delete_file(path:str):
#     return