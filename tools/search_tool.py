"""Tavily search helper."""

from __future__ import annotations

import os

from tavily import TavilyClient


def search_web(query: str) -> dict:
    api_key = os.getenv("TAVILY_API_KEY", "")
    if not api_key:
        raise ValueError("TAVILY_API_KEY is required")

    client = TavilyClient(api_key=api_key)
    return client.search(query=query, max_results=5, search_depth="advanced")
