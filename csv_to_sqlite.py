
import csv
import sqlite3


connection = sqlite3.connect("users.db")
cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    name TEXT,
    email TEXT
)
""")


with open("program3_csv_database/users.csv", "r") as file:
    reader = csv.DictReader(file)

    
    for row in reader:
        cursor.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)",
            (row["name"], row["email"])
        )


connection.commit()


cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

print("\nUSER DETAILS")
print("----------------------")

for user in users:
    print("Name:", user[0])
    print("Email:", user[1])
    print("----------------------")

connection.close()

print("Data imported successfully!")
