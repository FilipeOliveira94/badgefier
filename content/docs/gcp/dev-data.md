---
id: gcp-dev-data
title: Storing and accessing data from application code
platform: gcp
summary: Choosing a database for an app, Spanner and Bigtable key design, Firestore practices, strong and eventual consistency, signed URLs, BigQuery Storage Write API, connecting to Cloud SQL from Cloud Run and GKE, connection pools.
verified: 2026-12
---
Data questions for developers are about picking a store that matches the access pattern, designing keys that don't create hotspots and connecting to the store safely from code.

## Choosing a data store for an app
tags: gcp.dev-data
> - **Cloud SQL** (MySQL, PostgreSQL, SQL Server) or **AlloyDB** (PostgreSQL-compatible, faster analytics on the same data): relational apps in one region.
> - **Spanner**: relational, **strongly consistent**, horizontally scalable, regional or multi-region with high availability.
> - **Firestore**: serverless document database for web and mobile apps, real-time listeners, offline sync.
> - **Bigtable**: wide-column store for very high write rates and low-latency key lookups (time series, IoT, personalization).
> - **Cloud Storage** for files and large objects; **Memorystore** for caches; **BigQuery** for analytics, not for transactional reads.

## Key design: Spanner, Bigtable and Firestore
tags: gcp.dev-data
> - **Spanner**: avoid primary keys that start with a timestamp or sequence; use **UUIDv4**, a **bit-reversed sequence** or a hashed shard prefix. **Interleave** child tables in their parent for locality.
> - **Bigtable**: one **row key** is the only index; put a high-cardinality value (user or device ID) first, then the time. Don't start with a timestamp; reverse domain names to group related rows. Writes are atomic **per row**.
> - **Firestore**: avoid monotonically increasing document IDs (use automatic IDs), ramp traffic up gradually on new collections, exempt large or sequential fields from indexing, and page with **cursors**, not offsets.
> - Keep Bigtable cells under 10 MB and rows under 100 MB; about 100 column families per table at most.

## Consistency
tags: gcp.dev-data
> - **Spanner** reads are **strong** by default; **stale reads** (exact or bounded staleness, for example 15 seconds) lower latency when slightly old data is acceptable.
> - **Bigtable** replication is **eventually consistent**; **single-cluster routing** in the app profile gives read-your-writes.
> - **Cloud Storage** is strongly consistent for object writes, overwrites, deletes and listing; **access changes** and **cached public objects** are eventually consistent.
> - Cloud SQL replicas are asynchronous: reads from a read replica may lag the primary.

## Signed URLs and direct uploads
tags: gcp.dev-data
> - A **signed URL** gives time-limited access to one object to anyone who has the link, without a Google account; V4 signing allows up to **7 days**.
> - Sign with a service account (the IAM `signBlob` API through impersonation works without a key file).
> - Let browsers **upload directly** to Cloud Storage with a signed URL for `PUT`, so large files don't pass through your service.

## Writing to BigQuery from code
tags: gcp.dev-data, gcp.dev-data-access
> - The **Storage Write API** is the recommended way to stream rows: the **default stream** (at least once, rows visible at once) for high throughput, a **committed** stream with **offsets** for exactly once, a **pending** stream for atomic batch commits.
> - Data goes over gRPC as protocol buffers (Arrow supported); it costs less than the legacy streaming inserts.
> - For files already in Cloud Storage, a **load job** is free and simpler; a Pub/Sub **BigQuery subscription** writes messages with no code.

## Connecting to databases from Cloud Run and GKE
tags: gcp.dev-data-access
> - Cloud Run to Cloud SQL: `--add-cloudsql-instances=PROJECT:REGION:INSTANCE` gives a Unix socket at `/cloudsql/...`; or use a **Cloud SQL connector** library; for **private IP**, use Direct VPC egress or a connector to the VPC.
> - The service account needs **Cloud SQL Client**. Each Cloud Run instance allows up to **100** connections to Cloud SQL.
> - Use a **connection pool**, size it with `max instances × pool size` below the database limit, and prefer instance-based billing so idle pool maintenance isn't throttled.
> - Firestore and Cloud Storage: create one client per process and reuse it; client libraries use ADC and retry idempotent calls.

## Messaging from code
tags: gcp.dev-data-access, gcp.dev-events
> - Publish with the Pub/Sub client library, which **batches** messages (by count, size and delay) for throughput; set an ordering key when order matters.
> - Pull subscribers use **flow control** (max outstanding messages or bytes) so a slow worker doesn't take more than it can process.
> - Ack only after the work is done; extend the deadline for long work; make the handler idempotent.
