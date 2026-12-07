import sqlite3

conn = sqlite3.connect("expo.db")
cursor = conn.cursor()

cursor.execute("ALTER TABLE booth_customization ADD COLUMN logo TEXT")

conn.commit()
conn.close()

print("Logo column added successfully")