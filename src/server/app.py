"""A slightly more structured server wrapper for the learning project."""

from __future__ import annotations

from pathlib import Path

from src.logging.logger import get_logger
from src.minimal_mcp_server import MinimalMCPServer
from src.tools import file_tool, time_tool


def build_server(allowed_root: Path | None = None) -> MinimalMCPServer:
    server = MinimalMCPServer(allowed_root=allowed_root)
    server.register_tool(time_tool.TOOL_DEFINITION, time_tool.execute)
    server.register_tool(file_tool.TOOL_DEFINITION, server.read_file_tool)
    get_logger("learning-mcp.server").info("server initialized")
    return server
