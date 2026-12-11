---
id: gcp-storage
title: Choosing storage on Google Cloud
platform: gcp
summary: Cloud Storage classes, lifecycle, Autoclass, locations and retention; Bigtable, Spanner, Cloud SQL and AlloyDB; lakes with Lakehouse (BigLake) tables, Iceberg, Omni and Knowledge Catalog.
verified: 2026-12
---
Pick storage by **access pattern**: analytics scans → BigQuery; files and raw lake data → Cloud Storage; huge key lookups at low latency → Bigtable; relational transactions → Cloud SQL, AlloyDB or Spanner.

## Database choice
tags: gcp.storage, gcp-db.choose
> - **Bigtable**: wide-column NoSQL, high throughput, low latency, **time series and IoT**, key lookups and range scans; no joins; scale by nodes.
> - **Spanner**: relational, **horizontally scalable**, strongly consistent, multi-region with **99.999%** availability.
> - **Cloud SQL**: managed MySQL, PostgreSQL, SQL Server for regional OLTP and lift-and-shift apps.
> - **AlloyDB**: PostgreSQL-compatible with a **columnar engine** for analytics on live transactional data and read pools.

| Requirement | Pick |
|---|---|
| Petabytes of sensor readings, read by device and time | Bigtable |
| Global orders with ACID transactions | Spanner |
| Existing MySQL app, one region | Cloud SQL |
| PostgreSQL app that also runs heavy reports | AlloyDB |
| SQL analytics over TBs | BigQuery |

## Bigtable design
tags: gcp.storage, gcp-db.perf
> - Design the **row key** for your reads; reads by key, prefix or range are fast, everything else scans.
> - Avoid **hotspots**: don't start keys with a timestamp or sequential ID; lead with a high-cardinality value (device ID), reverse sequential IDs.
> - Atomicity is **per row** only; group related columns in **column families** (garbage collection is per family).
> - **Replication** across clusters is eventually consistent; **app profiles** route traffic (single-cluster to isolate batch analytics, multi-cluster for failover).

## Cloud Storage classes and lifecycle
tags: gcp.storage, gcp.cost
> - Classes: **Standard** (no minimum), **Nearline** (30-day minimum), **Coldline** (90), **Archive** (365); colder classes add retrieval fees.
> - **Lifecycle rules**: `Delete`, `SetStorageClass`, `AbortIncompleteMultipartUpload`, with conditions such as `age`, `createdBefore`, `numNewerVersions`, `isLive`, `matchesPrefix`; actions run asynchronously.
> - **Autoclass** moves each object by its access (30 days → Nearline, optionally on to Coldline and Archive) with no retrieval or early deletion fees; use it when access is unpredictable.
> - Autoclass can't be combined with lifecycle `SetStorageClass` rules.

## Locations, durability and retention
tags: gcp.storage, gcp.reliability
> - **Region**: cheapest, zone-redundant. **Dual-region**: two named regions, optional **turbo replication** (15-minute RPO). **Multi-region**: US, EU, ASIA.
> - **Object Versioning** keeps noncurrent versions; **soft delete** keeps deleted objects for a retention period.
> - **Retention policy** blocks deletion until objects reach an age; **locking** it is irreversible (can only be extended); max 100 years.
> - **Event-based holds** block deletion until released.

Compliance cue: "records must be kept unchanged for 7 years and nobody may delete them" → bucket retention policy, then lock it.

## Data lakes: Lakehouse tables, Iceberg and Omni
tags: gcp.lake
> - **BigLake tables** (the BigLake product is now called **Lakehouse**) query files in Cloud Storage, S3 or Azure Blob with row/column security and **access delegation**: users need access to the table, not the bucket.
> - **Apache Iceberg managed tables** in BigQuery keep Parquet data in **your bucket** in open Iceberg format with full DML and streaming; other engines read the same copy.
> - **Metadata caching** speeds queries over many files; **object tables** expose unstructured files to SQL.
> - **BigQuery Omni** runs queries where the data lives in AWS or Azure, avoiding egress of raw data.

Portability cue: "must stay readable by Spark and other engines, avoid lock-in" → Iceberg on Cloud Storage. "Data must stay in AWS" → Omni.

## Governance with Knowledge Catalog (formerly Dataplex)
tags: gcp.governance, gcp.lake
> - **Knowledge Catalog** (renamed from Dataplex Universal Catalog in April 2026; API and IAM names still say Dataplex) indexes metadata across BigQuery, Cloud Storage, databases and more, with semantic search.
> - **Data profiling scans** compute null %, distinct %, top values, min/max; **data quality scans** apply rules (non-null, range, regex, uniqueness, SQL) on a schedule, incrementally if needed.
> - **Data lineage** is captured automatically for BigQuery jobs and can be sent by Managed Airflow, Spark and Dataflow; kept **30 days**.
> - **Business glossary**, **aspects** and **data products** support a federated (data mesh) model: domains own data, central teams set standards.

Monitoring a lake: quality scan results to BigQuery plus alerts through Cloud Logging; cost controls through lifecycle rules, Autoclass and partitioned external data.
