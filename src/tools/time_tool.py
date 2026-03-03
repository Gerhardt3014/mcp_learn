"""Learning tool: return current time for a timezone."""

from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo


TOOL_DEFINITION = {
    "name": "get_time",
    "description": "Return current local time for a given timezone",
    "inputSchema": {
        "type": "object",
        "properties": {
            "timezone": {
                "type": "string",
                "description": "IANA timezone name, for example Asia/Shanghai",
            }
        },
        "required": ["timezone"],
    },
}


def execute(arguments: dict) -> dict:
    timezone = arguments.get("timezone")
    if not timezone or not isinstance(timezone, str):
        raise ValueError("timezone is required and must be a string")

    current_time = datetime.now(ZoneInfo(timezone)).isoformat()
    return {
        "content": [
            {
                "type": "text",
                "text": current_time,
            }
        ]
    }
