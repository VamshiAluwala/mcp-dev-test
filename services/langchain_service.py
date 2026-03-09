"""LangChain-backed content generation service."""

from __future__ import annotations

from langchain_openai import ChatOpenAI


def _build_llm() -> ChatOpenAI:
    return ChatOpenAI(model="gpt-4o-mini", temperature=0.3)


def generate_content(topic: str) -> str:
    llm = _build_llm()
    prompt = f"Write a short professional article about: {topic}"
    response = llm.invoke(prompt)
    return response.content
