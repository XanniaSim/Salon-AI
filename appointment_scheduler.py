import sqlite3
from datetime import datetime, timedelta, date

DB = "salon.db"


def connect():
    conn = sqlite3.connect(DB)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def find_appointments(customer, service, appointment_date):
    conn = connect()

    try:
        rows = conn.execute("""
            SELECT
                customers.customer_id AS customer_id,
                stylists.id AS stylist_id,
                stylists.name AS stylist,
                services.id AS service_id,
                services.name AS service,
                services.price,
                services.duration,
                availability.start_time,
                availability.end_time
            FROM customers
            JOIN services
                ON services.price <= customers.budget
            JOIN qualifications
                ON qualifications.service_id = services.id
            JOIN stylists
                ON stylists.id = qualifications.stylist_id
            JOIN availability
                ON availability.stylist_id = stylists.id
            WHERE LOWER(customers.name) = LOWER(?)
            AND LOWER(services.name) = LOWER(?)
            AND availability.available_date = ?
        """, (customer, service, appointment_date)).fetchall()

        results = []
        for row in rows:
            start = datetime.strptime(
                appointment_date + " " + row["start_time"],
                "%Y-%m-%d %H:%M"
            )
                
            closing = datetime.strptime(
                appointment_date + " " + row["end_time"],
                "%Y-%m-%d %H:%M"
            )
            
            duration = timedelta(minutes=row["duration"]) 
            
            while start + duration <= closing:
                end = start + duration
                
                start_time = start.strftime("%H:%M")
                end_time = end.strftime("%H:%M")
            
                conflict = conn.execute("""
                    SELECT id FROM appointments
                    WHERE appointment_date = ?
                    AND status = 'booked'
                    AND (stylist_id = ? OR customer_id = ?)
                    AND start_time < ?
                    AND end_time > ?
                """, (
                    appointment_date,
                    row["stylist_id"],
                    row["customer_id"], 
                    end_time,
                    start_time  
                )).fetchone()
            
                if not conflict and start >= datetime.now():
                    results.append({
                        "customer_id": row["customer_id"],
                        "stylist_id": row["stylist_id"],
                        "service_id": row["service_id"],
                        "stylist": row["stylist"],  
                        "service": row["service"],
                        "price": row["price"],
                        "date": appointment_date,
                        "start": start_time,   
                        "end": end_time
                    })
              start += timedelta(minutes=30)
                    
        return sorted(
            results,
            key=lambda x: (x["start"], x["price"], x["stylist"])
        )
                    
    finally:
        conn.close()
            
                
def book_appointment(option):
    conn = connect()
                        
    try:
        conn.execute("BEGIN IMMEDIATE")
                        
        conflict = conn.execute("""
            SELECT id FROM appointments
            WHERE appointment_date = ?
            AND status = 'booked'
            AND (stylist_id = ? OR customer_id = ?)
            AND start_time < ?
            AND end_time > ?
        """, (      
            option["date"],
            option["stylist_id"],
            option["customer_id"],
            option["end"],
            option["start"]
        )).fetchone()
        
        if conflict:
            conn.rollback()
            print("Appointment is no longer available.")
            return False
                        
        conn.execute("""
            INSERT INTO appointments   
            (customer_id, stylist_id, service_id,
             appointment_date, start_time, end_time, status)
            VALUES (?, ?, ?, ?, ?, ?, 'booked')
        """, (
            option["customer_id"],
            option["stylist_id"],
            option["service_id"],
            option["date"], 
            option["start"],
            option["end"]  
        ))
            
        conn.commit()
        print("Appointment booked successfully!")
        return True  
        
    finally:
        conn.close()
            
            
if __name__ == "__main__":
        
    tomorrow = (
        date.today() + timedelta(days=1)
    ).isoformat()
            
    options = find_appointments(
        "Jessica",
        "Deep Conditioning",
        tomorrow
    )
            
    if options:
        print("Available appointments:")
            
        for option in options[:5]:
            print(option)
        
        best = options[0]
    
        print("\nBest appointment:")
        print(best)
            
        answer = input("\nBook this appointment? (y/n): ")
        
        if answer.lower() == "y":
            book_appointment(best)
    
    else:   
        print("No available appointments found.")

