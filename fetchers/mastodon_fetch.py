from mastodon import Mastodon
import json
import os

# ✅ Connect to Mastodon instance
mastodon = Mastodon(
    api_base_url="https://mastodon.social",   # correct domain
    access_token="WUeKZDx06Nw1ETk0oYI-SCESXfSSgyb64npVSlMEUEM"  # your access token
)

def fetch_mastodon_posts(brand="Tesla", limit=5, save_file=None):
    """
    Fetch posts containing a hashtag from Mastodon.
    Returns a list of dictionaries with source, author, text.
    Optionally saves to a JSON file if save_file is provided.
    """
    try:
        posts = mastodon.timeline_hashtag(brand, limit=limit)
    except Exception as e:
        print(f"❌ Error while fetching Mastodon posts: {e}")
        return []

    data = []
    for post in posts:
        data.append({
            "source": "Mastodon",
            "author": post["account"]["username"],
            "text": post["content"]
        })

    # Save if file path provided
    if save_file:
        os.makedirs(os.path.dirname(save_file), exist_ok=True)
        with open(save_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"✅ Saved {len(data)} Mastodon posts to {save_file}")

    return data

# Example standalone usage
if __name__ == "__main__":
    fetch_mastodon_posts("Tesla", limit=5, save_file="data/member2_posts.json")
