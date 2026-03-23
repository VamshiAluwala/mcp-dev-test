"""
LangChain Service

This module provides a content generation service using LangChain
for creating professional articles based on a given topic.
"""

from __future__ import annotations

from langchain_openai import ChatOpenAI
import requests
from bs4 import BeautifulSoup



def _build_llm() -> ChatOpenAI:
    """
    Builds and returns a ChatOpenAI instance configured
    with a specific model and temperature setting.

    Returns:
        ChatOpenAI: An instance of ChatOpenAI with GPT-4o-mini model.
    """
    return ChatOpenAI(model="gpt-4o-mini", temperature=0.3)


def scrape_web_page(url: str) -> str:
    """
    Scrapes the content of a web page given its URL.

    Args:
        url (str): The URL of the web page to scrape.

    Returns:
        str: The text content of the web page.
    """
    try:
        response = requests.get(url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            return soup.get_text()
        else:
            return f"Failed to retrieve the page, status code: {response.status_code}"
    except requests.RequestException as e:
        return f"An error occurred: {str(e)}"


def generate_content(topic: str) -> str:
    """
    Generates a professional article about the specified topic.

    Args:
        topic (str): The topic to generate content about.

    Returns:
        str: The generated content as a string.
    """
    llm = _build_llm()
    prompt = f"Write a short professional article about: {topic}"
    response = llm.invoke(prompt)
    return response.content
