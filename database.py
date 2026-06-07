import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS roadmap(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT,
    skills TEXT,
    role TEXT,
    level TEXT
)
""")

conn.commit()
conn.close()

print("Database Created")