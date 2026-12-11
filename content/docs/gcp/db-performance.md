---
id: gcp-db-performance
title: Sizing, monitoring and tuning Google Cloud databases
platform: gcp
summary: Capacity planning for Cloud SQL, AlloyDB, Spanner and Bigtable; autoscaling; Query Insights, Spanner lock and query statistics, Bigtable Key Visualizer; hotspot-free keys; recommenders, alerts and Database Center.
verified: 2026-12
---
Size for the **peak** you expect plus headroom, then let monitoring and recommenders tell you when to scale. Scale **up** (bigger machine) for single-node engines; scale **out** (more nodes, replicas or read pools) for reads or for distributed engines.

## Sizing Cloud SQL and AlloyDB
tags: gcp-db.size
> - Cloud SQL: pick vCPUs and memory for the working set; **Enterprise Plus** adds a **data cache** on local SSD for read-heavy workloads whose data doesn't fit in memory.
> - Storage: SSD for production (HDD only on Enterprise, and storage type can't change later). Disk size drives IOPS on some machine series; turn on **storage auto-increase** (increases are permanent unless you shrink manually).
> - Changing machine type: under 60 seconds offline on Enterprise, near-zero downtime on Enterprise Plus.
> - AlloyDB: size the primary for writes, add **read pool** nodes for reads; compute and storage scale separately.

Limits to remember: Cloud SQL storage up to **64 TB** (dedicated-core); shared-core machines are for development only and have no SLA.

## Sizing Spanner
tags: gcp-db.size
> - Compute is set in **processing units** (PUs): **1 node = 1,000 PUs**; below 1,000 PUs, use multiples of **100**.
> - Storage per compute: **10 TiB per node** (1 TiB per 100 PUs under one node).
> - Keep high-priority CPU under **65%** (regional) or **45%** per region (multi-region) so a zone or region can fail without overload.
> - The **managed autoscaler** (Enterprise and Enterprise Plus) scales between a min and max (max up to 10× min) to CPU and storage targets.

Scale-ups usually finish in minutes with no downtime; scaling down can briefly raise latency.

## Sizing Bigtable
tags: gcp-db.size
> - Throughput scales roughly linearly with **nodes**; an SSD node handles about 17,000 reads or 14,000 writes of 1 KB rows per second.
> - Storage per node: up to **5 TB SSD** or **16 TB HDD**; keep CPU under about 60% for latency-sensitive apps (90% for throughput).
> - **Autoscaling** per cluster: min and max nodes (max up to 10× min), CPU target 10 to 80%, storage target (default 50%).
> - Use SSD for serving; HDD only for large, rarely read, latency-tolerant data.

Performance improves up to 20 minutes after a scale-up as data rebalances. Test with realistic data volumes for at least 10 minutes.

## Hotspots and key design
tags: gcp-db.perf
> - Spanner: don't start a primary key with a **monotonically increasing** value (timestamp, sequence). Use **UUID v4**, a **bit-reversed sequence**, or a hash **shard prefix**.
> - Spanner: **interleave** child tables in the parent to store related rows together; an index on a monotonic column has the same hotspot risk.
> - Bigtable: lead row keys with a high-cardinality value (device ID), not a timestamp; reverse sequential IDs.
> - Keep Bigtable rows under 100 MB and cells under 10 MB; only single-row operations are atomic.

## Query Insights and statistics
tags: gcp-db.monitor, gcp-db.perf
> - Cloud SQL and AlloyDB **Query Insights**: database load by query, tag, user and client; p50, p95, p99 latency; sampled **query plans**; tags from **sqlcommenter**.
> - Cloud SQL Enterprise Plus adds **wait events**, **active queries** (you can terminate sessions), **index advisor** and 30-day retention (Enterprise: 7 days).
> - Spanner: **Query insights** dashboard (CPU by query), **lock insights** and **transaction insights**, `SPANNER_SYS` tables such as `LOCK_STATS_TOP_*`, `TXN_STATS_*` and oldest active queries.
> - Bigtable **Key Visualizer**: heatmaps of row-key ranges over time to find hotspots (tables of at least 1 GB, updated every 15 minutes).

Typical fixes: add the missing index the advisor suggests, rewrite the query, shorten transactions that hold locks, or change the key design.

## Metrics, alerts and quotas
tags: gcp-db.monitor
> - Watch **CPU**, **memory**, **disk usage** and IOPS, **connections**, **replication lag**, and for Spanner and Bigtable **CPU per priority** and **storage per node**.
> - Create **Cloud Monitoring alerting policies** on these metrics (for example memory above 80%) and notify by email, chat or PagerDuty.
> - **Quotas and limits** (connections per instance, API rate limits, nodes per project) cause errors that look like outages; check and request increases early.
> - Use logs (error logs, slow query logs, audit logs) in **Cloud Logging** with log-based metrics for patterns like deadlocks.

## Recommenders and Database Center
tags: gcp-db.monitor, gcp-db.perf
> - Cloud SQL recommenders: **idle** instances, **overprovisioned** (low peak CPU or memory over 30 days, suggests a smaller machine), **underprovisioned**, and out-of-disk risks.
> - **Database Center**: one fleet view of Cloud SQL, AlloyDB, Spanner, Bigtable, Firestore, Memorystore and more; flags missing backups, no HA, weak security settings and outdated versions; Gemini chat for questions.
> - Use **committed use discounts** for steady database usage and stop or delete idle non-production instances.
> - Review cost regularly: right-size, remove unused replicas, choose the right edition.
