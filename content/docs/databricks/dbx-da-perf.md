---
id: dbx-da-perf
title: Analyzing query performance in Databricks SQL
platform: databricks
summary: Photon, query history, query profiles and performance insights, result and disk caches, predictive optimization and automatic liquid clustering, fixing wrong results.
verified: 2026-12
---
Analysts must spot a slow or wrong query, explain why and pick the lowest-effort fix. Start in **Query History**, open the **query profile**, read the **performance insights**, then decide: rewrite the query, resize the warehouse or improve the table layout.

## Photon
tags: dbx.query-perf
> - **Photon** is Databricks' native **vectorized C++ engine**; Catalyst still plans the query. No code changes.
> - Fast for scans, filters, joins (hash joins), aggregations, sorts, window functions and Delta/Parquet writes (MERGE, UPDATE, DELETE).
> - **On by default** on SQL warehouses and serverless compute.
> - Not supported: UDFs, RDD/Dataset APIs, stateful streaming; those parts fall back to Spark and stay correct. Queries under ~2 seconds gain little.
> - In the query profile, the share of task time **in Photon** shows how much was accelerated.

## Query history and query profile
tags: dbx.query-perf
> - **Query History** lists queries from SQL warehouses (and serverless notebooks/jobs); filter by user, time, compute, duration, status, statement type.
> - The **details panel** shows the duration split into scheduling, optimization and file pruning, and execution, plus rows returned, data pruned and top operators.
> - The **query profile** is a graph of operators with time spent, rows and peak memory; look for **exploding joins**, **full table scans** and spill.
> - You see your own queries; seeing others' needs permission on the warehouse (CAN MONITOR or higher for profiles). Admins can query `system.query.history`.

## Performance insights
tags: dbx.query-perf
> - **Performance insights** (in Query History and the profile) name the problem and the fix; the **Optimize** button hands it to Genie Code.
> - `EXPLODING_JOIN` → fix the join condition; `SELECTIVE_JOIN` → filter before the join; `WIDE_PROJECTION` → select only needed columns.
> - `DATA_SPILL` → larger warehouse or fewer rows/columns; `EXCESSIVE_QUEUE_TIME` → raise max clusters.
> - `DATA_FILE_SIZE` (small files) → predictive optimization / OPTIMIZE / liquid clustering; `COVERAGE_FILTER_KEYS_CLUSTERING` → filter on the clustering keys.

## Caching
tags: dbx.query-perf
> - **Result cache**: identical query on unchanged data returns the stored result. **Local** cache lives on the warehouse (lost on stop); the **remote result cache** (serverless) persists across warehouses for **24 hours**. Any table change invalidates it.
> - **Disk cache**: copies of data files on local SSDs; detects file changes automatically.
> - **UI cache**: per-user cache of SQL editor results (up to 7 days).
> - Disable for benchmarking with `SET use_cached_result = false`.
> - Scheduled dashboard refreshes warm the cache for viewers.

## Predictive optimization and liquid clustering
tags: dbx.query-perf, dbx.optimize, delta
> - **Predictive optimization** runs `OPTIMIZE`, `VACUUM` and `ANALYZE` automatically on **Unity Catalog managed tables** only (not external); on by default; billed as serverless jobs; history in `system.storage.predictive_optimization_operations_history`.
> - **Liquid clustering** (`CLUSTER BY (col, ...)`, up to 4 keys) replaces partitioning and ZORDER; change keys with `ALTER TABLE ... CLUSTER BY` without rewriting data.
> - **Automatic liquid clustering** (`CLUSTER BY AUTO`) lets Databricks choose and change keys from the observed query workload; needs predictive optimization.
> - Good fits: filters on high-cardinality columns, skewed data, fast growth, concurrent writers, **changing access patterns**.

## Fixing a query that returns wrong results
tags: dbx.query-perf, sql
> - Too many rows after a join → duplicate keys on one side (fan-out) or a missing join key; check with `GROUP BY key HAVING count(*) > 1`.
> - Rows missing after a join → INNER where a LEFT join was needed, or a filter on the right table in `WHERE` that turns a LEFT join into an inner one (move it into `ON`).
> - Wrong averages → NULL handling (`avg` ignores NULLs; `coalesce` if zero is meant) or integer division with `div`, which drops the fraction (`/` on two INT columns returns a DOUBLE).
> - Wrong counts → `count(col)` skips NULLs; `UNION` silently removed duplicates that `UNION ALL` would keep.
> - Validate with Delta history: compare `VERSION AS OF` results before and after a change.
