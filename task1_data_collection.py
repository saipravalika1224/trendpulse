import requests
import json
import os
import time
from datetime import datetime

# 1. Define the keyword mapping based on the instructions
CATEGORIES = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
}


def get_category(title):
    title_lower = title.lower()
    for category, keywords in CATEGORIES.items():
        for word in keywords:
            if word.lower() in title_lower:
                return category
    return None  # If it doesn't match any category


def fetch_task1_data():
    headers = {"User-Agent": "TrendPulse/1.0"}
    os.makedirs('data', exist_ok=True)

    # Get top stories
    top_stories_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    print("Fetching top story IDs...")
    story_ids = requests.get(top_stories_url, headers=headers).json()

    collected_data = []
    counts = {cat: 0 for cat in CATEGORIES}  # Track 25 per category

    print("Filtering stories into categories...")
    for s_id in story_ids:
        # Stop if we hit 125 total or all categories are full
        if len(collected_data) >= 125 or all(c >= 25 for c in counts.values()):
            break

        item_url = f"https://hacker-news.firebaseio.com/v0/item/{s_id}.json"
        try:
            story = requests.get(item_url, headers=headers).json()
            if not story or 'title' not in story:
                continue

            category = get_category(story['title'])

            # Only save if it matches a category and that category isn't full (25 limit)
            if category and counts[category] < 25:
                collected_data.append({
                    "post_id": story.get("id"),
                    "title": story.get("title"),
                    "category": category,
                    "score": story.get("score"),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by"),
                    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                counts[category] += 1
                print(f"[{category.upper()}] {story['title'][:50]}...")

                # Wait 2 seconds between category matches as requested
                time.sleep(2)

        except Exception as e:
            print(f"Request failed for ID {s_id}: {e}")
            continue

    # Save to JSON
    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"
    with open(filename, 'w') as f:
        json.dump(collected_data, f, indent=4)
    print(f"Collected {len(collected_data)} stories.Saved to {filename}")

if __name__ == "__main__":
    fetch_task1_data()