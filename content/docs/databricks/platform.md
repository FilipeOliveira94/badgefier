---
id: dbx-platform
title: Databricks platform and compute
platform: databricks
summary: Lakehouse building blocks (Delta Lake, Unity Catalog, workspaces), compute types and how to choose them, cost levers.
verified: 2026-12
---
Databricks keeps data in open formats in your cloud storage (**Delta Lake** tables), governs it centrally with **Unity Catalog**, and runs work on compute you pick per workload. The exam cares about choosing the right compute for a job, not memorising instance types.

## Core components
tags: dbx.platform, delta
> - **Delta Lake**: ACID transactions, schema enforcement, time travel and MERGE on Parquet files plus a transaction log (`_delta_log`).
> - **Unity Catalog**: one metastore per region; three-level names `catalog.schema.table`; governs tables, views, volumes, functions and models; lineage and audit built in.
> - **Workspace**: notebooks, Git folders, jobs, pipelines, SQL editor and dashboards; data lives in cloud storage, not in the workspace.

The *control plane* (UI, jobs scheduler, notebooks) is run by Databricks; the *compute plane* runs your clusters or serverless compute and reads your storage.

## Choosing compute
tags: dbx.platform
> - **Serverless compute** (notebooks, jobs, pipelines): starts in seconds, no cluster config, billed only while running; the default choice for most new jobs.
> - **Classic jobs compute**: created for a job run and terminated after it; cheaper than all-purpose for scheduled production work.
> - **All-purpose compute**: interactive, shared by people in notebooks; the most expensive way to run scheduled jobs.
> - **SQL warehouses** (serverless, pro, classic): for SQL queries, dashboards and BI tools; serverless starts fastest.
> - **Instance pools**: keep idle instances ready to cut classic cluster start time.

Rules of thumb: production schedule → job compute or serverless jobs; ad-hoc exploration → all-purpose or serverless notebooks; BI and SQL analysts → SQL warehouse. **Autoscaling** adds or removes workers with load; **auto termination** stops idle all-purpose clusters.

## Access modes
tags: dbx.platform, dbx.governance
> - **Standard** (formerly shared): many users, Unity Catalog enforced with user isolation; supports row filters and column masks.
> - **Dedicated** (formerly single user): assigned to one user or group; needed for some ML and low-level APIs.

Unity Catalog requires one of these access modes; "No isolation shared" clusters can't access UC data.
