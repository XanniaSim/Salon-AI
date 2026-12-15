from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SalonAI Analytics") \
    .master("local[*]") \
    .getOrCreate()

data = [
    ("Haircut", 42, 40),
    ("Braids", 35, 90),
    ("Coloring", 24, 120),
    ("Conditioning", 30, 65),
    ("Protein Treatment", 18, 85)
]

df = spark.createDataFrame(
    data, ["service", "appointments", "price"]
)

df.createOrReplaceTempView("salon_services")

results = spark.sql("""
    SELECT service,
           appointments,
           price,
           appointments * price AS revenue
    FROM salon_services
    ORDER BY revenue DESC
""")

results.show()

pandas_table = results.toPandas()

print(pandas_table)

spark.stop()
