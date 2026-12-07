import sqlite3

conn = sqlite3.connect("expo.db")
cursor = conn.cursor()

cursor.execute("ALTER TABLE users ADD COLUMN details TEXT")

conn.commit()
conn.close()

print("details column added successfully")
