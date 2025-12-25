import json
import csv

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

# Step 1: collect all dates and topics
dates = sorted(set(item["date"] for item in reviews))
topics = set()

daily_counts = {}

for item in reviews:
    date = item["date"]
    topic = get_topic(item["review"])

    topics.add(topic)

    if topic not in daily_counts:
        daily_counts[topic] = {}

    daily_counts[topic][date] = daily_counts[topic].get(date, 0) + 1

topics = sorted(topics)

# Step 2: write CSV
with open("output.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header
    writer.writerow(["Topic"] + dates)

    # Rows
    for topic in topics:
        row = [topic]
        for date in dates:
            row.append(daily_counts.get(topic, {}).get(date, 0))
        writer.writerow(row)

print("output.csv file created successfully")
