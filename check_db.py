import sqlite3

conn = sqlite3.connect('expo.db')
cursor = conn.cursor()

# Get all tables
cursor.execute('SELECT name FROM sqlite_master WHERE type="table"')
tables = cursor.fetchall()
print('Tables:', tables)

# Check each seat table
for table in tables:
    table_name = table[0]
    if 'seats' in table_name:
        cursor.execute(
            f'SELECT COUNT(*) FROM {table_name} WHERE status="booked"')
        booked = cursor.fetchone()[0]
        cursor.execute(f'SELECT COUNT(*) FROM {table_name}')
        total = cursor.fetchone()[0]
        print(f'{table_name}: {booked}/{total} booked seats')

conn.close()
