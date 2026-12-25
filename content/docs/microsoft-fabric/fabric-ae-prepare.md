---
id: fabric-ae-prepare
title: Preparing and querying data for analytics in Fabric
platform: microsoft-fabric
summary: Connections, OneLake catalog and Real-Time hub, OneLake integration for eventhouses and semantic models, views/functions/procedures, Power Query transformations, the visual query editor and SQL/KQL query patterns.
verified: 2026-12
---
The analytics engineer's prep loop: **find** the data, **connect or shortcut** to it, **shape** it into a star schema (T-SQL, Spark or Power Query), then **query** it with SQL, KQL or DAX.

## Connections and discovery
tags: fabric.discover, fabric.ingestion
> - **Manage connections and gateways**: shared connections with roles **User**, **User with resharing**, **Owner**.
> - On-premises sources need an **on-premises data gateway**; sources in a private Azure network can use a **VNet data gateway**.
> - **OneLake catalog** (Explore, Govern, Secure tabs): find items by domain, type, **Endorsed items**, tags; details show lineage and permissions.
> - **Real-Time hub**: tenant-wide list of data streams, KQL tables, Microsoft sources, Fabric and Azure events; connect sources and set alerts.

- Share connections only with trusted users: anyone with access uses the stored credentials.
- Explore lists only items you can access; endorsed items show certified before promoted.
- Real-Time hub is provisioned automatically for every tenant; from a stream you can open the eventstream, add a KQL destination or create an alert.

## OneLake integration for eventhouses and semantic models
tags: fabric.discover, fabric.ingestion
> - **Eventhouse OneLake availability** (database or table): writes a Delta copy of KQL data that lakehouses, warehouses, notebooks and **Direct Lake** can read.
> - Choose **Apply to existing tables** to backfill. New rows arrive in **near real time**; a table enabled earlier may still use delayed batching until you turn availability **off and on again**.
> - While on: no table rename, no column type change, no RLS, no delete/purge.
> - **Semantic model OneLake integration** (Import models, F/P capacity): each refresh writes the imported tables as Delta under `.SemanticModel`; consume with a **shortcut**.

- Semantic model export happens only during refresh; measures, DirectQuery, hybrid and calculation-group tables aren't exported.
- When the model has RLS/OLS roles, only users with write access can read the exported data.
- Eventhouse retention also applies to the OneLake copy; turning availability off soft-deletes it.

## Choosing where analytics data lives
tags: fabric.ingestion, fabric.warehouse
> - **Warehouse**: T-SQL team, full DML, **multi-table transactions**.
> - **Lakehouse**: Spark team, any file type; T-SQL readers use the read-only SQL analytics endpoint.
> - **Eventhouse**: streaming/time-series events, KQL, billions of rows.
> - **SQL database**: OLTP app workloads; analytics via its SQL analytics endpoint.
> - **Shortcut / mirroring**: reach data without copying (shortcut) or replicate operational databases in near real time (mirroring).

## Views, functions and stored procedures
tags: fabric.warehouse, sql, fabric.ae-transform
> - Warehouse: tables, views, inline table-valued functions, stored procedures, CTAS, MERGE, temp tables, IDENTITY.
> - **SQL analytics endpoint**: views, functions and procedures over Delta tables, but **no** table DDL or INSERT/UPDATE/DELETE.
> - Not supported: triggers, materialized views, recursive CTEs.
> - Cross-item queries with three-part names: `SELECT ... FROM LH_Sales.dbo.Orders` in the same workspace.

| Need | Object |
| --- | --- |
| Reusable, always-current query logic for reports | View |
| Parameterized row set (e.g. by region) usable in FROM | Inline table-valued function |
| Multi-step load with parameters, run from a pipeline | Stored procedure |
| Materialize a query result as a new table | `CREATE TABLE ... AS SELECT` |

## Transforming data for a star schema
tags: fabric.ae-transform, modeling, sql
> - **Denormalize** lookup chains (Product–Subcategory–Category) into one dimension.
> - **Dedupe** with ROW_NUMBER() over the business key (SQL) or Remove duplicates (Power Query).
> - Handle **nulls**: COALESCE/ISNULL in SQL, Replace values or Fill down in Power Query, an "Unknown" member for missing dimension keys.
> - **Aggregate** to the grain reports need (GROUP BY, Group by).
> - **Convert types** early (CAST/TRY_CAST, Change type) so joins and relationships match.

- Joins: INNER (matches only), LEFT (keep all facts), FULL (both sides), anti joins (rows with no match, e.g. orphan keys).
- Enrich with derived columns (fiscal year, margin, age band) in the source query or a view rather than DAX calculated columns.
- Filter early to reduce rows moved downstream.

## Power Query in Dataflow Gen2
tags: fabric.dataflows, fabric.ae-transform
> - Low-code transformations with 100+ connectors; output to **lakehouse, warehouse, KQL database, SQL database** and more.
> - **Merge queries** = join (left outer, right outer, full outer, inner, left anti, right anti; fuzzy matching on text).
> - **Append queries** = union rows. **Group by** = aggregate. **Unpivot** = columns to rows.
> - **Column quality/distribution/profile** show valid, error, empty, distinct and unique counts; profiling uses the **top 1,000 rows** unless switched to the entire data set.

- Remove duplicates keeps the first row per selected key columns; Fill down copies the value above into nulls; Replace values swaps nulls or text.
- Column from examples and Conditional column add derived columns without M code.
- Query folding pushes steps to the source; keep foldable steps first.
- New Dataflow Gen2 items support Git integration and deployment pipelines.

## Visual query editor
tags: fabric.ae-query
> - No-code queries in a warehouse, SQL analytics endpoint or mirrored database, using the **Power Query diagram**.
> - Drag tables, **Merge queries** to join, filter, group; **View query** shows the generated T-SQL.
> - **Save as view** or **Save as table** (CTAS); download results to Excel or visualize them.
> - Read-only: SELECT only, and only steps that fold to SQL.

Tables from several warehouses can be merged on one canvas (cross-warehouse query).

## SQL and KQL query patterns
tags: fabric.ae-query, sql, fabric.kql
> - SQL: `WHERE` filters rows before grouping, `HAVING` filters groups, `TOP`/`ORDER BY` for top N, window functions (`ROW_NUMBER`, `RANK`, `SUM() OVER`) for ranking and running totals.
> - KQL: `where` → `summarize ... by` → `top`/`sort`; `bin(Timestamp, 1h)` for time buckets; `dcount()` distinct counts; `arg_max()` latest row per key.
> - KQL querysets save and share KQL (and some SQL) queries against eventhouses.
> - DAX queries: `EVALUATE SUMMARIZECOLUMNS(...)` (see the DAX doc).

```
SELECT TOP 5 c.Region, SUM(s.Amount) AS Sales
FROM dbo.FactSales s JOIN dbo.DimCustomer c ON s.CustomerKey = c.CustomerKey
WHERE s.OrderDate >= '2026-01-01'
GROUP BY c.Region
HAVING SUM(s.Amount) > 10000
ORDER BY Sales DESC;
```

```
Sales
| where OrderDate >= ago(30d)
| summarize Total = sum(Amount), Orders = count() by Region
| top 5 by Total desc
```
