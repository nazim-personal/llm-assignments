import os
from llm.ollama_client import get_ollama_client


def summarize_text(text):
    """
    Sends text to Ollama for summarization
    """

    client = get_ollama_client()

    text = text[:6000]  # prevent token overflow

    response = client.chat.completions.create(
        model=os.getenv("OLLAMA_MODEL"),
        messages=[
            {
                "role": "system",
                "content": "You are an AI that summarizes web pages clearly."
            },
            {
                "role": "user",
                "content": f"Summarize the following content with bullet points:\n\n{text}"
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content