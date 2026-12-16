import sqlite3
import re


def atom(value):
    value = str(value).strip().lower()
    value = re.sub(r"[^a-z0-9]+", "_", value)
    return "'" + value.strip("_") + "'"
    

def generate_facts():
    conn = sqlite3.connect("salon.db")
    cursor = conn.cursor()
    
    with open("customer_facts.pl", "w") as file:
    
        cursor.execute("""
            SELECT name, hair_type, hair_condition, budget
            FROM customers
        """)
        
        for name, hair_type, condition, budget in cursor:
            file.write(
                f"customer({atom(name)}, {atom(hair_type)}, "
                f"{atom(condition)}, {budget}).\n"
            )
             
        cursor.execute("""
            SELECT name, price, duration FROM services
        """)
        
        for name, price, duration in cursor:
            file.write(
                f"service({atom(name)}, {price}, {duration}).\n"
            )
             
        cursor.execute("SELECT name FROM stylists")
        
        for (name,) in cursor:
            file.write(f"stylist({atom(name)}).\n")
            
        cursor.execute("""
            SELECT stylists.name, services.name
            FROM qualifications
            JOIN stylists
                ON qualifications.stylist_id = stylists.id
            JOIN services
                ON qualifications.service_id = services.id
        """) 
             
        for stylist, service in cursor:
            file.write(
                f"qualified({atom(stylist)}, {atom(service)}).\n"
            )
        
    conn.close()
    print("Prolog facts generated successfully!")
             
             
if __name__ == "__main__":
    generate_facts()
        
