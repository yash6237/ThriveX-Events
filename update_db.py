import sqlite3

conn = sqlite3.connect("expo.db")
cursor = conn.cursor()

cursor.execute("ALTER TABLE users ADD COLUMN logo TEXT")
cursor.execute("ALTER TABLE users ADD COLUMN description TEXT")
cursor.execute("ALTER TABLE users ADD COLUMN website TEXT")

conn.commit()
conn.close()

print("Columns added successfully")
