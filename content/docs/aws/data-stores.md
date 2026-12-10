---
id: aws-data-stores
title: Data stores and the catalog on AWS
platform: aws
summary: Choosing S3, Redshift, DynamoDB or RDS; S3 storage classes and lifecycle; Redshift distribution and sort keys; Glue Data Catalog and crawlers.
verified: 2026-12
---
Store choice follows **access pattern**: key lookups → DynamoDB; analytics over large data → Redshift or S3 + Athena; transactional relational → RDS/Aurora; cheapest durable raw storage → S3.

## Choosing a store
tags: aws.storage, modeling
> - **S3**: data lake storage, any format, cheapest; query with Athena/Spectrum/EMR.
> - **Redshift**: columnar warehouse for complex SQL analytics and BI at scale; Serverless or provisioned.
> - **DynamoDB**: single-digit-ms key-value access at any scale; design keys for access patterns; TTL deletes items.
> - **RDS/Aurora**: OLTP relational workloads.
> - **OpenSearch**: search and log analytics.

## S3 storage classes and lifecycle
tags: aws.storage
> - Standard → Standard-IA (infrequent, retrieval fee) → Glacier Instant/Flexible/Deep Archive (colder, cheaper, slower).
> - **Intelligent-Tiering** moves objects automatically when access is unpredictable.
> - **Lifecycle rules** transition or expire objects by age/prefix/tag; versioning + noncurrent-version rules control old versions.

Deep Archive retrieval takes hours; Glacier Instant Retrieval returns in milliseconds. Use lifecycle expiration to meet retention limits ("delete after 7 years") and transitions to cut cost.

## Redshift design
tags: aws.redshift, modeling, sql
> - **Distribution style**: KEY (co-locate join keys), ALL (small dimensions copied to every node), EVEN, AUTO.
> - **Sort keys** speed range filters (often date); zone maps skip blocks.
> - Load with **COPY** from S3 (parallel, many files), not row-by-row INSERTs.
> - **Spectrum** queries S3 data from Redshift; **materialized views** precompute aggregates; **data sharing** shares live data across clusters.

Large joins between big tables on the same key → KEY distribution on that key. Small dimensions → ALL. VACUUM and ANALYZE are automatic in most cases; workload management (WLM) and concurrency scaling handle spikes. Redshift Serverless bills per RPU-hour of use.

## Glue Data Catalog and crawlers
tags: aws.catalog
> - The **Data Catalog** is the Hive-compatible metastore for Athena, Glue, EMR and Redshift Spectrum.
> - **Crawlers** infer schemas and add partitions; schedule them or use partition projection / `MSCK REPAIR TABLE` / `ALTER TABLE ADD PARTITION`.
> - New partitions not visible in Athena → the catalog doesn't know them yet.

Schema changes in source files are picked up by crawlers according to their schema change policy. Lake Formation adds fine-grained permissions on catalog resources.

## Vector stores and indexes
tags: aws.storage, modeling
> - **Aurora PostgreSQL + pgvector** stores embeddings next to relational data; **HNSW** indexes give fast approximate search.
> - **HNSW**: graph index, more memory, no training step, accepts live inserts, recall tuned at query time (`hnsw.ef_search`).
> - **IVFFlat**: clusters vectors with k-means at build time, less memory, needs existing data and a rebuild when data drifts.
> - **Bedrock knowledge bases** chunk documents, embed each chunk and write vectors to a store; **sync** the data source after changes.

Vectorization turns text (or images) into numeric embeddings so similar items sit close together. Chunking strategy matters: fixed-size chunks with overlap are the default style, **hierarchical** chunking matches small child chunks but returns their larger parent for context, and **semantic** chunking splits by meaning. A knowledge base sync is incremental: only added, changed or deleted files are processed.

For fast key/value access as a durable primary database, **Amazon MemoryDB** keeps data in memory with a Multi-AZ transaction log (microsecond reads). **DAX** is a read cache in front of DynamoDB.

## Open table formats, locks and remote access
tags: aws.storage, aws.redshift, aws.catalog
> - **Iceberg** schema changes (add, drop, rename, reorder, safe type promotion) are metadata-only.
> - Compact Iceberg tables with Athena `OPTIMIZE ... REWRITE DATA USING BIN_PACK` or the Glue **table optimizers** (compaction, snapshot retention, orphan file deletion).
> - Redshift: find lock holders in **STV_LOCKS**, end a session with `PG_TERMINATE_BACKEND`; use `LOCK` to serialize conflicting writers.
> - **Federated query** reads live RDS/Aurora PostgreSQL and MySQL data from Redshift; **Spectrum** reads S3.

A Glue ETL job can add partitions to the Data Catalog while it writes (`enableUpdateCatalog` plus `partitionKeys`), so no crawler run is needed. EMR clusters can use the Glue Data Catalog as their Hive metastore so tables outlive transient clusters and are shared with Athena and Spectrum. **Redshift COPY JOB** (auto-copy) loads new files from an S3 prefix automatically, each file once. Schema conversion between engines uses **DMS Schema Conversion** (managed, built on the AWS SCT engine) or the AWS SCT desktop tool.

## Business catalog and lineage
tags: aws.catalog, aws.governance
> - **SageMaker Catalog** (in SageMaker Unified Studio) is the business catalog: producers **publish** assets, consumers **subscribe**, publishers approve.
> - Subscribing for **This Project** grants the project role, so members and scheduled workflows can use the data.
> - **Data lineage** in SageMaker Unified Studio is OpenLineage-compatible and captures flows from Glue, Redshift and other sources.
> - **SageMaker ML Lineage Tracking** records the datasets, jobs and models of ML workflows.

Domains are split into **domain units** (business units) that carry authorization policies, such as who may create projects or glossaries. Projects group people, data and compute.
