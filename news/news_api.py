import requests
from config import NEWS_API_KEY, BASE_URL

def get_news():

    params = {
        "country": "us",
        "apiKey": NEWS_API_KEY
    }

    response = requests.get(BASE_URL, params=params)

    data = response.json()

    articles = data.get("articles", [])

    news_list = []

    for article in articles:

        news = {
            "title": article.get("title"),
            "description": article.get("description"),
            "url": article.get("url"),
            "image": article.get("urlToImage")
        }

        news_list.append(news)

    return news_list