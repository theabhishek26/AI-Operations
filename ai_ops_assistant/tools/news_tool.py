import requests
import os
from dotenv import load_dotenv

load_dotenv()

class NewsTool:
    def get_latest_news(self, query="technology"):
        api_key = os.getenv("NEWS_API_KEY")
        if not api_key:
            raise ValueError("NEWS_API_KEY is missing")

        url = "https://newsapi.org/v2/top-headlines"

        params = {
            "q": query,
            "language": "en",
            "apiKey": api_key
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        articles = response.json().get("articles", [])[:5]

        return [
            {
                "title": a.get("title"),
                "source": a.get("source", {}).get("name")
            }
            for a in articles
        ]
