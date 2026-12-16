import requests
import os
API_KEY=os.environ.get("NEWS_API_KEY")
def categorize(title):
    title=title.lower()
    if any(word in title for word in
           ['cricket','football','sports']):
        return 'sports'
    elif any(word in title for word in
             ['election','minister','modi','bjp','parliament']):
        return 'politics'
    else:
        return 'general'
def get_news():
    url=f"https://newsapi.org/v2/top-headlines?country=in&apikey={API_KEY}"
    response=requests.get(url)
    data = response.json()
    grouped_news={
        'sports':[]
        'politics': []
        'general':[]
    }
    for article in data["articles"]:
        category=
categorize(article["title"])
        grouped_news[category].append({ "title":article["title"],"description":
article["description"],"url":article["url"]
                                        })
        return grouped_news
