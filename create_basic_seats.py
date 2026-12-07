import sqlite3

conn = sqlite3.connect("expo.db")
c = conn.cursor()

# Create table
c.execute("""
CREATE TABLE IF NOT EXISTS basic_seats (
    seat_number TEXT PRIMARY KEY,
    status TEXT NOT NULL
)
""")

# Clear old seats
c.execute("DELETE FROM basic_seats")

# Insert 30 seats
for i in range(1,31):
    seat = f"B{i}"
    c.execute("INSERT INTO basic_seats VALUES (?,?)",(seat,"available"))

conn.commit()
conn.close()

print("30 Basic seats created successfully")