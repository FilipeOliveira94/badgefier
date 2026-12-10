---
id: azure-dbx-compute
title: Azure Databricks compute configuration
platform: azure
summary: Picking and configuring compute on Azure Databricks - serverless, job, all-purpose, SQL warehouses, pools, autoscaling, spot VMs, Photon, runtime versions, libraries, compute permissions and policies.
verified: 2026-12
---
On Azure Databricks the classic compute you configure runs as Azure VMs in your subscription; serverless compute runs in a Databricks-managed compute plane. Most exam questions ask you to match a workload to a compute type and then tune a few settings: size, autoscaling, termination, runtime and Photon.

## Choosing a compute type
tags: azure.dbx-compute, dbx.platform
> - **Serverless** (notebooks, jobs, pipelines): no cluster to configure, fast start, versionless runtime; requires Unity Catalog. Libraries go in an **environment**, not on a cluster.
> - **Job compute**: created for one job run, terminated afterwards; cheaper than all-purpose for scheduled work.
> - **All-purpose compute**: interactive notebooks, shared by a team; set **auto termination** so it stops when idle.
> - **SQL warehouse** (serverless recommended, pro, classic): SQL queries, dashboards, Power BI/Tableau; Photon always on.
> - **Standard access mode** (formerly shared) is recommended; **dedicated** (formerly single user) only when a feature needs it (ML runtime, GPUs, R).

Access mode **Auto** picks standard unless you choose an ML runtime, a GPU node type or a runtime below 14.3, in which case it picks dedicated. Serverless jobs and notebooks support only `availableNow`/`once` streaming triggers; continuous streaming on serverless belongs in a continuous pipeline.

## Size, autoscaling and termination
tags: azure.dbx-compute
> - One **driver** plus zero or more **workers**; each worker runs one executor. **Single node** = driver only, cannot be converted to multi-node.
> - **Autoscaling**: set min and max workers; don't also enable Spark dynamic allocation.
> - **Auto termination**: 10 to 10,000 minutes of inactivity (0 disables it).
> - **Spot instances**: the driver is always on-demand; evicted spot workers fall back to on-demand.
> - **Tags** flow to the Azure VMs, disks and usage records, so they drive cost reporting.

Rules of thumb: bursty interactive work → autoscaling all-purpose with a short termination; heavy nightly batch → job compute sized for the job (spot workers when interruptions are tolerable); tiny data or single-machine libraries → single node.

## Pools
tags: azure.dbx-compute
> - A **pool** keeps idle, ready VMs so clusters start and scale faster.
> - Idle pool instances incur **Azure VM cost but no DBUs**.
> - Attach the driver and workers through the driver/worker type (API: `driver_instance_pool_id`, `instance_pool_id`).
> - Pool permissions: **CAN ATTACH TO**, **CAN MANAGE**; creating pools needs the *Allow pool creation* entitlement.
> - If the workload can run on serverless, Databricks recommends serverless over pools.

For autoscaling clusters on a pool, keep the requested size within the pool's minimum idle instances (otherwise start time is like a normal cluster) and the max size within the pool's capacity (otherwise creation fails). Don't use spot instances for the driver pool.

## Runtime, Photon and ML
tags: azure.dbx-compute
> - Pick an **LTS** Databricks Runtime for production jobs; the newest runtime for interactive work.
> - **Databricks Runtime ML** adds ML libraries; it forces dedicated access mode under Auto.
> - **Photon** (vectorized C++ engine) is on by default for classic compute, always on for SQL warehouses and serverless; API-created clusters set `runtime_engine: PHOTON`.
> - Photon helps large scans, joins, aggregations and MERGE/UPDATE/DELETE; it does not help UDFs, RDD code or queries under about two seconds.

Photon compute is billed at a different DBU rate, so turn it on where the workload is SQL/DataFrame heavy, not for Python-UDF-bound code.

## Libraries and compute permissions
tags: azure.dbx-compute
> - **Compute-scoped** libraries: installed on the cluster for every notebook and job; sources: PyPI/Maven/CRAN, **Unity Catalog volumes** (recommended with UC), workspace files.
> - **Notebook-scoped**: `%pip install` in the notebook, isolated to that session.
> - Libraries on the **DBFS root are deprecated**; init scripts are not the recommended way to install libraries.
> - Maven/JAR libraries on standard access mode must be on the **allowlist** (`MANAGE ALLOWLIST`).
> - Compute permissions: **CAN ATTACH TO** (use), **CAN RESTART** (start/stop/restart), **CAN MANAGE** (edit, permissions, driver logs).

Users installing a library from a volume need `READ VOLUME` plus `USE CATALOG`/`USE SCHEMA`. Grant compute permissions to groups, not to individuals.

## Compute policies and cost control
tags: azure.dbx-compute, azure.dbx-monitor
> - **Compute policies** (Premium) restrict what users can configure: fixed or hidden values, allowed node types, **max DBUs per hour**, required tags, max compute per user.
> - Users without unrestricted cluster creation can only create compute through policies they're granted.
> - Policies can install libraries automatically (up to 500); users can't change them on governed compute.
> - Editing a policy doesn't change existing compute until compliance is enforced.

Combine policies (guardrails), tags (attribution) and `system.billing.usage` (measurement) to keep compute spend under control.
