# Databricks notebook source
# MAGIC %md
# MAGIC # 01 - Bronze ingestion
# MAGIC Ingestão batch dos CSVs sintéticos para Delta Bronze.

# COMMAND ----------
CATALOG = "sap_demo"
SCHEMA = "analytics"
VOLUME = "sap_raw"
BASE_PATH = f"/Volumes/{CATALOG}/{SCHEMA}/{VOLUME}"
BRONZE_SCHEMA = f"{CATALOG}.{SCHEMA}"

spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {BRONZE_SCHEMA}")

# COMMAND ----------
from pyspark.sql.functions import current_timestamp, input_file_name, sha2, concat_ws, lit

tables = ["mara", "makt", "kna1", "vbak", "vbap", "ekko", "ekpo"]

for table_name in tables:
    path = f"{BASE_PATH}/{table_name}.csv"
    df = (spark.read
          .option("header", True)
          .option("inferSchema", False)
          .csv(path)
          .withColumn("_source_file", input_file_name())
          .withColumn("_ingestion_timestamp", current_timestamp())
          .withColumn("_record_hash", sha2(concat_ws("||", *[c for c in spark.read.option("header", True).csv(path).columns]), 256)))
    target = f"{BRONZE_SCHEMA}.brz_{table_name}"
    (df.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(target))
    print(f"Loaded {target}: {df.count()} rows")

# COMMAND ----------
display(spark.sql(f"""
SELECT 'mara' AS table_name, COUNT(*) AS row_count FROM {BRONZE_SCHEMA}.brz_mara
UNION ALL SELECT 'makt', COUNT(*) FROM {BRONZE_SCHEMA}.brz_makt
UNION ALL SELECT 'kna1', COUNT(*) FROM {BRONZE_SCHEMA}.brz_kna1
UNION ALL SELECT 'vbak', COUNT(*) FROM {BRONZE_SCHEMA}.brz_vbak
UNION ALL SELECT 'vbap', COUNT(*) FROM {BRONZE_SCHEMA}.brz_vbap
UNION ALL SELECT 'ekko', COUNT(*) FROM {BRONZE_SCHEMA}.brz_ekko
UNION ALL SELECT 'ekpo', COUNT(*) FROM {BRONZE_SCHEMA}.brz_ekpo
"""))
