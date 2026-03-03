"""Minimal learning server that mimics the core shape of an MCP server."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Callable

from src.tools import file_tool, time_tool

ToolHandler = Callable[[dict], dict]


class MinimalMCPServer:
    """Register tools, list them, and dispatch calls by name."""

    def __init__(self, allowed_root: Path | None = None) -> None:
        self.allowed_root = (allowed_root or Path.cwd()).resolve()
        self._tools: dict[str, dict] = {}
        self._handlers: dict[str, ToolHandler] = {}

    def register_tool(self, definition: dict, handler: ToolHandler) -> None:
        name = definition["name"]
        self._tools[name] = definition
        self._handlers[name] = handler

    def read_file_tool(self, arguments: dict) -> dict:
        return file_tool.execute(arguments, self.allowed_root)

    def list_tools(self) -> dict:
        return {
            "tools": list(self._tools.values()),
        }

    def call_tool(self, name: str, arguments: dict) -> dict:
        if name not in self._handlers:
            return {
                "error": {
                    "code": -32601,
                    "message": f"Unknown tool: {name}",
                }
            }
        try:
            return self._handlers[name](arguments)
        except Exception as exc:  # Learning code should surface clear errors.
            return {
                "error": {
                    "code": -32000,
                    "message": str(exc),
                }
            }


def print_json(label: str, payload: dict) -> None:
    print(f"\n=== {label} ===")
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def main() -> None:
    server = MinimalMCPServer()
    server.register_tool(time_tool.TOOL_DEFINITION, time_tool.execute)
    server.register_tool(file_tool.TOOL_DEFINITION, server.read_file_tool)

    tools_list = {
        "jsonrpc": "2.0",
        "id": 2,
        "result": server.list_tools(),
    }
    tool_call = {
        "jsonrpc": "2.0",
        "id": 3,
        "result": server.call_tool(
            "get_time",
            {
                "timezone": "UTC",
            },
        ),
    }

    print_json("Tools List Response", tools_list)
    print_json("Tool Call Response", tool_call)


if __name__ == "__main__":
    main()
