---
id: azure-sqladmin-monitoring
title: Monitoring Azure SQL resources and queries
platform: azure
summary: Performance baselines and metric sources, resource DMVs, database watcher and its retirement, Extended Events, Intelligent Insights, Query Store configuration, waits, blocking, index suggestions and execution plans for Azure SQL.
verified: 2026-12
---
Monitoring questions ask where a number comes from (metrics, DMVs, Query Store, Extended Events) and what it means. Execution plans, blocking and deadlocks are also covered in [Optimizing SQL database performance](#doc-sql-ai-performance).

## Baselines and metric sources
tags: azure.sqladmin-monitor
> - A **baseline** records normal CPU, data I/O, log write, memory, workers and waits over a representative period, so you can tell when something is abnormal.
> - **Azure Monitor metrics** (cpu_percent, log_write_percent, DTU or vCore percentage, deadlocks, storage) are collected automatically; **diagnostic settings** send resource logs to Log Analytics, Storage or Event Hubs.
> - `sys.dm_db_resource_stats`: one row every **15 seconds** for about **one hour** (run in the user database).
> - `sys.resource_stats` in `master`: **5-minute** rows kept about **14 days**; pools use `sys.dm_elastic_pool_resource_stats` and `sys.elastic_pool_resource_stats`.

Interpreting: CPU above 80% for long periods means scale up or tune the top CPU queries; `avg_log_write_percent` near 100% means the tier's log rate limit is the bottleneck; workers near the limit cause new requests to fail. On SQL Server VMs also use Windows performance counters (for example `Memory\Available Bytes`, disk latency).

Permissions: `VIEW DATABASE STATE` for database DMVs; `VIEW SERVER PERFORMANCE STATE` or the `##MS_ServerStateReader##` role for server-level DMVs in SQL Database.

## Database watcher
tags: azure.sqladmin-monitor
> - Remote collection (nothing to install on the targets) of detailed monitoring data from SQL Database, elastic pools and Managed Instance into **Azure Data Explorer** or **Real-Time Analytics in Fabric**, with dashboards built on workbooks.
> - Connects with the watcher's **managed identity** (Entra) and limited server roles; SQL authentication needs Key Vault.
> - It stayed in **preview** and is being **retired on 30 April 2027**: since 9 November 2026 you can't create or edit watchers.
> - The successor is **Database Hub in Microsoft Fabric**.

## Extended Events
tags: azure.sqladmin-monitor
> - Lightweight tracing (successor to SQL Trace and Profiler): **sessions** collect **events** with **actions** into **targets**.
> - In SQL Database sessions are **database-scoped** (`CREATE EVENT SESSION ... ON DATABASE`); Managed Instance and SQL Server use `ON SERVER`.
> - The **event_file** target writes to **Azure Blob Storage** in Azure SQL, authorised with a managed identity (Storage Blob Data Contributor) or a SAS credential; **ring_buffer** keeps events in memory.
> - Use it for deadlock graphs, long-running statements, errors and waits for one query.

```sql
CREATE EVENT SESSION slow_q ON DATABASE
ADD EVENT sqlserver.sql_statement_completed (WHERE duration > 5000000)
ADD TARGET package0.ring_buffer;
ALTER EVENT SESSION slow_q ON DATABASE STATE = START;
```

SQL Database limits sessions to 128 MB of memory per database and 100 started sessions. The storage account must be Hot tier without hierarchical namespace.

## Intelligent Insights
tags: azure.sqladmin-query, azure.sqladmin-monitor
> - Uses AI to watch query duration, timeouts, waits and errors against a learned baseline and writes a root-cause analysis to the **SQLInsights** resource log.
> - Detects patterns such as reaching resource or pool limits, workload increase, memory pressure, excessive locking and plan regressions (15 patterns).
> - Enable the **SQLInsights** category in **diagnostic settings** and send it to Log Analytics, Event Hubs or Storage.
> - Works on SQL Database and Managed Instance; still labelled preview and not offered in a few regions.

## Query Store configuration
tags: azure.sqladmin-query
> - On by default in SQL Database, Managed Instance and new SQL Server 2022 and later databases (`READ_WRITE`).
> - `QUERY_CAPTURE_MODE = AUTO` skips trivial queries; `ALL` captures everything; `CUSTOM` sets thresholds.
> - When it reaches `MAX_STORAGE_SIZE_MB` it switches to **READ_ONLY** silently (`readonly_reason` 65536): raise the size, clear old data, or rely on `SIZE_BASED_CLEANUP_MODE = AUTO` and `STALE_QUERY_THRESHOLD_DAYS`.
> - Check `actual_state_desc` against `desired_state_desc` in `sys.database_query_store_options`.

```sql
ALTER DATABASE CURRENT SET QUERY_STORE = ON
  (OPERATION_MODE = READ_WRITE, QUERY_CAPTURE_MODE = AUTO,
   MAX_STORAGE_SIZE_MB = 2048, WAIT_STATS_CAPTURE_MODE = ON);
```

Reports: **Regressed queries**, **Top resource consuming queries**, **Query wait statistics**, **Queries with forced plans**, **Tracked queries**. Query Store for readable secondaries (SQL Database and SQL Server 2025) sends replica data to the primary's store. Can't be enabled on `master` or `tempdb`.

## Waits, blocking and DMVs
tags: azure.sqladmin-query
> - `sys.dm_exec_requests` shows running requests, `wait_type` and `blocking_session_id`; follow the chain to the **head blocker** (often an open transaction from a sleeping session).
> - Wait families: `PAGEIOLATCH_*` data file reads, `WRITELOG` log writes, `PAGELATCH_*` on `2:x:y` resources tempdb contention, `LCK_M_*` blocking, `RESOURCE_SEMAPHORE` memory grants, `CXPACKET`/`CXCONSUMER` parallelism.
> - `sys.dm_exec_query_stats` aggregates cached plans (lost when evicted or on failover); Query Store keeps history.
> - Kill a runaway head blocker with `KILL <session_id>` only after checking what it rolls back.

## Index and query changes
tags: azure.sqladmin-query
> - **Missing index** DMVs (`sys.dm_db_missing_index_details`, `_group_stats`) and plan warnings suggest indexes; review before creating (overlap, write cost).
> - `sys.dm_db_index_usage_stats` shows unused indexes (many updates, no seeks or scans) that only slow writes.
> - Query rewrites: make predicates **SARGable** (no functions on the column, matching data types to avoid **implicit conversions**), avoid `SELECT *`, replace row-by-row cursors with set-based statements.
> - **Key lookups** in a hot query: add the looked-up columns as `INCLUDE` columns.

Read the **actual** plan to compare estimated and actual rows; a large gap points to stale statistics or parameter sensitivity. Use Query Store to compare plans over time and force a good one.
