---
id: fabric-warehouse
title: Fabric Data Warehouse T-SQL
platform: microsoft-fabric
summary: Supported types and statements, common errors and performance habits.
verified: 2026-12
---
Fabric Data Warehouse is T-SQL over Delta/Parquet with no user-created indexes. Error questions usually test unsupported types, constraints, or DML in the wrong place.

## Unsupported types and constraints
tags: fabric.warehouse, fabric.troubleshooting
> - No `NVARCHAR`/`NCHAR` → `VARCHAR`/`CHAR`. No `DATETIME` → `DATETIME2(0–6)`.
> - No `MONEY`, `TINYINT`, `XML`, `TEXT`.
> - Primary keys must be `NONCLUSTERED NOT ENFORCED`; no indexes.

| Unsupported | Use instead |
| --- | --- |
| `NVARCHAR`, `NCHAR` | `VARCHAR`, `CHAR` (UTF-8 collation stores Unicode) |
| `DATETIME`, `SMALLDATETIME`, `DATETIMEOFFSET` | `DATETIME2(0–6)`, `DATE`, `TIME` |
| `MONEY`, `SMALLMONEY` | `DECIMAL(p,s)` |
| `TINYINT` | `SMALLINT` |
| `TEXT`, `NTEXT`, `IMAGE`, `XML`, `GEOGRAPHY` | `VARCHAR`, `VARBINARY` |
| `PRIMARY KEY CLUSTERED`, enforced constraints | `PRIMARY KEY NONCLUSTERED NOT ENFORCED` |
| Indexes | None; statistics are automatic |

## Supported statements and features
tags: fabric.warehouse, sql
> - CTAS, `INSERT…SELECT`, `UPDATE`, `DELETE`, `MERGE`, `TRUNCATE`, `COPY INTO`, temp tables.
> - `CREATE TABLE … AS CLONE OF` = zero-copy clone. Time travel with `OPTION (FOR TIMESTAMP AS OF …)`.
> - Cross-database three-part names, same workspace only.

- `CREATE TABLE AS SELECT` (CTAS), `INSERT ... SELECT`, `UPDATE`, `DELETE`, `MERGE`, `TRUNCATE`, `COPY INTO`, `#temp` tables, stored procedures, views, functions.
- `CREATE TABLE t2 AS CLONE OF t1` creates a zero-copy, point-in-time clone.
- `OPTION (FOR TIMESTAMP AS OF '2026-12-01T10:00:00')` queries a past state.
- `ROW_NUMBER() OVER (PARTITION BY k ORDER BY d DESC)` for latest per key; `SUM(x) OVER (... ROWS UNBOUNDED PRECEDING)` for running totals; `GROUPING SETS` / `ROLLUP` / `CUBE` for subtotals.
- `NULLIF(q, 0)` avoids divide-by-zero; `ISNULL` / `COALESCE` replace NULLs.

## Common errors
tags: fabric.warehouse, fabric.troubleshooting
> - DML on the lakehouse SQL endpoint fails: it's **read-only**.
> - Snapshot isolation update conflict: concurrent writers on one table → retry/serialize.
> - "Invalid object name" across workspaces → shortcut.
> - Bad estimates after big loads → **UPDATE STATISTICS**.

| Symptom | Cause / fix |
| --- | --- |
| `UPDATE`/`INSERT` fails on a lakehouse | SQL analytics endpoint is read-only; use Spark or a warehouse |
| Snapshot isolation update conflict | Two transactions wrote the same table; retry or serialize writers |
| "Invalid object name" for another warehouse | Different workspace; bring it in with a shortcut |
| New Spark table not visible in SQL endpoint | Metadata sync lag; refresh the endpoint metadata |
| Slow after big load, bad estimates | `UPDATE STATISTICS` / `CREATE STATISTICS` |
| Slow trickle inserts | Batch into bulk loads |

## Performance habits
tags: fabric.warehouse, fabric.optimization
> - Narrowest data types, set-based bulk loads, current statistics, result set caching for repeated queries.

Singleton inserts create many small files and overhead; stage data and load it in bulk with `COPY INTO` or `INSERT ... SELECT`.
