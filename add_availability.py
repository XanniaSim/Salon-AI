import sqlite3
from datetime import date, timedelta

conn = sqlite3.connect("salon.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

# Generate availability for the next seven days
for day in range(7):
    available_date = (
        date.today() + timedelta(days=day)
    ).isoformat()

    cursor.execute("""
        INSERT OR IGNORE INTO availability
        (stylist_id, available_date, start_time, end_time)
        SELECT id, ?, '09:00', '17:00'
        FROM stylists
    """, (available_date,))

conn.commit()
conn.close()

print("Stylist availability added successfully!")
