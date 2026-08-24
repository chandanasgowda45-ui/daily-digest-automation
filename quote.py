import requests


def get_quote():
    url = "https://zenquotes.io/api/random"

    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        print("Quote API Error:", response.status_code)
        return None

    data = response.json()

    if not data:
        print("No quote received.")
        return None

    return {
        "quote": data[0]["q"],
        "author": data[0]["a"]
    }


if __name__ == "__main__":
    quote = get_quote()

    if quote:
        print("Quote:", quote["quote"])
        print("Author:", quote["author"])