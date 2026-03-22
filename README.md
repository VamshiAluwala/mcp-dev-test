# Secure FastMCP + Okta OAuth Server

Production-style FastMCP v3 server secured with Okta OAuth/OIDC.  
It verifies JWT access tokens via Okta JWKS, enforces scopes, applies custom authorization checks, and exposes tools for math, web search, and content generation.

## Usage

Authentication and authorization are managed through Okta's OAuth 2.0 and OpenID Connect (OIDC) mechanisms. This means no traditional login page setup is needed; instead, clients must handle authentication flow with the Okta Authorization Server before accessing the Secure FastMCP server.

After obtaining the OAuth access token, the server verifies the token, checks for necessary scopes, and applies additional authorization checks such as verifying the user's email address for certain tools.

Ensure your client application properly manages token acquisition and storage to integrate seamlessly with this server.

## Architecture

```text
MCP Client / Agent
        |
        | OAuth Login
        v
Okta Authorization Server
        |
        | JWT Access Token
        v
FastMCP Server
        |
        +-- Token Verification (JWKS)
        +-- Scope Authorization
        +-- Identity Extraction
        |
        v
Tools
- Tavily Search
- Addition
- Subtraction
- Content Generator (LangChain)
```

## Project Structure

```text
secure-mcp-okta/
|
|- main.py
|- config.py
|- requirements.txt
|- .env
|- README.md
|- auth/
|  |- __init__.py
|  |- okta_verifier.py
|  |- auth_checks.py
|- tools/
|  |- __init__.py
|  |- math_tools.py
|  |- search_tool.py
|  |- content_tool.py
|- services/
|  |- __init__.py
|  |- langchain_service.py
|- examples/
   |- client_example.py
```

## Features Implemented

- Okta OAuth/OIDC JWT verification with JWKS
- OAuth-based login functionality
- Scope-based authorization
- Extra auth check for verified email on sensitive tool
- Identity extraction via `whoami` tool
- Tavily web search tool
- Addition and subtraction tools
- LangChain-powered article generation tool

## Prerequisites

- Python 3.10+
- Okta tenant with an Authorization Server (commonly `default`)
- API Access Management enabled in Okta
- OpenAI API key
- Tavily API key

## Okta Setup

1. Create an OAuth 2.0 app integration in Okta for your MCP client.
2. In your Authorization Server, set audience to match `OKTA_AUDIENCE`.
3. Add scopes you plan to enforce, for example `api`.
4. Ensure issued access tokens contain expected claims (`email_verified`, `sub`, etc.).
5. Confirm issuer value looks like:
   `https://your-company.okta.com/oauth2/default`
6. Create or use a pre-registered client app and note `client_id` (and `client_secret` if confidential client).
7. Add redirect URI to the Okta app:
   `http://localhost:8765/callback`

## Install

```bash
python3 -m venv venv-okta-mcp
source venv-okta-mcp/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Configuration

Update `.env`:

```env
OPENAI_API_KEY=xxxxx
TAVILY_API_KEY=xxxxx

OKTA_DOMAIN=https://your-company.okta.com
OKTA_ISSUER=https://your-company.okta.com/oauth2/default
OKTA_AUDIENCE=api
REQUIRED_SCOPES=api
MCP_BASE_URL=http://localhost:8000
REQUIRE_VERIFIED_EMAIL_FOR_ADD=false
OKTA_CLIENT_ID=your_okta_client_id
OKTA_CLIENT_SECRET=optional_client_secret
OAUTH_CALLBACK_PORT=8765
```

`REQUIRED_SCOPES` supports comma-separated values, for example:

```env
REQUIRED_SCOPES=api,profile
```

## Run Server

```bash
python main.py
```

Server endpoint:

```text
http://localhost:8000/mcp
```

## Tools Exposed

- `add(a: int, b: int)`: Requires configured scopes (and optionally `email_verified=true` when `REQUIRE_VERIFIED_EMAIL_FOR_ADD=true`)
- `subtract(a: int, b: int)`: Requires configured scopes
- `tavily_search(query: str)`: Requires configured scopes
- `generate_article(topic: str)`: Requires configured scopes
- `whoami()`: Requires configured scopes and returns token identity data

## Sample Client Call

Use `examples/client_example.py`:

```bash
python examples/client_example.py
```

Client flow:

1. Discovers protected-resource metadata from FastMCP.
2. Resolves Okta authorization server metadata.
3. Uses pre-registered `OKTA_CLIENT_ID` (no local DCR fallback).
4. Starts auth flow and calls MCP tool with token.

## Security Notes

- JWT signature validation uses Okta JWKS (`{issuer}/v1/keys`).
- Token validation covers issuer, audience, expiration, and required scopes.
- Optional custom auth check (`require_verified_email`) blocks unverified emails when enabled.
- Identity can be audited through token claims in `whoami`.

## Production Enhancements

- Add structured audit logs: user, tool, request ID, latency.
- Add rate limiting (for example Redis + SlowAPI).
- Add observability (OpenTelemetry + Prometheus).
- Add RBAC using Okta groups (`admin`, `developer`, `viewer`).
- Add tenant-aware policy checks for multi-tenant deployments.

## Troubleshooting

- `OKTA_ISSUER is required`: set `OKTA_ISSUER` in `.env`.
- `OKTA_AUDIENCE is required`: set `OKTA_AUDIENCE` in `.env`.
- `MCP_BASE_URL is required`: set `MCP_BASE_URL` to the server public URL (for local testing: `http://localhost:8000`).
- `Set OKTA_CLIENT_ID in .env`: add a pre-registered Okta OAuth client ID for the sample client.
- `TAVILY_API_KEY is required`: set `TAVILY_API_KEY` in `.env`.
- Authorization errors: ensure token has required scopes from `REQUIRED_SCOPES`.
- `Email must be verified`: set `REQUIRE_VERIFIED_EMAIL_FOR_ADD=true` only after your access token includes `email_verified=true`.
- `externally-managed-environment` with pip: your shell may alias `pip` to Homebrew pip. Use `python -m pip ...` after activating venv, or run `unalias pip`.
