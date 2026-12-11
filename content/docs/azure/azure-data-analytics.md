---
id: azure-data-analytics
title: Analytics workloads on Azure (Azure Data Fundamentals)
platform: azure
summary: Data ingestion and processing (ETL, ELT, pipelines), analytical stores (warehouse, lake, lakehouse), Microsoft Fabric and Azure Databricks, batch vs streaming, and real-time services (Event Hubs, Stream Analytics, Fabric Real-Time Intelligence).
verified: 2026-12
---
Large-scale analytics moves operational data into a store built for queries, then serves models and reports. DP-900 asks which service or pattern fits a short description.

## Ingestion and processing
tags: azure.analytics-ingest
> - **ETL**: transform before loading into the target; **ELT**: load raw data first, transform inside the target (common with data lakes and lakehouses).
> - **Pipelines** orchestrate activities (copy, transform, notebooks) and run on a schedule or on events.
> - **Azure Data Factory**: cloud data integration service (pipelines, linked services, datasets, integration runtime, mapping data flows).
> - **Data Factory in Microsoft Fabric**: the next generation, with pipelines, **Dataflow Gen2** (low-code transforms), **copy job** and **mirroring**; Microsoft recommends it for new integration work.

Mirroring in Fabric replicates an operational database (Azure SQL Database, Azure Cosmos DB, Snowflake and others) into OneLake in near real time, so analytics needs no hand-built pipeline.

## Analytical data stores
tags: azure.analytics-stores, modeling
> - **Data warehouse**: relational, SQL, schema-on-write, **star schema** of fact and dimension tables.
> - **Data lake**: files of any type in distributed storage, **schema-on-read**, processed by engines such as Apache Spark.
> - **Lakehouse**: lake files stored as **Delta** tables (ACID over Parquet) queried with Spark and SQL.
> - Fact tables hold numeric measures of events; dimension tables hold the entities you group by (customer, product, date). A **snowflake** schema adds tables for dimension hierarchies.

## Microsoft Fabric and Azure Databricks
tags: azure.analytics-services
> - **Microsoft Fabric**: a **SaaS** analytics platform; every tenant has one **OneLake** (built on ADLS, Delta/Parquet, shortcuts to external data).
> - Fabric workloads: **Data Factory**, **Data Engineering** (lakehouse, Spark notebooks), **Data Warehouse** (full T-SQL DDL/DML), **Data Science**, **Real-Time Intelligence**, **Databases** (SQL database in Fabric), **Power BI**, Fabric IQ.
> - The lakehouse's **SQL analytics endpoint** is **read-only** T-SQL over its Delta tables; writes with T-SQL need a warehouse.
> - **Azure Databricks**: Apache Spark-based data and AI platform on Azure with **Delta Lake**, **Unity Catalog** governance, notebooks and **SQL warehouses**.

## Batch and streaming data
tags: azure.realtime, streaming
> - **Batch**: data collected over time and processed together on a schedule; high latency (minutes to hours), large volumes, complex analysis.
> - **Streaming**: each event processed as it arrives; low latency (seconds or less), continuous, often over **time windows**.
> - Lambda architecture keeps a batch (cold) path and a stream (hot) path; Kappa uses a single stream path.
> - Stream pipeline: source → **ingestion** (event hub, eventstream) → **processing** → sink (store, dashboard, alert).

## Real-time analytics services
tags: azure.realtime, fabric.real-time
> - **Azure Event Hubs**: managed event ingestion for millions of events per second, **Kafka**-compatible, partitions, Capture to storage.
> - **Azure Stream Analytics**: managed stream processing with a **SQL-based** query language; inputs Event Hubs, IoT Hub, Blob; outputs SQL, Cosmos DB, Power BI and more.
> - **Fabric Real-Time Intelligence**: **Real-Time hub** (catalog of streams), **eventstreams** (no-code capture, transform, route), **eventhouse** with **KQL databases** (time-based event data, KQL), Real-Time dashboards and **Activator** (actions on conditions).
> - **Spark Structured Streaming** in Fabric or Azure Databricks for code-first streaming into Delta tables.
