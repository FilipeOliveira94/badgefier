---
id: gcp-db-operations
title: Deploying and automating Google Cloud databases
platform: gcp
summary: Provisioning databases with Terraform, deploying replicas and multi-region setups, major version upgrades, clones for testing, automated exports and maintenance, and SLOs.
verified: 2026-12
---
Deployment questions are about doing the same thing **repeatably**: code the configuration, test changes on a copy, and automate routine work.

## Automated provisioning
tags: gcp-db.deploy
> - **Terraform** describes instances, databases, users, replicas and flags declaratively; `terraform plan` shows changes, `terraform apply` makes them, the **state** file tracks resources.
> - A Cloud SQL replica in Terraform is another `google_sql_database_instance` with `master_instance_name` set to the primary.
> - **Infrastructure Manager** runs Terraform as a managed Google Cloud service.
> - Decide settings that can't change later at creation: region, database version, storage type, encryption (CMEK).

## Deploying HA and multi-region databases
tags: gcp-db.deploy, gcp-db.replicas
> - Cloud SQL: enable HA at creation or later (`--availability-type=REGIONAL`), add cross-region replicas or a **DR replica** (Enterprise Plus), add **read pools** for read scale.
> - AlloyDB: create an HA primary, read pools, and **secondary clusters** in other regions.
> - Spanner: choose a **regional**, **dual-region** or **multi-region** instance configuration (Enterprise Plus for the last two); you can move an instance to another configuration later.
> - Bigtable: add clusters in other zones or regions and create app profiles for routing.

Place replicas near readers, and keep at least one replica or secondary in another region when the RPO and RTO must survive a regional outage.

## Upgrades and clones
tags: gcp-db.auto, gcp-db.deploy
> - Cloud SQL **in-place major version upgrade**: takes a pre-upgrade and post-upgrade backup automatically; the instance is unavailable during the upgrade.
> - Test first on a **clone**: an independent copy with the same data, users and settings (new IP, no replicas or manual backups).
> - Replicas must be included in the upgrade (recreated from the post-upgrade backup) or have replication disabled.
> - Roll back by restoring the pre-upgrade backup to an instance on the old version.

## Automating routine tasks
tags: gcp-db.auto
> - **Scheduled exports**: Cloud Scheduler → Pub/Sub → Cloud Run functions calling the export API; or serverless export for less load.
> - **Maintenance**: rebuild bloated indexes, `VACUUM` and `ANALYZE` on PostgreSQL, purge old data on a schedule (or use TTL in Spanner, Bigtable garbage collection, Firestore TTL).
> - Spanner **backup schedules** and AlloyDB **automated backups** replace custom backup scripts.
> - Watch maintenance notifications and use Database Center to find instances on old versions.

## SLAs and SLOs
tags: gcp-db.auto, gcp-db.monitor
> - The **SLA** is Google's commitment (for example 99.99% for Cloud SQL Enterprise Plus, 99.999% for Spanner multi-region); your **SLO** is what you promise your users.
> - Define **SLIs** such as query latency p99, error rate and availability, and alert on **error budget** burn.
> - A design can't exceed the SLA of its weakest component; adding a cross-region replica or switching edition raises it.
> - Track SLOs in Cloud Monitoring service monitoring.
