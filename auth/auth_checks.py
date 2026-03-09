"""Custom authorization checks used by tools."""

from __future__ import annotations

from fastmcp.exceptions import AuthorizationError
from fastmcp.server.auth import AuthContext


def require_verified_email(ctx: AuthContext) -> bool:
    if ctx.token is None:
        raise AuthorizationError("Authentication required")

    email_verified = ctx.token.claims.get("email_verified")
    if not email_verified:
        raise AuthorizationError("Email must be verified")

    return True
