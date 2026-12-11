---
id: gcp-cdl-data
title: Data transformation with Google Cloud (Cloud Digital Leader)
platform: gcp
summary: Business-level data topics for the Cloud Digital Leader exam: the value of data, data types, databases versus warehouses and lakes, the data supply chain, governance, choosing Google Cloud data products, storage classes, database migration, Looker and streaming pipelines.
verified: 2026-12
---
Data questions on this exam describe a business need ("global inventory that must never disagree", "dashboards for every store manager") and ask which product or idea fits. Learn each product's one-line purpose.

## Why data matters
tags: gcp.cdl-data
> - Data turns into **insights** (what happened and why), **real-time decisions**, **trends and forecasts**, and is the fuel for **AI**.
> - Value comes from **current data** you already hold, **new data** you start collecting, and **external data** you source.
> - **First-party** data: collected directly from your own customers. **Second-party**: another organization's first-party data shared with you. **Third-party**: aggregated by a provider with no direct link to you.
> - **Structured** (rows and columns), **semi-structured** (JSON, logs with tags) and **unstructured** (images, audio, documents, free text) data all hold value; the cloud makes unstructured data usable at scale.

Most organizational data is unstructured, and much of it was never analyzed. Cloud storage and AI services (vision, speech, language, Gemini) can extract meaning from it.

## Databases, data warehouses and data lakes
tags: gcp.cdl-data
> - **Database**: stores current data for an application's day-to-day transactions (orders, accounts).
> - **Data warehouse**: stores cleaned, structured, historical data from many sources for **analysis and reporting** (BigQuery).
> - **Data lake**: stores **raw data of any type** at low cost until it is needed (often Cloud Storage).
> - A **lakehouse** combines lake storage with warehouse-style querying and governance.

| Question | Store |
|---|---|
| Record each sale as it happens | Database |
| Compare five years of sales by region | Data warehouse |
| Keep raw clickstream, images and logs for future use | Data lake |

## The data supply chain
tags: gcp.cdl-data
> - **Genesis**: data is created (a purchase, a sensor reading).
> - **Collection**: it is captured and ingested.
> - **Processing**: it is cleaned, transformed and combined.
> - **Storage**: it lands in a database, warehouse or lake.
> - **Analysis**: queries, BI and ML find patterns.
> - **Activation**: insights trigger action, such as a personalized offer or an automated alert.

A pipeline that stops at analysis, with nobody acting on the results, has not delivered value. Activation is the step that closes the loop.

## Data governance and openness
tags: gcp.cdl-data
> - **Data governance** = policies, roles and processes that keep data **secure, accurate, available and compliant**: who owns it, who can see it, how quality is checked, how long it is kept.
> - Good governance builds **trust** in data and makes self-service analytics safe.
> - **Data silos** (data locked in separate systems) block a complete view; **open formats and interoperable services** break silos and avoid **vendor lock-in**.

Google Cloud supports governance with catalogs and lineage (Knowledge Catalog, formerly Dataplex Universal Catalog), IAM and policy tags, and data quality scans.

## Choosing Google Cloud data products
tags: gcp.cdl-data
> - **Cloud Storage**: object storage for any file (images, video, backups, data lake).
> - **Cloud SQL**: managed **MySQL, PostgreSQL and SQL Server** for standard relational apps.
> - **AlloyDB**: PostgreSQL-compatible database for demanding transactional and mixed analytical workloads.
> - **Spanner**: relational database with **global scale and strong consistency**, high availability.
> - **Bigtable**: wide-column **NoSQL** for huge volumes with low latency (IoT, time series, personalization).
> - **Firestore**: serverless **document NoSQL** for mobile and web apps, with real-time sync.
> - **BigQuery**: serverless data warehouse and analytics engine.

| Scenario | Product |
|---|---|
| Lift an existing MySQL app with minimal change | Cloud SQL |
| Bank ledger used worldwide, must stay consistent | Spanner |
| Billions of sensor readings per day, fast lookups by key | Bigtable |
| Mobile app that syncs user profiles in real time | Firestore |
| Petabyte-scale SQL analytics without managing servers | BigQuery |
| Store product photos and backup archives | Cloud Storage |

**Relational** databases use tables with fixed schemas and **SQL**; **non-relational (NoSQL)** databases use flexible models (documents, key-value, wide-column) and scale out easily. **Object storage** keeps whole files with metadata, addressed by name.

## Cloud Storage classes
tags: gcp.cdl-data
> - **Standard**: frequently accessed ("hot") data; highest storage price, no retrieval fee.
> - **Nearline**: accessed about once a month (30-day minimum).
> - **Coldline**: accessed about once a quarter (90-day minimum).
> - **Archive**: accessed less than once a year (365-day minimum); lowest storage price, highest access cost.
> - **Autoclass** moves each object to the right class automatically based on access, for unpredictable patterns.

All classes have the same low latency (milliseconds) and durability; they differ in price for storing and for reading.

## Migrating and modernizing databases
tags: gcp.cdl-data
> - **Rehost** a database on VMs (Compute Engine) for full control and minimal change.
> - **Move to a managed service** (Cloud SQL, AlloyDB) to drop patching and backups work; **Database Migration Service** helps move MySQL, PostgreSQL, SQL Server and Oracle sources.
> - **Modernize** to a cloud-native database (Spanner, Firestore) when the app needs global scale or a new data model.
> - Move warehouse workloads to **BigQuery** with the BigQuery Migration Service.

## Looker and business intelligence
tags: gcp.cdl-analytics
> - **Looker** is Google Cloud's BI platform with a **semantic layer (LookML)**: metrics are defined once, so everyone uses the same numbers.
> - It **democratizes data**: business users explore governed data and build dashboards themselves, also with natural-language questions (Gemini in Looker).
> - Looker queries **BigQuery** directly, so reports and dashboards show fresh data; insights can be **embedded** into apps and workflows or trigger actions.

BI answers "what happened and why" for people; ML predicts or automates. A shared semantic layer stops teams from reporting different numbers for the same metric.

## Streaming analytics and data pipelines
tags: gcp.cdl-analytics
> - **Streaming analytics** processes events **as they arrive**, so a business can react in seconds (fraud alerts, live inventory, personalized offers) instead of waiting for a nightly batch.
> - **Pub/Sub**: messaging service that **ingests and distributes events** between systems.
> - **Dataflow**: serverless service that **transforms data in streaming and batch** pipelines (Apache Beam).
> - **Managed Service for Apache Spark** (formerly Dataproc): runs existing **Spark and Hadoop** jobs without managing clusters by hand.

Typical real-time pipeline: events → Pub/Sub → Dataflow → BigQuery → Looker dashboard.
