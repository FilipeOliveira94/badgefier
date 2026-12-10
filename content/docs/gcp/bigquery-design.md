---
id: gcp-bigquery-design
title: BigQuery table design and loading
platform: gcp
summary: Datasets and locations, partitioning, clustering, nested and repeated fields, loading paths, Storage Write API, Dataform ELT, time travel and snapshots.
verified: 2026-12
---
BigQuery is the default analytical store on Google Cloud: serverless, columnar, separated storage and compute. Most design questions come down to **how the table is laid out** (partitioning, clustering, nesting) and **how data gets in** (load jobs, Storage Write API, transfers, Pub/Sub subscriptions).

## Datasets, locations and project layout
tags: gcp.bigquery, gcp.security
> - A dataset's **location is fixed at creation**; to move it, copy the dataset or recreate it.
> - Queries run **in the location of the data**; set the job location when you use the global endpoint.
> - `US` and `EU` are **multi-regions**, but the data sits in one region inside them: no automatic cross-region copy.
> - Separate **dev and prod** by project; group tables by access needs, because the dataset is the main unit of sharing.

Design pattern: one project per environment (dev, test, prod) and per team or domain where billing or quotas must be separated; datasets grouped by who reads them (raw, curated, reporting). Datasets carry the IAM grants, default table expiration, default CMEK key and the storage billing model (logical or physical).

## Partitioning
tags: gcp.bigquery, gcp.bq-perf
> - Three kinds: **time-unit column** (DATE, TIMESTAMP, DATETIME; hourly, daily, monthly, yearly), **ingestion time** (`_PARTITIONTIME`) and **integer range**.
> - Limit: **10,000 partitions per table**.
> - **Partition expiration** deletes whole old partitions automatically; **require partition filter** blocks queries that would scan every partition.
> - Partition pruning gives **exact cost estimates** before the query runs.

Prefer partitioning when queries filter on one date or integer column, partitions hold a reasonable amount of data (roughly 10 GB or more each) and you want to manage data by partition (expire, overwrite, load into one partition). Prefer clustering when filters use several columns, the column has high cardinality, or partitions would be tiny. Avoid date-sharded tables (`events_20260101`, ...): a partitioned table performs better and is easier to manage.

## Clustering
tags: gcp.bigquery, gcp.bq-perf
> - Up to **four clustering columns**; order matters: the first column sorts first.
> - Filters on clustered columns enable **block pruning**, so fewer bytes are scanned.
> - BigQuery **reclusters automatically** in the background at no cost to query capacity.
> - Adding clustering to an existing table only affects **new data**.

Clustering is a good first choice for tables over about 64 MB queried by filters on high-cardinality columns. Combine with partitioning: partition by date, cluster by `customer_id, product_id`. Unlike partitioning, the dry-run estimate is an upper bound; the real bytes scanned can be lower.

## Modeling: nested, repeated and denormalized data
tags: gcp.bigquery, modeling
> - BigQuery performs best with **denormalized** data; nested **STRUCT** and repeated **ARRAY** fields keep child rows with the parent and avoid joins.
> - A repeated RECORD is an array of structs (order lines inside an order row).
> - Use `UNNEST()` to turn array elements into rows.
> - Keep **star schemas** when dimensions change often or are shared widely; small dimensions join cheaply.

Normalization still has its place: slowly changing dimensions maintained in one table, or data that many fact tables share. A common exam cue: "orders with line items, queried together, joins are slow" → nest line items as a repeated record in the order table.

## Loading data
tags: gcp.bigquery, loading
> - **Load jobs** from Cloud Storage or local files: Avro, Parquet, ORC, CSV, JSON, Datastore/Firestore exports; wildcards in object names.
> - **Storage Write API** for streaming: the **default stream** is at-least-once; **committed** streams with offsets give **exactly-once**; **pending** streams commit atomically (batch).
> - **BigQuery Data Transfer Service**: scheduled managed loads from Cloud Storage, S3, Azure Blob, Redshift, Teradata, Snowflake, Google Ads, YouTube and SaaS apps; supports backfills; only into BigQuery.
> - **Pub/Sub BigQuery subscriptions** write messages straight to a table without a Dataflow job.

Self-describing formats (Avro, Parquet) carry their schema and types; CSV and JSON need a schema or autodetect. Use the Storage Write API (gRPC) for new streaming code; it is cheaper than the older streaming methods and supports exactly-once.

## ELT inside BigQuery: SQL, Dataform and data preparation
tags: gcp.bigquery, gcp.pipelines
> - **Dataform** manages SQL workflows in BigQuery: SQLX files, `ref()` dependencies, **assertions** for data quality, incremental tables, Git integration.
> - **Release configurations** compile code; **workflow configurations** schedule runs.
> - **BigQuery data preparation** uses Gemini to suggest cleaning and transformation steps as SQL; runs are scheduled through Dataform.
> - `MERGE` handles upserts and slowly changing dimensions in one statement.

Choose Dataform when transformations are SQL, the data is already in BigQuery and you want version control, testing and dependency ordering. Gemini in BigQuery can also generate SQL from natural language; review generated queries before you schedule them.

## Time travel, snapshots and clones
tags: gcp.bigquery, gcp.reliability
> - **Time travel**: query or restore any table state within the window (default **7 days**, configurable **2–7 days**) with `FOR SYSTEM_TIME AS OF`.
> - **Fail-safe**: another **7 days** after the window, not configurable; recovery only through Cloud Customer Care.
> - **Table snapshots** are read-only point-in-time copies; you pay only for data that differs from the base table.
> - **Table clones** are writable lightweight copies (good for test environments).

Use time travel to undo a bad `UPDATE` or recover a dropped table quickly; use scheduled snapshots when you need restore points older than the time travel window.
