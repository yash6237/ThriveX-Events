import sqlite3

conn = sqlite3.connect("expo.db")
c = conn.cursor()

# =========================
# USERS TABLE
# =========================
c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT NOT NULL,
    company TEXT,
    category TEXT NOT NULL,
    details TEXT,
    password TEXT,
    seat TEXT,
    logo TEXT,
    description TEXT,
    website TEXT
)
""")

# Add missing columns if they don't exist
try:
    c.execute("ALTER TABLE users ADD COLUMN details TEXT")
except sqlite3.OperationalError:
    pass
try:
    c.execute("ALTER TABLE users ADD COLUMN password TEXT")
except sqlite3.OperationalError:
    pass
try:
    c.execute("ALTER TABLE users ADD COLUMN seat TEXT")
except sqlite3.OperationalError:
    pass
try:
    c.execute("ALTER TABLE users ADD COLUMN logo TEXT")
except sqlite3.OperationalError:
    pass
try:
    c.execute("ALTER TABLE users ADD COLUMN description TEXT")
except sqlite3.OperationalError:
    pass
try:
    c.execute("ALTER TABLE users ADD COLUMN website TEXT")
except sqlite3.OperationalError:
    pass

# =========================
# VIP SEATS TABLE
# =========================
c.execute("""
CREATE TABLE IF NOT EXISTS vip_seats (
    seat_number TEXT PRIMARY KEY,
    status TEXT NOT NULL
)
""")

# =========================
# VIP BOOKINGS TABLE
# =========================
c.execute("""
CREATE TABLE IF NOT EXISTS vip_bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    seat_number TEXT,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
""")

# =========================
# INSERT VIP SEATS (ONLY IF NOT EXIST)
# =========================
for i in range(1, 11):
    seat = f"V{i}"
    try:
        c.execute(
            "INSERT INTO vip_seats (seat_number, status) VALUES (?, ?)",
            (seat, "available")
        )
    except sqlite3.IntegrityError:
        pass

conn.commit()
conn.close()

print("Database Updated Successfully ✅")
