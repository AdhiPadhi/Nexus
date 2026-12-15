import os
from pathlib import Path

ROOT = Path.home().resolve()

BLOCKED = {
    ".exe", ".bat", ".cmd", ".ps1", ".vbs", ".msi",
    ".js", ".lnk", ".scr", ".com", ".hta", ".reg",
    ".wsf", ".pif", ".cpl", ".py", ".pyw", ".jar", ".url"
}


def validate_path(path: str):
    if not path or not path.strip():
        raise ValueError("Path cannot be empty")

    target = Path(path.strip()).expanduser().resolve()

    if not target.is_relative_to(ROOT):
        raise PermissionError(f"Only paths inside {ROOT} are allowed")

    if any(":" in part for part in target.parts[1:]):
        raise ValueError("Invalid path")

    return target


def validate_name(name: str):
    name = name.strip()

    if not name or name in {".", ".."}:
        raise ValueError("Invalid name")

    if any(c in '<>:"/\\|?*' or ord(c) < 32 for c in name):
        raise ValueError("Invalid characters in name")

    if name.endswith("."):
        raise ValueError("Invalid name")

    if Path(name).is_reserved():
        raise ValueError("Reserved Windows name")

    return name


def open_path(path: str):
    target = validate_path(path)

    if not target.exists():
        raise FileNotFoundError(f"Path not found: {target}")

    if target.is_dir():
        kind = "folder"
    elif target.is_file():
        kind = "file"
        if target.suffix.lower() in BLOCKED:
            raise PermissionError(f"Opening {target.suffix} files is not allowed")
    else:
        raise ValueError("Unsupported path type")

    os.startfile(str(target))

    return {"opened": str(target), "type": kind}


def create_folder(name: str, directory: str):
    name = validate_name(name)
    base = validate_path(directory)

    if not base.is_dir():
        raise FileNotFoundError(f"Directory not found: {base}")

    folder = validate_path(str(base / name))
    folder.mkdir(exist_ok=False)

    return {"path": str(folder), "created": True}


def create_file(name: str, directory: str):
    name = validate_name(name)
    base = validate_path(directory)

    if not base.is_dir():
        raise FileNotFoundError(f"Directory not found: {base}")

    file = validate_path(str(base / name))
    file.touch(exist_ok=False)

    return {"path": str(file), "created": True}


def search_paths(name, base, max_results, search_folders):
    if not name or not name.strip():
        raise ValueError("Name cannot be empty")

    if type(max_results) is not int or not 1 <= max_results <= 100:
        raise ValueError("max_results must be between 1 and 100")

    if not base.is_dir():
        raise FileNotFoundError(f"Directory not found: {base}")

    target = name.strip().casefold()
    matches = []

    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [
            d for d in dirnames
            if not (Path(dirpath) / d).is_symlink()
            and not getattr(Path(dirpath) / d, "is_junction", lambda: False)()
            and (Path(dirpath) / d).resolve().is_relative_to(ROOT)
        ]

        entries = dirnames if search_folders else filenames

        for entry in entries:
            if target in entry.casefold():
                path = Path(dirpath) / entry

                if not path.resolve().is_relative_to(ROOT):
                    continue

                matches.append(str(path))

                if len(matches) > max_results:
                    return {
                        "matches": matches[:max_results],
                        "count": max_results,
                        "truncated": True
                    }

    return {
        "matches": matches,
        "count": len(matches),
        "truncated": False
    }


def find_file(name: str, folder: str = "", max_results: int = 1):
    base = validate_path(folder) if folder.strip() else ROOT
    return search_paths(name, base, max_results, False)


def find_folder(name: str, max_results: int = 1):
    return search_paths(name, ROOT, max_results, True)
