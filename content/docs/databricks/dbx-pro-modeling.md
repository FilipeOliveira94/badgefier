---
id: dbx-pro-modeling
title: Data modeling for the lakehouse
platform: databricks
summary: Physical layouts for Delta and Iceberg (partitioning, clustering, compaction), dimensional models with materialized views, and Unity Catalog metric views as a semantic layer.
verified: 2026-12
---
Modeling questions pair a **logical** choice (star schema, SCD type, grain) with a **physical** one (layout and refresh).

## Physical layout for Delta and Iceberg
tags: dbx.modeling, delta
> - Default for new tables: **liquid clustering** (or `CLUSTER BY AUTO`) on the columns used in filters and joins; no partitioning for tables under about a terabyte.
> - Compaction: `OPTIMIZE` (or predictive optimization) merges small files; auto-compaction and optimized writes reduce them at write time.
> - Managed **Iceberg** tables support liquid clustering and predictive optimization too; partition evolution only through external engines.
> - Wide fact tables: cluster on date and the most selective dimension key; keep dimension tables small and unclustered unless large.

## Dimensional models with pipelines
tags: dbx.modeling, modeling
> - **Facts** at a declared grain; **dimensions** with surrogate or natural keys; SCD type 2 dimensions from `AUTO CDC ... STORED AS SCD TYPE 2`.
> - Gold aggregates as **materialized views**: always correct after refresh, incremental on serverless.
> - Use identity columns (`GENERATED ALWAYS AS IDENTITY`) for surrogate keys; declare informational `PRIMARY KEY`/`FOREIGN KEY` constraints for tools and the optimizer.
> - Point-in-time joins to an SCD 2 dimension use `fact.ts >= __START_AT AND (fact.ts < __END_AT OR __END_AT IS NULL)`.

## Unity Catalog metric views
tags: dbx.modeling, dbx.governance
> - A **metric view** defines **measures** and **dimensions** once (YAML in `CREATE VIEW ... WITH METRICS`), over a source table or a star/snowflake join.
> - Queries must wrap measures in **`MEASURE(...)`** and group by any dimensions; `SELECT *` is not supported.
> - Measures stay correct at any grain (ratios, distinct counts), unlike a standard view that fixes its grouping at creation.
> - Consumers: dashboards, Genie, alerts, external BI tools; optional **materialization** pre-aggregates and the engine rewrites queries to use it.
