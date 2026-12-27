---
id: gcp-ace-data
title: Data and storage services for cloud engineers
platform: gcp
summary: Choosing databases, caches, messaging and file storage; Cloud Storage access control, versioning, soft delete, retention and lifecycle; loading data; backups and restore; Database Center, query tools, job status and CMEK.
verified: 2026-12
---
For the data part of the cloud engineer exam you **choose and operate** services; you don't design pipelines. See also the database table in *Choosing storage on Google Cloud*.

## Choosing data services
tags: gcp.storage, gcp.databases, gcp-db.choose
> - **Cloud SQL**: managed MySQL, PostgreSQL, SQL Server, one region. **AlloyDB**: PostgreSQL-compatible, higher performance and analytics. **Spanner**: relational, horizontally scalable, global, strong consistency.
> - **Firestore**: serverless document database for web and mobile apps. **Bigtable**: wide-column NoSQL for huge, low-latency key lookups (time series, IoT).
> - **BigQuery**: serverless data warehouse for SQL analytics. **Dataflow**: managed Apache Beam pipelines. **Pub/Sub**: messaging. **Managed Service for Apache Kafka**: managed Kafka clusters.
> - **Memorystore**: managed in-memory cache (Valkey, Redis, Redis Cluster, Memcached) for sessions and caching.

## Choosing file and object storage
tags: gcp.storage
> - **Cloud Storage**: objects (files, backups, media, data lake); global namespace of buckets.
> - **Filestore**: managed **NFS** file shares for VMs and GKE.
> - **Google Cloud NetApp Volumes**: managed **NFS and SMB** (Windows shares) and block volumes for enterprise apps.
> - **Google Cloud Managed Lustre**: parallel file system for **HPC and AI training** throughput.
> - **Persistent Disk / Hyperdisk**: block storage attached to VMs.

## Cloud Storage classes and locations
tags: gcp.storage, gcp.cost
> - **Standard** (hot, no minimum), **Nearline** (about monthly, 30-day minimum), **Coldline** (about quarterly, 90-day), **Archive** (less than yearly, 365-day). Colder classes are cheaper to store but charge **retrieval** and **early deletion**.
> - Class is set **per object**; the bucket has a default class.
> - Locations: **region** (cheapest), **dual-region** (two regions; optional **turbo replication** within 15 minutes), **multi-region**. **Bucket relocation** moves a bucket to another location under the same name; it needs **Storage Intelligence**. Without it, copy the data to a new bucket.
> - **Autoclass** moves each object between classes based on access, with no retrieval or early deletion fees.

Estimate cost with the **Pricing Calculator**: storage per GB-month by class and location, operations, retrieval and network egress.

## Securing Cloud Storage
tags: gcp.storage, gcp.security
> - **Uniform bucket-level access**: IAM only, ACLs disabled (can be reverted only within 90 days).
> - **Public access prevention** blocks making data public (`storage.publicAccessPrevention` org policy).
> - **Signed URLs** give time-limited access to one object to anyone holding the link (V4 max **7 days**).
> - Roles: **Storage Object Viewer** (read), **Storage Object Creator** (write only), **Storage Object User/Admin**, **Storage Admin** (buckets too).

## Versioning, soft delete, retention and lifecycle
tags: gcp.storage
> - **Object Versioning** keeps **noncurrent versions** when objects are overwritten or deleted.
> - **Soft delete** keeps deleted objects and buckets restorable for a retention window (default **7 days**, configurable, 0 disables).
> - **Retention policy** blocks deletion until objects reach an age; **Bucket Lock** makes it permanent (WORM).
> - **Object Lifecycle Management**: rules with an action (**Delete**, **SetStorageClass**, AbortIncompleteMultipartUpload) and conditions (**age**, `numNewerVersions`, `daysSinceNoncurrentTime`, `isLive`, prefix/suffix, storage class). Changes can take up to 24 hours.

Example lifecycle: move to Nearline at 30 days, Coldline at 90, delete at 365; keep only 3 noncurrent versions.

## Loading data
tags: gcp.storage, loading
> - Command line: `gcloud storage cp` (and `gcloud storage rsync`) for files and folders; parallel composite uploads for large files.
> - **Storage Transfer Service**: managed, scheduled transfers from **Amazon S3, Azure Blob, HTTP lists, other buckets and on-premises file systems** (with agents); best for large or recurring transfers.
> - Load into databases from Cloud Storage: `bq load` into BigQuery, **import** SQL dumps or CSV into Cloud SQL, Dataflow templates into Bigtable or Spanner.
> - Transfer Appliance for petabytes over slow links.

## Backups and multi-region redundancy
tags: gcp.databases, gcp.reliability, gcp-db.backup
> - **Cloud SQL**: automated and on-demand backups, **point-in-time recovery**; **HA** = standby in another zone (synchronous); **cross-region read replicas** for DR.
> - **Spanner**: backups (up to about a year) and backup schedules; **multi-region instance configurations** for 99.999%.
> - **Firestore**: scheduled daily or weekly backups, restore to a **new database**; multi-region locations.
> - **Bigtable**: backups restore to a **new table**; **replication** across clusters in other zones or regions.
> - **AlloyDB**: continuous backup with point-in-time recovery plus on-demand and scheduled backups; cross-region secondary clusters.

## Querying data and reviewing jobs
tags: gcp.databases
> - Cloud SQL: connect with `gcloud sql connect` or the console's **Cloud SQL Studio**; Spanner and AlloyDB also have **Studio** query editors.
> - BigQuery: console, `bq query`; Bigtable: `cbt` CLI or the console; Firestore: console data viewer and queries.
> - Job status: BigQuery `bq ls -j`, `bq show -j JOB_ID`, `INFORMATION_SCHEMA.JOBS`; Dataflow **Jobs** page in the console and `gcloud dataflow jobs list`.

## Database Center and CMEK
tags: gcp.databases, gcp.security, gcp-db.monitor
> - **Database Center**: one AI-assisted view of the **database fleet** (Cloud SQL, AlloyDB, Spanner, Bigtable, Firestore, Memorystore and more): inventory, health issues (backups, HA, security) and recommendations, with Gemini chat.
> - **CMEK**: encrypt data with your own **Cloud KMS** key. Grant the service's **service agent** the **CryptoKey Encrypter/Decrypter** role on the key. Disabling or destroying the key makes the data unreadable.
> - Most services take the key at **creation time** (for example, a Cloud SQL instance or a bucket default key).
