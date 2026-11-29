# AuditFlow

A tested, incremental PySpark pipeline that turns raw US federal spending data
(USAspending.gov) into trusted analytics tables and an audit-flags table, so bad
data is caught by the pipeline, not discovered later in a dashboard.

**Status:** work in progress (Week 1 of 4: environment setup).

## Planned features
- Medallion architecture: bronze → silver → gold, with checks between layers
- Quarantine with reasons instead of silently dropping bad rows
- Audit checks based on real data problems (duplicates, impossible amounts, missing IDs)
- Incremental, idempotent loads, proven by tests
- Reconciliation against totals published by USAspending.gov
- Same code locally and on Azure (ADLS Gen2 + Databricks)

## Tech stack
PySpark · Parquet · pytest · DuckDB · Azure · Power BI

## Local setup (WSL2 / Ubuntu)
Requires Java 17 with `JAVA_HOME` set, and Python 3.11+.

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python scripts/spark_smoke_test.py