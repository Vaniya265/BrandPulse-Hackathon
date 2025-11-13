import json
import os

# --- Import your fetchers ---
from fetchers.news_fetch import fetch_news_posts     # Must have function fetch_news_posts(brand)
from fetchers.reddit_fetch import fetch_reddit_posts # Must have function fetch_reddit_posts(subreddit, brand)
from fetchers.mastodon_fetch import fetch_mastodon_posts # Function fetch_mastodon_posts(brand, limit)

def fetch_all(brand="Tesla"):
    all_posts = []

    # --- Fetch News posts ---
    print("Fetching News posts...")
    try:
        news_posts = fetch_news_posts(brand)
        all_posts.extend(news_posts)
        print(f"✅ Fetched {len(news_posts)} news posts")
    except Exception as e:
        print(f"❌ Error fetching News posts: {e}")

    # --- Fetch Reddit posts ---
    print("Fetching Reddit posts...")
    try:
        reddit_posts = fetch_reddit_posts("all", brand)
        all_posts.extend(reddit_posts)
        print(f"✅ Fetched {len(reddit_posts)} Reddit posts")
    except Exception as e:
        print(f"❌ Error fetching Reddit posts: {e}")

    # --- Fetch Mastodon posts ---
    print("Fetching Mastodon posts...")
    try:
        mastodon_posts = fetch_mastodon_posts(brand, limit=5)
        all_posts.extend(mastodon_posts)
        print(f"✅ Fetched {len(mastodon_posts)} Mastodon posts")
    except Exception as e:
        print(f"❌ Error fetching Mastodon posts: {e}")

    # --- Save combined posts ---
    os.makedirs("data", exist_ok=True)
    output_file = "data/member2_posts.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(all_posts, f, indent=2, ensure_ascii=False)

    print(f"✅ Total posts saved: {len(all_posts)} to {output_file}")

# --- Run ---
if __name__ == "__main__":
    fetch_all("Tesla")   # Change brand here if needed
