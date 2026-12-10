---
id: dbx-transformation
title: Transformation, pipelines and data quality on Databricks
platform: databricks
summary: Medallion layers, cleaning and joins in PySpark/SQL, deduplication and aggregations, Lakeflow Spark Declarative Pipelines, streaming tables, materialized views and expectations.
verified: 2026-12
---
The **medallion** pattern: **bronze** keeps raw data as ingested, **silver** cleans and conforms it (types, nulls, duplicates, joins), **gold** holds business-level aggregates and models for consumers.

## Cleaning bronze into silver
tags: dbx.transform, pyspark
> - Cast types: `col("amount").cast("decimal(10,2)")`, `to_date`, `to_timestamp`.
> - Nulls: `fillna`, `coalesce(a, b)`, `dropna(subset=[...])`, `WHERE x IS NOT NULL`.
> - Columns: `withColumn`, `withColumnRenamed`, `drop`, `split(col, ',')`, `explode`.
> - Rows: `filter`/`where`, `distinct`, `dropDuplicates(["id"])`.

To keep the **latest** row per key, rank with a window: `row_number() OVER (PARTITION BY id ORDER BY updated_at DESC)` and keep rank 1. Incremental upserts into silver use `MERGE INTO`.

## Joins, unions and aggregations
tags: dbx.transform, sql, spark-perf
> - Join types: inner, left/right/full outer, left semi (rows with a match), left anti (rows without), cross.
> - Multi-key joins: `df1.join(df2, ["k1", "k2"])` avoids duplicate key columns.
> - `union`/`UNION ALL` keep duplicates; SQL `UNION` removes them; `unionByName` matches by column name.
> - `approx_count_distinct` is far cheaper than `count(DISTINCT)` on big data; `describe()`/`summary()` give quick statistics.

**Broadcast join**: `broadcast(small_df)` ships the small table to every executor and avoids shuffling the large one. Adaptive Query Execution (AQE) also switches to broadcast and coalesces shuffle partitions at run time. `spark.sql.shuffle.partitions` sets shuffle parallelism; measure again after each change.

## Lakeflow Spark Declarative Pipelines
tags: dbx.pipelines, streaming
> - Formerly Delta Live Tables. You declare datasets; the pipeline works out dependencies, orchestration, retries and infrastructure.
> - **Streaming table**: incremental, append-style processing of new data (each input row read once); ideal for ingestion and bronze/silver.
> - **Materialized view**: precomputed query result kept up to date, incrementally when possible; ideal for gold aggregates.
> - SQL: `CREATE OR REFRESH STREAMING TABLE ... AS SELECT * FROM STREAM read_files(...)`; Python: `from pyspark import pipelines as dp`, `@dp.table`, `@dp.materialized_view`.
> - `AUTO CDC` (formerly APPLY CHANGES) handles CDC feeds and SCD type 1/2.

A plain **view** stores only the query; a **table** stores data that you write yourself. Choose a materialized view when consumers need fast reads of an aggregate that must stay fresh.

## Expectations and quality checks
tags: dbx.quality, dbx.pipelines
> - `CONSTRAINT name EXPECT (condition)`: **warn** (default), records kept, violations counted.
> - `... ON VIOLATION DROP ROW` (`dp.expect_or_drop`): invalid rows removed, counts logged.
> - `... ON VIOLATION FAIL UPDATE` (`dp.expect_or_fail`): stops the update; needs manual fixing.
> - Metrics appear in the pipeline UI and the **event log**.

Outside pipelines, Delta `CHECK` constraints (`ALTER TABLE ... ADD CONSTRAINT ... CHECK (...)`) and `NOT NULL` reject bad writes. Quarantine pattern: route failing rows to a separate table instead of dropping them.
