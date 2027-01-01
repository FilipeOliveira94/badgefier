---
id: gcp-db-choose
title: Choosing Google Cloud databases
platform: gcp
summary: Cloud SQL editions, AlloyDB, Spanner editions and configurations, Bigtable, Firestore editions and Memorystore; managed versus self-managed, vector search for generative AI, and combining several databases.
verified: 2026-12
---
The database engineer exam starts from requirements: data model, scale, consistency, latency, availability, region count, compatibility with an existing engine, and cost. Pick the **smallest managed service** that meets all of them. See also *Choosing storage on Google Cloud* and *Data and storage services for cloud engineers*.

## Matching requirements to a database
tags: gcp-db.choose
> - **Relational, one region, existing MySQL, PostgreSQL or SQL Server app** → **Cloud SQL**.
> - **PostgreSQL with demanding OLTP or analytics on live data** → **AlloyDB** (columnar engine, read pools).
> - **Relational at horizontal scale, strong consistency, multi-region writes, 99.999%** → **Spanner**.
> - **Wide-column, very high throughput, key or range lookups (time series, IoT, ad tech)** → **Bigtable**. **Documents for mobile and web apps** → **Firestore**. **Sub-millisecond cache or session store** → **Memorystore**.

| Requirement | Pick | Why not the others |
|---|---|---|
| Lift-and-shift SQL Server app, one region | Cloud SQL for SQL Server | AlloyDB and Spanner are not SQL Server |
| PostgreSQL app with heavy reporting on the same data | AlloyDB | Cloud SQL has no columnar engine |
| Global ledger with ACID across continents | Spanner (Enterprise Plus, multi-region) | Cloud SQL and AlloyDB write in one region |
| 2 million writes per second of sensor data, read by device and time | Bigtable | Relational engines can't absorb this cheaply |
| Mobile app with offline sync and real-time listeners | Firestore | Others need a custom sync layer |
| Leaderboard or session cache | Memorystore | Disk-based databases add latency |

**Managed versus self-managed.** Running a database on Compute Engine or GKE gives full control (any version, extension, OS access) but you own patching, backups, HA and scaling. Choose it only for a hard requirement a managed service can't meet, such as an unsupported engine or version. Oracle workloads that must stay on Oracle can use **Oracle Database@Google Cloud**.

## Cloud SQL editions
tags: gcp-db.choose, gcp-db.size
> - **Enterprise**: 99.95% SLA (maintenance excluded), up to 96 vCPU, under 60 seconds of downtime for maintenance, **PITR logs up to 7 days**, HDD allowed.
> - **Enterprise Plus**: 99.99% SLA **including maintenance**, larger machines (up to 128 vCPU on N2, more on C4D), **data cache** on local SSD, **sub-second** maintenance downtime, **PITR logs up to 35 days**.
> - Enterprise Plus only: **read pools**, **advanced disaster recovery** with a write endpoint, **Managed Connection Pooling**, Query Insights **index advisor** and wait events.
> - The edition can be changed after creation; storage type, region and database version can't.

Engines: MySQL, PostgreSQL and SQL Server. New MySQL 8.4 instances default to Enterprise Plus.

## AlloyDB for PostgreSQL
tags: gcp-db.choose
> - A **cluster** in one region holds one **primary instance** (read-write) and optional **read pool instances** (read-only, up to 20 nodes each, load-balanced).
> - The primary is **HA** (active and standby nodes in different zones, automatic failover) or **basic** (one node).
> - Storage is a separate distributed layer replicated across zones; compute scales independently of storage.
> - The **columnar engine** keeps hot columns in memory in columnar format to speed up analytical queries on transactional data.

**Secondary clusters** in other regions receive asynchronous replication for DR and local reads (see *HA and DR for Google Cloud databases*). **AlloyDB Omni** runs the same engine on premises or in other clouds.

## Spanner editions and configurations
tags: gcp-db.choose
> - **Standard**: regional only. **Enterprise**: regional, managed autoscaler, vector and full-text search, read-only replicas, incremental backups. **Enterprise Plus**: adds **dual-region** and **multi-region** configurations and **geo-partitioning**.
> - **Regional**: three read-write replicas in three zones, **99.99%**. **Dual-region** and **multi-region**: **99.999%**, zero RPO for a regional outage.
> - Editions can be upgraded or downgraded in about ten minutes with no downtime.
> - Spanner offers GoogleSQL and **PostgreSQL** interface dialects, plus **Spanner Graph**.

## Bigtable, Firestore and Memorystore
tags: gcp-db.choose
> - **Bigtable**: one sorted row key, column families, single-row transactions only, no joins; scale with nodes; replication across up to 8 regions.
> - **Firestore**: serverless documents. **Standard** edition (Native or Datastore API) and **Enterprise** edition (Native API or **MongoDB compatibility**, advanced query engine). Enterprise can change a database's access mode after creation; Standard only while the database is empty.
> - **Memorystore for Valkey**: cluster mode enabled (one or more shards) or disabled (one shard), up to **5 replicas per shard** spread across zones. **Memorystore for Redis** Standard tier has a replica and automatic failover; **Basic** tier is a single node with no replication.
> - Datastore mode is for existing Datastore and App Engine apps.

## Databases for generative AI and vectors
tags: gcp-db.genai, gcp-db.choose
> - **AlloyDB AI**: `vector` (pgvector) plus **ScaNN** indexes (`alloydb_scann`), and `google_ml.embedding()` to create embeddings in SQL.
> - **Cloud SQL for PostgreSQL**: `pgvector` with **HNSW** indexes; `embedding()` from `google_ml_integration`.
> - **Spanner**: exact **KNN** functions and **ANN** with vector indexes and `APPROX_COSINE_DISTANCE` (Enterprise and Enterprise Plus).
> - **Firestore**: KNN vector search with a vector index and `find_nearest` (up to 2,048 dimensions). It doesn't create embeddings itself.

Keep vectors next to the operational data when results must be filtered by live attributes (stock, permissions, tenant). KNN is exact and fine for small sets; ANN trades a little recall for much lower latency at scale.

## Combining databases
tags: gcp-db.choose
> - **Datastream** replicates changes from MySQL, PostgreSQL, AlloyDB, Oracle, SQL Server, MongoDB and Spanner into **BigQuery** or Cloud Storage for analytics.
> - **Spanner change streams** (retention 1 to 30 days, default 7) feed Dataflow, Pub/Sub, Kafka or Datastream.
> - **Spanner Data Boost** runs analytics and exports on separate serverless compute, so BigQuery federated queries don't slow the OLTP workload.
> - Federated queries from BigQuery reach Cloud SQL, AlloyDB and Spanner without copying data.

A common pattern: Spanner or Cloud SQL for transactions, Memorystore as a cache in front, BigQuery fed by Datastream for reporting.
