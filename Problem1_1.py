import requests
import sqlite3

# Fetch book data from API

API_URL = "https://openlibrary.org/search.json?q=machine+learning"
response = requests.get(API_URL)

if response.status_code != 200:
    print("Unable to fetch data from API")
    exit()

data = response.json()
books_list = data.get("docs", [])[:10]  # taking only the first 10 result 

# Create local SQLite database
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

# Insert books records into DB
for book in books_list:
    title = book.get("title", "Unknown")
    author = book.get("author_name", ["Unknown"])[0]
    year = book.get("first_publish_year", None)

    cursor.execute(
        "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        (title, author, year)
    )

conn.commit()

# Read and display stored data
cursor.execute("SELECT title, author, publication_year FROM books")
rows = cursor.fetchall()

print("\nStored Books Data:\n")
for row in rows:
    print(f"Title: {row[0]},\t\t Author: {row[1]}, \t\tYear: {row[2]}")

conn.close()
print("\nProgram completed successfully.")


