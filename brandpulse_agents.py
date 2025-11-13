import json
import time
import re
import random
from dataclasses import dataclass
import requests
from transformers import pipeline  # Transformer-based sentiment

API_URL = "http://127.0.0.1:8000/posts"
STATUS_LOG = "agent_status_log.json"
OUTPUT_JSON = "brandpulse_output.json"

def status_update(agent, message):
    log = {"time": time.strftime("%H:%M:%S"), "agent": agent, "message": message}
    with open(STATUS_LOG, 'a', encoding="utf-8") as f:
        f.write(json.dumps(log) + "\n")
    print(f"[{agent}] {message}")

def clean_text(text):
    if not text:
        return None
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'http\S+|www\S+|https\S+', '', text)
    text = re.sub(r'[@#]\S+', '', text)
    text = re.sub(r'[^\w\s,.!?]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text if text else None

@dataclass
class Post:
    id: str
    text: str
    source: str

class SentimentAgent:
    def __init__(self):
        status_update("SentimentAgent", "Loading transformer model...")
        self.analyzer = pipeline("sentiment-analysis")

    def analyze_post(self, post):
        status_update("SentimentAgent", f"Analyzing post {post.id}")
        cleaned_text = clean_text(post.text)
        if not cleaned_text:
            sentiment = "neutral"
            score = 0.0
            status_update("SentimentAgent", f"Post {post.id} empty → neutral")
        else:
            result = self.analyzer(cleaned_text[:512])[0]
            sentiment = "positive" if result["label"] == "POSITIVE" else "negative"
            score = result["score"] if sentiment == "positive" else -result["score"]
            status_update("SentimentAgent", f"Post {post.id} → {sentiment} ({score})")
        return {
            "id": post.id,
            "sentiment": sentiment,
            "score": score,
            "text": cleaned_text if cleaned_text else "",
            "source": post.source
        }

class MonitoringAgent:
    def __init__(self, sentiment_agent):
        self.sentiment_agent = sentiment_agent

    def process_posts(self, posts):
        status_update("MonitoringAgent", f"Received {len(posts)} posts")
        results = []
        for p in posts:
            cleaned_text = clean_text(p.text)
            if not cleaned_text:
                status_update("MonitoringAgent", f"Skipping empty post {p.id}")
                continue
            status_update("MonitoringAgent", f"Sending post {p.id} to SentimentAgent")
            result = self.sentiment_agent.analyze_post(p)
            results.append(result)
            time.sleep(random.uniform(0.1, 0.3))  # tiny delay for realism
        return results

class ReportAgent:
    def create_summary(self, results):
        total = len(results)
        positives = len([r for r in results if r["sentiment"] == "positive"])
        negatives = len([r for r in results if r["sentiment"] == "negative"])
        neutrals = total - positives - negatives

        pos_ratio = positives / total if total > 0 else 0
        neg_ratio = negatives / total if total > 0 else 0

        score = 50 + (pos_ratio - neg_ratio) * 50
        score = max(0, min(100, round(score, 2)))

        if neg_ratio > 0.4:
            summary = f"[GPT MOCK] Brand reputation is weak ({score}/100). Many negative mentions detected."
        elif pos_ratio > 0.6:
            summary = f"[GPT MOCK] Brand reputation is strong ({score}/100). Mostly positive reviews."
        else:
            summary = f"[GPT MOCK] Brand reputation stable ({score}/100) with mixed feedback."

        negative_responses = [
            "[GPT MOCK] Sorry to hear this. Please DM us your details.",
            "[GPT MOCK] Oops! Please send a DM for help.",
            "[GPT MOCK] Noted your issue. DM us to assist quickly."
        ]
        responses = {r["id"]: random.choice(negative_responses) for r in results if r["sentiment"] == "negative"}

        status_update("ReportAgent", "Generated summary and responses")
        return {
            "summary": summary,
            "score": score,
            "positives": positives,
            "negatives": negatives,
            "neutrals": neutrals,
            "responses": responses
        }

def main():
    open(STATUS_LOG, "w").close()
    status_update("System", "Starting BrandPulse analysis...")

    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        raw_posts = response.json()
        status_update("System", f"Fetched {len(raw_posts)} posts from API")

        posts = [Post(str(i+1), item.get("text", ""), item.get("source", "Unknown"))
                 for i, item in enumerate(raw_posts) if item.get("text") and item.get("text").strip()]

        random.shuffle(posts)  # 🔄 shuffle posts for dynamic output
        status_update("System", "Posts shuffled to produce dynamic output")

        empty_count = len(raw_posts) - len(posts)
        if empty_count > 0:
            status_update("System", f"⚠️ {empty_count} empty posts skipped")
        status_update("System", f"{len(posts)} valid posts ready for analysis")

    except Exception as e:
        status_update("System", f"❌ Error fetching posts: {e}")
        return

    sentiment_agent = SentimentAgent()
    monitor = MonitoringAgent(sentiment_agent)
    reporter = ReportAgent()

    results = monitor.process_posts(posts)
    report = reporter.create_summary(results)

    dashboard_data = {
        "posts": results,
        "report": report,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(dashboard_data, f, indent=2, ensure_ascii=False)

    status_update("System", "✅ Analysis complete! Results saved to brandpulse_output.json")

if __name__ == "__main__":
    main()





