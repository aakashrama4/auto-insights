import requests
from bs4 import BeautifulSoup
import json
import os

BASE_URL = "https://www.autocarindia.com"

def scrape_autocar():
    url = BASE_URL + "/car-news"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = []

    # 🔥 Updated selectors (more generic & robust)
    news_blocks = soup.select("a")  # grab all links

    for item in news_blocks:
        try:
            href = item.get("href")

            # filter only news links
            if href and "/car-news/" in href:
                title = item.get_text(strip=True)

                if len(title) < 20:
                    continue

                articles.append({
                    "title": title,
                    "summary": "",
                    "date": "",
                    "link": BASE_URL + href if href.startswith("/") else href
                })

        except Exception:
            continue

    # 🔥 Remove duplicates
    unique_articles = {a["title"]: a for a in articles}.values()
    articles = list(unique_articles)

    # 🔥 Save output
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    OUTPUT_DIR = os.path.join(BASE_DIR, "output")
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(os.path.join(OUTPUT_DIR, "raw_news.json"), "w") as f:
        json.dump(articles, f, indent=4)

    return articles