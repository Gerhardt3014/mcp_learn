"""Learning tool: safely read a file inside an allowed root."""

from __future__ import annotations

from pathlib import Path


TOOL_DEFINITION = {
    "name": "read_file",
    "description": "Read a UTF-8 text file within an allowed root directory",
    "inputSchema": {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Relative file path inside the allowed root directory",
            }
        },
        "required": ["path"],
    },
}


def execute(arguments: dict, allowed_root: Path) -> dict:
    requested_path = arguments.get("path")
    if not requested_path or not isinstance(requested_path, str):
        raise ValueError("path is required and must be a string")

    base = allowed_root.resolve()
    target = (base / requested_path).resolve()
    if base not in target.parents and target != base:
        raise ValueError("requested path is outside the allowed root")
    if not target.exists():
        raise FileNotFoundError(f"file does not exist: {requested_path}")
    if not target.is_file():
        raise ValueError(f"path is not a file: {requested_path}")

    text = target.read_text(encoding="utf-8")
    return {
        "content": [
            {
                "type": "text",
                "text": text,
            }
        ]
    }
