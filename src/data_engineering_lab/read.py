import os

from pyspark.sql import SparkSession

JAVA_HOME = "/usr/lib/jvm/java-17-openjdk-amd64"
PATH = "$JAVA_HOME/bin:$PATH"

## Session

spark = (
    SparkSession.builder.appName("My first application")
    .config("spark.ui.port", "4050")
    .getOrCreate()
)

### Parquet

df = spark.read.parquet("products.parquet")
df.printSchema()
df.show(5, truncate=False)

### CSV
df_csv = spark.read.csv("products.csv", header=True, inferSchema=True)
df_csv.printSchema()
df_csv.show(5, truncate=False)

### JSON
df_json = spark.read.json("products.json")
df_json.printSchema()
df_json.show(5, truncate=False)
