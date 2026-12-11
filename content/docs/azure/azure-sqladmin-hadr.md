---
id: azure-sqladmin-hadr
title: High availability and disaster recovery for Azure SQL
platform: azure
summary: Choosing HA/DR by RPO and RTO, built-in HA and zone redundancy, automated backups, point-in-time and geo-restore, long-term retention, native backup to URL, active geo-replication, failover groups, Always On availability groups and failover cluster instances on Azure VMs, log shipping, and testing and monitoring.
verified: 2026-12
---
HA/DR questions give an RPO (how much data you may lose), an RTO (how long you may be down) and a scope (server, zone, region) and ask for the cheapest feature that meets them.

## Planning by RPO and RTO
tags: azure.sqladmin-hadr
> - **Built-in HA** (every tier) covers hardware and software failures in one datacenter; **zone redundancy** covers a zone outage with zero committed-data loss.
> - **Geo-restore** from geo-redundant backups: cheapest DR; RTO about **12 hours**, RPO about **1 hour**.
> - **Failover groups** (or active geo-replication): RTO typically under a minute (Managed Instance figure: less than 60 seconds), RPO a few seconds; asynchronous, so not zero.
> - **Point-in-time restore** protects against human error (a dropped table), which replicas copy instantly.

| Need | Feature |
| --- | --- |
| Survive a zone outage, no data loss | Zone-redundant configuration |
| Survive a region outage, minutes of downtime acceptable | Failover group |
| Region DR at lowest cost, hours acceptable | Geo-restore (GRS backups) |
| Undo a bad update from 3 hours ago | Point-in-time restore |
| Keep monthly backups 7 years for audit | Long-term retention |
| Hybrid: on-premises SQL Server with DR in Azure | Managed Instance link or AG replica on an Azure VM |

A **DR-only (standby) secondary** that serves no reads gets free SQL licensing for its vCores (you still pay compute and storage). For hybrid estates, an Azure VM replica in an AG, log shipping to a VM, or the Managed Instance link (SQL Server 2022 and 2025 can fail back) are the options.

## Built-in high availability and zone redundancy
tags: azure.sqladmin-hadr
> - General Purpose, Basic and Standard use **remote storage** with a stateless compute node; Business Critical and Premium keep **local storage** with an availability group of replicas; Hyperscale has its own replica model.
> - Zone redundancy is available for General Purpose (provisioned and serverless), Business Critical, Hyperscale and Premium; not for Basic or Standard.
> - Test HA with `Invoke-AzSqlDatabaseFailover` or `Invoke-AzSqlElasticPoolFailover` (at most once every 15 minutes).
> - Apps should use **retry logic** for transient errors during failovers and maintenance.

For Hyperscale, zone redundancy can only be set when the database is created (or migrated into Hyperscale) and needs at least one HA replica.

## Automated backups and restore
tags: azure.sqladmin-backup
> - SQL Database: **full** weekly, **differential** every 12 or 24 hours, **log** about every 10 minutes; Hyperscale uses **snapshots** instead.
> - PITR retention **1 to 35 days** (7 by default; Basic up to 7); changing it applies to future backups.
> - Backup storage redundancy: **LRS, ZRS, GRS (default), GZRS**; **geo-restore** needs GRS or GZRS; changes apply to future backups (Hyperscale: only at creation).
> - PITR always restores to a **new database on the same server**; to replace the original, rename it and rename the restored copy.

Other restores: a **deleted database** to its deletion time; **geo-restore** to any server in any region of the same subscription; **LTR** to any server in the subscription. Restores use the portal, PowerShell, CLI or REST, not T-SQL. Recovery time grows with database size and the amount of log to replay. Managed Instance has the same options per database, and restores to another instance are allowed.

## Long-term retention
tags: azure.sqladmin-backup
> - Keeps full backups up to **10 years** in separate Blob storage, for SQL Database (including Hyperscale) and Managed Instance.
> - Policy: **W** weekly, **M** monthly (first backup of the month), **Y** yearly with **WeekOfYear**.
> - Example: `W=12, M=12, Y=10, WeekOfYear=20` keeps weekly backups 12 weeks, monthlies 12 months and the week-20 backup 10 years.
> - LTR backups survive deletion of the database and server; they can be made **immutable**.

You can't take an LTR backup on demand: the service copies automated full backups, and the first may take up to 7 days to appear. Configure the same policy on a geo-secondary so it applies after failover.

## Native backup and restore
tags: azure.sqladmin-backup
> - SQL Server (VMs): full, differential and log backups with `BACKUP DATABASE` / `BACKUP LOG`; **full** recovery model for point-in-time; `RESTORE ... WITH NORECOVERY` then `STOPAT`.
> - **Backup to URL** writes to Azure Blob Storage: with a **SAS credential** (named after the container URL) it uses block blobs and can **stripe** across up to 64 URLs; with an account key it uses a single page blob.
> - Managed Instance: only `COPY_ONLY` user backups to URL (not with service-managed TDE); restore with `RESTORE DATABASE ... FROM URL`, no `WITH MOVE`.
> - The SQL IaaS Agent extension can schedule **automated backups** to a storage account for VM databases.

