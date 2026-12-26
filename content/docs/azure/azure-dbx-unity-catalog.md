---
id: azure-dbx-unity-catalog
title: Unity Catalog objects on Azure Databricks
platform: azure
summary: Organizing catalogs and schemas, managed storage on ADLS Gen2, workspace-catalog binding, volumes, views and materialized views, foreign catalogs with Lakehouse Federation, DDL on managed and external tables, and Genie Agent instructions.
verified: 2026-12
---
Unity Catalog uses one metastore per Azure region. **Catalogs** are the main isolation boundary (by environment, business unit or both), **schemas** group objects for a team or domain, and tables, views, volumes, functions and models live in schemas.

## Catalog layout and naming
tags: azure.dbx-uc
> - Use **one metastore per region**; isolate with catalogs, not extra metastores.
> - Typical names encode environment and domain: `dev_sales`, `prod_sales`, or catalog `prod` + schema `sales`.
> - **Workspace-catalog binding**: restrict a catalog to chosen workspaces (e.g. prod catalog only in the prod workspace), optionally **read-only**.
> - Give each team a schema with `USE SCHEMA` + `CREATE TABLE`, and `USE CATALOG` on the parent.
> - Data for **external sharing** goes in a dedicated catalog/schema that you add to a share.

Assign ownership of production catalogs and schemas to groups. Creating a catalog makes the `default` and `information_schema` schemas automatically.

## Managed storage on ADLS Gen2
tags: azure.dbx-uc, azure.dbx-identity
> - `CREATE CATALOG c MANAGED LOCATION 'abfss://container@account.dfs.core.windows.net/path'` stores the catalog's managed tables and volumes there.
> - The path must sit in an **external location**; you need `CREATE MANAGED STORAGE` on it.
> - Catalog-level managed storage is the preferred isolation unit; metastore-level storage is optional.
> - Never reuse a container used for the DBFS root, and don't mount containers that are also external locations.

An **external location** = storage credential (usually an Azure managed identity through an access connector) + an `abfss://` path. Create external tables and volumes in subdirectories, never at the root of an external location.

## Volumes, views and materialized views
tags: azure.dbx-uc
> - **Volumes** govern files: path `/Volumes/<catalog>/<schema>/<volume>/...`; managed volumes live in UC managed storage, external volumes point at an existing path.
> - Volume privileges: `READ VOLUME`, `WRITE VOLUME`. Dropping a managed volume deletes its files; an external volume's files stay.
> - **Views** store only a query; **materialized views** store results and refresh (`REFRESH MATERIALIZED VIEW`, `SCHEDULE CRON`, `TRIGGER ON UPDATE`).
> - A standalone materialized view is refreshed by an automatically created **serverless pipeline**; refresh needs ownership or `SELECT` + `REFRESH`.

Incremental refresh of a materialized view works best when sources are Delta tables with **row tracking** (and deletion vectors) enabled. Materialized views don't support time travel or identity columns.

## Managed and external tables: DDL
tags: azure.dbx-uc, delta
> - `CREATE TABLE` without `LOCATION` creates a **managed** Delta table (add `USING iceberg` for managed Iceberg).
> - `CREATE TABLE ... LOCATION 'abfss://...'` creates an **external** table in an external location.
> - `DROP TABLE` on managed: files deleted after the recovery window (default 7 days, `UNDROP TABLE`); on external: metadata only.
> - `ALTER TABLE` for columns, comments, properties, clustering, owner; `CREATE OR REPLACE TABLE` replaces content and schema in one atomic step.

Managed tables get predictive optimization, automatic liquid clustering and automatic file cleanup; prefer them unless another engine must write the files directly.

## Foreign catalogs (Lakehouse Federation)
tags: azure.dbx-uc, dbx.ingest
> - **Query federation**: `CREATE CONNECTION` (host, port, credentials, ideally via `secret()`), then `CREATE FOREIGN CATALOG ... USING CONNECTION ... OPTIONS (database '...')`.
> - Queries are pushed down to the source over JDBC; foreign tables are **read-only**.
> - Needs `CREATE CONNECTION` on the metastore, then `CREATE CATALOG` + ownership or `CREATE FOREIGN CATALOG` on the connection.
> - Sources include SQL Server, Azure Synapse, PostgreSQL, MySQL, Oracle, Snowflake, BigQuery, Redshift.
> - For high volume or low latency ingestion, prefer **Lakeflow Connect** over federation.

Compute: Databricks Runtime 13.3 LTS+ with standard or dedicated access mode, or a pro/serverless SQL warehouse.

## Genie Agents for data discovery
tags: azure.dbx-uc, azure.dbx-governance
> - A **Genie Agent** (formerly a Genie space) answers business questions in natural language over a curated set of tables (aim for about five).
> - Genie relies on Unity Catalog **table and column descriptions**; add synonyms and descriptions in the agent where needed.
> - **Text instructions** carry global rules (jargon, fiscal year, time zone); **example SQL queries** and **SQL functions** teach specific question patterns; define **join relationships** (or UC foreign keys).
> - **Trusted assets** give verified answers; **benchmarks** measure accuracy.

Prefer example SQL over long text instructions, and keep instructions short and organized.
