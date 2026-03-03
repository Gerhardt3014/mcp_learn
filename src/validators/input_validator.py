"""Simple validation helpers for the learning project."""

from __future__ import annotations


def require_string(arguments: dict, field_name: str) -> str:
    value = arguments.get(field_name)
    if not value or not isinstance(value, str):
        raise ValueError(f"{field_name} is required and must be a string")
    return value
