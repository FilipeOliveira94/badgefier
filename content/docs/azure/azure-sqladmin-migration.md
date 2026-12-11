---
id: azure-sqladmin-migration
title: Migrating to and between Azure SQL services
platform: azure
summary: Assessing a migration, online versus offline methods, Managed Instance link, Log Replay Service, Azure Database Migration Service, native restore from URL, transactional replication and BACPAC, database copy and Managed Instance copy and move, and troubleshooting.
verified: 2026-12
---
Migration questions turn on two things: how much **downtime** the business accepts and which **target** you chose. Online methods keep the target in sync until a short cutover; offline methods stop writes first.

## Assessing and planning a migration
tags: azure.sqladmin-migrate
> - Run an assessment first: **SSMS 22** (Hybrid and Migration workload) and SQL Server enabled by **Azure Arc** both report targets as **Ready** or **Ready with conditions** and list blockers.
> - **Offline**: stop the application, take a final backup or export, restore, repoint; simple, longer downtime.
> - **Online**: replicate or ship logs continuously, then **cut over** in minutes.
> - Take a **performance baseline** on the source so you can compare after the move.

Azure Data Studio and its Azure SQL Migration extension are retired; use SSMS, the Azure portal (DMS or Arc) or PowerShell and the Azure CLI instead.

## Migrating to SQL Managed Instance
tags: azure.sqladmin-migrate
> - **Managed Instance link**: distributed availability group from SQL Server 2016 or later; minimal downtime, and the only true online path to **Business Critical**; two-way failover with SQL Server 2022 and 2025.
> - **Log Replay Service (LRS)**: restores full, differential and log backups you copy to **Blob Storage**; **autocomplete** mode finishes after the last named file, **continuous** mode waits for a manual cutover; one job runs at most **30 days**.
> - **Azure Database Migration Service** (in the portal, SSMS or Arc): online or offline, near-zero downtime, good for many databases.
> - **Native restore**: `RESTORE DATABASE ... FROM URL` with a SAS credential; simplest, but downtime equals backup plus copy plus restore.

LRS is the only way to apply differential backups on a managed instance, and the database stays in a restoring state until cutover. Back up with `CHECKSUM`. The link uses port 5022 for the mirroring endpoint and needs VPN, ExpressRoute or VNet peering. Logins, SQL Agent jobs and other server objects aren't moved by any of these: script them separately.

DMS cutover: stop incoming transactions, take a tail-log backup, wait until every backup shows *Restored*, select **Complete cutover**, then repoint the application.

## Migrating to SQL Database
tags: azure.sqladmin-migrate
> - **DMS offline** migration for a straightforward move with a maintenance window.
> - **Transactional replication** for minimal downtime: SQL Database is a **push subscriber**; sync until you switch connection strings; can publish a subset of tables.
> - **BACPAC** export and import (SqlPackage) moves schema and data offline; keep the file close to the target region.
> - Speed up loading: scale the target up (Business Critical or Hyperscale for log rate), disable automatic statistics during the load, then scale down.

SQL Database has no SQL Agent, cross-database queries or CLR; if the assessment shows these, consider Managed Instance instead. After loading, update statistics with full scan and raise the compatibility level when tested.

## Moving between Azure SQL services
tags: azure.sqladmin-migrate
> - **Database copy** (SQL Database): `CREATE DATABASE B AS COPY OF server1.A` gives a transactionally consistent copy on the same or another server; watch progress in `sys.dm_database_copies`.
> - **Managed Instance copy and move**: online, uses Always On technology, same region, across subscriptions in one tenant; select **Complete** within **24 hours** of seeding or it's cancelled; a move drops the source.
> - **Hyperscale** to General Purpose only within 45 days of the original migration.
> - Changing tier or compute is a **scale** operation, not a migration: only a brief connection drop at the end.

Copies to another server keep contained users working, but server logins must exist with matching SIDs or be remapped with `ALTER USER`. Managed Instance copy and move can't run on databases in a failover group or a Managed Instance link; PITR backups don't move with the database.

## Troubleshooting a migration
tags: azure.sqladmin-migrate
> - Backups not restoring: check the **SAS** or credential, the backup chain (full, then differential, then logs), and **one folder per database** for LRS.
> - Users can't log in after cutover: **orphaned users** (logins not migrated or SIDs differ).
> - Slow load into SQL Database: the target's **log write rate** limit; scale up temporarily.
> - Queries slower after migration: compare with the baseline and Query Store; check compatibility level and statistics.

Monitor seeding for Managed Instance copy and move or the link with `sys.dm_hadr_physical_seeding_stats`; check LRS with `Get-AzSqlInstanceDatabaseLogReplay`.
