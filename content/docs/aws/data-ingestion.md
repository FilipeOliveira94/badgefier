---
id: aws-data-ingestion
title: Data ingestion and transformation on AWS
platform: aws
summary: Kinesis vs Firehose vs MSK, DMS for CDC, AppFlow, Glue jobs and bookmarks, EMR, Lambda and Athena for transformation.
verified: 2026-12
---
Pick the ingestion service by **source** (stream, database, SaaS, files) and **latency** (seconds vs minutes vs batch). Pick the transform engine by **size** and **how much you want to manage**.

## Streaming ingestion
tags: aws.ingestion, streaming
> - **Kinesis Data Streams**: you write the consumers; shards; replay within retention; ordering per partition key.
> - **Amazon Data Firehose**: no consumers to write; buffers by size/time, then delivers to S3, Redshift, OpenSearch, HTTP; can convert to Parquet.
> - **Amazon MSK**: managed Apache Kafka when you need Kafka APIs or ecosystem.
> - Hot shard → better partition key; throughput errors → more shards or on-demand mode.

| Need | Service |
| --- | --- |
| Custom real-time consumers, replay, ordering by key | Kinesis Data Streams |
| Land a stream in S3/Redshift with no code, near real time (buffered) | Amazon Data Firehose |
| Existing Kafka producers/consumers | Amazon MSK |
| Stream processing with SQL/Java (windows, joins) | Amazon Managed Service for Apache Flink |

Kinesis Data Streams capacity is per shard (writes ~1 MB/s or 1,000 records/s per shard). `ProvisionedThroughputExceededException` means a shard is hot or capacity is too low: choose a higher-cardinality partition key, add shards, or switch to on-demand mode. Enhanced fan-out gives each consumer its own read throughput.

Firehose buffers records until a size or time threshold, so latency is seconds to minutes. It can transform records with Lambda and convert JSON to Parquet/ORC using a Glue table schema, and it supports dynamic partitioning of S3 prefixes.

## Database and SaaS ingestion
tags: aws.ingestion, loading
> - **AWS DMS**: full load + **CDC** from relational sources to S3, Redshift, Kinesis…
> - **AppFlow**: SaaS (Salesforce, SAP, Zendesk…) to S3/Redshift, scheduled or event-driven.
> - **DataSync**: bulk file transfer from on-premises/NFS/SMB to S3; **Snow Family** (Snowball Edge) for offline petabytes, closed to new customers.
> - **Zero-ETL integrations** (Aurora/RDS/DynamoDB → Redshift) replicate without pipelines.

DMS replication tasks run full load, CDC only, or full load + CDC. CDC reads the source's transaction log (binlog, WAL…), so the source must have logging configured. To land changes in S3 as files, use an S3 target endpoint; for streaming consumers, a Kinesis target.

## Transformation engines
tags: aws.transform, loading
> - **AWS Glue** (serverless Spark/Python): ETL jobs, **job bookmarks** for incremental runs, DynamicFrames, Glue Studio.
> - **Amazon EMR**: managed Spark/Hive/Presto clusters when you need full control or long-running clusters; EMR Serverless for no cluster management.
> - **AWS Lambda**: small, event-driven transforms (max 30 minutes per on-demand invocation; 15 before November 2026).
> - **Athena CTAS/INSERT INTO**: SQL transforms that write Parquet to S3.

Glue job bookmarks remember what a job already processed (for S3: by file; for JDBC: by bookmark keys), so reruns only process new data. Scale Glue with worker type (G.1X, G.2X…) and number of workers; enable auto scaling. Out-of-memory errors in Glue/EMR usually mean skew, too few/too small workers, or collecting data to the driver.

Lambda suits per-file or per-event logic (for example, triggered by an S3 event). Long-running or large jobs belong in Glue, EMR or Step Functions-coordinated steps.

## File formats and partitioning
tags: aws.storage, modeling
> - **Parquet/ORC**: columnar, compressed, best for Athena/Redshift Spectrum/Glue scans.
> - Partition S3 prefixes by columns used in filters (for example `dt=2026-12-10/`); keep files ~128 MB–1 GB.
> - Too many small files slow every engine: compact them (Glue job, Athena CTAS, Firehose buffering).

Athena bills by data scanned, so columnar formats plus partitions plus compression cut cost and time. Partition projection avoids crawler runs for predictable partition schemes.

## Lambda with streams and event-driven patterns
tags: aws.ingestion, streaming
> - Kinesis event source mapping: **BatchSize**, **ParallelizationFactor** (up to 10 batches per shard), **BisectBatchOnFunctionError**, **ReportBatchItemFailures**, on-failure destination (SQS/SNS).
> - Starting position: `TRIM_HORIZON`, `LATEST` or `AT_TIMESTAMP` (replay from a time within retention).
> - **Tumbling windows** carry state between invocations for windowed aggregates (stateful processing).
> - Fan-out: **SNS topic → SQS queue per consumer**; fan-in: cross-account CloudWatch Logs subscriptions to one stream.

Throttling: retry with exponential backoff and jitter (DynamoDB, Kinesis), put **RDS Proxy** in front of RDS for connection bursts, buffer with **SQS** and move poison messages to a **dead-letter queue**. Allowlisting: a NAT gateway's Elastic IP gives private-subnet jobs one stable outbound IP; security group inbound rules allow specific CIDRs. Glue jobs in a VPC need a **self-referencing** inbound rule on their security group. **EventBridge Pipes** connect a source (such as SQS or a DynamoDB stream) to a target with filtering and enrichment.

## Containers, LLMs and data APIs
tags: aws.transform
> - Long container jobs without servers → **ECS on Fargate**; Spark on an existing EKS cluster → **EMR on EKS**.
> - Large offline LLM jobs → **Bedrock batch inference** (input and output in S3); LLM calls from SQL → **Redshift ML** with Bedrock.
> - Data APIs → **API Gateway + Lambda**, with usage plans for per-client throttling; ODBC/JDBC drivers connect SQL tools.
> - Lambda: `/tmp` up to 10,240 MB, EFS for shared files, provisioned concurrency against cold starts, arm64 for price-performance.

Redshift loads fastest from many similar-size files (a multiple of the slice count, 1 MB–1 GB compressed). A Glue driver OOM with many small files is fixed by grouping input files.
