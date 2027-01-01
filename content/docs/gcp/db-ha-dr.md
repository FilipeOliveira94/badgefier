---
id: gcp-db-ha
title: HA and DR for Google Cloud databases
platform: gcp
summary: Zonal, regional and multi-regional designs; Cloud SQL HA, read replicas, read pools and advanced DR; AlloyDB HA and secondary clusters; Spanner and Bigtable replication; maintenance windows and DR drills.
verified: 2026-12
---
Availability questions compare **zonal** (one zone, cheapest), **regional** (survives a zone loss) and **multi-regional** (survives a region loss) designs. Ask what failure must be survived, the **RPO** (data you may lose) and **RTO** (time to recover).

## Cloud SQL high availability
tags: gcp-db.ha
> - An **HA (regional) instance** has a primary and a **standby in another zone** of the same region; writes are **synchronously** replicated to both zones before commit.
> - Failover is automatic after missed heartbeats; the instance keeps the **same IP**, so apps reconnect without changes. Expect about a minute of unavailability.
> - The standby doesn't serve reads; **read replicas are not failover targets** for HA.
> - After failover the old primary becomes the standby; fail back with the same procedure if you need the original zone.

HA protects against zone failure, not against bad writes or deleted data: you still need backups and PITR.

## Cloud SQL replicas and read pools
tags: gcp-db.replicas
> - **Read replicas** replicate **asynchronously**; types: in-region, **cross-region**, **cascading** (replicas of replicas, up to four levels) and external.
> - Up to 10 direct replicas per primary is recommended. Replicas can have **HA** themselves. Backups can't be configured on a replica.
> - **Promoting** a replica makes it a standalone primary (used for regional DR or migration). Replicas below a promoted cascading replica keep replicating.
> - **Read pools** (Enterprise Plus): 1 to 20 read nodes behind **one read endpoint**, load-balanced, can autoscale.

Watch **replica lag**: reads from replicas can be stale. Use a standalone replica when one workload needs special settings; use a read pool when many clients need one scalable read endpoint.

## Cloud SQL disaster recovery
tags: gcp-db.ha, gcp-db.drtest
> - **Advanced DR** (Enterprise Plus): designate a **DR replica** (a cross-region replica of the primary).
> - **Switchover**: planned, **zero data loss**; the primary goes read-only until the DR replica catches up, then roles swap. Use it for **DR drills** and failback.
> - **Replica failover**: unplanned, immediate promotion; may lose data equal to replication lag. The old primary is recreated as a replica when its region returns.
> - The **write endpoint** is a global DNS name that always points to the current primary, so apps need no connection change.

Without advanced DR, legacy DR means **promoting a cross-region replica** by hand: non-zero RPO, manual fallback, and take a backup of the new primary right away.

## AlloyDB HA and cross-region replication
tags: gcp-db.ha, gcp-db.replicas
> - The HA primary has **active and standby nodes in different zones** with automatic failover.
> - **Read pool instances** scale reads (up to 20 nodes each).
> - **Secondary clusters** (up to 5 per primary) replicate **asynchronously** to other regions; each has a read-only secondary instance that can be basic or HA and can add read nodes.
> - **Promotion** makes a secondary a standalone primary (regional outage). **Switchover** swaps roles with **zero data loss** (drills, failback, regional migration).

## Spanner and Bigtable replication
tags: gcp-db.ha, gcp-db.replicas
> - Spanner **regional**: 3 read-write replicas in 3 zones. **Dual-region** and **multi-region**: read-write replicas in two regions plus a **witness**, **99.999%**, zero RPO for a regional outage (Enterprise Plus).
> - Spanner **read-only replicas** (Enterprise and Enterprise Plus, custom configurations) serve low-latency stale reads far from the leader; they don't vote and aren't a DR solution on their own. You can change a database's **default leader region**.
> - Bigtable replication: clusters in up to **8 regions**, eventually consistent, **last write wins** on conflicts.
> - Bigtable **app profiles**: **multi-cluster routing** fails over automatically; **single-cluster routing** gives read-your-writes and allows single-row transactions, but failover is manual.

Use a separate Bigtable app profile with single-cluster routing (or **Data Boost**) to isolate batch reads from serving traffic.

## Maintenance windows and notifications
tags: gcp-db.maint, gcp-db.ha
> - Cloud SQL: choose a **day and hour** (one-hour window) and a **maintenance timing** (formerly order of update: Week 1, Week 2, Week 5 or Any) so test instances update before production.
> - **Deny maintenance periods** block maintenance for up to **90 days** (for example a sales season); not allowed if the maintenance version is more than 12 months old.
> - **Notifications** are opt-in emails at least a week ahead; you can **reschedule** (up to 24 hours before) or apply **self-service maintenance** at any time.
> - Downtime: Enterprise a short disconnect (under 30 seconds of lost connectivity on average); Enterprise Plus **under 1 second**.

Spanner, Bigtable and Firestore are updated by Google without maintenance windows to plan.

## Testing HA and DR
tags: gcp-db.drtest
> - Test HA by triggering a **manual failover** of a Cloud SQL or AlloyDB instance and checking how the app reconnects (retries, connection pool settings).
> - Run DR drills with **switchover** (Cloud SQL advanced DR, AlloyDB secondary clusters), which keeps zero data loss and is reversible.
> - Test restores regularly: restore a backup or PITR clone into a **new instance** and measure the real **RTO**.
> - Monitor HA databases: replication lag, failover events in audit logs (`cloudsql.instances.failover`), and alerts on instance state.

Write down the runbook: who decides to fail over, how DNS or the write endpoint changes, how to fail back, and how to verify data afterwards.