```sql
CREATE CREDENTIAL [https://bkpstore.blob.core.windows.net/sql]
  WITH IDENTITY = 'SHARED ACCESS SIGNATURE', SECRET = '<sas token without ?>';
BACKUP DATABASE Sales
  TO URL = 'https://bkpstore.blob.core.windows.net/sql/Sales_1.bak',
     URL = 'https://bkpstore.blob.core.windows.net/sql/Sales_2.bak'
  WITH COMPRESSION, CHECKSUM, MAXTRANSFERSIZE = 4194304, BLOCKSIZE = 65536;
```

A single block blob holds about 195 GB; stripe bigger backups. SQL Server 2022 and later can also back up to **S3-compatible** storage.

## Active geo-replication
tags: azure.sqladmin-repl
> - SQL Database only: up to **four readable secondaries** per database, in the same or other regions, replicated **asynchronously**.
> - Failover is manual per database: **planned** (syncs first, no data loss) or **forced** (`FORCE_FAILOVER_ALLOW_DATA_LOSS`).
> - **No listener**: the primary moves to another server, so connection strings must change.
> - Secondary must use the **same service tier**; a smaller compute size can throttle the primary's log rate.

Monitor `replication_lag_sec` in `sys.dm_geo_replication_link_status`. After a critical transaction call `sp_wait_for_database_copy_sync` to wait until it reaches the secondary. SQL logins must exist with the same SID on the secondary server; contained users replicate with the database.

## Failover groups
tags: azure.sqladmin-repl
> - Group several databases (SQL Database) or **all user databases of a managed instance** and fail them over together.
> - **Listeners** keep connection strings stable: `<fog>.database.windows.net` (read-write) and `<fog>.secondary.database.windows.net` (read-only, `ApplicationIntent=ReadOnly`).
> - Failover policy: **customer managed** (recommended) or Microsoft managed (only for region-wide outages, after a grace period of at least one hour).
> - **Planned failover** for drills and failback (no data loss); **forced failover** during an outage.

SQL Database: the secondary server needs an elastic pool with the **same name** if the databases are pooled. Managed Instance: one failover group per instance, the secondary in another region and in the **same DNS zone** (created with the primary as DNS zone partner), global VNet peering recommended, logins and Agent jobs re-created on the secondary (system databases aren't replicated). Listener names on Managed Instance include the DNS zone ID.

## Always On availability groups on Azure VMs
tags: azure.sqladmin-repl
> - Windows Server failover cluster across VMs in an **availability set** or **availability zones** (not both); **cloud witness** for quorum.
> - **Synchronous commit** with automatic failover within a region; **asynchronous** to another region for DR.
> - Listener: deploy replicas in **multiple subnets** (no load balancer needed, recommended); in a single subnet use a **distributed network name (DNN)** or an **Azure Load Balancer** (VNN).
> - Managed Instance Business Critical uses AG technology internally; you configure geo-DR with failover groups or the link, not AGs.

Readable secondaries offload reports and backups. Watch the **data movement** and **synchronization health** in the AG dashboard or `sys.dm_hadr_database_replica_states`. Cluster heartbeat settings (`SameSubnetDelay`, `CrossSubnetDelay`) and `HealthCheckTimeout` may need relaxing on Azure to avoid false failovers.

## Failover cluster instances and log shipping
tags: azure.sqladmin-repl
> - **FCI** protects the whole instance (including logins and jobs) with **shared storage**: **Azure shared disks** (Premium SSD ZRS for zones), **Premium file shares** (SMB), **Storage Spaces Direct** (availability sets only) or **Azure Elastic SAN**.
> - FCI connectivity: multi-subnet, or **DNN** (recommended) or VNN with a load balancer in one subnet.
> - **Log shipping**: backup job on the primary, **copy** and **restore** jobs on each secondary, optional **monitor server** with an alert job; failover is **manual**.
> - A log-shipped secondary in **STANDBY** mode allows read-only queries between restores; a restore **delay** protects against shipping a mistake.

FCIs registered with the SQL IaaS Agent extension get only basic features (no automated backup or patching). Log shipping needs the full or bulk-logged recovery model and works across regions and to on-premises servers.

## Testing, monitoring and troubleshooting HA/DR
tags: azure.sqladmin-hadr
> - Write a **DR runbook** and test it with **planned failovers** (no data loss) on a schedule, then fail back.
> - Check that logins, firewall rules, Key Vault access (customer-managed TDE), Agent jobs and app connection strings work on the secondary.
> - Monitor replication lag (`sys.dm_geo_replication_link_status`, AG dashboard), backup success and LTR policy.
> - Common problems: secondary smaller than primary (throttling and lag), missing logins (login failures after failover), DNS caching, and the secondary missing an elastic pool or Key Vault key.
