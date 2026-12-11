---
id: sql-ai-objects
title: Database objects in SQL Server 2025, Azure SQL and SQL database in Fabric
platform: azure
summary: Tables, data types and indexes (rowstore and columnstore), specialized tables (temporal, ledger, graph, memory-optimized, external), the json type and JSON indexes, constraints, sequences and partitioning.
verified: 2026-12
---
DP-800 targets the SQL Database Engine as it runs in **SQL Server 2025**, **Azure SQL Database**, **Azure SQL Managed Instance** and **SQL database in Fabric**. The same T-SQL works on all of them, with a few platform gaps (preview features in SQL Server 2025, update policy on Managed Instance).

## Tables, data types and indexes
tags: azure.sql-ai-objects, sql
> - Choose the **smallest type that fits**: `int` vs `bigint`, `date` vs `datetime2`, `nvarchar(n)` only when Unicode is needed; `(max)` types are stored off-row when large.
> - **Clustered index** = the table's row order (one per table); **nonclustered** indexes are extra B-trees with pointers; add **included columns** to cover a query.
> - **Filtered index**: a nonclustered index with a `WHERE` clause, small and cheap for a selective subset (for example only open orders).
> - **Clustered columnstore**: column-wise, compressed storage for large scans and aggregations; a **nonclustered columnstore** on an OLTP table enables real-time analytics on the same rows.

| Need | Choose |
| --- | --- |
| Point lookups and range seeks | Rowstore clustered or nonclustered B-tree index |
| Large aggregations over millions of rows | Clustered columnstore index |
| Analytics on a busy OLTP table | Nonclustered columnstore index |
| Index only the rows a query targets | Filtered index |

A `vector` column can't be a B-tree or columnstore key; it uses a **vector index** instead. A `json` column can't be an index key either; it uses a **JSON index**.

## Specialized tables
tags: azure.sql-ai-objects
> - **System-versioned temporal table**: `PERIOD FOR SYSTEM_TIME` plus a history table; query the past with `FOR SYSTEM_TIME AS OF`, `BETWEEN` or `ALL`. Use for auditing and point-in-time analysis.
> - **Ledger table**: tamper evidence through cryptographic hashes and database digests. **Updatable** ledger tables keep a history; **append-only** ledger tables allow only inserts.
> - **Graph tables**: `AS NODE` and `AS EDGE` tables queried with `MATCH`; fit many-to-many, hierarchy and network questions.
> - **Memory-optimized table**: in-memory OLTP for hot, latch-heavy workloads (session state, ingestion buffers); `DURABILITY = SCHEMA_ONLY` skips data persistence.
> - **External table**: metadata over data that lives elsewhere (files or another database) through an external data source.

Ledger and temporal both keep history, but only ledger proves the data was not changed outside the application. A ledger table can't be converted back to a normal table.

## JSON columns and JSON indexes
tags: azure.sql-ai-objects, sql
> - The native **json** type stores documents in a parsed **binary** format: faster reads, in-place updates and better compression than `nvarchar(max)`.
> - It accepts only a JSON **object or array** at the top level; duplicate keys keep the first value.
> - **CREATE JSON INDEX** indexes the whole document (`$`) or chosen paths with `FOR ('$.a', '$.b')`; the table needs a **clustered primary key**; one JSON index per json column.
> - The index serves `JSON_VALUE` equality and range filters, `JSON_PATH_EXISTS` and `JSON_CONTAINS`; `OPTIMIZE_FOR_ARRAY_SEARCH = ON` helps searches inside arrays.

Update a single property of a json column with the `modify` method (`SET doc.modify('$.status', 'shipped')`) instead of rewriting the whole document. On older code paths, a computed column over `JSON_VALUE` plus a normal index is the classic way to index one property.

## Constraints
tags: azure.sql-ai-objects, sql
> - **PRIMARY KEY**: unique and not null, one per table, clustered by default. **UNIQUE**: allows one NULL, many per table.
> - **FOREIGN KEY**: references a primary or unique key; `ON DELETE CASCADE` or `SET NULL` define what happens to child rows.
> - **CHECK**: a Boolean rule per row (for example `Quantity > 0`, or `REGEXP_LIKE` on an email column); **DEFAULT** supplies a value when none is given.
> - Constraints are enforced by the engine for every client; prefer them to triggers for simple rules.

`vector` columns allow only `NULL` or `NOT NULL`: no key, `CHECK` or `DEFAULT` constraints.

## Sequences
tags: azure.sql-ai-objects
> - A **SEQUENCE** is a schema object that hands out numbers independently of any table: `NEXT VALUE FOR dbo.OrderNumbers`.
> - Use it when several tables share one number series, when you need the number **before** the insert, or when you need `CYCLE`, `INCREMENT BY` or `CACHE` control.
> - **IDENTITY** is a column property tied to one table; get the last value with `SCOPE_IDENTITY()`.
> - Gaps happen with both (rollbacks, caching); neither guarantees a gapless series.

## Partitioning
tags: azure.sql-ai-objects
> - A **partition function** maps a column value to partitions (`RANGE LEFT` or `RANGE RIGHT` boundaries); a **partition scheme** maps partitions to filegroups (Azure SQL Database uses `PRIMARY` only).
> - Benefits: **partition elimination** in queries, and fast data loading or archiving with `ALTER TABLE ... SWITCH` and `TRUNCATE TABLE ... WITH (PARTITIONS (n))`.
> - **Aligned** indexes use the same scheme as the table, which is required for `SWITCH`.
> - Partitioning is a manageability feature first; it doesn't speed up queries that can't eliminate partitions.
