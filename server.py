"""FastMCP Gateway entrypoint: ``server.py:mcp``.

All of the server's code lives in the groupme-mcp-server package that uv.lock
pins; this file only hands its server object to the Gateway.
"""

from groupme_mcp_server.server import mcp

__all__ = ["mcp"]
