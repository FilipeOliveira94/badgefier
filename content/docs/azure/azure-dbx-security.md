---
id: azure-dbx-security
title: Identity, secrets and governance on Azure Databricks
platform: azure
summary: Azure Key Vault-backed secret scopes, service principals, managed identities with the Access Connector, comments and metadata, retention, lineage in Catalog Explorer, audit logs through diagnostic settings and system tables, and Delta Sharing (OpenSharing).
verified: 2026-12
---
Azure-specific security on Azure Databricks is mostly about **which identity reaches which resource**: users and groups for people, **service principals** for automation, **managed identities** (through an Access Connector) for storage, and **Azure Key Vault** for secrets.

## Azure Key Vault-backed secret scopes
tags: azure.dbx-identity
> - Two scope types: **Azure Key Vault-backed** (read-only view of a vault; manage secrets in Azure) and **Databricks-backed**.
> - Create an AKV scope at `https://<workspace-url>#secrets/createScope` (capital S) with the vault **DNS name** and **resource ID**; you need Key Vault Contributor, Contributor or Owner on the vault.
> - The vault must use the **Vault access policy** permission model; creation grants the Azure Databricks app Get/List.
> - Read with `dbutils.secrets.get(scope, key)`; values are shown as `[REDACTED]` in output.
> - Anyone with access to an AKV scope can read **every secret in that vault**; use separate vaults for separate audiences.

Scope permissions are set with secret ACLs (`databricks secrets put-acl`), with MANAGE the highest level. Secrets can also feed Spark config and Unity Catalog connections (`secret('scope','key')`).

## Service principals
tags: azure.dbx-identity
> - A **service principal** is an API-only identity for jobs, CI/CD and tools.
> - **Databricks-managed** SPs authenticate with Databricks OAuth (recommended for Databricks-only automation); **Microsoft Entra ID-managed** SPs also get Entra tokens for other Azure resources.
> - Jobs should **run as** a service principal so they don't break when a user leaves; users need the **Service principal: User** role to run jobs as it.
> - Grant the SP Unity Catalog privileges (e.g. `MODIFY` on production tables) instead of giving people write access.

CI pipelines that call the Databricks CLI or REST API should authenticate as a service principal with OAuth machine-to-machine credentials, not with a person's token.

## Managed identities and the Access Connector
tags: azure.dbx-identity
> - The **Access Connector for Azure Databricks** is an Azure resource that holds a system-assigned and/or user-assigned **managed identity**.
> - Grant the identity **Storage Blob Data Contributor** on the ADLS Gen2 account (or container) and use it in a **storage credential**.
> - Storage credential + `abfss://` path = **external location**; the metastore or catalog managed storage uses the same mechanism.
> - Versus a service principal: **no secret to rotate**, and it can reach storage accounts behind a firewall (add the connector under *Resource instances*).

Creating the connector needs Contributor/Owner on a resource group; assigning roles on storage needs Owner or User Access Administrator. File events for Auto Loader and file arrival triggers need extra queue/Event Grid roles.

## Comments and metadata for discovery
tags: azure.dbx-governance
> - `COMMENT ON TABLE t IS '...'`; `ALTER TABLE t ALTER COLUMN c COMMENT '...'` or `COMMENT ON COLUMN t.c IS '...'`; or `COMMENT` clauses in `CREATE TABLE`.
> - **AI-generated comments** can be suggested for tables and columns in Catalog Explorer; review before accepting.
> - Users with `BROWSE` can see comments; editing a table comment needs ownership or `MODIFY` + `SELECT`.
> - **Governed tags** (with `APPLY TAG`) classify data and drive ABAC policies.

Good descriptions help people find data in Catalog Explorer and help Genie generate correct SQL.

## Data retention
tags: azure.dbx-governance, delta
> - `delta.logRetentionDuration` (default **30 days**) controls how long table history is kept.
> - `delta.deletedFileRetentionDuration` (default **7 days**) controls which old files `VACUUM` may delete; time travel needs those files.
> - To keep 30 days of time travel, raise `deletedFileRetentionDuration` to 30 days (and keep log retention at least as long).
> - Dropped managed tables are recoverable with `UNDROP` for 7 days by default (configurable 0 or 7-30 days per catalog/schema).
> - Physical deletion of deleted rows (e.g. GDPR): `REORG TABLE ... APPLY (PURGE)` then `VACUUM`.

Table history is not a backup: for long-term retention copy data or change records to another table.

## Lineage in Catalog Explorer
tags: azure.dbx-governance
> - Lineage is captured automatically, **table and column level**, for queries, notebooks, jobs, pipelines and dashboards on Unity Catalog data.
> - In Catalog Explorer open the table's **Lineage** tab, then **See lineage graph**; the **Overview**, **History** and **Insights** tabs show owner, schema, versions and usage.
> - Viewing lineage needs at least `BROWSE` on the catalog; objects you can't access appear masked.
> - Query lineage with `system.access.table_lineage` and `system.access.column_lineage`.
> - Not captured: renamed objects (lineage breaks across renames), RDD code, path-based column lineage in the UI.

Use downstream lineage for impact analysis before changing or dropping a table.

## Audit logging
tags: azure.dbx-governance, azure.dbx-monitor
> - **`system.access.audit`** is the recommended way to query audit events with SQL.
> - **Diagnostic settings** on the Azure Databricks resource stream diagnostic (audit) logs to a **Log Analytics workspace**, a storage account or **Event Hubs**.
> - In Log Analytics, categories land in tables such as `DatabricksJobs`, `DatabricksClusters`, `DatabricksUnityCatalog`.
> - Logs usually arrive within about 15 minutes; automated actions show as `System-User`.

Configure diagnostic settings in the Azure portal (Monitoring > Diagnostic settings), PowerShell, Azure CLI or the ARM REST API.

## Delta Sharing (OpenSharing)
tags: azure.dbx-governance
> - Delta Sharing is now called **OpenSharing** in the docs; shares, recipients and providers work the same way.
> - **Databricks-to-Databricks**: recipient identified by a **sharing identifier**, no tokens to manage; can share volumes, models and notebooks too.
> - **Open sharing**: bearer token or **OIDC federation** (short-lived tokens) for non-Databricks clients such as Power BI or pandas.
> - Shares are **read-only**; share partitions or views to limit data, share **with history** to allow time travel and streaming reads.
> - Revoke by removing the recipient's grant, rotating tokens, restricting IP access or deleting the recipient.

Creating recipients needs `CREATE RECIPIENT` on the metastore (or metastore admin). Tables with table-level row filters or column masks can't be shared; share a view or a filtered copy instead.
