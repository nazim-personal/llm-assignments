import requests
from bs4 import BeautifulSoup


def get_website_text(url):
    """
    Fetches and extracts readable text from a website
    """

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")

        text = " ".join(p.get_text() for p in paragraphs)

        return text

    except requests.exceptions.RequestException as e:
        print(f"Error fetching website: {e}")
        return None