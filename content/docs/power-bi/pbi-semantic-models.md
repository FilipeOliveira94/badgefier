---
id: pbi-semantic-models
title: Semantic models: storage modes, Direct Lake, relationships and composite models
platform: power-bi
summary: Import, DirectQuery, Dual and Direct Lake; Direct Lake on OneLake vs on SQL; framing and fallback; star schema, relationships, bridge tables, composite models and the large storage format.
verified: 2026-12
---
A semantic model is the layer reports query. Its design decisions are: **how each table stores data** (storage mode), **how tables relate** (star schema, cardinality, filter direction) and **how big it may grow** (storage format, capacity limits).

## Storage modes
tags: pbi.model
> - **Import**: data copied into memory; fastest queries; fresh only after refresh.
> - **DirectQuery**: no copy; each visual sends a query to the source; fresher but slower.
> - **Dual**: answers from cache when it can, else DirectQuery; use for **dimensions** shared by Import and DirectQuery facts.
> - **Direct Lake**: reads Delta tables in OneLake into memory on demand; refresh is a cheap **framing** (metadata only).
> - DirectQuery → Import/Dual is **one-way** in Desktop.

| Mode | Data copy | Refresh cost | Query speed | Typical use |
| --- | --- | --- | --- | --- |
| Import | Full copy in the model | Reload of the data | Fastest | Small/medium data, any source |
| DirectQuery | None | None | Depends on the source | Very large or near-real-time sources outside OneLake |
| Dual | Copy + live | Like Import | Fast where cached | Dimension tables in a mixed model |
| Direct Lake | Columns paged in from Delta on demand | Framing (seconds, metadata only) | Close to Import | Large Delta tables in a lakehouse or warehouse |

- Storage mode is set per table. Desktop offers to set related dimensions to **Dual** when you change a DirectQuery table to Import, which avoids **limited relationships**.
- Dual tables carry DirectQuery restrictions (limited M transformations, restricted DAX in calculated columns).
- Since September 2025, Fabric no longer creates a "default" semantic model for each lakehouse or warehouse; you create semantic models explicitly and pick the tables.

## Direct Lake on OneLake vs Direct Lake on SQL
tags: pbi.directlake, pbi.model
> - **On OneLake**: tables from one or more Fabric items (incl. shortcuts); **no DirectQuery fallback**; can mix with Import tables (web modeling); uses OneLake security.
> - **On SQL** (SQL analytics endpoint): one source item; **falls back to DirectQuery** for SQL views, SQL-endpoint RLS/OLS, or when guardrails are exceeded.
> - Non-materialized SQL views: not supported on OneLake (use a lakehouse materialized view), fallback on SQL.
> - Semantic-model RLS/OLS works with both; a **fixed identity** connection is recommended with RLS.

| Need | Choose |
| --- | --- |
| Tables from several lakehouses/warehouses in one model | Direct Lake on OneLake |
| Combine Direct Lake tables with Import tables | Direct Lake on OneLake |
| Model must keep answering (slower) when a guardrail is exceeded | Direct Lake on SQL with fallback |
| Model must use SQL views or SQL-endpoint row-level security | Direct Lake on SQL (queries fall back) |
| Never silently switch to DirectQuery | On OneLake, or on SQL with **DirectLakeOnly** |

Other facts: Direct Lake works only with cloud connections (no gateway); models live in the same region as the data; calculated columns/tables are limited (calculation groups, what-if and field parameters are allowed on SQL); user-defined hierarchies, hybrid tables, model partitions and user-defined aggregations aren't supported.

## Framing, automatic updates and fallback
tags: pbi.directlake, pbi.perf
> - **Framing** = a Direct Lake refresh: points the model at the latest Delta version; copies no data.
> - **Keep your Direct Lake data up to date** (on by default): reframes automatically when the Delta tables change. Turn off to expose data only after ETL finishes, then refresh yourself.
> - **Direct Lake behavior** (SQL only): **Automatic** (default, fallback allowed), **DirectLakeOnly** (fail instead), **DirectQueryOnly** (always DirectQuery, for testing).
> - Guardrails per SKU (files, row groups, rows per table, model size): on SQL → fallback; on OneLake → refresh fails until tables are optimized.

