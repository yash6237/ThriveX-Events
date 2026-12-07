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

conn.commit()
conn.close()

print("booth_customization table created successfully ✅")
