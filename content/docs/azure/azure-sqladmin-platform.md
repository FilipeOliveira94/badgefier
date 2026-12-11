---
id: azure-sqladmin-platform
title: Planning and configuring Azure SQL platforms (Database Administrator)
platform: azure
summary: Choosing between Azure SQL Database, elastic pools, Hyperscale, SQL Managed Instance and SQL Server on Azure VMs; purchasing models and tiers; Azure Arc and SQL database in Fabric; VM performance settings and patching; partitioning, sharding and data compression.
verified: 2026-12
---
Platform questions on DP-300 give a set of requirements (compatibility, size, latency, budget, who patches) and ask for the offering, tier or setting that fits with the least effort. The basic family overview is in [Relational data on Azure](#doc-azure-data-relational--the-azure-sql-family); this page goes into the administrator's detail.

## Choosing an Azure SQL offering
tags: azure.sqladmin-deploy, azure.sql-family
> - **Azure SQL Database**: one database (or an **elastic pool**) on a logical server; no SQL Agent, no cross-database queries; least administration.
> - **Azure SQL Managed Instance**: an instance in your **virtual network** with SQL Agent, Database Mail, cross-database queries, linked servers, CLR, Service Broker and CDC; best for lift-and-shift.
> - **SQL Server on Azure VMs**: full OS and instance control (FCI, SSRS, third-party agents, any version); you patch and back up, helped by the **SQL IaaS Agent extension**.
> - **SQL database in Microsoft Fabric**: the same engine as Azure SQL Database, Microsoft Entra authentication, data mirrored to **OneLake** in near real time for analytics.

| Requirement | Choice |
| --- | --- |
| Many tenant databases with spiky, non-overlapping load | SQL Database elastic pool |
| Database expected to grow past 4 TB, fast restores | SQL Database Hyperscale |
| On-premises app uses SQL Agent jobs and three-part names across databases | SQL Managed Instance |
| Needs OS access, FILESTREAM or a failover cluster instance | SQL Server on Azure VM |
| Operational database whose data analysts query in Fabric | SQL database in Fabric |
| Manage on-premises SQL Server from the Azure portal | SQL Server enabled by Azure Arc |

`SERVERPROPERTY('EngineEdition')` returns 8 on a managed instance; `SERVERPROPERTY('Edition')` returns `SQL Azure` on both PaaS services.

## Purchasing models and service tiers
tags: azure.sqladmin-deploy, azure.sqladmin-scale
> - **DTU** model bundles compute, memory and I/O (Basic, Standard, Premium); **vCore** model lets you choose hardware and vCores, and only vCore gets **Azure Hybrid Benefit** and **reservations**.
> - **General Purpose**: remote premium storage, 5 to 10 ms latency, up to 4 TB, about 320 IOPS per vCore.
> - **Business Critical**: local SSD, 1 to 2 ms latency, three secondary replicas, one **free read scale-out replica**, In-Memory OLTP; costs about 2.7 times General Purpose.
> - **Hyperscale**: up to 128 TB, 0 to 4 HA replicas, up to 30 named replicas, snapshot backups.
> - **Serverless** (Standard-series hardware only): autoscales between a min and max vCore setting, billed per second, can auto-pause.

Hardware: **standard-series (Gen5)** is the default; **premium-series** and **premium-series memory optimized** exist for Hyperscale; **DC-series** (Intel SGX, up to 8 vCores) is only for Always Encrypted with SGX enclaves and reaches end of support on 31 October 2027. Fsv2-series retired in October 2026.

PITR retention is 1 to 35 days (7 by default) on every vCore tier; zone redundancy is available on General Purpose, Business Critical, Hyperscale and DTU Premium, not on Basic or Standard.

## Hyperscale
tags: azure.sqladmin-scale
> - Storage is separated from compute: up to **128 TB**, billed on allocated space; compute scales in minutes without moving data.
> - Backups are **file snapshots**: nearly instant, no I/O impact, and restores take minutes even for large databases.
> - **HA replicas** (0 to 4) take over on failure; **named replicas** (up to 30) give read scale-out with their own compute size.
> - **Reverse migration** to General Purpose is allowed within **45 days** of moving to Hyperscale; a database created as Hyperscale can't leave the tier.

Zone redundancy and backup storage redundancy for Hyperscale are set at creation. Restores between Hyperscale and other tiers aren't supported.

## Elastic pools and sharding
tags: azure.sqladmin-scale, azure.sqladmin-deploy
> - An **elastic pool** shares a fixed set of eDTUs or vCores among databases on one server; it suits many databases with **low average use and spikes at different times**.
> - Size a pool as the larger of (databases × average use) and (concurrently peaking databases × peak use), then check storage.
> - Set **per-database min and max** to stop one tenant starving the others; moving a database into or out of a pool only drops connections for seconds.
> - **Sharding** (scale out) spreads rows across databases by a key, using the **Elastic Database client library**; the **split-merge** tool moves tenants between shards.

Pools are a poor fit for databases with steady medium or high use: give those their own compute. Vertical scaling (scale up) changes one database's size; horizontal scaling (scale out) adds databases.

## Configuring SQL Managed Instance
tags: azure.sqladmin-deploy, azure.sqladmin-scale
> - Tiers: **General Purpose**, **Next-gen General Purpose** (more IOPS and flexibility) and **Business Critical** (local storage, low latency, readable secondary).
> - Lives in a **dedicated subnet** of your VNet with a private endpoint by default; put several instances in the same subnet to speed provisioning.
> - **Update policy**: SQL Server 2022, SQL Server 2025 (cumulative updates) or **Always-up-to-date**; it limits which SQL Server versions you can restore its backups to.
> - **Stop and start** to pay only for storage while stopped; **instance pools** share capacity across small instances.

vCores and storage are set per instance and shared by all its databases. Only automated backups and `COPY_ONLY` user backups are allowed, and `RESTORE ... WITH MOVE` isn't, because there are no file paths.

## SQL Server on Azure VMs: performance settings
tags: azure.sqladmin-scale
> - Use **memory-optimized** sizes with at least 4 vCores (Ebdsv5 for price-performance, Mbdsv3 or M-series for the biggest workloads).
> - Separate drives for data, log and tempdb; **read-only host caching** for data disks, **none** for log disks; Premium SSD v2 or Ultra Disk for sub-millisecond log latency.
> - Put **tempdb on the local ephemeral D: drive** (shared storage for an FCI), one file per core up to eight.
> - Stripe disks with **Storage Spaces**, format with a **64 KB** allocation unit; enable instant file initialization, lock pages in memory, backup compression and Query Store; cap max server memory.

Enable **Accelerated Networking**, register with the SQL IaaS Agent extension, use LRS (not geo-redundant) storage for data disks, and exclude SQL Server files from antivirus scans.

## Patching and the SQL IaaS Agent extension
tags: azure.sqladmin-deploy
> - The **SQL IaaS Agent extension** adds automated backup, Azure Key Vault integration, tempdb and storage configuration, license switching (pay-as-you-go or Azure Hybrid Benefit), best practices assessment and Entra authentication.
> - **Azure Update Manager** patches Windows and SQL Server, including **cumulative updates**, on a schedule.
> - The older **Automated Patching** installs only Important or Critical updates and retires on **17 September 2027**: don't use it for new VMs.
> - Use one patching service per VM; patch secondaries of an availability group first, then fail over.

## Hybrid: Azure Arc and SQL database in Fabric
tags: azure.sqladmin-deploy
> - **SQL Server enabled by Azure Arc** projects on-premises or other-cloud instances into Azure through the **Connected Machine agent** and the **Azure extension for SQL Server**.
> - Arc gives an inventory in the portal, best practices assessment, Microsoft Defender for Cloud, Entra authentication (SQL Server 2022 and later), **pay-as-you-go licensing**, **Extended Security Updates** and migration assessment.
> - **SQL database in Fabric** is for OLTP and AI apps that also need analytics: it mirrors to OneLake automatically and is billed through Fabric capacity.

Arc needs outbound HTTPS (port 443) from the server; nothing moves to Azure except metadata unless you migrate.

## Partitioning and data compression
tags: azure.sqladmin-scale
> - **Partitioning**: a partition function (boundary values) and a partition scheme (filegroups) split one table; switching or truncating a partition is a metadata-only operation.
> - **Row** and **page** compression shrink rowstore tables and indexes, trading CPU for fewer pages read; page compression saves more.
> - **COLUMNSTORE_ARCHIVE** compresses rarely read columnstore partitions further; compression can differ per partition.
> - Estimate savings with `sp_estimate_data_compression_savings` before rebuilding.

```sql
ALTER TABLE dbo.Sales REBUILD PARTITION = ALL
  WITH (DATA_COMPRESSION = PAGE ON PARTITIONS (1 TO 3));
```

Partitioning helps maintenance (load, archive, rebuild one partition) more than query speed; a query only benefits when it filters on the partitioning column.
