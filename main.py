import requests
import os
from send_email import send_email

topic = "techcrunch"
api_key = os.getenv("NEWS_API")
url = f"https://newsapi.org/v2/everything?q={topic}& \
from=2025-07-04&sortBy=publishedAt&apiKey={api_key}&language=en"


# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

news = "Subject: Today's News\n\n"
# Access the article titles and description
for article in content["articles"][:20]:
    title = article["title"]
    description = article["description"]
    news_url = article["url"]

    if title is not None:
        news = news + title + "\n" + description + "\n" + "READ MORE: " \
               + news_url + 2*"\n"

news = news.encode("utf-8")
send_email(news)