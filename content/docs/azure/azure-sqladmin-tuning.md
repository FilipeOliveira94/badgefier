---
id: azure-sqladmin-tuning
title: Configuring Azure SQL for performance
platform: azure
summary: Index and statistics maintenance, DBCC CHECKDB, automatic tuning, server settings, Resource Governor, database scoped configuration, scaling compute and storage, and intelligent query processing.
verified: 2026-12
---
Configuration questions ask which maintenance task, setting or feature fixes a symptom with the least effort, and which of them exist on each platform.

## Index maintenance
tags: azure.sqladmin-tune
> - Don't decide by fixed fragmentation thresholds alone: measure the benefit; low **page density** often costs more than fragmentation.
> - **REORGANIZE**: always online, light, compacts leaf pages; doesn't update statistics.
> - **REBUILD**: recreates the index (fill factor, all levels) and updates its statistics as if with **FULLSCAN**; `ONLINE = ON` keeps the table available; `RESUMABLE = ON` lets you pause and resume.
> - Columnstore: `REORGANIZE` compresses closed rowgroups and removes deleted rows; `COMPRESS_ALL_ROW_GROUPS = ON` forces open ones.

Check with `sys.dm_db_index_physical_stats` (`avg_fragmentation_in_percent`, `avg_page_space_used_in_percent`, `page_count`). Schedule maintenance with SQL Agent (VMs and Managed Instance) or elastic jobs (SQL Database).

## Statistics maintenance
tags: azure.sqladmin-tune
> - Keep `AUTO_CREATE_STATISTICS` and `AUTO_UPDATE_STATISTICS` on; from compatibility level 130 the update threshold is dynamic (about √(1000 × rows) for large tables).
> - `AUTO_UPDATE_STATISTICS_ASYNC` lets queries compile with old statistics instead of waiting.
> - Manually update after big loads or ascending keys: `UPDATE STATISTICS dbo.T WITH FULLSCAN` or `sp_updatestats`; `PERSIST_SAMPLE_PERCENT` keeps a sample rate.
> - `sys.dm_db_stats_properties` shows `last_updated` and `modification_counter`.

**Incremental statistics** (`INCREMENTAL = ON`) refresh only changed partitions; **filtered statistics** cover a subset of rows. Histograms have at most 200 steps on the first key column.

## Database integrity checks
tags: azure.sqladmin-tune
> - `DBCC CHECKDB` runs CHECKALLOC, CHECKTABLE on every table and CHECKCATALOG using an internal **database snapshot**.
> - `WITH PHYSICAL_ONLY` is a low-overhead check for frequent production runs; schedule a full check less often or on a restored copy.
> - Corruption: **restore from a good backup**; `REPAIR_ALLOW_DATA_LOSS` (single-user mode) is a last resort.
> - Hyperscale doesn't support `DBCC CHECKDB`; use `DBCC CHECKTABLE ... WITH TABLOCK` per table.

On SQL Server VMs integrity checks are your job: schedule them with SQL Agent and keep backups long enough to restore from before the corruption began.

## Automatic tuning
tags: azure.sqladmin-tune
> - Options: **FORCE_LAST_GOOD_PLAN**, **CREATE_INDEX**, **DROP_INDEX**; Managed Instance and SQL Server support only FORCE_LAST_GOOD_PLAN.
> - Azure defaults: FORCE_LAST_GOOD_PLAN **on**, CREATE_INDEX and DROP_INDEX **off**; set at the server and let databases **INHERIT** (recommended).
> - Applied changes are **validated** (30 minutes to 72 hours) and reverted automatically if performance doesn't improve.
> - Recommendations you apply yourself with T-SQL aren't validated or reverted.

```sql
ALTER DATABASE CURRENT SET AUTOMATIC_TUNING (FORCE_LAST_GOOD_PLAN = ON, CREATE_INDEX = ON);
```

