import sqlite3

conn = sqlite3.connect("expo.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    date TEXT,
    time TEXT,
    location TEXT,
    theme TEXT,
    description TEXT
)
""")

events = [
    ("InnovateX 2026", "15 April 2026", "10:00 AM – 6:00 PM",
     "Pune International Exhibition Center",
     "AI & Cybersecurity",
     "Premium startup expo focused on AI and future technology."),

    ("TechVision Summit", "28 May 2026", "9:00 AM – 5:00 PM",
     "Mumbai Trade Center",
     "Digital India",
     "India’s leading digital transformation summit."),

    ("FutureBuild Expo", "12 June 2026", "11:00 AM – 7:00 PM",
     "Bangalore Tech Park",
     "Robotics & Automation",
     "Robotics startups and automation industries."),

    ("Startup Connect 2026", "2 July 2026", "10:00 AM – 4:00 PM",
     "Delhi Convention Hall",
     "Funding & Networking",
     "Connect with angel investors and VCs."),

    ("GreenTech Expo", "18 August 2026", "9:30 AM – 6:30 PM",
     "Hyderabad Expo Center",
     "Green Technology",
     "Renewable and sustainable innovation showcase.")
]

cursor.executemany("""
INSERT INTO events (name, date, time, location, theme, description)
VALUES (?, ?, ?, ?, ?, ?)
""", events)

conn.commit()
conn.close()

print("✅ 5 Events Added Successfully")