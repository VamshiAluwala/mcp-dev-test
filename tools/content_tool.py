"""Content generation tool wrapper."""

from __future__ import annotations

from services.langchain_service import generate_content


def create_content(topic: str) -> str:
    return generate_content(topic)
