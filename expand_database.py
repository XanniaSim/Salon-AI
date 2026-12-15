import sqlite3

conn = sqlite3.connect("salon.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

# Services table
cursor.execute("""
CREATE TABLE IF NOT EXISTS services (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    price REAL NOT NULL,
    duration INTEGER NOT NULL
)
""")

# Stylists table
cursor.execute("""
CREATE TABLE IF NOT EXISTS stylists (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
)
""")

# Stylist qualifications
cursor.execute("""
CREATE TABLE IF NOT EXISTS qualifications (
    stylist_id INTEGER NOT NULL,
    service_id INTEGER NOT NULL,
    PRIMARY KEY (stylist_id, service_id),
    FOREIGN KEY (stylist_id) REFERENCES stylists(id),
    FOREIGN KEY (service_id) REFERENCES services(id) 
)
""")

# Stylist availability
cursor.execute("""
CREATE TABLE IF NOT EXISTS availability (
    id INTEGER PRIMARY KEY,
    stylist_id INTEGER NOT NULL,
    available_date TEXT NOT NULL,
    start_time TEXT NOT NULL,
    end_time TEXT NOT NULL,  
    UNIQUE (stylist_id, available_date, start_time),
    FOREIGN KEY (stylist_id) REFERENCES stylists(id)
)   
""")

# Appointments table
cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    stylist_id INTEGER NOT NULL,
    service_id INTEGER NOT NULL,
    appointment_date TEXT NOT NULL,
    start_time TEXT NOT NULL,
    end_time TEXT NOT NULL,
    status TEXT DEFAULT 'booked',
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (stylist_id) REFERENCES stylists(id),
    FOREIGN KEY (service_id) REFERENCES services(id)
)
""")
    
# Insert sample services     
services = [
    ("Deep Conditioning", 65, 60),
    ("Protein Treatment", 85, 60),
    ("Haircut", 40, 45),
    ("Hair Coloring", 120, 120),
    ("Braids", 90, 120)
]

cursor.executemany("""
INSERT OR IGNORE INTO services   
(name, price, duration)
VALUES (?, ?, ?)
""", services)
    
# Insert stylists
stylists = [
    ("Maria",),
    ("Ashley",),
    ("Jasmine",)
]

cursor.executemany("""
INSERT OR IGNORE INTO stylists (name)
VALUES (?)  
""", stylists)

# Assign stylist qualifications
qualifications = [
    ("Maria", "Deep Conditioning"),
    ("Maria", "Protein Treatment"),
    ("Ashley", "Haircut"),
    ("Ashley", "Hair Coloring"),
    ("Jasmine", "Braids")
]

for stylist, service in qualifications:
    cursor.execute("""
    INSERT OR IGNORE INTO qualifications
    (stylist_id, service_id)
    SELECT stylists.id, services.id
    FROM stylists, services
    WHERE stylists.name = ?
    AND services.name = ?
    """, (stylist, service))

conn.commit()
conn.close()
print("SalonAI database expanded successfully!")
