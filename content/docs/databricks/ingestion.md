---
id: dbx-ingestion
title: Ingestion and loading on Databricks
platform: databricks
summary: Auto Loader, COPY INTO, Lakeflow Connect, volumes, JDBC and REST sources, semi-structured data and VARIANT.
verified: 2026-12
---
Pick the ingestion tool by **source**: files in cloud storage → Auto Loader or COPY INTO; SaaS apps and databases → Lakeflow Connect managed connectors; anything else with an API → notebook code (JDBC/REST) run by a job.

## Auto Loader
tags: dbx.ingest, streaming
> - `spark.readStream.format("cloudFiles")` with `cloudFiles.format` (json, csv, parquet, avro, text, binaryFile...).
> - Processes each file **exactly once**; progress is kept in the stream's checkpoint.
> - Scales to millions of files; file notification mode avoids listing large directories.
> - Run continuously or incrementally in batch with `trigger(availableNow=True)`.

**Schema inference and evolution.** Set `cloudFiles.schemaLocation`; the inferred schema is stored there in `_schemas`. JSON and CSV columns are inferred as **strings** unless `cloudFiles.inferColumnTypes` is `true`; `cloudFiles.schemaHints` pins chosen types. `cloudFiles.schemaEvolutionMode`:
- `addNewColumns` (default without a schema): adds the new columns, the stream **fails once**, and the restart picks up the new schema.
- `rescue`: never changes the schema or fails; unexpected data lands in `_rescued_data`.
- `failOnNewColumns`: fails until you update the schema.
- `none` (default with a provided schema): ignores new columns.

## COPY INTO
tags: dbx.ingest, loading
> - SQL command: `COPY INTO tbl FROM 'path' FILEFORMAT = CSV FORMAT_OPTIONS(...) COPY_OPTIONS('mergeSchema'='true')`.
> - **Idempotent**: files already loaded are skipped on re-runs.
> - Good for thousands of files and scheduled SQL loads; Auto Loader scales better to millions of files and streams.

Use `COPY_OPTIONS ('force' = 'true')` to reload files deliberately. Files must be reachable through a Unity Catalog external location or volume.

## Lakeflow Connect and other sources
tags: dbx.ingest
> - **Lakeflow Connect managed connectors** ingest from SaaS apps (Salesforce, Workday...) and databases (SQL Server, PostgreSQL...) incrementally, with CDC where supported, into Unity Catalog tables; no code to maintain.
> - **Standard connectors** include Auto Loader and file upload; **partner connectors** (Partner Connect) cover tools outside Databricks.
> - **JDBC/ODBC/REST** from notebooks: `spark.read.format("jdbc")` with `url`, `dbtable` or `query`, credentials from **secrets**; schedule the notebook as a Lakeflow Jobs task.

For a parallel JDBC read set `partitionColumn`, `lowerBound`, `upperBound` and `numPartitions`. Keep credentials in a secret scope, read with `dbutils.secrets.get`.

## Volumes and local files
tags: dbx.ingest, dbx.governance
> - **Volumes** are Unity Catalog objects for non-tabular files: `/Volumes/catalog/schema/volume/path`.
> - Managed volumes live in UC-managed storage; external volumes point to an external location.
> - Upload small local files through the UI ("Create or modify table" / upload to volume).

## Semi-structured and unstructured data
tags: dbx.ingest, dbx.transform
> - `from_json(col, schema)` parses JSON strings; `col:field.sub` path syntax reads JSON strings in SQL.
> - **VARIANT** stores semi-structured data efficiently without a fixed schema; `parse_json()` converts strings.
> - `explode()` turns array elements into rows; `inline()` explodes arrays of structs into columns.
> - Unstructured files (PDF, images) load with `binaryFile` format or stay in volumes.
