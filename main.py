import requests
import os
from send_email import send_email

api_key = os.getenv("NEWS_API")
url = f"https://newsapi.org/v2/top-headlines?sources=techcrunch&\
apiKey={api_key}"

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

news = ""
# Access the article titles and description
for article in content["articles"]:
    title = article["title"]
    description = article["description"]

    news = news + title + "\n" + description + 2*"\n"

news = news.encode("utf-8")
send_email(news)