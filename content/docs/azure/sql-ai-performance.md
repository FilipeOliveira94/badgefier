---
id: sql-ai-performance
title: Optimizing SQL database performance and concurrency
platform: azure
summary: Database configuration choices, isolation levels and concurrency control, execution plans, DMVs, Query Store and Query Performance Insight, and resolving blocking and deadlocks.
verified: 2026-12
---
Performance questions describe a symptom (slow query, blocked sessions, plan regression) and ask which tool shows the cause or which setting fixes it.

## Database configuration
tags: azure.sql-ai-perf
> - **Compatibility level** controls T-SQL features and optimizer behaviour: level **170** is needed for `REGEXP_LIKE` and the newest functions; raise it after testing with Query Store.
> - Database scoped configurations: `MAXDOP`, `LEGACY_CARDINALITY_ESTIMATION`, `PARAMETER_SENSITIVE_PLAN_OPTIMIZATION`, and `PREVIEW_FEATURES` (SQL Server 2025 previews such as vector indexes).
> - Azure SQL Database: **serverless** auto-scales and pauses idle compute; **Hyperscale** for large databases and fast scale; **read scale-out** sends `ApplicationIntent=ReadOnly` connections to a replica.
> - **Automatic tuning** (`FORCE_LAST_GOOD_PLAN`, `CREATE_INDEX`, `DROP_INDEX`) acts on Query Store data.

## Isolation levels and concurrency
tags: azure.sql-ai-perf
> - **READ COMMITTED** (default) with **RCSI** (on by default in Azure SQL Database) reads the last committed version: readers don't block writers and writers don't block readers.
> - **SNAPSHOT** isolation gives a transaction-wide consistent view and raises **update conflicts** (error 3960) instead of blocking.
> - **REPEATABLE READ** keeps shared locks on read rows; **SERIALIZABLE** also locks ranges, preventing phantoms; both increase blocking.
> - **READ UNCOMMITTED** / `NOLOCK` allows dirty reads and missing or double-counted rows; avoid it for correctness.

**Optimized locking** (TID locking plus lock after qualification) is on in Azure SQL Database and SQL database in Fabric; it needs accelerated database recovery and works best with RCSI. It holds far fewer row locks and avoids lock escalation. For optimistic concurrency in apps, compare a **rowversion** column in the `WHERE` of the update.

## Execution plans and DMVs
tags: azure.sql-ai-perf
> - **Estimated plan** shows the optimizer's choice without running; **actual plan** adds row counts, so big **estimated vs actual** gaps point to stale statistics or parameter sniffing.
> - Red flags: **scan** where a seek is expected, **key lookup** in a loop (add included columns), **implicit conversion** warnings, spills to tempdb, missing index hints.
> - DMVs: `sys.dm_exec_requests` (running now, `blocking_session_id`, wait type), `sys.dm_exec_query_stats` (cached plan stats), `sys.dm_tran_locks`, `sys.dm_os_waiting_tasks`, `sys.dm_db_missing_index_details`.
> - DMV data is in memory: it resets on restart or failover and covers only cached plans.

## Query Store and Query Performance Insight
tags: azure.sql-ai-perf
> - **Query Store** persists query texts, plans, runtime and wait statistics in the database; on by default in Azure SQL Database.
> - Views: **Regressed queries**, **Top resource consuming queries**, **Queries with forced plans**, **Query wait statistics**.
> - Fix a plan regression by **forcing the last good plan** (`sp_query_store_force_plan`) or adding a **Query Store hint** (`sp_query_store_set_hints`) without changing app code; `ABORT_QUERY_EXECUTION` blocks a known bad query.
> - **Query Performance Insight** (Azure portal) shows top queries by CPU, duration and execution count; it **requires Query Store**.

## Blocking and deadlocks
tags: azure.sql-ai-perf
> - **Blocking**: a session waits on a lock held by another; find the **head blocker** with `sys.dm_exec_requests.blocking_session_id` and fix long transactions, missing indexes or chatty apps.
> - **Deadlock**: two sessions each hold what the other needs; the engine kills the cheaper one as **victim** (error **1205**), which should retry.
> - Capture deadlock graphs with Extended Events (`xml_deadlock_report`; in Azure SQL Database a deadlock event session or the Azure portal).
> - Prevent: access tables in the **same order**, keep transactions **short**, add indexes so updates touch fewer rows, use RCSI so readers don't take shared locks.

`SET LOCK_TIMEOUT` limits how long a statement waits; `READPAST` skips locked rows for queue tables; `UPDLOCK` on a read that precedes an update prevents conversion deadlocks.
