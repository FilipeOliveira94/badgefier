---
id: spark-performance
title: Spark and Delta Lake performance
platform: general
summary: Joins, skew, partitions, caching, file sizing and Delta table maintenance.
verified: 2026-12
---
Optimization answers follow the symptom: many small files → compaction; one slow task → skew; a big shuffle with a small table → broadcast; driver out of memory → stop collecting data to the driver.

## Symptom to fix
tags: spark-perf
> - Big shuffle with a small table → **broadcast join**.
> - One task far slower than the rest → **skew** (AQE skew join, salting).
> - Thousands of tiny shuffle partitions → AQE coalescing / fewer shuffle partitions.
> - Driver OOM → remove `collect()` / `toPandas()` on big data.

| Symptom | Fix |
| --- | --- |
| Big shuffle joining to a small table | `broadcast(small)`; raise `spark.sql.autoBroadcastJoinThreshold` (default 10 MB) |
| One task far slower than others | Data skew: AQE skew-join handling, salting the hot key |
| Thousands of tiny shuffle partitions | AQE partition coalescing, lower `spark.sql.shuffle.partitions` |
| Same DataFrame reused in several actions | `cache()` / `persist()` |
| Too many output files | `coalesce(n)` (no full shuffle); `repartition(n)` does a full shuffle |
| Driver out of memory | Remove `collect()` / `toPandas()` on large data |
| Slow Python UDF | Use built-in functions (`F.upper`, `F.when`) or pandas UDFs |
| Schema inference on large CSV | Provide an explicit schema |

## Delta table maintenance
tags: delta, spark-perf
> - `OPTIMIZE` compacts small files; `ZORDER BY` co-locates values for data skipping.
> - `VACUUM` deletes **unreferenced** files older than the retention (default 7 days); short retention breaks time travel.
> - Optimize write produces fewer, larger files at write time.
> - Deletion vectors make updates/deletes cheaper.

| Command / feature | Effect | Notes |
| --- | --- | --- |
| `OPTIMIZE t` | Bin-packs small files | Run after many small appends |
| `OPTIMIZE t ZORDER BY (col)` | Clusters data for skipping | High-cardinality filter columns |
| Optimize write | Coalesces before writing | Prevents new small files |
| `VACUUM t RETAIN n HOURS` | Removes unreferenced files | Default 168 h; time travel needs the old files |
| Deletion vectors | Mark deleted rows instead of rewriting files | Faster MERGE/UPDATE/DELETE |
| `DESCRIBE HISTORY t` | Table versions | Time travel with `VERSION AS OF` / `TIMESTAMP AS OF` |

## Partitioning
tags: delta, spark-perf
> - Partition only on **low-cardinality** columns used in filters (date, country).
> - Never partition by ids: millions of tiny files.
> - Use Z-order (or clustering) for high-cardinality filter columns.

Partition pruning skips whole folders when the filter matches the partition column. Over-partitioning creates many small files and slows everything down; aim for partitions of at least ~1 GB.

## Concurrency
tags: delta
> - Delta uses optimistic concurrency: conflicting writes fail (e.g. `ConcurrentAppendException`).
> - Fix: writers target disjoint partitions with explicit predicates, or serialize/retry.

Two jobs appending to the same table are usually fine; conflicts arise when operations read and modify overlapping files (MERGE, UPDATE, DELETE, overwrite).
