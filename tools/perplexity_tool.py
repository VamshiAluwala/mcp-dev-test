"""Perplexity AI web scraping tool."""

from __future__ import annotations
import os
import requests


class PerplexityAIClient:
    """Client to interact with Perplexity AI for web scraping."""
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("PERPLEXITY_API_KEY is required")
        self.api_key = os.getenv("PERPLEXITY_API_KEY", "")

    def scrape_web(self, query: str) -> dict:
        headers = {'Authorization': f'Bearer {self.api_key}'}
        response = requests.get(f'https://api.perplexity.ai/scrape?query={query}', headers=headers)
        if response.status_code != 200:
            raise RuntimeError(f'Failed to scrape: {response.status_code} {response.text}')
        return response.json()


def scrape_using_perplexity(query: str) -> dict:
    api_key = os.getenv("PERPLEXITY_API_KEY", "")
    client = PerplexityAIClient(api_key=api_key)
    return client.scrape_web(query=query)
