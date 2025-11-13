from fastapi import FastAPI
from pydantic import BaseModel
from mastodon import Mastodon
import requests
import praw

app = FastAPI(title="Brand Reputation API")

# --------------------------
# Input schema
# --------------------------
class BrandRequest(BaseModel):
    brand: str
    platforms: list[str] = ["Reddit", "Mastodon", "News"]
    limit: int = 5

# --------------------------
# Mastodon setup
# --------------------------
mastodon = Mastodon(
    api_base_url="https://mastodon.social",
    access_token="WUeKZDx06Nw1ETk0oYI-SCESXfSSgyb64npVSlMEUEM"
)

def fetch_mastodon_posts(brand: str, limit: int = 5):
    try:
        hashtag = brand.replace(" ", "").lower()  # remove spaces for hashtags
        posts = mastodon.timeline_hashtag(hashtag, limit=limit)
        return [
            {
                "source": "Mastodon",
                "author": p["account"]["username"],
                "text": p["content"]
            }
            for p in posts
        ]
    except Exception as e:
        print(f"❌ Mastodon fetch error: {e}")
        return []

# --------------------------
# NewsAPI setup
# --------------------------
NEWSAPI_KEY = "e10cba05d22648cfbd2c63120bfcb2b4"

def fetch_news_posts(brand: str, limit: int = 5):
    url = f"https://newsapi.org/v2/everything?q={brand}&language=en&sortBy=publishedAt&apiKey={NEWSAPI_KEY}"
    try:
        response = requests.get(url)
        data = response.json()
        if data.get("status") != "ok" or data.get("totalResults", 0) == 0:
            print("❌ NewsAPI fetch error or no results:", data)
            return []
        articles = data.get("articles", [])[:limit]
        return [
            {
                "source": a.get("source", {}).get("name", ""),
                "title": a.get("title", ""),
                "description": a.get("description", ""),
                "url": a.get("url", ""),
                "publishedAt": a.get("publishedAt", "")
            } for a in articles
        ]
    except Exception as e:
        print(f"❌ NewsAPI exception: {e}")
        return []

# --------------------------
# Reddit setup
# --------------------------
reddit = praw.Reddit(
    client_id="YvExx2q8gpQIcscNRNm9SQ",
    client_secret="z9UUwdTLUm9KF2HpkbhTiKLUd8W9tA",
    user_agent="BrandSentimentBot/0.1 by Longjumping-Side-839"
)

def fetch_reddit_posts(brand: str, limit: int = 5):
    posts = []
    try:
        # sort by relevance and filter last month to improve results
        for submission in reddit.subreddit("all").search(
            brand, 
            sort="relevance", 
            time_filter="month", 
            limit=limit
        ):
            posts.append({
                "source": "Reddit",
                "text": submission.title + " " + submission.selftext,
                "brand": brand
            })
    except Exception as e:
        print(f"❌ Reddit fetch error: {e}")
    return posts

# --------------------------
# Combine data
# --------------------------
def get_brand_data(brand: str, platforms: list[str], limit: int):
    results = []
    if "Reddit" in platforms:
        results.extend(fetch_reddit_posts(brand, limit))
    if "Mastodon" in platforms:
        results.extend(fetch_mastodon_posts(brand, limit))
    if "News" in platforms:
        results.extend(fetch_news_posts(brand, limit))
    return {
        "brand": brand,
        "platforms_fetched": platforms,
        "total_posts": len(results),
        "posts": results
    }

# --------------------------
# Default homepage (auto brand)
# --------------------------
@app.get("/")
def home():
    default_brand = "Nike"
    return get_brand_data(default_brand, ["Reddit", "Mastodon", "News"], 3)

# --------------------------
# POST endpoint (dynamic brand)
# --------------------------
@app.post("/fetch_brand_data", summary="Fetch data for a specific brand")
def fetch_brand_data(request: BrandRequest):
    return get_brand_data(request.brand, request.platforms, request.limit)
