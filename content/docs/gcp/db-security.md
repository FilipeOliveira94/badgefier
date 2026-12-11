---
id: gcp-db-security
title: Connectivity, access and encryption for Google Cloud databases
platform: gcp
summary: Private services access, Private Service Connect, public IP and authorized networks, Cloud SQL connectors and SSL modes, connection pooling, IAM database authentication, Spanner fine-grained access, CMEK, organization policies and audit logging.
verified: 2026-12
---
Database security questions combine three layers: **network path** (who can reach the instance), **authentication** (who can log in) and **authorization** (what they can do), plus **encryption** and **auditing**.

## Private and public connectivity
tags: gcp-db.conn
> - **Private Service Connect (PSC)**: private IP reachable from **many VPC networks**, projects or organizations; the default private option for new Cloud SQL projects.
> - **Private services access (PSA)**: private IP through **VPC Network Peering** with one VPC network. Once private IP is on, it can't be turned off.
> - **Public IP**: needs **authorized networks** for direct connections, or a Cloud SQL connector. Prefer private IP unless there is a specific need.
> - On-premises clients reach private IPs through **Cloud VPN** or **Cloud Interconnect**.

## Cloud SQL connectors and SSL/TLS
tags: gcp-db.conn
> - The **Cloud SQL Auth Proxy** and **Language Connectors** (Java, Python, Go, Node.js) encrypt traffic, verify identities and authorize with IAM (`roles/cloudsql.client`); no client certificates to manage, and they work with changing client IPs.
> - On GKE, run the Auth Proxy as a **sidecar** in the app's pod; `--private-ip` makes it use the private address.
> - **SSL modes**: `ALLOW_UNENCRYPTED_AND_ENCRYPTED` (default), `ENCRYPTED_ONLY`, `TRUSTED_CLIENT_CERTIFICATE_REQUIRED`.
> - Direct connections over private IP have lower latency; enforce SSL yourself.

## Connection pooling
tags: gcp-db.conn, gcp-db.perf
> - Many short-lived connections (serverless apps, microservices) exhaust database connections and CPU; a **pooler** reuses server connections.
> - **Managed Connection Pooling** (Cloud SQL **Enterprise Plus**): a pool cluster in front of the instance; **transaction** mode (default, best for short connections) or **session** mode.
> - Transaction mode doesn't support session state such as `SET`, `LISTEN`, `PREPARE` or session advisory locks.
> - Otherwise run **PgBouncer** yourself or use the client library's pool; long-lived connections gain little from pooling.

## IAM database authentication and users
tags: gcp-db.access
> - **IAM database authentication** (Cloud SQL, AlloyDB): users log in with short-lived **OAuth tokens** instead of passwords; needs the `cloudsql.iam_authentication` flag and the **Cloud SQL Instance User** role.
> - **Automatic** mode: the Auth Proxy or a connector fetches and refreshes tokens. **Manual** mode: pass a token as the password (valid one hour, SSL required).
> - **IAM group authentication**: add a Cloud Identity group; members get a database user at first login and inherit the group's privileges.
> - IAM controls **login only**: database privileges still come from `GRANT`. Service account users are named `sa-name@project-id.iam`.

Built-in users keep passwords: store them in **Secret Manager**, use password policies, and avoid shared admin accounts.

## Spanner and Bigtable access
tags: gcp-db.access
> - Spanner IAM roles work at instance and database level (`databaseReader`, `databaseUser`, `databaseAdmin`).
> - **Fine-grained access control** adds **database roles** with `GRANT` on tables, columns and views; principals get IAM access to a database role.
> - **Data Boost** needs `spanner.databases.useDataBoost` (`databaseReaderWithDataBoost` role).
> - Bigtable IAM roles go down to instance, table, backup and authorized view level.

## Encryption with CMEK
tags: gcp-db.conn, gcp-db.access
> - Data is encrypted at rest by default; **CMEK** uses your **Cloud KMS** key for control over rotation and revocation.
> - Cloud SQL: choose CMEK **at creation** (it can't be added later); the key ring must be in the **same region** as the instance; cross-region replicas need a key in their own region.
> - **Disabling** the key suspends the instance until the key is back; **destroying** a key version makes its data and backups unrecoverable.
> - Rotation doesn't re-encrypt existing data automatically; new backups use the new primary version.

## Organization policies and auditing
tags: gcp-db.conn, gcp-db.monitor
> - Constraints: `sql.restrictPublicIp`, `sql.restrictAuthorizedNetworks`, `gcp.restrictNonCmekServices` (require CMEK) and `gcp.restrictCmekCryptoKeyProjects`.
> - **Cloud Audit Logs**: Admin Activity logs are always on; **Data Access** logs must be enabled.
> - **pgAudit** on Cloud SQL for PostgreSQL: set `cloudsql.enable_pgaudit`, run `CREATE EXTENSION pgaudit`, set `pgaudit.log`; entries appear as Data Access audit logs.
> - **VPC Service Controls** put database APIs inside a perimeter against data exfiltration.
