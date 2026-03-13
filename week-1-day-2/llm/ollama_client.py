import os
from openai import OpenAI

def get_ollama_client():
    """
    Creates an OpenAI-compatible client for Ollama
    """
    client = OpenAI(
        base_url=os.getenv("OLLAMA_BASE_URL"),
        api_key=os.getenv("OLLAMA_API_KEY"),
    )
    return client