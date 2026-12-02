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

df = spark.read.parquet("products.parquet")
df.select("product_id").show(5, truncate=False)
