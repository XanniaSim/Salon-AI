import subprocess
from sql_to_prolog import generate_facts, atom


def get_recommendations(customer):
    generate_facts()
    
    customer_atom = atom(customer)
    
    query = (
        f"forall(recommendation({customer_atom},S,T,P,D),"
        f"format('~w|~w|~w|~w~n',[S,T,P,D]))"
    )
     
    result = subprocess.run(
        ["swipl", "-q", "-s", "salon_reasoning.pl",
         "-g", query, "-t", "halt"],
        capture_output=True,
        text=True,
        timeout=30
    )
     
    if result.returncode != 0:
        raise RuntimeError(result.stderr)
        
    recommendations = []
    
    for line in result.stdout.splitlines():
        service, stylist, price, duration = line.split("|")
        
        recommendations.append({
            "service": service.replace("_", " ").title(),
            "stylist": stylist.title(),
            "price": float(price),
            "duration": int(duration)
        })
          
    return recommendations
    

if __name__ == "__main__":
    customer = input("Customer name: ")
    
    for item in get_recommendations(customer):
        print(item)
