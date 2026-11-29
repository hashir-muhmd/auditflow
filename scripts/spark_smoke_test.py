"""Smoke test: proves Python, Java and Spark work together, including file writes."""
from pyspark.sql import SparkSession

# Start Spark on this laptop, using all CPU cores ("local[*]")
spark = (
    SparkSession.builder
    .appName("auditflow-smoke-test")
    .master("local[*]")
    .getOrCreate()
)

# A tiny fake spending table. Note the negative amount:
# in real federal data that can be a legitimate de-obligation, not an error.
rows = [
    ("T001", "AGENCY_A", 1500.00),
    ("T002", "AGENCY_A", -200.00),
    ("T003", "AGENCY_B", 9800.50),
]
df = spark.createDataFrame(rows, ["transaction_key", "agency", "amount"])

df.show()
print("Row count:", df.count())

# Write as Parquet, then read it back and compare row counts
out_path = "data/smoke_test"
df.write.mode("overwrite").parquet(out_path)
back = spark.read.parquet(out_path)
assert back.count() == df.count(), "Row count changed after Parquet round trip!"
print("Parquet write + read OK:", back.count(), "rows")

spark.stop()