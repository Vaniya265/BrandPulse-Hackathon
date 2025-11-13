import json

# Load real Member 2 data
with open("member2_posts.json", "r", encoding="utf-8") as f:
    member2_posts = json.load(f)

# Mock Instagram & Twitter posts
mock_instagram = [
    {"id": "insta1", "text": "New Nike sneaker drop! Can't wait to try them!", "source": "Instagram"},
    {"id": "insta2", "text": "Loving the summer collection #Nike", "source": "Instagram"},
    {"id": "insta3", "text": "Check out my latest sneaker haul!", "source": "Instagram"}
]

mock_twitter = [
    {"id": "tw1", "text": "Just got my new AirPods! #excited", "source": "Twitter"},
    {"id": "tw2", "text": "Nike stock soaring after latest launch", "source": "Twitter"},
    {"id": "tw3", "text": "Can't wait for the next Nike event!", "source": "Twitter"}
]

# Combine all posts
all_posts = member2_posts + mock_instagram + mock_twitter

# Optional: Assign unique sequential IDs
for i, post in enumerate(all_posts, start=1):
    post["id"] = str(i)

# Save combined JSON
with open("member2_combined_posts.json", "w", encoding="utf-8") as f:
    json.dump(all_posts, f, indent=2, ensure_ascii=False)

print(f"✅ Combined JSON ready with {len(all_posts)} posts")
