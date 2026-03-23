"""
main.py
-------
This module sets up a secure FastMCP server using Okta OAuth for authentication and scoped tools access.

This includes:
- Environment loading with dotenv
- Configuration loading
- Tool setup with FastMCP and scoped authorization
- Definition of several example tools (add, subtract, web search, etc.)
"""

from __future__ import annotations

from dotenv import load_dotenv
from fastmcp import FastMCP
from fastmcp.server.auth import require_scopes
from fastmcp.server.dependencies import get_access_token
from fastmcp.server.middleware import AuthMiddleware

from auth.auth_checks import require_verified_email
from auth.okta_verifier import create_okta_verifier
from config import load_settings
from tools.content_creation_tool import advanced_create_content as create_content
from tools.math_tools import add_numbers, subtract_numbers
from tools.search_tool import search_web

load_dotenv()
settings = load_settings()

add_auth = []

mcp = FastMCP(
    name="Secure Okta MCP Server",
    auth=auth_verifier,
    middleware=[AuthMiddleware(auth=scope_guard)],
)


@mcp.tool(auth=add_auth)
def add(a: int, b: int) -> int:
    return add_numbers(a, b)


@mcp.tool(auth=scope_guard)
def subtract(a: int, b: int) -> int:
    return subtract_numbers(a, b)


@mcp.tool(auth=scope_guard)
def tavily_search(query: str) -> dict:
    return search_web(query)


@mcp.tool(auth=scope_guard)
def generate_article(topic: str) -> str:
    return create_content(topic)


@mcp.tool(auth=scope_guard)
def whoami() -> dict | str:
    token = get_access_token()
    if token is None:
        return "anonymous"

    return {
        "client_id": token.client_id,
        "scopes": token.scopes,
        "claims": token.claims,
    }


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host=settings.host,
        port=settings.port,
        path=settings.path,
    )
if __name__ == "__main__":
    mcp.run(
        transport="http",
        host=settings.host,
        port=settings.port,
        path=settings.path,
    )
