import requests
from assistant import speak

API_KEY = "1daeafe636bf49a6a4a0ee6caa3dffcd"

def get_news():

    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"

    response = requests.get(url)

    data = response.json()

    articles = data["articles"]

    for i in range(5):

        headline = articles[i]["title"]

        print(f"{i+1}. {headline}")

        speak(headline)