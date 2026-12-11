---
id: azure-data-nonrelational
title: Non-relational data on Azure (Azure Data Fundamentals)
platform: azure
summary: Azure Blob Storage (blob types, access tiers), Data Lake Storage hierarchical namespace, Azure Files, Azure Table storage, and Azure Cosmos DB use cases, APIs and consistency levels.
verified: 2026-12
---
Non-relational storage on Azure is mostly **Azure Storage** (blobs, files, tables in a storage account) and **Azure Cosmos DB**.

## Azure Blob Storage and Data Lake Storage
tags: azure.storage
> - Object storage for unstructured data: account → **container** → **blob**.
> - Blob types: **block** (files, images, most data), **append** (logs, append-only writes), **page** (random access, VM disks/VHDs).
> - Access tiers for block blobs: **Hot** (frequent access), **Cool** (min 30 days), **Cold** (min 90 days), **Archive** (offline, min 180 days, must be **rehydrated** before reading, up to hours).
> - **Data Lake Storage** = Blob Storage with **hierarchical namespace** enabled: real directories, atomic rename, POSIX-style ACLs, Hadoop/Spark access (ABFS).

Archive cannot be the account default tier; it is set per blob. Lifecycle management policies can move blobs between tiers by age.

## Azure Files
tags: azure.storage
> - Fully managed **file shares** in the cloud, mounted concurrently over **SMB** (Windows, Linux, macOS) or **NFS** (Linux), and reachable through REST.
> - Use to replace or supplement on-premises **file servers** and for lift-and-shift apps that expect a shared drive.
> - **Azure File Sync** caches shares on Windows Server for fast local access.

## Azure Table storage
tags: azure.storage
> - NoSQL **key/attribute** store for structured, non-relational data; **schemaless** (rows in one table can have different properties).
> - Each entity has a **PartitionKey** (groups entities, scale and fast lookups), a **RowKey** (unique within the partition) and a Timestamp.
> - No joins, foreign keys or stored procedures; cheap at large scale.
> - **Azure Cosmos DB for Table** is the premium upgrade path (global distribution, automatic secondary indexes).

## Azure Cosmos DB use cases
tags: azure.cosmos
> - Fully managed **NoSQL** (and vector) database for operational data with **single-digit millisecond** responses.
> - Turnkey **global distribution** to any Azure region, optional **multi-region writes**, automatic indexing, elastic scale of throughput and storage.
> - Throughput in **request units (RU/s)**: provisioned, autoscale or **serverless** (spiky, unpredictable traffic).
> - Fits IoT and telematics, retail catalogs, gaming, social, personalization and AI apps; poor fit for heavy analytics (use Fabric) or highly relational apps (use Azure SQL).
> - Five consistency levels from strongest to weakest: **Strong, Bounded staleness, Session, Consistent prefix, Eventual**.

## Azure Cosmos DB APIs
tags: azure.cosmos
> - **NoSQL**: native API, JSON documents, queried with a **SQL-like** syntax (formerly the SQL API).
> - **MongoDB**: MongoDB drivers and MQL, BSON documents. For full MongoDB compatibility Microsoft now points to **Azure DocumentDB**, a separate service.
> - **Table**: key-value, same model as Azure Table storage (PartitionKey, RowKey).
> - **Apache Cassandra**: **column-family**, queried with CQL.
> - **Apache Gremlin**: **graph** of vertices and edges, queried with Gremlin.

Pick the API by the application you already have: existing Cassandra app → Cassandra API; existing Table storage app → Table API; graph relationships → Gremlin; new app → NoSQL.
