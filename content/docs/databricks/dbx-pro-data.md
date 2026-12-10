---
id: dbx-pro-data
title: Advanced data manipulation and quality on Databricks
platform: databricks
summary: Window functions, joins and aggregations at scale, VARIANT for semi-structured data, AI functions such as ai_query in pipelines, and expectation patterns to quarantine, drop or fail bad records.
verified: 2026-12
---
Manipulation questions at this level hinge on the right function for the shape of the data and the cost of running it on billions of rows.

## Window functions at scale
tags: dbx.transform, sql
> - `row_number()` (unique rank), `rank()` (gaps on ties), `dense_rank()` (no gaps); `lag`/`lead` for previous/next rows; running totals with `sum(...) OVER (... ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`.
> - `QUALIFY` filters on a window result without a subquery: `QUALIFY row_number() OVER (PARTITION BY id ORDER BY ts DESC) = 1`.
> - A window **without** `PARTITION BY` moves all rows to one task: avoid on big data.
> - `RANGE BETWEEN INTERVAL 7 DAYS PRECEDING AND CURRENT ROW` gives time-based moving windows; `ROWS` counts rows.

## Joins and aggregations on large data
tags: dbx.transform, spark-perf
> - Broadcast the small side; AQE converts joins to broadcast and splits **skewed** partitions at run time.
> - Range/inequality joins on large tables are expensive; bucket the range or use a time-bounded condition.
> - Duplicate keys on both sides multiply rows (exploding join): deduplicate the dimension first.
> - `GROUPING SETS`, `ROLLUP`, `CUBE` compute several aggregation levels in one pass; `approx_count_distinct` and `approx_percentile` trade small error for big savings.
> - `MERGE` with a duplicate source key fails ("multiple source rows matched"): deduplicate the source first.

## VARIANT for semi-structured data
tags: dbx.transform, dbx.ingest
> - Store JSON as `VARIANT` (`parse_json`, or `try_parse_json` to get NULL on bad input) instead of JSON strings: faster queries, no fixed schema.
> - Paths: `v:customer.address.city`, arrays `v:items[0]`, cast with `::int` or `variant_get(v, '$.a', 'int')`; `try_variant_get` returns NULL when a cast fails.
> - `schema_of_variant` (one value) and `schema_of_variant_agg` (all rows) show the inferred shape; `variant_explode` turns arrays/objects into rows.
> - SQL `NULL` and a JSON `null` inside a variant differ (`is_variant_null`).
> - VARIANT can't be a clustering key, partition column or used in GROUP BY/ORDER BY/comparisons: extract typed columns for those.

## AI functions in pipelines
tags: dbx.transform
> - Task functions: `ai_classify`, `ai_extract`, `ai_analyze_sentiment`, `ai_summarize`, `ai_translate`, `ai_mask`, `ai_parse_document`...
> - `ai_query(endpoint, request, ...)` calls any serving endpoint (Databricks-hosted foundation models, custom or external models) for custom prompts or ML inference; `returnType`/`responseFormat` for structured output.
> - For batch: submit the **whole table in one query** (the function parallelizes and retries); set `failOnError => false` so one bad row doesn't fail the run and errors are returned per row.
> - Usable in SQL, notebooks, jobs, Structured Streaming and Lakeflow pipelines; not on classic SQL warehouses.

## Expectation patterns: warn, drop, fail, quarantine
tags: dbx.quality, dbx.pipelines
> - Warn (`EXPECT`, `dp.expect`) keeps rows and counts violations; drop (`ON VIOLATION DROP ROW`, `expect_or_drop`); fail (`ON VIOLATION FAIL UPDATE`, `expect_or_fail`) rolls back the flow's transaction.
> - Python groups rules with `expect_all`, `expect_all_or_drop`, `expect_all_or_fail`.
> - **Quarantine**: keep every row, flag invalid ones (e.g. an `is_quarantined` column computed from the inverse of the rules), and route them to a quarantine table while valid rows go on.
> - Expectations work on streaming tables, materialized views and temporary views, **not on sinks** or `AUTO CDC FROM SNAPSHOT` flows.
> - Fail actions record no metrics (the update fails); warn/drop counts are in the event log.
