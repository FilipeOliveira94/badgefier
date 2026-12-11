---
id: gcp-db-backup
title: Backup, recovery and retention for Google Cloud databases
platform: gcp
summary: RTO and RPO; Cloud SQL automated, on-demand, final and enhanced backups and PITR; AlloyDB continuous backup; Spanner backups, schedules and PITR; Bigtable and Firestore backups; exports and imports.
verified: 2026-12
---
Backups answer "the data is wrong or gone", which replication does not: a bad `DELETE` replicates to every replica in seconds. Pick tools by **RPO** (how much data you may lose) and **RTO** (how long recovery may take), plus how long data must be kept.

## RTO, RPO and choosing a method
tags: gcp-db.backup
> - **PITR** gives the lowest RPO for logical errors (seconds or microseconds), but restores into a **new** instance, cluster or database.
> - **Scheduled backups** set the RPO for full recovery to the backup interval; **on-demand** backups before risky changes (upgrades, schema changes).
> - **Exports** (SQL dump, CSV, Avro) are portable and good for archiving or moving data, but slow to restore at scale.
> - **Cross-region** copies or replicas protect against a regional outage; backups in the same region don't.

Retention rules (legal holds, 7 years of data) usually mean long-retention backups or exports to Cloud Storage with a retention policy.

## Cloud SQL backups and PITR
tags: gcp-db.backup
> - **Automated backups** run daily in a backup window; keep 1 to 365 of them. **On-demand backups** stay until you delete them.
> - **PITR** replays write-ahead or binary logs: up to **7 days** of logs on Enterprise, up to **35 days** on Enterprise Plus. Recovery creates a **new instance** (a clone at a timestamp).
> - When an instance is deleted, a **final backup** can be kept (30 days by default, configurable) and **retained backups** stay restorable at the project level.
> - **Enhanced backups** use the **Backup and DR Service**: a central backup project, enforced retention up to **10 years**, storage in another region.

Backups can't be configured on read replicas; back up the primary.

## AlloyDB backups
tags: gcp-db.backup
> - **Continuous backup and recovery** is on by default: **14 days** default, **1 to 35 days** configurable, microsecond-level PITR.
> - **Automated backups** on a schedule (hourly, daily or weekly in the standard tier) and **on-demand** full backups, kept up to a year.
> - Every restore (PITR or backup) creates a **new cluster**; PITR must be in the same region, but can go to another project.
> - Standard on-demand backups can be stored in another region.

## Spanner backups and PITR
tags: gcp-db.backup
> - **Backups** are kept from 6 hours to **366 days**. **Backup schedules**: full (at least 12 hours apart) or **incremental** (Enterprise and Enterprise Plus), up to four per database.
> - Backups stay in the instance's regions; **copy** a backup to an instance in another region or project for regional protection.
> - **PITR** uses `version_retention_period`: default **1 hour**, maximum **7 days**. Recover rows with a **stale read** at a past timestamp, a table with export and import, or the whole database by backup or export at a timestamp into a **new database**.
> - Export and import use **Dataflow** (Avro or CSV in Cloud Storage); Data Boost keeps exports off the provisioned compute.

## Bigtable and Firestore backups
tags: gcp-db.backup
> - Bigtable: **standard** backups (long-term) and **hot** backups (SSD, fast restore). Automated daily backups up to 90 days; on-demand up to 365 days on Enterprise Plus. Restores always create a **new table**, in any instance, region or project.
> - Firestore **scheduled backups**: one daily and one weekly schedule, kept up to **14 weeks**, restored into a **new database** in the same location.
> - Firestore **PITR**: off by default; keeps one version per minute for **7 days**. Recover by stale reads, **clone** at a timestamp, or export at a timestamp.
> - Firestore restores don't bring back TTL policies or security rules.

## Exports and imports
tags: gcp-db.backup, gcp-db.auto
> - Cloud SQL exports and imports go through **Cloud Storage**. **SQL** format exports the whole database; **CSV** lets you choose tables or a query.
> - **Serverless export** runs on a temporary instance, so the primary keeps its performance (extra cost, at least five minutes).
> - Exporting from a **read replica** also keeps load off the primary.
> - Cloud SQL has no built-in export scheduler: use **Cloud Scheduler** with Pub/Sub and **Cloud Run functions** calling the export API.
