---
id: azure-sqladmin-security
title: Securing Azure SQL (Database Administrator)
platform: azure
summary: Microsoft Entra and SQL authentication, logins, contained users and roles, least privilege, TDE with service-managed or customer-managed keys, Always Encrypted with secure enclaves, firewall rules, service endpoints and private endpoints, data classification, ledger, change tracking and CDC, and Microsoft Defender for SQL.
verified: 2026-12
---
Security questions give a requirement and ask for the feature or the exact principal to create. Dynamic data masking, row-level security, object permissions and auditing are covered in [Securing AI-enabled SQL databases](#doc-sql-ai-security); this page adds the administrator's view.

## Authentication
tags: azure.sqladmin-auth
> - A logical server or managed instance has a **SQL admin** (created at deployment, can't be renamed) and can have one **Microsoft Entra admin** (a user or, better, a **group**).
> - You must set the Entra admin before any Entra principal can connect; only an Entra account can create Entra users.
> - **Microsoft Entra-only authentication** blocks all SQL logins (existing ones aren't deleted); enable it with `az sql server ad-only-auth enable` or Azure Policy; check with `SERVERPROPERTY('IsExternalAuthenticationOnly')`.
> - SQL Server on Azure VMs and Arc-enabled SQL Server 2022 or later can use Entra authentication too (through the SQL IaaS Agent extension or Arc).

```sql
-- in master: a server login for an Entra group
CREATE LOGIN [dba-team] FROM EXTERNAL PROVIDER;
-- in the user database: a contained user for an app's managed identity
CREATE USER [app-orders] FROM EXTERNAL PROVIDER;
ALTER ROLE db_datareader ADD MEMBER [app-orders];
```

The Owner, Contributor or **SQL Security Manager** Azure role can turn Entra-only authentication on or off; SQL Server Contributor can't.

## Logins, users and least privilege
tags: azure.sqladmin-auth
> - **Login** in `master` mapped to users: one password across databases, but must be recreated (same SID) on geo-secondaries.
> - **Contained user** stored in the database: moves with copies and geo-replicas automatically; preferred for SQL Database.
> - Server roles for limited admins: `##MS_DatabaseManager##` (create databases), `##MS_LoginManager##` (create logins), `##MS_ServerStateReader##` (server DMVs), `##MS_DefinitionReader##`.
> - Least privilege: grant to **roles** or Entra **groups**, prefer **custom roles** with only the needed permissions over `db_owner`; **DENY** overrides GRANT.

Common errors: **18456** login failed (wrong password, missing user, or SQL login blocked by Entra-only); **40615** client IP not allowed by the firewall; **40914** subnet not allowed by a virtual network rule. A user that exists in a database without a matching login SID is an **orphaned user**: fix it with `ALTER USER ... WITH LOGIN = ...`.

In SSMS, database and object permissions are on the **Securables** page of the user or role properties; the T-SQL equivalents are `GRANT`, `DENY`, `REVOKE` and `ALTER ROLE ... ADD MEMBER`.

## Transparent data encryption
tags: azure.sqladmin-protect
> - **TDE** encrypts data files, log files and backups at rest; it's **on by default** for new databases in SQL Database and Managed Instance.
> - **Service-managed** key: a server certificate Microsoft rotates yearly.
> - **Customer-managed key (BYOK)**: the TDE protector lives in **Azure Key Vault** or **Managed HSM**; the server's identity needs get, wrapKey and unwrapKey; if access is revoked the database becomes **inaccessible**.
> - Check progress in `sys.dm_database_encryption_keys`; tempdb is always encrypted.

Geo-replicas, copies and restores keep TDE without decryption. A BACPAC export is **not** encrypted. On Managed Instance, a manual `COPY_ONLY` backup of a database using a service-managed key isn't allowed (the certificate isn't accessible): switch to a customer-managed key first. On SQL Server VMs, TDE uses a certificate in `master` that you must back up.

## Always Encrypted and object-level encryption
tags: azure.sqladmin-protect
> - **Always Encrypted**: the **client driver** encrypts; column master key in **Key Vault** or the Windows certificate store protects column encryption keys; DBAs never see plaintext.
> - **Deterministic** allows equality and joins; **randomized** is stronger and allows nothing without an enclave.
> - **Secure enclaves** add range comparisons, `LIKE`, sorting and **in-place encryption**: **VBS** enclaves on most Azure SQL Database hardware (no attestation), **Intel SGX** only on DC-series (Microsoft Azure Attestation required); SQL Server 2019 and later uses VBS.
> - **Object-level (cell) encryption**: `ENCRYPTBYKEY` with a symmetric key protected by a certificate; the engine holds the keys, so admins can decrypt.

Only enclave-enabled keys (column master key with `ENCLAVE_COMPUTATIONS`) work inside an enclave. Enable accelerated database recovery before creating the first index on a randomized enclave-enabled column. Clients connect with `Column Encryption Setting=Enabled` and, for SGX, an attestation protocol and URL.

## Network security
tags: azure.sqladmin-protect
> - **Server-level IP rules** (stored in `master`, set in the portal, PowerShell, CLI or `sp_set_firewall_rule`) apply to every database; **database-level rules** (`sp_set_database_firewall_rule`, T-SQL only) are checked **first** and move with the database.
> - Up to **256** rules at each level; changes can take up to five minutes (`DBCC FLUSHAUTHCACHE` to refresh).
> - **Allow Azure services** creates the 0.0.0.0 rule and lets in **any** Azure tenant's traffic: avoid it.
> - **VNet service endpoint** + virtual network rule: a subnet tagged `Microsoft.Sql` may reach the server's public endpoint; same region, no on-premises access.
> - **Private endpoint** (Private Link): a private IP in your VNet, reachable from peered VNets and on-premises over VPN or ExpressRoute; then set **Deny public network access**.

Clients still use `<server>.database.windows.net` with a private endpoint; DNS resolves it to the private IP. A private endpoint maps to one server, which helps prevent data exfiltration. Managed Instance has a VNet-local endpoint by default and an optional public endpoint on port 3342.

## Data classification and compliance features
tags: azure.sqladmin-comply
> - **Data Discovery & Classification** recommends sensitive columns; each classification has a **label** (sensitivity) and an **information type**; T-SQL: `ADD SENSITIVITY CLASSIFICATION`, view `sys.sensitivity_classifications`.
> - Audit logs record the labels of data a query returned in **data_sensitivity_information**.
> - **Ledger**: updatable ledger tables keep history, **append-only** tables allow only inserts; a **ledger database** makes every table a ledger table and can't be reverted; digests go to immutable Blob Storage or **Azure Confidential Ledger**.
> - **Change tracking** records which rows changed (for sync); **change data capture** records the changed values from the log (for ETL), kept 3 days by default.

```sql
ADD SENSITIVITY CLASSIFICATION TO dbo.Customer.Email
WITH (LABEL = 'Confidential', INFORMATION_TYPE = 'Contact Info');
```

Choosing: masking hides values from some readers, RLS hides rows, auditing records who did what, ledger proves nothing was tampered with, classification labels and reports sensitive data. Using the Purview (MIP) policy instead of the built-in SQL Information Protection policy turns off automatic recommendations.

## Microsoft Defender for SQL
tags: azure.sqladmin-comply, azure.sqladmin-protect
> - A **Defender for Cloud** plan with **vulnerability assessment** (misconfigurations, excessive permissions, baselines) and **Advanced Threat Protection** (SQL injection, unusual access, suspicious activity).
> - Enable it at **subscription** level (recommended) or per server or managed instance; billed per server or instance, covering all its databases.
> - SQL Server on VMs and Arc-enabled servers are covered by Defender for SQL servers on machines.
> - Alerts explain the activity and suggest how to investigate.
