from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
import os

app = FastAPI(title="Member 2 Data Provider")

# Allow frontend or other members to access this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Path to data folder
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

# Helper function to load all JSON files
def load_data():
    posts = []
    for file_name in os.listdir(DATA_DIR):
        if file_name.endswith(".json"):
            with open(os.path.join(DATA_DIR, file_name), "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                    posts.extend(data)
                except json.JSONDecodeError:
                    print(f"Error reading {file_name}")
    return posts

@app.get("/")
def home():
    return {"message": "Member 2 API is running. Use /posts to fetch data."}

@app.get("/posts")
def get_posts():
    return load_data()
