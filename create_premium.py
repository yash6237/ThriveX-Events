import sqlite3

conn = sqlite3.connect("expo.db")
c = conn.cursor()

# create table
c.execute("""
CREATE TABLE IF NOT EXISTS premium_seats (
    seat_number TEXT PRIMARY KEY,
    status TEXT NOT NULL
)
""")

# clear old seats
c.execute("DELETE FROM premium_seats")

# insert 20 seats
for i in range(1,21):
    seat = f"P{i}"
    c.execute("INSERT INTO premium_seats VALUES (?,?)",(seat,"available"))

conn.commit()
conn.close()

print("20 Premium seats created successfully")