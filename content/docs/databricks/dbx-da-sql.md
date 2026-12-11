---
id: dbx-da-sql
title: Databricks SQL - warehouses, queries and tables
platform: databricks
summary: SQL warehouse types and sizing, Genie Code in the SQL editor, joins, set operators, aggregates, cleaning with SQL, managed and external tables, views, materialized views, streaming tables, federation, time travel and AI functions.
verified: 2026-12
---
Everything an analyst runs in the SQL editor goes to a **SQL warehouse**. The exam tests which warehouse fits, how to write correct ANSI SQL and which object (table, view, materialized view, streaming table) to create.

## SQL warehouses
tags: dbx.sql-warehouse
> - A **SQL warehouse** is the compute that runs SQL from the SQL editor, dashboards, alerts, Genie and BI tools (JDBC/ODBC). **Photon** is on for every type.
> - **Serverless**: starts in seconds, **Intelligent Workload Management** (IWM), predictive IO, fastest autoscaling, compute in the Databricks account. **Pro**: predictive IO, no IWM, ~4 min start, runs in your cloud account. **Classic**: entry-level performance.
> - **Cluster size** (T-shirt size) = power per query; **min/max clusters** = concurrency. Queries **queue** when busy, then the warehouse scales out.
> - Bytes **spilled to disk** → bigger size; constant **queued queries** → raise max clusters (about one cluster per 10 concurrent queries for pro/classic).
> - A stopped warehouse **restarts automatically** when a query, dashboard, job or JDBC connection uses it. Permissions: CAN VIEW, CAN MONITOR, CAN USE, CAN MANAGE, IS OWNER.

Notebooks can also attach to a pro or serverless SQL warehouse (SQL cells only).

## Genie Code in the SQL editor and notebooks
tags: dbx.sql-warehouse, dbx.genie
> - **Genie Code** (formerly Databricks Assistant) writes SQL from natural language using **Unity Catalog metadata** (table and column names, comments, popular assets).
> - **Quick Fix** suggests a fix for simple errors (accept and run); **Diagnose error** analyses harder failures; inline **autocomplete** suggests code as you type.
> - Agent mode (default) runs multi-step tasks; always review generated code before running it.
> - Better table and column comments → better generated SQL.

## Joins, set operators, sorting and aggregates
tags: dbx.dbsql, sql
> - `INNER` keeps matches; `LEFT`/`RIGHT` keep all rows of one side with NULLs; `FULL` keeps both; `LEFT SEMI` = left rows **with** a match (no right columns); `LEFT ANTI` = left rows **without** a match; `CROSS` = every combination.
> - Multiple keys: `ON a.k1 = b.k1 AND a.k2 = b.k2` or `USING (k1, k2)`. A missing join condition behaves like a CROSS JOIN.
> - `UNION`, `INTERSECT`, `EXCEPT` remove duplicates by default; `UNION ALL` keeps them and is cheaper. Columns match **by position** and must have compatible types.
> - `ORDER BY` puts **NULLs first for ASC and last for DESC** unless you write `NULLS FIRST/LAST`. Use `WHERE` before grouping, `HAVING` after, `QUALIFY` to filter on window functions.
> - `count(*)` counts rows, `count(col)` skips NULLs; `approx_count_distinct(col)` estimates distinct values with HyperLogLog++ (default 5% relative error) and is much cheaper than `count(DISTINCT col)` on big data.

Summary statistics: `avg`, `min`, `max`, `stddev`, `percentile_approx`/`median`; in notebooks the **data profile** tab gives per-column statistics.

## Cleaning tables with SQL
tags: dbx.dbsql, sql
> - Remove invalid rows: `DELETE FROM t WHERE amount < 0` (needs `MODIFY`), or keep only valid rows in a new table or view.
> - Missing values: `coalesce(col, default)` returns the first non-NULL argument; `nvl` is similar; filter with `IS NULL` / `IS NOT NULL` (never `= NULL`).
> - Bad types: `try_cast('abc' AS INT)` returns **NULL** instead of failing like `CAST`.
> - Duplicates: `SELECT DISTINCT`, or `QUALIFY row_number() OVER (PARTITION BY id ORDER BY ts DESC) = 1` to keep the latest row per key.
> - Fix values in place with `UPDATE t SET col = ... WHERE ...`; Delta history lets you check and roll back changes.

