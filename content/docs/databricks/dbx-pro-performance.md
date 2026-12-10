---
id: dbx-pro-performance
title: Cost and performance optimization for Delta tables
platform: databricks
summary: Managed tables with predictive optimization, liquid clustering vs partitioning and ZORDER, CLUSTER BY AUTO, deletion vectors, disk cache, change data feed for incremental work, and reading query profiles.
verified: 2026-12
---
The cheapest optimization is the one you don't run by hand: **Unity Catalog managed tables + predictive optimization + liquid clustering**. Then use the query profile to find what is still slow.

## Managed tables and predictive optimization
tags: dbx.optimize, delta
> - **Predictive optimization** runs `OPTIMIZE` (incl. incremental clustering), `VACUUM` and `ANALYZE` automatically on **UC managed tables** only (not external or shared tables); billed as serverless jobs.
> - Enabled by default; override with `ALTER CATALOG|SCHEMA|TABLE ... ENABLE|DISABLE|INHERIT PREDICTIVE OPTIMIZATION`.
> - History in `system.storage.predictive_optimization_operations_history`.
> - It does **not** apply `ZORDER`.

## Liquid clustering, partitioning and ZORDER
tags: dbx.optimize, delta
> - **Liquid clustering** (`CLUSTER BY (a, b)`, up to 4 keys) is recommended for **all new tables**; keys can change without rewriting data; incompatible with partitioning and ZORDER.
> - **`CLUSTER BY AUTO`** (automatic liquid clustering) lets Databricks choose and evolve keys from the query workload; needs predictive optimization.
> - Good fits: high-cardinality filters, skewed values, fast-growing tables, concurrent writers, changing access patterns.
> - **Partitioning** only pays off for very large tables with a low-cardinality column used in nearly every filter (roughly 1 GB+ per partition); over-partitioning creates tiny files.
> - **ZORDER** is legacy: not incremental, rewrites files on every `OPTIMIZE`, and ignored by predictive optimization.

After changing keys, `OPTIMIZE` clusters new data; `OPTIMIZE ... FULL` reclusters existing files. VARIANT columns can't be clustering keys.

## Deletion vectors
tags: dbx.optimize, delta
> - `DELETE`, `UPDATE` and `MERGE` **mark rows** as removed in a deletion vector instead of rewriting whole Parquet files (merge-on-read): faster writes, slightly more read work.
> - Files are rewritten later by `OPTIMIZE`, auto-compaction or `REORG TABLE ... APPLY (PURGE)`.
> - Deleted rows **still exist physically** until purged and vacuumed: matters for erasure requests.
> - Enabled per table (`delta.enableDeletionVectors`) or by workspace defaults; upgrades the table protocol (old clients can't read).

## Disk cache
tags: dbx.optimize, spark-perf
> - The **disk cache** (formerly Delta cache) keeps copies of remote Parquet/Delta files on workers' local SSDs automatically after the first read.
> - On by default on SSD instance types; detects changed files itself, so no stale reads.
> - Different from Spark `cache()`/`persist()`, which you call manually and which stores in memory.
> - Best for repeated reads of the same tables (dashboards, iterative analysis).

## Incremental processing with change data feed
tags: dbx.optimize, dbx.cdc
> - Downstream jobs that re-read whole tables each run waste compute: read only changed rows with `readChangeFeed` / `table_changes`.
> - Combine with `MERGE` into gold, or `AUTO CDC` in a pipeline.
> - Materialized views on serverless refresh incrementally when the engine can; the event log `planning_information` explains why a refresh was full.

## Reading query profiles
tags: dbx.optimize, spark-perf
> - Open from **Query History** (or the SQL editor, notebook, job or pipeline UI): a DAG of operators with **time spent, rows and peak memory**.
> - **Pruning**: scan nodes show how many files/bytes were read versus pruned; little pruning on a selective filter means poor layout (cluster on that column) or a non-sargable predicate (a function wrapped around the column).
> - **Joins**: check the join type (broadcast vs shuffle) and output rows; an output far larger than inputs = **exploding join** (duplicate keys).
> - **Shuffle** and **spill** nodes show data movement and memory pressure.
> - Queries answered from the **query result cache** have no profile.
