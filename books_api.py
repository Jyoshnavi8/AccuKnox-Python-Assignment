
import requests
import sqlite3


url = "https://openlibrary.org/search.json?q=python&limit=10"

response = requests.get(url)
data = response.json()


connection = sqlite3.connect("books.db")
cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")


for book in data["docs"]:
    title = book.get("title", "Unknown")
    authors = book.get("author_name", ["Unknown"])
    author = authors[0]
    year = book.get("first_publish_year", 0)

    cursor.execute(
        "INSERT INTO books VALUES (?, ?, ?)",
        (title, author, year)
    )


connection.commit()


cursor.execute("SELECT * FROM books")
books = cursor.fetchall()

print("\nBOOK DETAILS\n")

for book in books:
    print("Title:", book[0])
    print("Author:", book[1])
    print("Publication Year:", book[2])
    print("----------------------")

connection.close()
