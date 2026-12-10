---
id: fabric-real-time
title: Real-Time Intelligence: eventstreams, eventhouses and KQL
platform: microsoft-fabric
summary: Eventstream operators and destinations, eventhouse policies and a KQL cheat sheet.
verified: 2026-12
---
Engine choice: **eventstreams** for no-code ingestion and routing, **eventhouses/KQL** for low-latency analytics over telemetry, **Spark structured streaming** for custom code, ML and MERGE into Delta. See the general stream-processing doc for window types.

## Eventstreams
tags: fabric.real-time
> - Operators: Filter, Manage fields, Aggregate, Group by (windows), Join, Union, Expand, SQL.
> - Destinations: eventhouse, lakehouse, **Activator**, derived stream, custom endpoint (not reports, not warehouses).
> - Tiny files in a lakehouse destination → raise **Minimum rows / Maximum duration**.
> - Backlog → higher **event throughput**; one **consumer group** per reader.

| Area | Facts |
| --- | --- |
| Sources | Event Hubs, IoT Hub, Kafka, CDC connectors (Azure SQL, PostgreSQL, MySQL, Cosmos DB), custom endpoint, sample data, Fabric workspace item events, OneLake events, job events |
| Operators | Filter, Manage fields (drop/rename/cast), Aggregate, Group by (windows), Join, Union (same schema), Expand (arrays), SQL code |
| Destinations | Eventhouse, lakehouse, Activator, derived stream, custom endpoint (Kafka/Event Hubs compatible) |
| Troubleshooting | Data insights and runtime logs per node; source "Inactive" = connection/credentials |

## Eventhouse policies and features
tags: fabric.real-time
> - **Retention** = how long data is kept; **caching** = how much stays hot.
> - **Update policy** transforms on ingestion; **materialized view** precomputes aggregates/dedup.
> - **OneLake availability** exposes KQL tables as Delta; **query acceleration** speeds up shortcuts.

| Feature | Purpose |
| --- | --- |
| Retention policy | How long data is kept |
| Caching policy | How much recent data stays hot for fast queries |
| Update policy | Function reads a source table on ingestion and writes a target table |
| Materialized view | Incrementally maintained aggregation or dedup (`arg_max` by key) |
| OneLake availability | KQL tables readable as Delta by Spark/SQL |
| Query acceleration | Indexes and caches OneLake shortcut data |
| `.show ingestion failures` | Diagnose missing data (mapping/format errors) |

## KQL cheat sheet
tags: fabric.kql, fabric.real-time
> - Latest row per key: `summarize arg_max(Timestamp, *) by Key`.
> - Tumbling counts: `summarize count() by bin(Timestamp, 5m)`.
> - Filter on time first; `has` beats `contains`; smaller table on the left of a join.

```
T | where Timestamp > ago(1h)                        // filter time first
  | summarize count() by DeviceId, bin(Timestamp, 5m)
T | summarize arg_max(Timestamp, *) by DeviceId      // latest full row per key
T | summarize take_any(Col) by Key                    // cheap dedup
T | summarize percentile(LatencyMs, 95) by Endpoint
T | make-series avg(Temp) default=0 on Timestamp from ago(7d) to now() step 1h
Orders | join kind=leftouter Customers on CustomerId   // keep all left rows
T | extend Temp = toreal(Payload.temp)                // dynamic field
T | extend ingested = ingestion_time()                // detect late arrivals
```

- Default `join` is `innerunique` (dedupes left keys).
- `materialize()` evaluates a reused subquery once.
- Results over 500,000 rows / 64 MB are truncated: filter and summarize.
