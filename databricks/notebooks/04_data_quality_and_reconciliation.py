# Databricks notebook source
# MAGIC %md
# MAGIC # 04 - Data quality and reconciliation
# MAGIC Controles de chave, órfãos e reconciliação de volume.

# COMMAND ----------
from pyspark.sql.functions import col, count, lit

DB = "sap_demo.analytics"

checks = []

def add_check(name, actual, expected, status):
    checks.append((name, int(actual), int(expected), status))

# Chaves duplicadas nas tabelas Silver
for table, keys in [
    ("slv_vbap", ["VBELN", "POSNR"]),
    ("slv_ekpo", ["EBELN", "EBELP"]),
    ("slv_makt", ["MATNR", "SPRAS"])
]:
    df = spark.table(f"{DB}.{table}")
    duplicates = df.groupBy(keys).count().filter(col("count") > 1).count()
    add_check(f"{table}_duplicate_keys", duplicates, 0, "PASS" if duplicates == 0 else "FAIL")

# Integridade referencial
vbap = spark.table(f"{DB}.slv_vbap")
vbak = spark.table(f"{DB}.slv_vbak")
ekpo = spark.table(f"{DB}.slv_ekpo")
ekko = spark.table(f"{DB}.slv_ekko")
sales_orphans = vbap.join(vbak.select("VBELN"), "VBELN", "left_anti").count()
purchase_orphans = ekpo.join(ekko.select("EBELN"), "EBELN", "left_anti").count()
add_check("sales_items_without_header", sales_orphans, 0, "PASS" if sales_orphans == 0 else "FAIL")
add_check("purchase_items_without_header", purchase_orphans, 0, "PASS" if purchase_orphans == 0 else "FAIL")

# Chaves obrigatórias
null_sales_keys = vbap.filter(col("VBELN").isNull() | col("POSNR").isNull()).count()
add_check("sales_null_keys", null_sales_keys, 0, "PASS" if null_sales_keys == 0 else "FAIL")

result = spark.createDataFrame(checks, ["check_name", "actual_value", "expected_value", "status"])
display(result)

result.write.format("delta").mode("overwrite").saveAsTable(f"{DB}.dq_results")
