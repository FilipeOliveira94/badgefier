---
id: gcp-db-migration
title: Migrating databases to Google Cloud
platform: gcp
summary: Downtime strategies, Database Migration Service paths, connectivity and limits; heterogeneous conversion with conversion workspaces; migrations to Spanner and Bigtable; validation, cutover, reverse replication and fallback.
verified: 2026-12
---
A migration plan answers: which tool, how much **downtime** is acceptable, how to **convert** schema and code if engines differ, how to **validate**, and how to **fall back** if the new system misbehaves.

## Downtime strategies
tags: gcp-db.migrate
> - **Extended outage** (offline): stop writes, dump and load, switch. Simple, but downtime equals the copy time. Fits small databases or generous windows.
> - **Near-zero downtime** (online): initial load plus **continuous change data capture (CDC)**; cut over when lag is near zero, with a brief write freeze.
> - **Fallback**: keep a way back, usually **reverse replication** from the new database to the old one after cutover, or keep the source untouched until you're confident.
> - Migrate in **waves**, rehearse the cutover, and freeze schema changes during CDC.

## Database Migration Service
tags: gcp-db.migrate
> - **Homogeneous**: MySQL → Cloud SQL for MySQL; PostgreSQL → Cloud SQL for PostgreSQL or **AlloyDB**; SQL Server → Cloud SQL for SQL Server.
> - **Heterogeneous**: **Oracle** → Cloud SQL for PostgreSQL or AlloyDB; **SQL Server** → Cloud SQL for PostgreSQL or AlloyDB.
> - **One-time** jobs dump and load (source writes blocked during the copy); **continuous** jobs load then replicate with CDC, and you **promote** the destination at cutover.
> - Sources can be on premises, in other clouds (for example Amazon RDS) or in Google Cloud.

**PostgreSQL sources** need the **pglogical** extension; users and roles aren't migrated (create them yourself); only DML is replicated during CDC, so apply DDL to both sides; tables without primary keys have limited support.

**SQL Server sources** (homogeneous): upload a full backup, optional differential and **transaction log backups** to **Cloud Storage**; DMS restores them and keeps applying new log files until you promote.

## DMS connectivity
tags: gcp-db.migrate, gcp-db.conn
> - **IP allowlist**: simplest; the source is exposed on a public IP (use TLS and firewall rules).
> - **Reverse SSH tunnel**: through a bastion VM, when the source isn't privately reachable but shouldn't be exposed.
> - **VPC peering**: private path, consumes peering quota; on-premises sources need Cloud VPN or Interconnect.
> - **Private Service Connect interfaces**: the recommended private method where supported.

## Heterogeneous conversion
tags: gcp-db.convert
> - A **conversion workspace** converts Oracle or SQL Server **schema and code** (tables, views, procedures, functions) to PostgreSQL and lists conversion issues.
> - Fix issues in the interactive **SQL editor**, use **Gemini-assisted conversion** for suggestions, and add **mapping rules** (rename, move, data type, case handling).
> - Apply the converted schema to the destination, then run the migration job; some objects must be fixed directly on the destination.
> - Plan application changes too: SQL dialect, sequences, data types, packages, and drivers.

DDL is converted once by the workspace; DML in the application (queries, hints, proprietary functions) must be rewritten and tested by you.

## Migrating to Spanner and Bigtable
tags: gcp-db.migrate, gcp-db.convert
> - **Spanner migration tool (SMT)**: open source; assessment, **schema conversion**, data migration and **reverse replication**.
> - **Live migration** from MySQL: **Datastream** captures CDC into Cloud Storage, **Dataflow** backfills existing data and then applies CDC to Spanner. Bulk loads use the Sourcedb to Spanner template.
> - Cassandra: schema conversion tool, bulk template, and the ZDM proxy for live traffic; Spanner also has a Cassandra-compatible interface.
> - **HBase → Bigtable**: the **HBase replication library** streams WAL mutations to Bigtable; pause the peer, copy existing data from snapshots, then resume to drain buffered writes, for a migration with almost no downtime.

Steps for Spanner: assess, migrate schema, migrate application code, optimize, migrate data, validate, configure fallback and cut over.

## Validation, cutover and fallback
tags: gcp-db.fallback
> - **Validate** before cutover: row counts, checksums or aggregates per table, sample queries, and app tests against the target.
> - **Cutover**: stop writes on the source, wait for CDC to drain, promote or point the app at the target, then re-enable writes.
> - **Reverse replication** to Spanner's source uses the `Spanner_to_SourceDb` Dataflow template, reading Spanner **change streams** and writing back to MySQL, so the app can return to the source with minimal downtime.
> - Set up fallback **before** cutover; decide the point of no return (when reverse replication stops).

For Cloud SQL targets without a built-in reverse path, keep the source database intact and plan a fresh CDC flow back if needed (for example with Datastream or native replication from the target).
