---
id: gcp-processing
title: Choosing and running processing services on Google Cloud
platform: gcp
summary: Dataflow vs Managed Service for Apache Spark (Dataproc) vs Data Fusion vs BigQuery SQL; cluster design, serverless Spark, autoscaling, secondary workers, workflow templates, shared Hive metadata; networking and encryption for pipelines.
verified: 2026-12
---
Google renamed several products in 2026. The exam guide (December 2025) still uses the old names, so learn both: **Dataproc** is now **Managed Service for Apache Spark** (on clusters, or serverless, formerly Dataproc Serverless / Serverless for Apache Spark); **Cloud Composer** is **Managed Service for Apache Airflow**.

## Choosing a processing service
tags: gcp.pipelines, gcp.spark
> - **Dataflow** (Apache Beam): serverless, autoscaling, one model for **batch and streaming**; best for new pipelines and event-time streaming.
> - **Managed Service for Apache Spark** (Dataproc): existing **Spark/Hadoop/Hive** code, lift and shift with minimal changes, open-source ecosystem.
> - **Cloud Data Fusion**: visual, **no-code** pipelines (CDAP), many connectors and plugins; runs on ephemeral Spark clusters.
> - **BigQuery SQL / Dataform**: ELT when data is already in BigQuery and logic is SQL.

| Need | Pick |
|---|---|
| Streaming with windows, late data | Dataflow |
| Migrate on-prem Spark jobs fast | Managed Spark (Dataproc) |
| Business users build pipelines in a UI | Data Fusion |
| SQL transformations with tests and Git | Dataform |
| Spark without managing clusters | Managed Spark serverless |

## Managed Spark clusters
tags: gcp.spark, gcp.cost
> - Clusters start in about **90 seconds**, billed **per second** (1-minute minimum).
> - Store data in **Cloud Storage** (`gs://`) through the preinstalled connector, not HDFS: data outlives the cluster, so clusters can be **ephemeral**.
> - **Secondary workers** are compute-only (no HDFS); preemptible by default, **Spot** VMs cost less; keep preemptible workers under about half the cluster.
> - **Autoscaling policies** scale workers; scale secondary workers and keep primary workers fixed; set a graceful decommission timeout longer than your longest job.

Autoscaling is not recommended for clusters that rely on on-cluster HDFS, for Spark Structured Streaming, or for idle clusters (use **scheduled deletion**: idle time 5 minutes to 14 days, or a fixed time or maximum age).

## Ephemeral vs persistent clusters
tags: gcp.spark, gcp.cost
> - **Job-scoped (ephemeral)** clusters: create, run, delete. Lowest cost, isolation per job, sized per workload.
> - **Workflow templates** with a **managed cluster** create a cluster, run a DAG of jobs and delete it; a **cluster selector** uses an existing labeled cluster instead.
> - **Persistent** clusters suit interactive notebooks or many short jobs where start time matters; control cost with autoscaling and idle deletion.
> - The **Lakehouse runtime catalog** (formerly BigLake metastore) keeps Hive metadata outside the clusters, shared by ephemeral clusters and BigQuery. It replaces **Dataproc Metastore**, now deprecated.

**Serverless** Spark (batches and interactive sessions in BigQuery Studio notebooks or Jupyter) removes cluster management entirely: you submit PySpark, Spark SQL, R or Scala/Java and pay only while it runs.

## Cloud Data Fusion
tags: gcp.pipelines
> - Graphical pipeline studio (sources, transforms, sinks), **Wrangler** for interactive data preparation, plugin Hub.
> - Editions: Developer, Basic, Enterprise.
> - Pipelines execute on ephemeral Managed Spark clusters created per run.

Good when the team prefers low-code and needs many prebuilt connectors; not the best fit for complex event-time streaming.

## Data cleansing and validation in pipelines
tags: gcp.pipelines, gcp.reliability
> - Validate early: schema checks at ingestion, **dead-letter outputs** for bad records, never silently drop data.
> - **Dataform assertions** and **Knowledge Catalog data quality scans** check uniqueness, nulls, ranges and custom SQL.
> - Deduplicate on a business key with `ROW_NUMBER()` or `MERGE` when sources are at-least-once.
> - Keep raw data unchanged so you can reprocess after fixing logic.

Tools for cleaning named in the exam guide: Dataform, Dataflow, Data Fusion and LLM-generated SQL (Gemini in BigQuery, data preparation). For AI-based enrichment use BigQuery generative AI functions or Dataflow `RunInference`.

## Networking and encryption for pipelines
tags: gcp.networking, gcp.security
> - Workers without external IPs need **Private Google Access** on the subnet to reach Google APIs.
> - Dataflow: set the **subnetwork** (network is inferred); for **Shared VPC** use the full subnet URL and give the Dataflow service account **Compute Network User**.
> - The subnet IP range caps worker count; leave room for autoscaling.
> - Data is encrypted at rest and in transit by default; use **CMEK** on Dataflow jobs, Managed Spark clusters, buckets and datasets when you must control keys.

On-premises sources connect over Cloud VPN or Cloud Interconnect; Datastream and Database Migration Service support private connectivity to source databases.
