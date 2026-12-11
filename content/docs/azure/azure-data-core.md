---
id: azure-data-core
title: Core data concepts (Azure Data Fundamentals)
platform: azure
summary: Structured, semi-structured and unstructured data, common file formats, kinds of data store, transactional vs analytical workloads, and the roles of database administrator, data engineer and data analyst.
verified: 2026-12
---
DP-900 opens with vocabulary: what shape data has, where it is kept, what kind of workload uses it and who does the work. Questions are short and conceptual; most hinge on one keyword.

## Ways to represent data
tags: azure.data-concepts
> - **Structured**: fixed schema, rows and columns, every row has the same fields (tables in a relational database, a CSV with a header).
> - **Semi-structured**: has some structure but fields can vary per record; self-describing (**JSON**, XML, key-value pairs).
> - **Unstructured**: no data model the store understands (**images, video, audio, PDFs, free-text documents**).
> - A JSON order with optional nested arrays is semi-structured, not unstructured.

| Kind | Schema | Examples | Typical store |
| --- | --- | --- | --- |
| Structured | Fixed, defined before data is written | Customer table, CSV with header | Azure SQL Database, Fabric Warehouse |
| Semi-structured | Flexible, per record | JSON documents, XML, key-value entities | Azure Cosmos DB, Azure Table storage |
| Unstructured | None | Photos, audio, video, scanned PDFs | Azure Blob Storage, OneLake files |

Schema-on-write (relational) checks data against the schema when it is saved; schema-on-read (data lake) applies a schema only when the files are queried.

## Data file formats
tags: azure.data-formats
> - **Delimited text** (CSV, TSV): human-readable, row-based, optional header line.
> - **JSON** and **XML**: human-readable, hierarchical, self-describing; JSON has largely replaced XML.
> - **Avro**: binary, **row-based**, schema stored as JSON in the header; good for streaming and record-at-a-time writes.
> - **Parquet** (and ORC): binary, **columnar**, compressed; best for analytical queries that read a few columns.
> - **Delta Lake**: Parquet files plus a **transaction log**, adding ACID transactions and versioning (the table format of Fabric and Azure Databricks).

BLOB (binary large object) is the generic term for binary data such as images or video that only the application interprets.

## Data stores and Azure datastores
tags: azure.data-formats, azure.data-concepts
> - **File stores** keep files (Azure Blob Storage, Azure Data Lake Storage, Azure Files, OneLake).
> - **Relational databases**: tables with keys and SQL (Azure SQL family, Azure Database for PostgreSQL / MySQL).
> - **Non-relational (NoSQL)**: **key-value**, **document**, **column-family** and **graph** stores (Azure Cosmos DB, Azure Table storage).
> - Analytical stores: data warehouse, data lake, lakehouse, eventhouse (Microsoft Fabric, Azure Databricks).

| Need | Azure choice |
| --- | --- |
| Images, video, backups, data lake files | Azure Blob Storage / Data Lake Storage |
| Shared drive mounted by VMs over SMB or NFS | Azure Files |
| Cheap key/attribute lookups at scale | Azure Table storage |
| Globally distributed JSON documents, low latency | Azure Cosmos DB for NoSQL |
| Relationships between entities (social graph) | Azure Cosmos DB for Apache Gremlin |
| Transactional relational app | Azure SQL Database |
| Open-source relational engine | Azure Database for PostgreSQL / MySQL |
| Enterprise analytics | Microsoft Fabric, Azure Databricks |

## Transactional and analytical workloads
tags: azure.data-workloads
> - **OLTP** (transactional): many small reads and writes, records business events as they happen, **normalized**, enforces **ACID**.
> - **ACID**: **Atomicity** (all or nothing), **Consistency** (valid state to valid state), **Isolation** (concurrent transactions don't interfere), **Durability** (committed changes survive failures).
> - **OLAP** (analytical): read-heavy, large aggregations over history, **denormalized** (star schema), refreshed in batches.
> - Typical flow: OLTP sources → ingest and transform (ETL/ELT) → analytical store → reports and dashboards.

Running heavy aggregate queries directly on an OLTP system slows the transactions it exists to serve, so analytics data is copied into a warehouse, lake or lakehouse.

## Roles for data workloads
tags: azure.data-roles
> - **Database administrator**: availability, performance, **backup and recovery**, security and user **permissions** of databases.
> - **Data engineer**: builds **ingestion pipelines**, cleans and transforms data, designs analytical stores, monitors data loads.
> - **Data analyst**: explores data, builds **semantic models**, **reports and visualizations** that answer business questions.
> - Other roles named in training: data scientist, data architect, AI engineer.

Match the verb: *grant access / restore a backup / tune a database* → DBA; *build a pipeline / load the lake* → data engineer; *build a report / find trends* → data analyst.
