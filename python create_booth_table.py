import sqlite3

conn = sqlite3.connect("expo.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS booth_info (
    seat TEXT PRIMARY KEY,
    booth_name TEXT,
    contact TEXT,
    product TEXT
)
""")

conn.commit()
conn.close()

print("booth_info table created successfully ✅")