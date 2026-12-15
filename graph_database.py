from neo4j import GraphDatabase
from getpass import getpass

# Neo4j connection
URI = "bolt://localhost:7687"
USERNAME = "neo4j"
PASSWORD = getpass("Enter Neo4j password: ")

driver = GraphDatabase.driver(
    URI, auth=(USERNAME, PASSWORD)
)
 
# Create salon knowledge graph
def create_graph(tx):

    customers = [
        ("Jessica", "Curly", "Dry", 100,
         "Deep Conditioning", 65, 60,   
         "Maria", "Hydrating Conditioner"),
         
        ("Sarah", "Straight", "Damaged", 150,
         "Protein Treatment", 85, 60,
         "Maria", "Protein Mask"),   
         
        ("Emily", "Coily", "Healthy", 120,
         "Braids", 90, 120,
         "Jasmine", "Hair Moisturizer")
    ]
     
    for customer in customers:
    
        name, hair, condition, budget, service, \
        price, duration, stylist, product = customer
        
        tx.run("""
            MERGE (c:Customer {name: $name})
            SET c.hair_type = $hair,
                c.condition = $condition,
                c.budget = $budget
                
            MERGE (s:Service {name: $service})
            SET s.price = $price,
                s.duration = $duration
                
            MERGE (e:Stylist {name: $stylist})
            MERGE (p:Product {name: $product})
        
            MERGE (c)-[:RECOMMENDED]->(s)
            MERGE (e)-[:PERFORMS]->(s) 
            MERGE (s)-[:USES]->(p)
        """,
            name=name,
            hair=hair,
            condition=condition,
            budget=budget,
            service=service,
            price=price,
            duration=duration,
            stylist=stylist,
            product=product
        ).consume()
                
            
# Retrieve salon recommendations 
def display_recommendations(tx):
                
    results = tx.run("""
        MATCH (c:Customer)-[:RECOMMENDED]->(s:Service)
        MATCH (e:Stylist)-[:PERFORMS]->(s)
        MATCH (s)-[:USES]->(p:Product)
            
        RETURN c.name AS customer,
               s.name AS service, 
               e.name AS stylist,
               p.name AS product,
               s.price AS price
            
        ORDER BY customer 
    """)
            
    for record in results:
        print("--------------------------------")
        print("Customer:", record["customer"])
        print("Service:", record["service"])
        print("Stylist:", record["stylist"])
        print("Product:", record["product"])
        print("Price: $", record["price"])

                
# Main program
try:
    driver.verify_connectivity()
        
    print("Successfully connected to Neo4j!")
        
    with driver.session() as session:
               
        session.execute_write(create_graph)
               
        print("Knowledge graph created successfully!")
        print("\nSALON AI RECOMMENDATIONS\n")
    
        session.execute_read(display_recommendations)
    
finally:
    driver.close()


