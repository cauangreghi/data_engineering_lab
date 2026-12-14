from pyspark.sql.functions import avg, max, min, sum, count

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

df.agg(min("year").alias("ano_minimo")).show()
df.agg(max("year").alias("ano_maximo")).show()

df.groupBy("uf").agg(count("*").alias("total")).show()
df.groupBy("uf").agg(count("*").alias("total")).orderBy("total", ascending=False).show()

df.groupBy("uf", "marca").agg(count("*").alias("total")).orderBy(
    "total", ascending=False
).show()
