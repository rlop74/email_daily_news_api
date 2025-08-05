import requests

api_key = "465920600be3429fa1c34f8160ff7e23"
url = "https://newsapi.org/v2/top-headlines?sources=techcrunch&\
apiKey=465920600be3429fa1c34f8160ff7e23"

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
for article in content["articles"]:
    print(article["title"])
    print(article["description"])