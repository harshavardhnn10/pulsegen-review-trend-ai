import json

# Load reviews
with open("reviews.json", "r") as file:
    reviews = json.load(file)

def get_topic(review_text):
    text = review_text.lower()

    if "rude" in text or "impolite" in text or "behaved badly" in text:
        return "Delivery partner rude"
    elif "cold" in text:
        return "Food cold"
    elif "stale" in text:
        return "Food stale"
    elif "crash" in text:
        return "App crash"
    elif "late" in text:
        return "Delivery late"
    else:
        return "Other"

# Extract topics
for item in reviews:
    topic = get_topic(item["review"])
    print(item["date"], "->", topic)
