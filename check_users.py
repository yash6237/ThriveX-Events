import sqlite3

conn = sqlite3.connect("expo.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(users)")
for row in cursor.fetchall():
    print(row)

conn.close()