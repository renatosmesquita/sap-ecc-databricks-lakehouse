# Databricks notebook source
# MAGIC %md
# MAGIC # 02 - Silver transformations
# MAGIC Padronização de identificadores, tipos e regras de qualidade.

# COMMAND ----------
from pyspark.sql.functions import col, trim, lpad, to_date, regexp_replace
from pyspark.sql.types import DecimalType, IntegerType

CATALOG = "sap_demo"
SCHEMA = "analytics"
DB = f"{CATALOG}.{SCHEMA}"

# COMMAND ----------
# IDs são mantidos como STRING para preservar zeros à esquerda.
mara = spark.table(f"{DB}.brz_mara").select(
    lpad(trim(col("MATNR")), 18, "0").alias("MATNR"),
    trim(col("MTART")).alias("MTART"),
    trim(col("MATKL")).alias("MATKL"),
    trim(col("MEINS")).alias("MEINS")
).dropDuplicates(["MATNR"])

makt = spark.table(f"{DB}.brz_makt").select(
    lpad(trim(col("MATNR")), 18, "0").alias("MATNR"),
    trim(col("SPRAS")).alias("SPRAS"),
    trim(col("MAKTX")).alias("MAKTX")
).dropDuplicates(["MATNR", "SPRAS"])

kna1 = spark.table(f"{DB}.brz_kna1").select(
    lpad(trim(col("KUNNR")), 10, "0").alias("KUNNR"),
    trim(col("NAME1")).alias("NAME1"),
    trim(col("LAND1")).alias("LAND1")
).dropDuplicates(["KUNNR"])

vbak = spark.table(f"{DB}.brz_vbak").select(
    lpad(trim(col("VBELN")), 10, "0").alias("VBELN"),
    to_date(col("ERDAT"), "yyyy-MM-dd").alias("ERDAT"),
    trim(col("AUART")).alias("AUART"),
    trim(col("VKORG")).alias("VKORG"),
    lpad(trim(col("KUNNR")), 10, "0").alias("KUNNR"),
    trim(col("WAERK")).alias("WAERK")
).dropDuplicates(["VBELN"])

vbap = spark.table(f"{DB}.brz_vbap").select(
    lpad(trim(col("VBELN")), 10, "0").alias("VBELN"),
    lpad(trim(col("POSNR")), 6, "0").alias("POSNR"),
    lpad(trim(col("MATNR")), 18, "0").alias("MATNR"),
    col("KWMENG").cast(DecimalType(18, 3)).alias("KWMENG"),
    col("NETWR").cast(DecimalType(18, 2)).alias("NETWR"),
    trim(col("VRKME")).alias("VRKME")
).dropDuplicates(["VBELN", "POSNR"])

ekko = spark.table(f"{DB}.brz_ekko").select(
    lpad(trim(col("EBELN")), 10, "0").alias("EBELN"),
    trim(col("BUKRS")).alias("BUKRS"),
    lpad(trim(col("LIFNR")), 10, "0").alias("LIFNR"),
    trim(col("EKORG")).alias("EKORG"),
    to_date(col("BEDAT"), "yyyy-MM-dd").alias("BEDAT"),
    trim(col("WAERS")).alias("WAERS")
).dropDuplicates(["EBELN"])

ekpo = spark.table(f"{DB}.brz_ekpo").select(
    lpad(trim(col("EBELN")), 10, "0").alias("EBELN"),
    lpad(trim(col("EBELP")), 5, "0").alias("EBELP"),
    lpad(trim(col("MATNR")), 18, "0").alias("MATNR"),
    trim(col("WERKS")).alias("WERKS"),
    col("MENGE").cast(DecimalType(18, 3)).alias("MENGE"),
    col("NETPR").cast(DecimalType(18, 2)).alias("NETPR"),
    col("PEINH").cast(IntegerType()).alias("PEINH"),
    trim(col("MEINS")).alias("MEINS")
).dropDuplicates(["EBELN", "EBELP"])

# COMMAND ----------
silver_tables = {
    "slv_mara": mara, "slv_makt": makt, "slv_kna1": kna1,
    "slv_vbak": vbak, "slv_vbap": vbap, "slv_ekko": ekko, "slv_ekpo": ekpo
}
for name, df in silver_tables.items():
    df.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{DB}.{name}")
    print(name, df.count())

# COMMAND ----------
# Exceções referenciais: não descartar silenciosamente.
sales_orphans = (vbap.alias("i").join(vbak.alias("h"), "VBELN", "left_anti"))
purchase_orphans = ekpo.join(ekko, "EBELN", "left_anti")
print("Sales items without header:", sales_orphans.count())
print("Purchase items without header:", purchase_orphans.count())
