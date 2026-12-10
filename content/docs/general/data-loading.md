---
id: data-loading
title: Data loading patterns
platform: general
summary: Full, incremental, CDC and upsert patterns that apply to any data platform.
verified: 2026-12
---
Pick the load pattern by table size and change rate: small tables get a full reload, large tables with a reliable change column get a watermark load, and sources where deletes matter need change data capture (CDC).

## Choosing a pattern
tags: loading
> - Small or cheap tables → **full reload** (overwrite).
> - Large tables with a reliable `LastModified` column → **watermark** incremental load.
> - Deletes must propagate → **CDC**.
> - Late corrections within a known window → **sliding-window reload**.

| Pattern | How it works | Use when | Watch out for |
| --- | --- | --- | --- |
| Full reload | Truncate/overwrite the target every run | Small dimensions, reference data, cheap sources | Cost grows with table size |
| Watermark (high-water mark) | Read rows changed since the last stored watermark | Append-heavy or updated tables with a trustworthy change column | Hard deletes are missed; clock skew; equal timestamps at the boundary |
| CDC | Read the source's change log (inserts, updates, deletes) | Deletes matter, low latency, minimal source load | Requires CDC enabled at source; ordering of changes |
| Sliding-window reload | Re-load the last N days every run | Facts that change for a few days after creation | Choose N from the real correction window |
| Partition overwrite | Replace only affected partitions | Reprocessing a known date/partition | Needs a partition-aligned predicate |

## Watermark load step by step
tags: loading
> 1. Read the old watermark from a control table.
> 2. Read the new watermark (current max change value at source).
> 3. Copy rows where change value > old and ≤ new.
> 4. Persist the new watermark only after the copy succeeds.

Capturing the new watermark *before* copying, and filtering `<= new`, avoids skipping rows written during the copy. Persisting it only after success makes reruns idempotent.

Typical control table: `etl.watermark(table_name, last_value, updated_at)`.

## Upserts with MERGE
tags: loading, delta
> - Upsert = update matched rows, insert unmatched rows.
> - **Deduplicate the source on the key first**: several source rows matching one target row makes MERGE fail.
> - Add a condition so older source rows never overwrite newer target rows.

Delta Lake (PySpark):

```
from delta.tables import DeltaTable
(DeltaTable.forName(spark, 'silver.customer').alias('t')
  .merge(src.alias('s'), 't.id = s.id')
  .whenMatchedUpdateAll(condition='s.updated_at > t.updated_at')
  .whenNotMatchedInsertAll()
  .execute())
```

Spark SQL / Delta:

```
MERGE INTO silver.customer t USING staging s ON t.id = s.id
WHEN MATCHED AND s.updated_at > t.updated_at THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
```

T-SQL (warehouses that support MERGE) uses the same shape with explicit column lists. `whenNotMatchedBySource` handles target rows missing from a full-snapshot source (soft or hard deletes).

## Reprocessing a slice
tags: loading, delta
> - Delta `replaceWhere` overwrites only rows matching a predicate.
> - Use it to reprocess one date or partition without touching the rest.

```
(df.write.mode('overwrite')
   .option('replaceWhere', "order_date = '2026-12-01'")
   .saveAsTable('gold.fact_sales'))
```

Without `replaceWhere`, `mode('overwrite')` replaces the whole table.