History is kept 21 days; send the **AutomaticTuning** diagnostic log to Log Analytics for longer. `sys.database_automatic_tuning_options` shows the desired and actual state.

## Server settings and Resource Governor
tags: azure.sqladmin-tune
> - On SQL Server VMs set `max server memory` to leave room for the OS, **MAXDOP** (about 8 or the cores per NUMA node), **cost threshold for parallelism**, **optimize for ad hoc workloads**, backup compression, instant file initialization and lock pages in memory.
> - **Resource Governor** (SQL Server and Managed Instance) uses a **classifier function** to put sessions into **workload groups** inside **resource pools** that cap CPU, memory, I/O, DOP and memory grants.
> - Azure SQL Database governs resources itself: you can't create pools or workload groups.
> - SQL Server 2025 adds Resource Governor limits on **tempdb** space and makes it available in Standard edition.

```sql
CREATE RESOURCE POOL ReportPool WITH (MAX_CPU_PERCENT = 30);
CREATE WORKLOAD GROUP Reports USING ReportPool;
-- classifier function returns N'Reports' for the reporting login
ALTER RESOURCE GOVERNOR WITH (CLASSIFIER_FUNCTION = dbo.fn_classify);
ALTER RESOURCE GOVERNOR RECONFIGURE;
```

Configure Resource Governor on every replica of an availability group; it doesn't propagate.

## Database scoped configuration
tags: azure.sqladmin-tune
> - `ALTER DATABASE SCOPED CONFIGURATION` sets per-database options: `MAXDOP`, `LEGACY_CARDINALITY_ESTIMATION`, `PARAMETER_SNIFFING`, `PARAMETER_SENSITIVE_PLAN_OPTIMIZATION`, `OPTIMIZE_FOR_AD_HOC_WORKLOADS`, `CLEAR PROCEDURE_CACHE`.
> - It's the way to tune these in SQL Database, where server options aren't available.
> - Some options can be set separately `FOR SECONDARY` replicas.
> - Prefer it over a server-wide change when only one database needs the behaviour.

```sql
ALTER DATABASE SCOPED CONFIGURATION SET MAXDOP = 4;
ALTER DATABASE SCOPED CONFIGURATION SET LEGACY_CARDINALITY_ESTIMATION = ON;
```

## Scaling compute and storage
tags: azure.sqladmin-tune, azure.sqladmin-scale
> - Change tier or size in the portal, PowerShell (`Set-AzSqlDatabase`), CLI (`az sql db update`) or T-SQL (`ALTER DATABASE ... MODIFY (SERVICE_OBJECTIVE = 'GP_Gen5_8')`).
> - Scaling is online; at the end open connections drop and uncommitted transactions roll back, so apps need **retry logic**.
> - **Serverless** scales automatically between min and max vCores; **read scale-out** (`ApplicationIntent=ReadOnly`) moves reports to a replica.
> - In-Memory OLTP databases can't move to General Purpose; Managed Instance scaling can take longer, so avoid it during long transactions.

Storage: raise max data size (General Purpose and Business Critical up to 4 TB, Hyperscale grows automatically). On VMs add or resize disks and stripe them; Premium SSD v2 lets you change IOPS and throughput separately.

## Intelligent query processing
tags: azure.sqladmin-tune
> - IQP features turn on with the **compatibility level**; no code change needed.
> - 140: batch mode **adaptive joins**, batch mode **memory grant feedback**, **interleaved execution**.
> - 150: **batch mode on rowstore**, row mode memory grant feedback, **table variable deferred compilation**, **scalar UDF inlining**.
> - 160: **parameter sensitive plan optimization**, **DOP feedback** and **CE feedback** (need Query Store); 170 (SQL Server 2025): **optional parameter plan optimization**.

Approximate functions such as `APPROX_COUNT_DISTINCT` trade a little accuracy for much less memory on big counts. Raise the compatibility level after capturing a Query Store baseline so regressions can be fixed by forcing the old plan.
