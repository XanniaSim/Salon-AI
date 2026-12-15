import subprocess
import re

        
def popper_recommendation():
    condition = input("Enter hair condition: ").strip().lower()
    
    # Rule previously learned by Popper
    if condition == "dry":
        print("Recommendation: Deep Conditioning")
    else:
        print("No conditioning recommendation from this rule.")
        
    print("Learned rule:")
    print("recommend_conditioning(X) :- dry_hair(X).")
    
        
def metagol_classification():
    statement = input("Describe your hair concern: ").lower()
    words = re.findall(r"[a-z]+", statement)
    
    atoms = ",".join("'" + word + "'" for word in words)
    
    subprocess.run([
        "swipl", "-q",
        "-s", "salon_text_model.pl",
        "-g", f"classify([{atoms}],R),writeln(R)",
        "-t", "halt"
    ], check=True)  
    
        
def predict_demand():
    from pyspark.sql import SparkSession
    from pyspark.ml.feature import VectorAssembler
    from pyspark.ml.regression import LinearRegression
    
    spark = SparkSession.builder \
        .appName("SalonAI Demand Prediction") \
        .master("local[2]") \
        .getOrCreate()
        
    try:
        # Simulated weekly appointment history
        data = [
            (1.0, 20.0),
            (2.0, 23.0),
            (3.0, 25.0),
            (4.0, 28.0),
            (5.0, 30.0),
            (6.0, 34.0)
        ]
    
        df = spark.createDataFrame(
            data, ["week", "appointments"]
        )
    
        assembler = VectorAssembler(
            inputCols=["week"],
            outputCol="features"
        )
        
        training = assembler.transform(df)
        
        model = LinearRegression(
            featuresCol="features",
            labelCol="appointments"
        ).fit(training)
        future = spark.createDataFrame(
            [(7.0,), (8.0,), (9.0,)],
            ["week"]
        )
            
        predictions = model.transform(
            assembler.transform(future)
        )
            
        print("Predicted weekly appointment demand:")
        predictions.select("week", "prediction").show()
        
    finally:
        spark.stop()
         
        
def learning_menu():
    print("""
1. Popper Learned Recommendation 
2. Metagol Text Classification
3. Predict Appointment Demand
""")
    choice = input("Select an option: ")
            
    if choice == "1":
        popper_recommendation()
    elif choice == "2":
        metagol_classification()
    elif choice == "3":
        predict_demand()
            
        
if __name__ == "__main__":
    learning_menu()
    
        

            
