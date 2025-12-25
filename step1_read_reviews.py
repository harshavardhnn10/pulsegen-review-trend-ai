import json

# open the reviews.json file
with open("reviews.json", "r") as file:
    reviews = json.load(file)

# print all reviews
for item in reviews:
    print(item)
