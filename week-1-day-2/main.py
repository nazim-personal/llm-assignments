import os
from utils.web_scraper import get_website_text
from llm.summarizer import summarize_text

from dotenv import load_dotenv

load_dotenv()

def main():
    print("Fetching website content...")
    text = get_website_text(os.getenv("WEBSITE_URL"))

    if not text:
        print("Failed to fetch website.")
        return

    print("Summarizing content with Ollama...")
    summary = summarize_text(text)

    print("\n===== SUMMARY =====\n")
    print(summary)


if __name__ == "__main__":
    main()