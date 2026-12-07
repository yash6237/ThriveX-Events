import sqlite3

conn = sqlite3.connect("expo.db")
cursor = conn.cursor()

cursor.execute("ALTER TABLE users ADD COLUMN password TEXT")

conn.commit()
conn.close()

print("password column added successfully")
