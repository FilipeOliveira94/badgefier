---
id: azure-dbx-data-design
title: Data design and ingestion on Azure Databricks
platform: azure
summary: Choosing ingestion tools (Lakeflow Connect, notebooks, Azure Data Factory), Event Hubs through the Kafka endpoint, change data feed, file and table formats, partitioning vs liquid clustering, Z-order and deletion vectors, SCD types, granularity and history tables.
verified: 2026-12
---
Design questions give a source, a volume, a latency target and a consumer, and ask for the tool, format or layout that fits with the least effort. Start from the managed option (Lakeflow Connect, Auto Loader in a pipeline, managed Delta tables with liquid clustering) and move to custom code only when a requirement forces it.

## Choosing an ingestion tool
tags: azure.dbx-ingest, dbx.ingest
> - **Lakeflow Connect** managed connectors: SaaS (Salesforce, Workday, SharePoint...) and databases (**SQL Server/Azure SQL** with change tracking or CDC) into streaming tables, serverless, incremental.
> - Database connectors use an **ingestion gateway** (classic compute, runs continuously, stages changes in a UC volume) plus a triggered **ingestion pipeline** (serverless).
> - **Auto Loader** / `read_files` for files in ADLS Gen2 or volumes; **COPY INTO** for simple idempotent SQL batch loads.
> - **Notebooks** (Spark JDBC, REST, Kafka) when no connector fits or you need custom logic.
> - **Azure Data Factory** when an existing ADF estate orchestrates many Azure services and must call Databricks.

Batch vs streaming is a latency and cost decision: incremental batch (`availableNow`, scheduled) covers most needs; continuous streaming only when minutes of delay are too much.

## Azure Data Factory with Azure Databricks
tags: azure.dbx-ingest, azure.dbx-pipelines
> - ADF's **Databricks Notebook activity** runs a workspace notebook through an **Azure Databricks linked service**.
> - The linked service can create a **new job cluster** per run, use an **existing interactive cluster** or an **instance pool**; new job clusters are recommended for reliability.
> - Linked service auth: access token or ADF's **system-assigned managed identity** (no token to store).
> - Pass values with `baseParameters` (read with `dbutils.widgets.get`); return a value with `dbutils.notebook.exit(...)` and read `activity('X').output.runOutput` downstream.

The return value is a string (up to 2 MB in ADF); for bigger results write a table and return its name.

## Azure Event Hubs
tags: azure.dbx-ingest, streaming
> - Read Event Hubs through its **Kafka-compatible endpoint** with the built-in Kafka source: `spark.readStream.format("kafka")`.
> - Bootstrap server `<namespace>.servicebus.windows.net:9093`, `SASL_SSL`, mechanism `PLAIN`, username `$ConnectionString`, password = the connection string.
> - Keep the shared access key in a **secret scope**; use a policy with **Listen** only for readers.
> - The `value` column is binary: cast to string and parse JSON (`from_json`) in the bronze step.

The separate Event Hubs Spark connector library isn't part of the runtime and can't be used in Lakeflow pipelines, which is why the Kafka endpoint is the documented path.

## Change data feed and CDC
tags: azure.dbx-ingest, delta
> - **Change data feed** (`delta.enableChangeDataFeed = true`) records row changes: `_change_type` (`insert`, `update_preimage`, `update_postimage`, `delete`), `_commit_version`, `_commit_timestamp`.
> - Read with `table_changes('t', start[, end])` or `readChangeFeed=true` + `startingVersion` (batch or stream).
> - CDF only covers changes **after** it was enabled and is cleaned up with the table's retention; copy it to a table for permanent history.
> - In pipelines, **AUTO CDC** applies a change feed as SCD type 1 or 2 using `KEYS` and `SEQUENCE BY`; **AUTO CDC FROM SNAPSHOT** derives changes from full snapshots.

Use CDF to propagate silver changes to gold incrementally instead of re-reading whole tables.

## File and table formats
tags: azure.dbx-design, delta
> - **Delta** (default for managed tables): ACID, time travel, MERGE, schema enforcement.
> - **Managed Iceberg** (`USING iceberg`): when external Iceberg engines must read and write through the Iceberg REST catalog.
> - **Parquet**: columnar files without a transaction log; **CSV/JSON**: landing/exchange formats, parse once into Delta.
> - Managed tables: UC owns files and maintenance; external tables only when other tools must write the files at a path you control.

Land raw files in a volume or ADLS path, convert to Delta in bronze, and serve curated Delta tables downstream.

## Partitioning, liquid clustering, Z-order and deletion vectors
tags: azure.dbx-design, delta, spark-perf
> - **Don't partition** tables under 1 TB; partitions should hold at least 1 GB; partition only on low-cardinality columns such as a date.
> - **Liquid clustering** (`CLUSTER BY`, up to 4 keys) is recommended for all new tables; change keys with `ALTER TABLE ... CLUSTER BY`, recluster with `OPTIMIZE ... FULL`.
> - **Z-order** (`OPTIMIZE ... ZORDER BY`) is the older layout for high-cardinality filter columns; it can't be combined with liquid clustering and isn't idempotent.
> - **Deletion vectors** make DELETE/UPDATE/MERGE mark rows instead of rewriting files; `OPTIMIZE` or `REORG ... APPLY (PURGE)` rewrites them.
> - Data skipping needs statistics: first 32 columns by default (`delta.dataSkippingStatsColumns` to choose).

Unpartitioned tables get ingestion-time clustering automatically, which already helps date-range queries.

## SCD types, granularity and history tables
tags: azure.dbx-design, modeling
> - **SCD type 1** overwrites attributes (no history); **type 2** adds a new row per change with validity columns (AUTO CDC adds `__START_AT`/`__END_AT`, current row has `__END_AT` null).
> - Track history only on columns that matter (`TRACK HISTORY ON * EXCEPT (...)`).
> - **Granularity**: store facts at the lowest grain consumers need (e.g. order line), aggregate in gold; choose column types that match precision (DECIMAL for money, DATE vs TIMESTAMP).
> - A **temporal/history table** keeps every version with effective dates; Delta time travel is not a substitute because retention removes old versions.

Choose type 2 when reports must show values as they were at the time of the fact; type 1 when only the current value matters.