- **Transcoding**: a column is loaded into memory the first time a query needs it and stays resident until evicted (refresh with changed data, unused for a while, memory pressure). Reframing only evicts segments whose data changed.
- If the working set exceeds the SKU's max memory, columns page in and out, so queries slow down but don't fail.
- Fewer, larger Parquet files and row groups (OPTIMIZE, V-Order) keep tables under guardrails and make transcoding faster.
- Diagnose fallback with `EVALUATE TABLETRAITS()`; DirectLakeFallbackInfo = None means Direct Lake.
- Framing failures show on the **Direct Lake** tab of refresh history. The model owner needs read access to the source tables or framing fails.

Example guardrails: F64 = 5,000 Parquet files and row groups per table, 1.5 billion rows per table, 25 GB max memory; F2–F8 = 1,000 files, 300 million rows.

## Star schema and relationships
tags: pbi.model, modeling
> - Facts on the **many** side, dimensions on the **one** side; the one side must be unique or refresh fails.
> - **Single** filter direction by default; **Both** only when needed (ambiguity, slower).
> - One **active** path between two tables; inactive ones are used with **USERELATIONSHIP**.
> - Many-to-many between dimensions: **bridge table** with two one-to-many relationships and one bi-directional filter.
> - Role-playing dates: separate date tables per role are clearest; inactive relationships work when roles aren't used together.

- **Denormalize** snowflaked dimensions (Product → Subcategory → Category) into one model table: fewer joins, simpler field list, multi-level hierarchies.
- **Regular** relationships (one-to-many within a source group) add a blank row for unmatched keys. **Limited** relationships (many-to-many, cross source group) use inner-join semantics, drop unmatched rows and block RELATED.
- Higher-grain facts (monthly targets): relate on the first date of the period, or use a single-direction many-to-many to the dimension, and blank the measure below the grain.
- **Assume referential integrity** (DirectQuery, same source) makes queries use INNER JOIN; only safe when every fact key exists.
- Mark a dedicated **date table** and disable **Auto date/time** to save memory.
- Degenerate dimensions (order number) can stay in the fact table; junk dimensions combine small flags.

## Composite models
tags: pbi.model
> - A model is **composite** when tables use different storage modes or different DirectQuery sources.
> - **DirectQuery to a Power BI semantic model**: live connection → **Make changes to this model** adds a local model for extra tables and measures.
> - Relationships across source groups are **limited**; Dual dimensions avoid this when sources match.
> - Owner needs **Build** on the source models; chains are limited to three models.

- Supported mixes: Import + DirectQuery (Desktop and service); several DirectQuery sources; Import + Direct Lake (web modeling); DirectQuery + Direct Lake (XMLA tools).
- Values from one source may be sent in queries to another source (security consideration).
- OLS of a remote model is applied at the source; RLS can't be defined on remote tables.
- **User-defined aggregations**: an Import aggregation table answers summary queries; the DirectQuery detail table answers the rest; dimensions set to Dual.

## Large semantic model storage format
tags: pbi.model, pbi.perf
> - Lets Import models grow **beyond 10 GB** in the service (up to the capacity limit); Desktop upload stays at 10 GB.
> - Set per model (**Large semantic model storage format**) or as the workspace default storage format.
> - Recommended for any model written through the **XMLA endpoint** (faster writes).
> - Brings **on-demand load**: only needed pages load after eviction.

- Needs Fabric F, Premium P, Embedded A, PPU or Reserved Capacity for Pro workspaces; the region must support Premium Files.
- After enabling, run a refresh so historical data loads into the new format.
- Push semantic models don't support it.
