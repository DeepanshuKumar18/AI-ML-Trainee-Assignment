import requests
import matplotlib.pyplot as plt

# Fetch data from API
url = "https://fakestoreapi.com/products"
response = requests.get(url)

if response.status_code != 200:
    print("Failed to fetch data")
    exit()

data = response.json()[:5]  # using first 5 entries

names = []
scores = []

for item in data:
    names.append(item["title"][:15])  # short names for display
    scores.append(item["rating"]["rate"])  # real numeric value

# Calculate average score
average_score = sum(scores) / len(scores)
print(f"Average Score: {average_score:.2f}")

# Create bar chart
plt.bar(names, scores)
plt.xlabel("Students")
plt.ylabel("Test Scores")
plt.title("Student Test Scores (API-based)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

