import os
from typing import List, Optional

from spoon_ai.tools.base import BaseTool


DEFAULT_IGNORES = [
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    "dist",
    "build",
    "out",
    ".next",
    ".yarn",
    "artifacts",
    "cache",
    ".idea",
    ".vscode",
]


class RepoTreeTool(BaseTool):
    name: str = "repo_tree"
    description: str = "List a repository tree with depth and entry limits."
    parameters: dict = {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Root directory path"},
            "max_depth": {
                "type": "integer",
                "description": "Maximum depth to traverse",
                "default": 3,
            },
            "max_entries": {
                "type": "integer",
                "description": "Maximum number of entries to return",
                "default": 200,
            },
            "ignore": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Directory names to ignore",
            },
            "include_hidden": {
                "type": "boolean",
                "description": "Include hidden files and folders",
                "default": False,
            },
        },
        "required": ["path"],
    }

    async def execute(
        self,
        path: str,
        max_depth: int = 3,
        max_entries: int = 200,
        ignore: Optional[List[str]] = None,
        include_hidden: bool = False,
    ) -> str:
        if not os.path.exists(path):
            return f"Error: path does not exist: {path}"
        if not os.path.isdir(path):
            return f"Error: path is not a directory: {path}"

        ignore_set = set(DEFAULT_IGNORES)
        if ignore:
            ignore_set.update(ignore)

        lines: List[str] = []
        entry_count = 0

        root_name = os.path.basename(os.path.abspath(path)) or path
        lines.append(f"{root_name}/")

        def should_ignore(name: str) -> bool:
            if not include_hidden and name.startswith("."):
                return True
            return name in ignore_set

        def walk(current: str, depth: int, prefix: str) -> None:
            nonlocal entry_count
            if depth > max_depth:
                return

            try:
                entries = sorted(os.listdir(current))
            except Exception as exc:
                lines.append(f"{prefix}[error] {exc}")
                return

            visible_entries = []
            for name in entries:
                if should_ignore(name):
                    continue
                visible_entries.append(name)

            for idx, name in enumerate(visible_entries):
                if entry_count >= max_entries:
                    lines.append(f"{prefix}... (truncated at {max_entries} entries)")
                    return

                is_last = idx == len(visible_entries) - 1
                connector = "`-- " if is_last else "|-- "
                full_path = os.path.join(current, name)
                lines.append(f"{prefix}{connector}{name}")
                entry_count += 1

                if os.path.isdir(full_path):
                    extension = "    " if is_last else "|   "
                    walk(full_path, depth + 1, prefix + extension)

        walk(path, 1, "")
        return "\n".join(lines)
