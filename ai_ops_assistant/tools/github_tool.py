import os
import requests
from dotenv import load_dotenv

load_dotenv()

class GitHubTool:
    BASE_URL = "https://api.github.com/search/repositories"

    def search_repositories(self, query: str):
        headers = {}
        token = os.getenv("GITHUB_TOKEN")
        if token:
            headers["Authorization"] = f"Bearer {token}"

        params = {"q": query, "sort": "stars", "order": "desc"}
        r = requests.get(self.BASE_URL, params=params, headers=headers, timeout=10)
        r.raise_for_status()

        items = r.json()["items"][:3]
        return [
            {
                "name": repo["full_name"],
                "stars": repo["stargazers_count"],
                "description": repo["description"]
            }
            for repo in items
        ]
