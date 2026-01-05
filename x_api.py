import requests

BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAANNw6gEAAAAA2wAEi5PxjZw9ln1%2BMjy%2FelAG%2FkM%3D0lEDuMgddjMXrE7TLJhN6YYEreZ94udWwkghhF28IB7fHdrYc2"

def fetch_text_only_tweets(limit=50):
    url = "https://api.twitter.com/2/tweets/search/recent"
    headers = {
        "Authorization": f"Bearer {BEARER_TOKEN}"
    }
    params = {
        "query": "technology",  # You can change the keyword
        "max_results": 50,
        "tweet.fields": "entities,attachments"
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
    except Exception as e:
        print("Error calling X API:", e)
        return []

    tweets = []
    for t in data.get("data", []):
        # Skip tweets with media or links
        if "attachments" in t:
            continue
        if "entities" in t and "urls" in t["entities"]:
            continue

        tweets.append({
            "id": t["id"],
            "text": t["text"]
        })

        if len(tweets) >= limit:
            break

    return tweets
