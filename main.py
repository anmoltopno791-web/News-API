import requests

api_key = "228c1b46de03456fb15bf42b53caad2f"
url = "https://newsapi.org/v2/everything?q=tesla&from=2026-01-20&sortBy=publishedAt&apiKey=228c1b46de03456fb15bf42b53caad2f"


# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
for article in content["articles"]:
    print(article["title"])
    print(article["description"])