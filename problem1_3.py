import csv
import sqlite3

# Connect to database
conn = sqlite3.connect("users.db")
cursor = conn.cursor()


# Create user table
cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    location TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)
""")
conn.commit()

# Read data from CSV file
csv_file = "demo.csv" 

users = []
with open(csv_file, "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
  
    for row in reader:
        users.append((row["Name"], row["Location"], row["Email"]))

# Insert data into SQLite table
cursor.executemany(
    "INSERT  INTO users (name, location, email) VALUES (?, ?, ?)",
    users
)
conn.commit()

# print data
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

print("\nData in database:")
for row in rows:
    print(row)

conn.close()
