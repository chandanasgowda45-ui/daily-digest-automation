from datetime import datetime
import os

from dotenv import load_dotenv

from news import get_news
from quote import get_quote
from weather import get_weather

load_dotenv()

CITY = os.getenv("CITY")

def generate_news_html(articles):
    html = ""

    for i, article in enumerate(articles, 1):
        title = article.get("title", "No title available")
        description = article.get("description") or "No description available."
        url = article.get("url", "#")

        html += f"""
        <div class="news-item">
            <h3>{i}. {title}</h3>
            <p>{description}</p>
            <a href="{url}">Read More →</a>
        </div>
        """

    return html


def generate_email():

    # Get news
    articles = get_news()

    # Get weather
    weather = get_weather("Mandya")

    if weather is None:
        weather = {
            "city": "Mandya",
            "temperature": "Unavailable",
            "feels_like": "Unavailable",
            "humidity": "Unavailable",
            "condition": "Weather unavailable"
        }

    # Get quote
    quote_data = get_quote()

    # Read HTML template
    with open("template.html", "r", encoding="utf-8") as file:
        html = file.read()

    # Generate news HTML
    news_html = generate_news_html(articles)

    # Replace placeholders
    html = html.replace(
        "{{ date }}",
        datetime.now().strftime("%A, %B %d, %Y")
    )

    html = html.replace(
        "{{ weather_city }}",
        str(weather["city"])
    )

    html = html.replace(
        "{{ temperature }}",
        str(weather["temperature"])
    )

    html = html.replace(
        "{{ feels_like }}",
        str(weather["feels_like"])
    )

    html = html.replace(
        "{{ humidity }}",
        str(weather["humidity"])
    )

    html = html.replace(
        "{{ weather_condition }}",
        str(weather["condition"])
    )

    html = html.replace(
        "{{ news_items }}",
        news_html
    )

    # Add quote
    if quote_data:
        html = html.replace(
            "{{ quote }}",
            quote_data["quote"]
        )

        html = html.replace(
            "{{ quote_author }}",
            quote_data["author"]
        )

    else:
        html = html.replace(
            "{{ quote }}",
            "Stay focused and keep moving forward."
        )

        html = html.replace(
            "{{ quote_author }}",
            "Daily Digest"
        )

    return html


if __name__ == "__main__":

    html = generate_email()

    with open(
        "daily_digest.html",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(html)

    print("Email HTML generated successfully!")
    print("Saved as: daily_digest.html")