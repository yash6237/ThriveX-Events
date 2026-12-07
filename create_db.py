import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO users(name,email,phone,company,category,seat,logo,password)
VALUES(
'Yash',
'yash@gmail.com',
'9876543210',
'ThriveX',
'Technology',
'A12',
'logo.png',
'hashedpassword123'
)
""")

conn.commit()
conn.close()

print("User added successfully")