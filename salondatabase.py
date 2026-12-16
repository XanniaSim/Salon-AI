import sqlite3

connection = sqlite3.connect("salon.db")
cursor = connection.cursor()

# Create customer table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE,
        hair_type TEXT,
        hair_condition TEXT,
        budget REAL
    )
""")

# Sample customer information
customers = [
    ("Jessica", "Curly", "Dry", 100),
    ("Sarah", "Straight", "Damaged", 150),
    ("Emily", "Coily", "Healthy", 120)
]

# Insert customer information
cursor.executemany("""
    INSERT OR IGNORE INTO customers
    (name, hair_type, hair_condition, budget)
    VALUES (?, ?, ?, ?)
""", customers)

connection.commit()

# Display customer records
cursor.execute("SELECT * FROM customers")

for customer in cursor.fetchall():
    print(customer)

connection.close()

print("Database created successfully.")

