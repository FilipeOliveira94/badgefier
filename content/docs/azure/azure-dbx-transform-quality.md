---
id: azure-dbx-transform-quality
title: Transforming data and enforcing quality on Azure Databricks
platform: azure
summary: Profiling data, choosing types, nulls and duplicates, set operators, PIVOT and UNPIVOT, MERGE and append loads, constraints, schema enforcement and evolution, and pipeline expectations.
verified: 2026-12
---
Silver-layer work is mostly profiling, cleaning, reshaping and loading with the right write pattern, guarded by constraints and expectations.

## Profiling data
tags: azure.dbx-transform
> - `dbutils.data.summarize(df)` shows summary statistics and histograms for a DataFrame; `precise=True` gives exact counts (slower).
> - Results tables in notebooks show column profiles when you select columns; `df.describe()` / `df.summary()` return stats as a DataFrame.
> - **Data profiling** (data quality monitoring) computes metric tables and a dashboard for a UC table over time (snapshot, time series or inference profiles).

Profile before choosing types and cleaning rules: count nulls, distinct values, min/max and skew per column.

## Types, nulls and duplicates
tags: azure.dbx-transform, pyspark
> - Use **DECIMAL(p,s)** for money, **DATE** vs **TIMESTAMP** as needed, **BIGINT** for large ids; parse strings with `to_date`, `try_cast`.
> - Nulls: `dropna`, `fillna`/`coalesce`, or keep and flag; `count_if(col IS NULL)` to measure.
> - Duplicates: `dropDuplicates([keys])`, or `row_number()` over a window ordered by a timestamp to keep the latest.
> - `try_cast` returns NULL instead of failing on bad values, so count NULLs afterwards to catch bad input.

## Set operators, PIVOT and UNPIVOT
tags: azure.dbx-transform, sql
> - `UNION` (distinct by default) / `UNION ALL`; `INTERSECT` rows in both; `EXCEPT` (alias `MINUS`) rows in the first but not the second. Columns match **by position**.
> - `PIVOT (sum(x) FOR col IN (v1 AS a, v2 AS b))` turns values into columns; other columns become grouping columns.
> - `UNPIVOT (value FOR name IN (c1, c2))` turns columns into rows; NULLs are excluded unless `INCLUDE NULLS`.
> - Denormalize by joining dimensions into a wide table for consumers that need fewer joins.

## Loading: append, insert overwrite and MERGE
tags: azure.dbx-transform, loading
> - **Append** (`INSERT INTO`, `mode("append")`) for new immutable events.
> - **INSERT OVERWRITE** / `replaceWhere` to rebuild a slice.
> - **MERGE INTO** for upserts: `WHEN MATCHED UPDATE`, `WHEN NOT MATCHED INSERT`, `WHEN NOT MATCHED BY SOURCE DELETE`.
> - MERGE fails if several source rows match one target row: **deduplicate the source first**.
> - Insert-only MERGE (`WHEN NOT MATCHED` only) avoids inserting records that already exist.

## Constraints and schema enforcement
tags: azure.dbx-quality, delta
> - Delta enforces the table schema on write; extra columns fail unless schema evolution is enabled (`mergeSchema`, `MERGE WITH SCHEMA EVOLUTION`, `INSERT WITH SCHEMA EVOLUTION`).
> - Changing a column's type or name needs a rewrite with `overwriteSchema` (or column mapping for rename/drop).
> - **NOT NULL** and **CHECK** constraints are enforced: a violating write fails the whole transaction; adding one validates existing rows first.
> - **Primary/foreign keys** are informational only (not enforced), useful for optimizers and tools like Genie.
> - Session-wide `autoMerge` config is legacy; prefer per-operation evolution.

Schema drift from files: Auto Loader keeps unexpected fields in `_rescued_data` or adds columns, depending on `cloudFiles.schemaEvolutionMode`.

## Pipeline expectations
tags: azure.dbx-quality, dbx.quality
> - `CONSTRAINT name EXPECT (cond)` warns (keeps rows); `ON VIOLATION DROP ROW` drops; `ON VIOLATION FAIL UPDATE` fails the update.
> - Python: `@dp.expect`, `@dp.expect_or_drop`, `@dp.expect_or_fail`, and `expect_all*` with a dict of rules.
> - Metrics for warn/drop show in the pipeline's **Data quality** tab and in the event log.
> - Typical checks: nullability (`id IS NOT NULL`), ranges (`qty BETWEEN 1 AND 1000`), allowed values, types (`try_cast(x AS INT) IS NOT NULL`).
> - Cardinality checks (e.g. one row per key) need an aggregate in a separate validation dataset, not a row-level expectation.

Quarantine pattern: write rows that fail a rule to a separate table instead of dropping them silently.
