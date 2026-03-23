"""
This module provides an advanced content creation tool utilizing LangChain.
"""

from services.langchain_service import generate_content

def advanced_create_content(topic: str, style: str = "professional") -> str:
    """
    Generates content based on the provided topic and style.

    Args:
        topic (str): The topic to generate content about.
        style (str): The style of the content (default is "professional").

    Returns:
        str: The generated content as a string.
    """
    content = generate_content(topic)
    # Here, we can further modify the content based on the style
    return f"[{style.upper()}]: {content}"
