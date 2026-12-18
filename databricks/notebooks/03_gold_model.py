# Databricks notebook source
# MAGIC %md
# MAGIC # 03 - Gold model
# MAGIC Fatos com granularidade explícita: pedido + item.

# COMMAND ----------
from pyspark.sql.functions import col, coalesce, lit
from pyspark.sql.types import DecimalType

DB = "sap_demo.analytics"

# COMMAND ----------
dim_material = (spark.table(f"{DB}.slv_mara").alias("m")
    .join(spark.table(f"{DB}.slv_makt").filter(col("SPRAS") == "P").alias("t"), "MATNR", "left")
    .select("MATNR", "MTART", "MATKL", "MEINS", "MAKTX"))

dim_customer = spark.table(f"{DB}.slv_kna1").select("KUNNR", "NAME1", "LAND1")

fact_sales = (spark.table(f"{DB}.slv_vbap").alias("i")
    .join(spark.table(f"{DB}.slv_vbak").alias("h"), "VBELN", "inner")
    .select(
        col("i.VBELN"), col("i.POSNR"), col("h.ERDAT"), col("h.AUART"),
        col("h.VKORG"), col("h.KUNNR"), col("i.MATNR"),
        col("i.KWMENG"), col("i.VRKME"), col("i.NETWR"), col("h.WAERK")
    ))

fact_purchase = (spark.table(f"{DB}.slv_ekpo").alias("i")
    .join(spark.table(f"{DB}.slv_ekko").alias("h"), "EBELN", "inner")
    .withColumn("ITEM_VALUE", (col("i.MENGE") * col("i.NETPR") / coalesce(col("i.PEINH"), lit(1))).cast(DecimalType(18,2)))
    .select(
        col("i.EBELN"), col("i.EBELP"), col("h.BEDAT"), col("h.BUKRS"),
        col("h.LIFNR"), col("h.EKORG"), col("i.MATNR"), col("i.WERKS"),
        col("i.MENGE"), col("i.MEINS"), col("i.NETPR"), col("i.PEINH"),
        col("ITEM_VALUE"), col("h.WAERS")
    ))

for name, df in {
    "dim_material": dim_material,
    "dim_customer": dim_customer,
    "fact_sales_order_item": fact_sales,
    "fact_purchase_order_item": fact_purchase
}.items():
    df.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{DB}.{name}")
    print(name, df.count())

# COMMAND ----------
display(spark.sql(f"""
SELECT VKORG, WAERK, COUNT(*) AS item_count, SUM(NETWR) AS sales_value
FROM {DB}.fact_sales_order_item
GROUP BY VKORG, WAERK
ORDER BY sales_value DESC
"""))
