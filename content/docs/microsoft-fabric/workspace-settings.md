---
id: fabric-workspace-settings
title: Workspace, Spark and capacity settings
platform: microsoft-fabric
summary: Starter vs custom pools, environments, high concurrency, OneLake and domain settings.
verified: 2026-12
---
Workspace settings questions are mostly "why is startup slow" and "where do I configure X once for everyone".

## Spark compute
tags: fabric.spark, fabric.workspace
> - **Starter pool**: pre-warmed, seconds to start; **not available with a managed VNet**.
> - **Custom pool**: node size, autoscale, dynamic allocation; requires capacity admin to allow **customized workspace pools**.
> - **High concurrency**: notebooks share one session.
> - `%%configure` for session-only executor settings; idle sessions time out (~20 min).

| Setting | Facts |
| --- | --- |
| Starter pool | Pre-warmed medium nodes, sessions start in seconds; not available when the workspace uses a managed VNet (managed private endpoints) |
| Custom pool | Node family/size, autoscale min–max, dynamic executor allocation; needs the capacity setting allowing customized workspace pools |
| High concurrency | Notebooks (also in pipelines) share a session when same user + environment |
| `%%configure` | First cell; session-level executor memory/cores/count |
| Session timeout | Idle sessions expire (default 20 minutes) |
| Job admission | Optimistic admission by minimum cores; "reserve maximum cores" lowers concurrency |
| Native execution engine | Vectorized engine for Spark SQL/DataFrames on Delta/Parquet, no code change |
| Autotune | ML-tunes shuffle partitions, broadcast threshold and similar |

## Environments
tags: fabric.spark, fabric.workspace
> - Bundle runtime version, Spark properties, compute and libraries.
> - Publish, then set as **workspace default** or attach per notebook.
> - Library conflicts → pin compatible versions and republish.

Environments replace per-notebook `%pip install` for shared dependencies and make Spark settings consistent across notebooks and Spark job definitions.

## Workspace-level settings
tags: fabric.workspace
> - OneLake: **shortcut caching** for S3/GCS/on-prem (retention 1–28 days).
> - **Apache Airflow Runtime Settings** (Data Factory section): default pool for Apache Airflow jobs.
> - Domain assignment; workspace identity; capacity assignment.

| Setting | Facts |
| --- | --- |
| OneLake | Shortcut caching for S3, GCS, S3-compatible and on-premises shortcuts |
| Apache Airflow Runtime Settings | Default pool for Apache Airflow jobs: starter or custom |
| Domain | One domain per workspace; domain admins manage domain settings |
| Workspace identity | Enables trusted workspace access to firewalled ADLS Gen2 |
| Capacity | Fabric items need a Fabric capacity (F SKU, trial or P SKU) |
| Tenant: external apps | Must allow apps outside Fabric to access OneLake (OneLake file explorer, ADLS APIs) |
