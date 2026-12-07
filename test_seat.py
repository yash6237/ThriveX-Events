import sqlite3

conn = sqlite3.connect("expo.db")
cursor = conn.cursor()

cursor.execute("UPDATE users SET seat='VIP-01' WHERE email='yashraut@sbi'")

conn.commit()
conn.close()

print("Seat assigned successfully")
