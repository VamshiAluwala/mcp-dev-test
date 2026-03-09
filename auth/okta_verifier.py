"""Okta JWT verifier construction for FastMCP."""

from __future__ import annotations

from fastmcp.server.auth import RemoteAuthProvider
from fastmcp.server.auth.providers.jwt import JWTVerifier

from config import Settings


def create_okta_verifier(settings: Settings) -> RemoteAuthProvider:
    if not settings.okta_issuer:
        raise ValueError("OKTA_ISSUER is required")
    if not settings.okta_audience:
        raise ValueError("OKTA_AUDIENCE is required")
    if not settings.required_scopes:
        raise ValueError("REQUIRED_SCOPES must contain at least one scope")
    if not settings.mcp_base_url:
        raise ValueError("MCP_BASE_URL is required")

    token_verifier = JWTVerifier(
        jwks_uri=f"{settings.okta_issuer}/v1/keys",
        issuer=settings.okta_issuer,
        audience=settings.okta_audience,
        required_scopes=settings.required_scopes,
    )

    return RemoteAuthProvider(
        token_verifier=token_verifier,
        authorization_servers=[settings.okta_issuer],
        base_url=settings.mcp_base_url,
        scopes_supported=settings.required_scopes,
        resource_name="Secure Okta MCP Server",
    )
