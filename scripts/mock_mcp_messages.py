"""Print a minimal MCP-style message flow for learning purposes.

This script does not implement a full MCP transport. It only helps you see
how initialize, tools/list, and tools/call messages fit together.
"""

from __future__ import annotations

import json


def pretty(label: str, payload: dict) -> None:
    print(f"\n=== {label} ===")
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def main() -> None:
    initialize_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "clientInfo": {
                "name": "claude-code-cli",
                "version": "learning-demo",
            }
        },
    }
    initialize_response = {
        "jsonrpc": "2.0",
        "id": 1,
        "result": {
            "serverInfo": {
                "name": "demo-mcp-server",
                "version": "0.1.0",
            },
            "capabilities": {
                "tools": {},
            },
        },
    }
    tools_list_request = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list",
        "params": {},
    }
    tools_list_response = {
        "jsonrpc": "2.0",
        "id": 2,
        "result": {
            "tools": [
                {
                    "name": "get_time",
                    "description": "Return current local time for a given timezone",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "timezone": {
                                "type": "string",
                            }
                        },
                        "required": ["timezone"],
                    },
                }
            ]
        },
    }
    tool_call_request = {
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "get_time",
            "arguments": {
                "timezone": "Asia/Shanghai",
            },
        },
    }
    tool_call_response = {
        "jsonrpc": "2.0",
        "id": 3,
        "result": {
            "content": [
                {
                    "type": "text",
                    "text": "2026-03-03T20:00:00+08:00",
                }
            ]
        },
    }

    pretty("Initialize Request", initialize_request)
    pretty("Initialize Response", initialize_response)
    pretty("Tools List Request", tools_list_request)
    pretty("Tools List Response", tools_list_response)
    pretty("Tool Call Request", tool_call_request)
    pretty("Tool Call Response", tool_call_response)


if __name__ == "__main__":
    main()
