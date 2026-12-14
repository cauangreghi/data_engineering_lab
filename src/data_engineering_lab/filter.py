from pyspark.sql.functions import col, lit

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

df = spark.read_parquet("products.parquet")
df.filter(col("product_id") > 100).show(5, truncate=False)
df.filter("marca = 'Fiat' AND product_id > 100").show(5, truncate=False)


df.filter(df.marca.isin(df.marca.isin(["Fiat"]))).show()
df.filter(~df.marca.isin(df.marca.isin(["Fiat"]))).show(5)

df.filter(df["product_id"].between(100, 200)).show(5, truncate=False)

df.filter(df["product_id"].like("%100%")).show(5, truncate=False)

df.filter(df["product_id"].like("%100%")).where("marca == 'Fiat'").show(
    5, truncate=False
)
