import requests
import json
import os

# ---- Replace with your API key ----
API_KEY = "e10cba05d22648cfbd2c63120bfcb2b4"

def fetch_news_posts(brand="Nike", limit=20):
    # ---- API endpoint ----
    url = f"https://newsapi.org/v2/everything?q={brand}&language=en&sortBy=publishedAt&apiKey={API_KEY}"

    response = requests.get(url)
    data = response.json()

    posts = []
    if data.get("status") == "ok":
        articles = data.get("articles", [])
        for article in articles[:limit]:
            posts.append({
                "source": article.get("source", {}).get("name", ""),
                "title": article.get("title", ""),
                "description": article.get("description", ""),
                "url": article.get("url", ""),
                "publishedAt": article.get("publishedAt", "")
            })
    else:
        print("❌ Error fetching news:", data)

    # Ensure folder exists
    os.makedirs("data", exist_ok=True)

    # Save JSON
    with open("data/member2_posts.json", "w", encoding="utf-8") as f:
        json.dump(posts, f, indent=4, ensure_ascii=False)

    print(f"✅ Saved {len(posts)} news posts to data/member2_posts.json")
    return posts
