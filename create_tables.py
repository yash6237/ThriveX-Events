import sqlite3

conn = sqlite3.connect("expo.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS booth_customization (
    seat TEXT PRIMARY KEY,
    company TEXT,
    description TEXT,
    website TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS booth_info (
    seat TEXT PRIMARY KEY,
    booth_name TEXT,
    contact TEXT,
    product TEXT
)
""")

conn.commit()
conn.close()

print("Tables created successfully ✅")