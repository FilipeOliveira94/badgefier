---
id: dbx-pro-sharing
title: OpenSharing, Clean Rooms and Lakehouse Federation
platform: databricks
summary: Sharing data without copying it - OpenSharing (Databricks-to-Databricks and open sharing), Clean Rooms for privacy-safe collaboration, and Lakehouse Federation connections and foreign catalogs.
verified: 2026-12
---
Three different problems: give **another organization** read access to your data (OpenSharing), **compute jointly** on data neither side may see (Clean Rooms), or **query an external system** in place (Lakehouse Federation).

## OpenSharing
tags: dbx.sharing
> - OpenSharing (the platform behind Delta Sharing) shares data and AI assets **read-only** with other organizations; a **share** holds tables, views, volumes, models, notebooks; a **recipient** gets access to shares.
> - **Databricks-to-Databricks**: recipient has a Unity Catalog workspace; no tokens; supports notebooks, volumes, models, metric views; recipient mounts the share as a catalog.
> - **Databricks-to-Open** (open sharing): any platform; access with a bearer token (credential file) or **OIDC federation**.
> - Share tables **with history** to let recipients use time travel, **change data feed** and streaming reads.
> - Dynamic views in a share can filter rows/columns per recipient.

Revoke by removing the recipient's grant on the share. Cross-region/cross-cloud reads may incur egress costs.

## Clean Rooms
tags: dbx.sharing, dbx.privacy
> - A Databricks-managed, isolated environment where up to **ten** collaborators combine data **without seeing each other's rows** (only column names and types).
> - Built on OpenSharing and **serverless**; every collaborator needs a UC-enabled Databricks workspace.
> - **Notebooks must be approved** by the other collaborators before they run; output tables are temporary and read-only (kept 30 days).
> - Shared tables must be Delta or managed Iceberg.

## Lakehouse Federation
tags: dbx.sharing, dbx.governance
> - **Query federation**: a UC **connection** (JDBC URL + credentials stored in the connection) and a **foreign catalog**; queries are pushed down to the source (MySQL, PostgreSQL, SQL Server, Snowflake, BigQuery, Redshift...).
> - **Catalog federation**: reads tables directly from object storage through external catalogs (Hive metastore, Glue, Snowflake Horizon); runs only on Databricks compute.
> - Federated data is **read-only** and governed by UC grants on the foreign catalog.
> - Create a connection: metastore admin or `CREATE CONNECTION`; create a foreign catalog: `CREATE CATALOG` + ownership or `CREATE FOREIGN CATALOG` on the connection.
> - Users never get the database password; they need `USE CATALOG`, `USE SCHEMA` and `SELECT` on the foreign objects.

Choose federation for ad-hoc and low-volume access without moving data; choose Lakeflow Connect ingestion for high volume, low latency and history. Materialized views over federated tables are a common way to cache results.
