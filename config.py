"""Application configuration for the secure MCP server."""

from __future__ import annotations

import os
from dataclasses import dataclass


def _split_csv(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


def _to_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    tavily_api_key: str
    okta_domain: str
    okta_issuer: str
    okta_audience: str
    required_scopes: list[str]
    mcp_base_url: str
    require_verified_email_for_add: bool
    host: str = "0.0.0.0"
    port: int = 8000
    path: str = "/mcp"


def load_settings() -> Settings:
    required_scopes = _split_csv(os.getenv("REQUIRED_SCOPES", "api"))

    return Settings(
        openai_api_key=os.getenv("OPENAI_API_KEY", ""),
        tavily_api_key=os.getenv("TAVILY_API_KEY", ""),
        okta_domain=os.getenv("OKTA_DOMAIN", ""),
        okta_issuer=os.getenv("OKTA_ISSUER", ""),
        okta_audience=os.getenv("OKTA_AUDIENCE", ""),
        required_scopes=required_scopes,
        mcp_base_url=os.getenv("MCP_BASE_URL", "http://localhost:8000"),
        require_verified_email_for_add=_to_bool(
            os.getenv("REQUIRE_VERIFIED_EMAIL_FOR_ADD"), default=False
        ),
    )
