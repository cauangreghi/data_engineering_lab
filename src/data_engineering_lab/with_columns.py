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

df = spark.read.parquet("products.parquet")
columns = df.columns
df_teste = df.withColumn("teste", col("index_level_0_"))
df_sum = df.withColumn("sum", col("product_id") * 10)

df_sum = df.withColumn("sum", col("product_id") * 10).drop("sum")

df.toDF(*columns).show(5, truncate=False)

df_teste.orderBy("product_id", ascending=False).show(5, truncate=False)
