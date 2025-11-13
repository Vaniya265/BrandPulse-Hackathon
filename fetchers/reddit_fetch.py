import praw
import json

# Reddit API credentials (replace with your own)
reddit = praw.Reddit(
    client_id="YvExx2q8gpQIcscNRNm9SQ",
    client_secret="z9UUwdTLUm9KF2HpkbhTiKLUd8W9tA",
    user_agent="BrandSentimentBot/0.1 by Longjumping-Side-839"
)

def fetch_reddit_posts(subreddit: str, brand: str, limit: int = 50):
    """
    Fetch recent posts mentioning the brand from a subreddit.
    Returns a list of post dictionaries with id, text, source, and brand.
    """
    posts = []
    try:
        for submission in reddit.subreddit(subreddit).search(brand, limit=limit):
            posts.append({
                "id": submission.id,
                "text": submission.title + " " + submission.selftext,
                "source": "Reddit",
                "brand": brand
            })
    except Exception as e:
        print(f"Error fetching Reddit posts: {e}")
    return posts

# Example usage: Fetch posts about Tesla from all subreddits
if __name__ == "__main__":
    brand_name = "Tesla"
    data = fetch_reddit_posts("all", brand_name, limit=50)

    # Save to JSON file
    with open("reddit_posts.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Fetched {len(data)} posts about {brand_name} from Reddit.")
