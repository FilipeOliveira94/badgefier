---
id: gcp-operations
title: Cost, capacity, monitoring and recovery for data workloads
platform: gcp
summary: BigQuery editions, reservations and cost controls; query queues and priorities; Cloud Monitoring, INFORMATION_SCHEMA and audit logs; budgets; disaster recovery and failure handling across services.
verified: 2026-12
---
Section 5 is about running data platforms well: paying the right amount, keeping critical jobs supplied with capacity, seeing problems early and recovering from failures.

## BigQuery pricing models and editions
tags: gcp.cost
> - **On-demand**: pay per TiB processed (logical bytes). **Capacity**: pay for **slots** (slot-hours) through editions.
> - Editions: **Standard** (autoscaling only, max 1,600 slots), **Enterprise** and **Enterprise Plus** (baseline + autoscaling, commitments, idle slot sharing, BI Engine).
> - **Commitments** (1 or 3 years) discount baseline slots for steady workloads.
> - **Enterprise Plus** adds **managed disaster recovery** and Assured Workloads compliance controls.

You can mix: some projects on-demand, others assigned to reservations. Storage is billed separately; choose **logical** or **physical** (compressed) billing per dataset.

## Reservations and workload isolation
tags: gcp.cost
> - **Reservations** are pools of slots; **assignments** attach a project, folder or organization for a job type: `QUERY`, `PIPELINE` (load/extract), `ML_EXTERNAL`, `BACKGROUND`, `CONTINUOUS`.
> - The most specific assignment wins (project over folder over organization); unassigned projects use on-demand.
> - **Idle slots** from one reservation can be used by others in the same admin project (unless `ignore_idle_slots`).
> - Give critical jobs their own reservation with **baseline** slots so ad hoc queries can't starve them.

## Query priority, queues and cost controls
tags: gcp.cost, gcp.monitoring
> - **Interactive** queries (default) start as soon as possible; **batch** queries queue when capacity is busy and then run normally.
> - **Dynamic concurrency** queues extra queries (up to 1,000 interactive and 20,000 batch per project per region); queued jobs show `PENDING`.
> - **Maximum bytes billed** fails a query that would exceed the limit, with no charge; **custom quotas** cap bytes per day per project or user.
> - **Dry run** shows bytes before running; partition expiration and table expiration cut storage.

For Managed Spark and Dataflow: ephemeral clusters, Spot secondary workers, autoscaling, FlexRS for delay-tolerant batch, and right-sized machine types.

## Monitoring and troubleshooting
tags: gcp.monitoring
> - **Cloud Monitoring** metrics and alerting policies for BigQuery (slots, jobs), Dataflow (**data freshness**, **system latency**, **backlog**), Pub/Sub (oldest unacked message age, undelivered messages).
> - **INFORMATION_SCHEMA.JOBS** views show per-job bytes, slot time, errors and state, including failed jobs.
> - BigQuery **administrative resource charts** and **jobs explorer** show slot use, concurrency and top consumers.
> - **Cloud Logging** holds job and audit logs; log-based alerts and sinks to BigQuery for analysis.

**Budgets** send alerts at thresholds (default 50/90/100%) but don't stop spend by themselves; a Pub/Sub budget notification can trigger automation. Quota errors (for example too many concurrent queries or table updates) are fixed by batching, queuing, or requesting quota increases.

## Disaster recovery and replication
tags: gcp.reliability
> - **BigQuery cross-region dataset replication**: async copy, read-only secondary; not a DR plan for a full region outage on its own.
> - **BigQuery managed disaster recovery** (Enterprise Plus): failover reservation, **hard** failover (now, may lose recent data) vs **soft** failover (waits for replication).
> - **Cloud Storage** dual-region with turbo replication (15-minute RPO); **Spanner** multi-region (99.999%); **Bigtable** multi-cluster routing; **Cloud SQL** HA standby in another zone.
> - Define **RPO** and **RTO** first, then pick the cheapest design that meets them.

## Handling failures, restarts and bad data
tags: gcp.reliability, gcp.monitoring
> - Make every step **idempotent** (MERGE, write-truncate a partition) so retries and backfills are safe.
> - Streaming: checkpoints and Pub/Sub retention allow restart; **seek** replays; **drain** before replacing incompatible jobs.
> - Recover bad writes with BigQuery **time travel** or snapshots; reload a partition from raw files kept in Cloud Storage.
> - Missing data: alert on freshness (quality scans, Dataflow freshness metric), then backfill the gap (Airflow backfill, Data Transfer Service backfill).

Run across zones by default (regional services); for regional outages use multi-region storage, replicas in another region and runbooks to restart pipelines there.
