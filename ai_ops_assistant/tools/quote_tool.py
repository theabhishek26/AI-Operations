import requests

class QuoteTool:
    def get_random_quote(self):
        url = "https://api.quotable.io/random"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        return {
            "quote": data["content"],
            "author": data["author"]
        }
