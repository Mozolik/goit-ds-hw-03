import requests
import json
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from pymongo import MongoClient

BASE_URL = "http://quotes.toscrape.com"

quotes = []
authors = {}
page_url = "/"

while page_url:
    response = requests.get(urljoin(BASE_URL, page_url))
    soup = BeautifulSoup(response.text, "html.parser")

    for q in soup.select(".quote"):
        text = q.select_one(".text").text
        author = q.select_one(".author").text
        tags = [tag.text for tag in q.select(".tags .tag")]

        quotes.append({
            "tags": tags,
            "author": author,
            "quote": text
        })

        if author not in authors:
            author_link = q.select_one("a")["href"]
            author_resp = requests.get(urljoin(BASE_URL, author_link))
            author_soup = BeautifulSoup(author_resp.text, "html.parser")

            authors[author] = {
                "fullname": author,
                "born_date": author_soup.select_one(".author-born-date").text,
                "born_location": author_soup.select_one(".author-born-location").text,
                "description": author_soup.select_one(".author-description").text.strip()
            }

    next_btn = soup.select_one("li.next a")
    page_url = next_btn["href"] if next_btn else None

# Запис файлів
with open("quotes.json", "w", encoding="utf-8") as f:
    json.dump(quotes, f, ensure_ascii=False, indent=2)

with open("authors.json", "w", encoding="utf-8") as f:
    json.dump(list(authors.values()), f, ensure_ascii=False, indent=2)

print("Скрапінг завершено")

client = MongoClient("mongodb+srv://mozollik_db_user:ESZiwlewlifR0bKs@goit.yglin7g.mongodb.net/?appName=GoIT")
db = client.quotes_db

print("Підключено!")

with open("authors.json", encoding="utf-8") as f:
    db.authors.insert_many(json.load(f))

with open("quotes.json", encoding="utf-8") as f:
    db.quotes.insert_many(json.load(f))

print("Дані імпортовано в MongoDB")