---
id: dbx-optimization
title: Troubleshooting and optimization on Databricks
platform: databricks
summary: Spark UI (skew, spill, shuffle), liquid clustering, predictive optimization, OPTIMIZE and VACUUM, cluster start failures, library conflicts and out-of-memory errors.
verified: 2026-12
---
Start from the symptom: a job slower than its history → find the longest stage in the Spark UI → check for skew, spill or heavy shuffle → fix the data layout or the query.

## Reading the Spark UI
tags: dbx.optimize, spark-perf
> - **Skew**: in a stage, a few tasks take far longer than the median (max task time ≫ 75th percentile); one key holds most of the data.
> - **Spill**: "Spill (memory/disk)" metrics in the stage; partitions too big for executor memory.
> - **Shuffle**: large shuffle read/write between stages from joins, groupBy, distinct.
> - The longest stage is where to look first.

Fixes: AQE skew join handling (on by default), salting a hot key, broadcasting the small side, more shuffle partitions or bigger workers for spill, filtering and selecting columns early to shrink shuffles.

## Liquid clustering and predictive optimization
tags: dbx.optimize, delta
> - **Liquid clustering**: `CLUSTER BY (col, ...)` on create or `ALTER TABLE`; up to four keys; replaces partitioning and `ZORDER` (not compatible with them).
> - Changing clustering keys doesn't rewrite data; `OPTIMIZE` clusters new data incrementally, `OPTIMIZE ... FULL` reclusters everything.
> - **Automatic liquid clustering** lets Databricks pick keys from query patterns; needs predictive optimization.
> - **Predictive optimization** runs `OPTIMIZE`, `VACUUM` and statistics automatically on Unity Catalog managed tables.

Choose clustering keys from columns used in filters and joins. `VACUUM` removes data files no longer referenced, older than the retention period (default 7 days), which limits time travel.

## Cluster and library problems
tags: dbx.optimize, dbx.platform
> - **Cluster fails to start**: cloud capacity or quota, instance type unavailable, init script errors, network/permissions. Read the event log of the cluster.
> - **Library conflicts**: two versions of a package, or a library that clashes with the runtime; pin versions, use one install method, check the Libraries tab and driver logs.
> - **Out of memory**: `collect()`/`toPandas()` on big data (driver OOM), huge broadcast, skewed partitions (executor OOM). Avoid collecting to the driver; fix skew; larger memory nodes as last resort.
