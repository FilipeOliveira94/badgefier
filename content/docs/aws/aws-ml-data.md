---
id: aws-ml-data
title: Collecting, storing and transforming data for ML on AWS
platform: aws
summary: Storage and formats for training data, SageMaker AI input modes, streaming ingestion, vector stores, Feature Store and the transformation tools (Glue, DataBrew, EMR, Data Wrangler in Canvas).
verified: 2026-12
---
Most ML data on AWS lands in **Amazon S3** first. From there it is transformed with Glue, EMR or Data Wrangler, stored as features in **SageMaker Feature Store**, read by training jobs, or embedded into a vector store for retrieval augmented generation (RAG).

## Storage and file formats for ML data
tags: aws.ml-data, aws.storage
> - **S3** is the default home for training data, model artifacts and batch inference input and output.
> - Columnar **Parquet** or **ORC** suit analytics and column-subset reads; **CSV** and **JSON Lines** suit row streaming and many built-in algorithms.
> - The dataset must be in the **same Region** as the training job.
> - **EFS** and **FSx for Lustre** serve data that already lives there or needs very high throughput.

| Need | Choice |
| --- | --- |
| Cheap, durable, any size | Amazon S3 (lifecycle rules to colder classes) |
| Shared POSIX file system already in use | Amazon EFS (job runs in a VPC) |
| Highest throughput and IOPS for large training sets and checkpoints | Amazon FSx for Lustre (VPC and subnet in the file system's AZ) |
| Low-latency key lookups (user profiles, features) | DynamoDB, ElastiCache, Feature Store online store |
| Relational source data | RDS or Aurora, extracted with Glue or SQL |

Partition data by the columns you filter on and avoid many tiny files: both lower scan cost in Athena and speed up Spark jobs.

## How training jobs read data
tags: aws.ml-data
> - **File mode** (default) copies the whole dataset to the instance before training starts.
> - **Fast File mode** streams S3 objects through a POSIX interface, so training starts at once; good for large datasets with sequential reads.
> - **Pipe mode** is legacy; AWS recommends Fast File instead.
> - Slow start-up with a huge dataset in File mode is the classic sign to switch to Fast File or FSx for Lustre.

File mode also supports manifests and sharding by S3 key across instances. When a job fails with a full disk, either increase the volume size, shard the data, or stop copying it (Fast File).

## Streaming data for ML
tags: aws.ml-data, streaming
> - **Kinesis Data Streams**: ordered shards, replay, several consumers.
> - **Amazon Data Firehose**: managed delivery to S3, Redshift or OpenSearch, with buffering and **Parquet or ORC conversion**.
> - **Managed Service for Apache Flink**: stateful stream processing (windows, joins) before features are written.
> - **Amazon MSK** for Apache Kafka workloads; **Lambda** for light per-record transforms.

A common pattern: events flow through Kinesis, Flink or Lambda computes rolling aggregates, and the results are written to the Feature Store online store for real-time inference while Firehose archives raw events to S3 for retraining.

## Vector stores for AI applications
tags: aws.ml-data, aws.vector
> - **OpenSearch Serverless** vector collections: managed k-NN search, hybrid (keyword plus vector) search, binary vectors.
> - **Aurora PostgreSQL with pgvector**: vectors next to relational data, SQL filters.
> - **Amazon S3 Vectors**: lowest-cost vector storage for large, infrequently queried indexes, sub-second queries.
> - Index dimension must match the **embedding model** (for example Titan Text Embeddings V2: 256, 512 or 1,024).

Bedrock Knowledge Bases can create the index for you (quick create) or use one you built. Other supported stores include OpenSearch managed clusters, Neptune Analytics (GraphRAG), Pinecone, Redis Enterprise Cloud and MongoDB Atlas. S3 Vectors stores float embeddings only and has per-vector metadata limits, so very large hierarchical chunks can fail ingestion there.

## SageMaker Feature Store
tags: aws.ml-features
> - A **feature group** has a **record identifier** and an **event time** feature.
> - **Online store**: low-latency reads of the latest value for real-time inference (`GetRecord`, `BatchGetRecord`).
> - **Offline store**: historical records in S3 (Glue or **Iceberg** table format) for training and batch scoring; query with Athena.
> - Ingest with **PutRecord** (streaming) or batch ingestion from Spark, Data Wrangler or Processing jobs.

With both stores enabled they stay in sync, which avoids training-serving skew. Online storage types: `Standard`, `Standard_V2` (adds partial updates with `UpdateRecord`, which rejects an update with an older event time) and `InMemory` (ElastiCache-backed, lowest latency, also supports `UpdateRecord`, online only, no offline store). Every online store keeps only the record with the latest event time. Use the offline store for point-in-time correct training sets: join labels to features as they were at the label's event time.

## Transformation tools
tags: aws.ml-features, aws.transform
> - **AWS Glue** (serverless Spark) for large joins and merges from many sources.
> - **Glue DataBrew**: no-code recipes and data profiling for analysts.
> - **EMR** or **EMR Serverless** for custom Spark at scale.
> - **Data Wrangler in SageMaker Canvas**: visual data flows with hundreds of built-in transforms, exportable to a Processing job or pipeline.

Pick by who maintains the flow and the data size: visual tools for exploration, Glue or EMR jobs for scheduled, large pipelines. Streaming transforms use Lambda or Flink.

## Feature engineering techniques
tags: aws.ml-features, ml-prep
> - **Standardization** (z-score) and **min-max scaling** put numeric features on comparable ranges for distance and gradient-based models.
> - **Log transform** reduces right skew; **binning** turns a continuous value into ranges.
> - **One-hot encoding** for low-cardinality categories; target or hashing encoding for high cardinality.
> - **Feature splitting**: split a timestamp into hour and weekday, or an address into city and postcode.

Fit scalers and encoders on the training split only and reuse them for validation, test and inference; fitting on all data leaks information. Tree-based models (XGBoost) rarely need scaling; linear models, k-NN and neural networks do.
