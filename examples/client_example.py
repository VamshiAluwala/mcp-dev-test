"""Example MCP client call using OAuth."""

from __future__ import annotations

import asyncio
import base64
import json
import os
from pathlib import Path
import webbrowser

from dotenv import load_dotenv
from fastmcp import Client
from fastmcp.client.auth import OAuth


class BrowserFirstOAuth(OAuth):
    """OAuth provider that opens browser directly without preflight rejection."""

    def _bind(self, mcp_url: str) -> None:
        super()._bind(mcp_url)
        # Okta can deny RFC 8707 resource indicators for localhost resources.
        # Disable resource parameter injection for authorize/token requests.
        self.context.should_include_resource_param = (  # type: ignore[method-assign]
            lambda _protocol_version=None: False
        )

    async def redirect_handler(self, authorization_url: str) -> None:
        print("\nOpen this URL in your browser if it does not open automatically:\n")
        print(authorization_url)
        print()
        webbrowser.open(authorization_url)


def _decode_jwt_payload_without_verify(token: str) -> dict:
    try:
        parts = token.split(".")
        if len(parts) < 2:
            return {"error": "not_a_jwt"}
        payload_b64 = parts[1]
        padded = payload_b64 + "=" * (-len(payload_b64) % 4)
        payload_bytes = base64.urlsafe_b64decode(padded.encode())
        return json.loads(payload_bytes.decode())
    except Exception as exc:
        return {"error": f"decode_failed: {exc}"}


async def run() -> None:
    env_path = Path(__file__).resolve().parents[1] / ".env"
    load_dotenv(env_path)

    client_id = os.getenv("OKTA_CLIENT_ID")
    client_secret = os.getenv("OKTA_CLIENT_SECRET")
    callback_port = int(os.getenv("OAUTH_CALLBACK_PORT", "8765"))
    if not client_id:
        raise RuntimeError(
            "Set OKTA_CLIENT_ID in .env. "
            "Okta often does not support open dynamic client registration for this flow."
        )

    oauth = BrowserFirstOAuth(
        scopes=["openid", "profile", "email", "api"],
        client_id=client_id,
        client_secret=client_secret or None,
        callback_port=callback_port,
    )

    try:
        async with Client("http://localhost:8000/mcp", auth=oauth) as client:
            result = await client.call_tool("add", {"a": 5, "b": 7})
            print(result)
    except Exception as exc:
        print(f"\nConnection failed: {exc}\n")
        token = None
        if hasattr(oauth, "context") and getattr(oauth.context, "current_tokens", None):
            token = oauth.context.current_tokens.access_token
        if token:
            claims = _decode_jwt_payload_without_verify(token)
            print("Token debug (unverified):")
            print(f"iss: {claims.get('iss')}")
            print(f"aud: {claims.get('aud')}")
            print(f"scope: {claims.get('scope')}")
            print(f"scp: {claims.get('scp')}")
        raise


if __name__ == "__main__":
    asyncio.run(run())
