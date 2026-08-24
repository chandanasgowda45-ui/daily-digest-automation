import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")


def get_news(country="us", category="technology", limit=5):
    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "country": country,
        "category": category,
        "pageSize": limit,
        "apiKey": API_KEY
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("News API Error:", response.text)
        return []

    data = response.json()

    return data.get("articles", [])


if __name__ == "__main__":
    articles = get_news()

    for i, article in enumerate(articles, 1):
        print(f"{i}. {article['title']}")
        print(f"   {article['url']}")
        print()