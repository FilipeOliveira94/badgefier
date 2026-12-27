---
id: dbx-pro-pipelines
title: Lakeflow pipelines in depth - CDC, AUTO CDC and change data feed
platform: databricks
summary: Professional-level Lakeflow Spark Declarative Pipelines - streaming tables vs materialized views, flows and sinks, AUTO CDC for SCD 1 and 2, snapshots, Lakeflow Connect database CDC and Delta change data feed.
verified: 2026-12
---
Lakeflow pipelines (built on Apache Spark Declarative Pipelines) turn table definitions into a managed DAG. At professional level the questions are about **which dataset type**, **which flow** and **how changes propagate**.

## Streaming table or materialized view
tags: dbx.pipelines, dbx.cdc
> - **Streaming table**: each input row processed once from an **append-only** source; low latency, cheap incremental ingestion and row-level transforms.
> - **Materialized view**: result kept correct as sources change (updates, deletes, late data); incremental refresh when possible (**needs serverless**), otherwise full recompute.
> - Stream-static joins in a streaming table **don't recompute** when the dimension changes; use a materialized view if results must always reflect current dimensions.
> - A **view** (temporary) is not persisted and is only visible inside its pipeline.
> - Query changes to a streaming table apply only to new rows; reprocessing history needs a **full refresh**.

A streaming table is owned by one pipeline. Full refresh truncates and reprocesses whatever the source still holds: if the source (e.g. a Kafka topic with 7-day retention) no longer has old data, that data is lost.

## Flows, sinks and pipeline modes
tags: dbx.pipelines
> - **Flows** write into targets: append flows, `AUTO CDC` flows, and materialized-view (batch) flows. Several append flows can feed one streaming table (e.g. one per region).
> - A one-time **backfill** can be an append flow with `once`.
> - **Sinks** send pipeline output to Kafka, Event Hubs, external Delta tables or custom Python data sources; they don't support expectations.
> - **Triggered** mode processes available data and stops; **continuous** keeps running.
> - How an update starts sets its **run behavior**: from the pipeline editor or monitoring page, a triggered pipeline reuses its cluster and doesn't retry; from a job or the Pipelines API, and always for continuous pipelines, it restarts and retries on recoverable errors.

## AUTO CDC (formerly APPLY CHANGES)
tags: dbx.pipelines, dbx.cdc
> - Create the target streaming table, then a flow: SQL `CREATE FLOW f AS AUTO CDC INTO target FROM stream(src) KEYS (id) SEQUENCE BY seq ...`; Python `dp.create_auto_cdc_flow(target=..., source=..., keys=[...], sequence_by=...)`.
> - `SEQUENCE BY` orders events, so **out-of-order** records are handled; NULL sequence values are not supported; a `STRUCT` breaks ties.
> - `APPLY AS DELETE WHEN op = 'DELETE'`, `APPLY AS TRUNCATE WHEN ...` (SCD 1 only), `COLUMNS * EXCEPT (op, seq)`.
> - `STORED AS SCD TYPE 1` (default) overwrites; `SCD TYPE 2` keeps versions with `__START_AT` / `__END_AT` (current row: `__END_AT` is NULL).
> - `TRACK HISTORY ON` a column subset: changes to other columns update the current version in place.

Requires serverless or the Pro/Advanced edition. For open-source Spark Declarative Pipelines the vendors' pages differ: Apache Spark's current guide documents AUTO CDC, while Databricks still lists it as a Lakeflow-only feature, so check your Spark version. A table targeted by AUTO CDC can only receive other AUTO CDC flows. To stream downstream from an AUTO CDC target, read its **change data feed**, not the table as an append-only stream.

## AUTO CDC FROM SNAPSHOT
tags: dbx.pipelines, dbx.cdc
> - For sources that deliver **full snapshots** instead of change events (nightly exports, a database table read by JDBC).
> - The pipeline compares consecutive snapshots and derives inserts, updates and deletes; SCD 1 or 2.
> - Python `dp.create_auto_cdc_from_snapshot_flow`; expectations aren't supported on this flow.

## Database CDC with Lakeflow Connect
tags: dbx.ingest, dbx.cdc
> - Managed connectors for **SQL Server, MySQL, PostgreSQL** (and Oracle) land changes in Unity Catalog **streaming tables**.
> - **Ingestion gateway** (classic compute, runs **continuously**) reads snapshots and change logs into a **staging volume**; the **ingestion pipeline** (serverless) applies them on any schedule.
> - Stopping the gateway risks losing changes once the source truncates its log; recovery needs a full refresh.
> - Source prerequisites: SQL Server **CDC or change tracking** on the primary (CDC needed for full SCD 2 history); MySQL **binary log** with `ROW` format and `FULL` row image; PostgreSQL `wal_level = logical`, a **publication** and a **replication slot** (`pgoutput`).
> - History mode per table: `SCD_TYPE_1` (default) or `SCD_TYPE_2`.

## Delta change data feed
tags: dbx.cdc, delta
> - Legacy CDF: `delta.enableChangeDataFeed = true`, changes recorded at write time. **Automatic CDF** (recent runtimes, UC tables with row tracking or Iceberg v3) computes changes at read time with no property.
> - Read: SQL `table_changes('t', start_version[, end])`; streaming `.option("readChangeFeed", "true")` with `startingVersion`.
> - Extra columns: `_change_type` (`insert`, `update_preimage`, `update_postimage`, `delete`), `_commit_version`, `_commit_timestamp`.
> - CDF is **not permanent history**: it follows table retention and `VACUUM`; reading a version before CDF was enabled fails.
> - Non-additive schema changes (rename, drop, type change) break reads over that range.

Use CDF to propagate silver updates and deletes to gold incrementally, to feed `AUTO CDC`, or to replicate changes to another system. Filter out `update_preimage` rows when you only need the new values.

## Iceberg targets
tags: dbx.pipelines, dbx.ingest
> - Managed **Iceberg** tables live in Unity Catalog and get predictive optimization and liquid clustering.
> - Lakeflow pipelines can write managed Iceberg tables, and all UC Iceberg tables are readable by external engines through the **Iceberg REST catalog**.
> - Foreign Iceberg tables (Glue, Snowflake Horizon, HMS) are **read-only** through Lakehouse Federation.
