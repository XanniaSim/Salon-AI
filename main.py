import sqlite3
import subprocess
import sys
from datetime import date, timedelta


def run_program(*args):
    subprocess.run(args, check=True)
    

def register_customer():
    name = input("Customer name: ").strip()
    hair_type = input("Hair type: ")
    condition = input("Hair condition: ")
    budget = float(input("Budget: $"))   
    
    if not name or budget < 0:
        print("Invalid customer information.")
        return
        
    with sqlite3.connect("salon.db") as conn:
        conn.execute("""
            INSERT INTO customers
            (name, hair_type, hair_condition, budget)
            VALUES (?, ?, ?, ?)
        """, (name, hair_type, condition, budget))
        
    print("Customer registered successfully!")
    

def view_customers():
    with sqlite3.connect("salon.db") as conn:
        for row in conn.execute("SELECT * FROM customers"):
            print(row)
            

def recommendations():
    from recommendation_engine import get_recommendations
    
    customer = input("Customer name: ")
    results = get_recommendations(customer)
    
    if not results:
        print("No recommendations found.")
    for item in results:
        print(item)
            
        
def schedule():
    from appointment_scheduler import (
        find_appointments, book_appointment
    )

    customer = input("Customer name: ")
    service = input("Service name: ")
            
    tomorrow = (
        date.today() + timedelta(days=1)
    ).isoformat()
    
    day = input(
        f"Appointment date [{tomorrow}]: "
    ).strip() or tomorrow
    
    options = find_appointments(customer, service, day)
        
    if not options:
        print("No available appointments.")
        return
            
    for i, option in enumerate(options[:5], 1):
        print( 
            i, option["stylist"],
            option["start"], option["end"],
            "$" + str(option["price"])
        )
    
    choice = int(input("Select appointment (0 to cancel): "))
            
    if 1 <= choice <= min(5, len(options)):
        book_appointment(options[choice - 1])
    
    
def view_appointments():
    with sqlite3.connect("salon.db") as conn:
        rows = conn.execute("""
            SELECT c.name, t.name, s.name,
                   a.appointment_date,
                   a.start_time, a.end_time, a.status
            FROM appointments a
            JOIN customers c
                ON a.customer_id = c.customer_id
            JOIN stylists t
                ON a.stylist_id = t.id
            JOIN services s
                ON a.service_id = s.id
            ORDER BY a.appointment_date, a.start_time
        """)
         
        for row in rows:
            print(row)
            
    
def main():
    while True:
        print("""
========================================
              SalonAI
    Intelligent Salon Management System
========================================  
1. Register Customer
2. View Customers
3. AI Service Recommendations  
4. Schedule Appointment
5. View Appointments
6. Revenue Analytics (Spark/Pandas)
7. Datalog Reasoning
8. Neo4j Knowledge Graph   
9. AI Learning and Predictions
10.Exit
========================================
""")     
        
        choice = input("Select an option: ")
            
        try:
            if choice == "1":
                register_customer()
        
            elif choice == "2":
                view_customers()
    
            elif choice == "3":
                recommendations()

            elif choice == "4":
                schedule()

            elif choice == "5":
                view_appointments()

            elif choice == "6":
                run_program(sys.executable, "analytics.py")

            elif choice == "7":
                run_program("souffle", "-D", "-", "salon.dl")
        
            elif choice == "8":
                run_program(
                    sys.executable, "graph_database.py"
                )
            elif choice == "9":
                from ai_learning import learning_menu
                learning_menu() 
    
            elif choice == "10":
                print("Thank you for using SalonAI!")
                break
            else:
                print("Invalid selection.")

        except Exception as error:
            print("Error:", error) 

        input("\nPress Enter to continue...")
                

if __name__ == "__main__":
    main()
