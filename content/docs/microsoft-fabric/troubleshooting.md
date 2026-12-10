---
id: fabric-troubleshooting
title: Troubleshooting Fabric errors
platform: microsoft-fabric
summary: Symptom-to-fix table across pipelines, dataflows, notebooks, eventhouses, eventstreams and T-SQL.
verified: 2026-12
---
Error questions give a symptom and ask for the most likely cause. Read the error text literally.

## Pipelines and dataflows
tags: fabric.troubleshooting
> - Gateway offline → gateway host/service or wrong gateway on the connection.
> - ForEach "expects an array" → `output.value`. Partial list → Lookup 5,000-row cap.
> - Dataflow suddenly slow after a new step → **broken query folding**.

| Area | Symptom | Cause / fix |
| --- | --- | --- |
| Pipeline | "gateway is offline" | Gateway host/service down or wrong gateway on the connection |
| Pipeline | ForEach error "expects an array" | Use `output.value` from Lookup |
| Pipeline | Only part of a list processed | Lookup capped at 5,000 rows / 4 MB |
| Pipeline | Type conversion fails on a few rows | Copy fault tolerance: skip incompatible rows + log |
| Pipeline | Login failed to another warehouse | Connection auth / identity lacks access |
| Dataflow | On-premises source fails, cloud sources work | Missing or unbound gateway |
| Dataflow | Destination fails after source type change | Align column types with the destination schema |
| Dataflow | Suddenly very slow after a new step | Step broke query folding |

## Notebooks
tags: fabric.troubleshooting, fabric.spark
> - "Table or view not found" in pipeline runs → no default lakehouse resolved.
> - MERGE "multiple source rows matched" → dedupe source.
> - Driver OOM → `collect()` on big data. ImportError → pin versions in the environment.

| Symptom | Cause / fix |
| --- | --- |
| "Table or view not found" when run from a pipeline | No default lakehouse resolved; attach one or use qualified names |
| ImportError after library change | Pin compatible versions in the environment |
| Driver OOM | `collect()` / `toPandas()` on large data |
| MERGE "multiple source rows matched" | Deduplicate the source on the key |
| ConcurrentAppendException | Concurrent writers on the same files: disjoint partitions or retry |
| Session gone after a break | Idle session timeout |

## Real-time and T-SQL
tags: fabric.troubleshooting, fabric.real-time, fabric.warehouse
> - Missing eventhouse rows → `.show ingestion failures`.
> - Eventstream data not landing → data insights/runtime logs; schema mapping.
> - `CREATE TABLE` fails → unsupported types/clustered PK. `COPY INTO` 403 → firewall/auth.

| Area | Symptom | Cause / fix |
| --- | --- | --- |
| Eventhouse | Missing rows | `.show ingestion failures` |
| Eventhouse | Result exceeds 500,000 rows / 64 MB | Filter and summarize |
| Eventhouse | Join low memory | Filter first, smaller table left, `hint.strategy=shuffle` |
| Eventstream | Data in, nothing in destination | Data insights/runtime logs; schema mapping |
| Eventstream | Source "Inactive" or receiver conflicts | Credentials; one consumer group per reader |
| T-SQL | CREATE TABLE fails | Unsupported types or clustered primary key |
| T-SQL | UPDATE on lakehouse endpoint fails | Endpoint is read-only |
| T-SQL | COPY INTO 403 | Trusted workspace access or a credential with network access |
| T-SQL | Header parsed as data | `FIRSTROW = 2` |
