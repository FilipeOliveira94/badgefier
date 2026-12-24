---
id: fabric-ingestion
title: Getting data into Fabric
platform: microsoft-fabric
summary: Mirroring, shortcuts, Copy job, pipelines, Dataflow Gen2, COPY INTO, and choosing a store.
verified: 2026-12
---
Decide by **source type**, **latency** and **effort**. A database + near real time + minimal effort is almost always mirroring; files you shouldn't copy are a shortcut.

## Ingestion options
tags: fabric.ingestion
> - Database, near real time, least effort → **mirroring**; app with no connector → **open mirroring**.
> - Files without copying → **shortcut** (not databases).
> - Incremental/CDC copy with least effort → **Copy job**.
> - Many tables, no code → pipeline Lookup → ForEach → Copy.
> - Power Query / business users → **Dataflow Gen2**. Fastest T-SQL load to a warehouse → **COPY INTO**.

| Option | Best for | Key facts |
| --- | --- | --- |
| Mirroring | Continuous replication of a database | Azure SQL DB, Azure SQL MI, SQL Server (via gateway), Snowflake, Cosmos DB, PostgreSQL, Azure Databricks Unity Catalog (metadata mirroring, no copy). Lands as Delta; read-only SQL analytics endpoint; replication compute free. Azure SQL needs a system-assigned managed identity; since April 2025 tables without a primary key can be mirrored too |
| Open mirroring | Apps with no built-in connector | App writes change files (Parquet + row marker) to the landing zone |
| Shortcut | No copy of files/tables | OneLake, ADLS Gen2, Azure Blob, S3, S3-compatible, GCS, Dataverse |
| Copy job | Bulk or incremental copy, least effort | Full, incremental (watermark), CDC (includes deletes) |
| Pipeline Copy activity | Orchestrated, metadata-driven copy | Gateway for on-premises; table action Append or Overwrite |
| Dataflow Gen2 | Low-code Power Query, many connectors | Append/Replace; incremental refresh needs a date column; fast copy; staging used for warehouse loads |
| Notebook | Code-heavy ingestion | Spark reads files, JDBC, APIs |
| Eventstream | Streaming events, no code | Event Hubs, IoT Hub, Kafka, CDC connectors, custom endpoint, Fabric events |
| `COPY INTO` | Highest-throughput T-SQL load into a warehouse | From ADLS/Blob, CSV/Parquet; `FIRSTROW = 2`; 403 = auth/firewall |
| Dataverse link | Dynamics 365 data | "Link to Microsoft Fabric" exposes tables via shortcuts |

## Shortcuts in detail
tags: fabric.ingestion
> - Delta folders appear as tables only at the **top level of Tables**.
> - Deleting a shortcut never deletes the target.
> - OneLake shortcuts use the **caller's identity** by default; external ones use the connection's credential.
> - Exceptions: T-SQL in **delegated identity mode** (the default for new SQL analytics endpoints) and Direct Lake over SQL reach a OneLake shortcut's target as the **item owner**; a shortcut created with **delegated** authentication uses its connection's identity.
> - Shortcut caching (workspace setting) reduces S3/GCS egress.

Shortcuts can be created in a lakehouse's Tables or Files area and in KQL databases. Cross-workspace data is usually brought in with a shortcut, since warehouse cross-database queries only work within one workspace.

## Choosing the store
tags: fabric.ingestion, fabric.warehouse
> - **Lakehouse**: Spark users, files + Delta; SQL endpoint read-only.
> - **Warehouse**: T-SQL users, full DML, multi-table transactions.
> - **Eventhouse**: telemetry/logs, sub-second ad-hoc KQL.
> - **SQL database**: OLTP with automatic OneLake replication.

| Store | Pick it when |
| --- | --- |
| Lakehouse | Spark/Python users, files + Delta tables, unstructured data. SQL analytics endpoint is read-only (views, functions, security only) |
| Warehouse | T-SQL users, full DML, stored procedures, multi-table transactions |
| Eventhouse (KQL database) | High-rate telemetry/logs, time series, low-latency ad-hoc queries |
| SQL database in Fabric | Operational (OLTP) workload with automatic replication to OneLake |

A warehouse reads a lakehouse in the **same workspace** with three-part names (`LH.dbo.t`) with no copy.
