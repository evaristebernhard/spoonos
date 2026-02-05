import os
from typing import List, Optional

from spoon_ai.tools.base import BaseTool


DEFAULT_ALLOWED_EXTS = [
    ".md",
    ".txt",
    ".py",
    ".js",
    ".ts",
    ".tsx",
    ".jsx",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".ini",
    ".cfg",
    ".html",
    ".css",
    ".sh",
    ".ps1",
    ".sol",
    ".rs",
    ".go",
    ".java",
]


class ReadFileTool(BaseTool):
    name: str = "read_file"
    description: str = "Read a text file with size and extension limits."
    parameters: dict = {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "File path"},
            "max_chars": {
                "type": "integer",
                "description": "Maximum characters to return",
                "default": 8000,
            },
            "start_line": {
                "type": "integer",
                "description": "Start reading at this line (1-based)",
                "default": 1,
            },
            "allow_exts": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Allowed file extensions (e.g., .md, .py)",
            },
        },
        "required": ["path"],
    }

    async def execute(
        self,
        path: str,
        max_chars: int = 8000,
        start_line: int = 1,
        allow_exts: Optional[List[str]] = None,
    ) -> str:
        if not os.path.exists(path):
            return f"Error: file does not exist: {path}"
        if not os.path.isfile(path):
            return f"Error: path is not a file: {path}"

        ext = os.path.splitext(path)[1].lower()
        allowed = DEFAULT_ALLOWED_EXTS if not allow_exts else allow_exts
        if ext and ext not in allowed:
            return (
                "Error: file extension not allowed. "
                f"Extension: {ext}. Allowed: {', '.join(allowed)}"
            )

        size = os.path.getsize(path)
        if start_line < 1:
            start_line = 1

        content_lines: List[str] = []
        total_chars = 0
        current_line = 0
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            for line in handle:
                current_line += 1
                if current_line < start_line:
                    continue
                content_lines.append(line)
                total_chars += len(line)
                if total_chars >= max_chars:
                    break

        content = "".join(content_lines)
        truncated = len(content) >= max_chars

        if truncated:
            content = content[:max_chars] + "\n...[truncated]"

        return (
            f"FILE: {path}\n"
            f"SIZE: {size} bytes\n"
            f"START_LINE: {start_line}\n"
            "---\n"
            f"{content}"
        )