## Managed and external tables, views
tags: dbx.dbsql, dbx.governance
> - **Managed table**: UC stores and manages the files; `DROP` deletes data; predictive optimization applies. **External table**: `CREATE TABLE ... LOCATION 's3://...'` under an **external location**; `DROP` removes only metadata.
> - Build one table from several file formats: `CREATE TABLE t AS SELECT ... FROM read_files('/Volumes/.../csv', format => 'csv') UNION ALL SELECT ... FROM read_files('.../parquet', format => 'parquet') UNION ALL SELECT ... FROM delta_table`.
> - A **view** stores only the query and runs it each time; a **dynamic view** uses `session_user()` or `is_account_group_member()` to filter rows or mask columns per user.
> - A **temporary view** lives only in the session.

## Materialized views and streaming tables
tags: dbx.dbsql, dbx.pipelines
> - **Materialized view** (`CREATE MATERIALIZED VIEW mv AS SELECT ...`): stores precomputed results; refreshed (incrementally when possible) by a serverless pipeline; `SCHEDULE EVERY 1 HOUR`, `SCHEDULE CRON ...` or `TRIGGER ON UPDATE`; `REFRESH MATERIALIZED VIEW mv`. Good for dashboards and aggregates. No time travel.
> - **Streaming table** (`CREATE OR REFRESH STREAMING TABLE st AS SELECT * FROM STREAM read_files(...)`): append-style incremental ingestion; each refresh reads only **new** data.
> - **Standard view**: always computed at query time, no storage, always current but pays the cost on every read.
> - Rule: new files or events arriving → streaming table; aggregates/joins that must stay correct when sources change → materialized view; cheap logic or per-user filtering → view (dynamic view).

## Lakehouse Federation in queries
tags: dbx.dbsql, dbx.sharing
> - A **connection** (host + credentials) and a **foreign catalog** expose an external database (PostgreSQL, MySQL, SQL Server, Snowflake, BigQuery, Redshift ...) as `catalog.schema.table`.
> - You can **join a federated table with a Delta table** in one query; filters are **pushed down** to the source; federated data is **read-only**.
> - Users need `USE CATALOG`, `USE SCHEMA`, `SELECT` on the foreign objects, never the database password.
> - For heavy repeated use, cache the result in a materialized view or ingest it with Lakeflow Connect.

## Delta history and time travel
tags: dbx.dbsql, delta
> - `DESCRIBE HISTORY t` lists every write: version, timestamp, user, operation, operation metrics (rows written, deleted ...).
> - Query old data with `SELECT * FROM t VERSION AS OF 12`, `TIMESTAMP AS OF '2026-11-01'` or `t@v12`.
> - Compare versions: `SELECT ... FROM t EXCEPT SELECT ... FROM t VERSION AS OF 11` shows rows added since v11.
> - `RESTORE TABLE t TO VERSION AS OF 11` rolls back (needs `MODIFY`).
> - Default history (log) retention **30 days**; `VACUUM` removes old files after 7 days by default, which limits how far back time travel works. History is not a backup.

## AI functions in SQL
tags: dbx.dbsql
> - Task functions: `ai_analyze_sentiment`, `ai_classify`, `ai_extract`, `ai_summarize`, `ai_translate`, `ai_mask`, `ai_fix_grammar`, `ai_similarity`, `ai_gen`, `ai_parse_document`; `ai_forecast` for time series.
> - `ai_query(endpoint, prompt)` is the general-purpose function for any supported model.
> - Run from Databricks SQL (serverless or pro warehouses, **not classic**) and notebooks; inference is billed separately from the query compute.
