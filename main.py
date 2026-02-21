import requests
from send_email import send_email
from api_key import API_KEY

params = {
  "q": "tesla",
  "from": "2026-01-20",
  "sortBy": "publishedAt",
  "language": "en",
  "apiKey": API_KEY
}
request = requests.get("https://newsapi.org/v2/everything", params=params)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
body = ""
for article in content["articles"][:20]:
    if article["title"] is not None:
        body = "Subject: Today's news" \
               + "\n" + body + article["title"] + "\n" \
               + article["description"] \
               + "\n" + article["url"] + 2*"\n"

body = body.encode("utf-8")
send_email(message=body)