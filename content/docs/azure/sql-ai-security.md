---
id: sql-ai-security
title: Securing AI-enabled SQL databases
platform: azure
summary: Always Encrypted and column-level encryption, dynamic data masking, row-level security, object permissions, passwordless access with Microsoft Entra and managed identities, auditing, and securing model, REST, GraphQL and MCP endpoints.
verified: 2026-12
---
Security questions usually give a requirement ("admins must not see salaries", "each tenant sees only its rows", "no passwords in config") and ask for the feature that meets it with the least effort.

## Encryption
tags: azure.sql-ai-security
> - **Always Encrypted**: the **client driver** encrypts and decrypts; the engine and its admins never see plaintext. Keys: a **column master key** (kept outside the database, for example in **Azure Key Vault**) protects **column encryption keys**.
> - **Deterministic** encryption allows equality lookups, joins, grouping and indexing; **randomized** is stronger but allows no operations. **Secure enclaves** add pattern matching, range comparisons and in-place encryption.
> - **Column-level encryption** with T-SQL: `ENCRYPTBYKEY` and `DECRYPTBYKEY` with a symmetric key protected by a certificate; the engine sees the key, so admins can decrypt.
> - **Transparent data encryption (TDE)** encrypts data and log files at rest, on by default in Azure SQL Database; it doesn't hide data from anyone who can query.

| Requirement | Feature |
| --- | --- |
| DBAs and cloud operators must never see plaintext card numbers | Always Encrypted |
| Encrypt files and backups at rest | TDE |
| Equality search on an encrypted column | Always Encrypted, deterministic |
| Range queries on encrypted data | Always Encrypted with secure enclaves |

`vector` columns can't use Always Encrypted.

## Dynamic data masking
tags: azure.sql-ai-security
> - Masks values **in query results** for users without **UNMASK**; the stored data is unchanged.
> - Functions: `default()`, `email()` (aXXX@XXXX.com), `random(low, high)` for numbers, `partial(prefix, "padding", suffix)`, `datetime("Y")` and similar parts.
> - **UNMASK** can be granted at database, schema, table or **column** level; admins and `db_owner` always see real data.
> - Masking is not encryption: users with query access can still infer values with `WHERE` filters.

```sql
ALTER TABLE dbo.Customer ALTER COLUMN Phone
  ADD MASKED WITH (FUNCTION = 'partial(0,"XXX-XXX-",4)');
GRANT UNMASK ON dbo.Customer(Phone) TO SupportLead;
```

## Row-level security
tags: azure.sql-ai-security
> - A **predicate function** (inline table-valued function, `WITH SCHEMABINDING`) plus a **security policy**: `CREATE SECURITY POLICY ... ADD FILTER PREDICATE ... ON dbo.T WITH (STATE = ON)`.
> - **Filter predicates** silently remove rows from `SELECT`, `UPDATE` and `DELETE`; **block predicates** stop writes (`AFTER INSERT`, `AFTER UPDATE`, `BEFORE UPDATE`, `BEFORE DELETE`).
> - Multi-tenant apps that share one login set the tenant with **`sp_set_session_context`** and read it with **`SESSION_CONTEXT(N'TenantId')`** in the predicate.
> - Without a block predicate, a user can insert rows they then can't see.

## Object-level permissions
tags: azure.sql-ai-security
> - `GRANT`, `DENY`, `REVOKE` on objects or whole **schemas** (`GRANT SELECT ON SCHEMA::Sales TO Analysts`); **DENY wins** over GRANT.
> - Grant to **roles**, not users; use built-in roles such as `db_datareader` only when they fit.
> - **Ownership chaining**: a user with `EXECUTE` on a procedure can read tables it touches when both have the same owner, so apps can get `EXECUTE` only.
> - Column permissions: `GRANT SELECT ON dbo.Employee (Name, Dept) TO HR` (column-level security).

AI-specific permissions: `EXECUTE ANY EXTERNAL ENDPOINT` for `sp_invoke_external_rest_endpoint`, `REFERENCES` on the database scoped credential, `CREATE EXTERNAL MODEL` and `EXECUTE ON EXTERNAL MODEL::name` for AI functions.

## Passwordless access
tags: azure.sql-ai-security
> - Use **Microsoft Entra authentication**: create database users with `CREATE USER [app-name] FROM EXTERNAL PROVIDER` (contained users, no login).
> - Apps on Azure use a **managed identity** (system-assigned or user-assigned); the connection string has no password (for example `Authentication=Active Directory Default` or `Active Directory Managed Identity`).
> - **Microsoft Entra-only authentication** disables SQL logins for the server.
> - SQL Server 2025 connected through **Azure Arc** can use a managed identity for outbound calls and for Entra logins.

Passwordless removes secrets to rotate and leak; it also lets you grant database roles to Entra groups.

## Auditing
tags: azure.sql-ai-security
> - **Azure SQL auditing** writes database events to **Azure Storage**, a **Log Analytics** workspace or **Event Hubs**; set it at server level to cover every database.
> - Log Analytics gives KQL queries and alerts; storage is cheap long-term retention; Event Hubs streams to a SIEM.
> - SQL Server uses **SQL Server Audit** (server and database audit specifications).
> - Auditing records who did what; **ledger** proves data wasn't tampered with. They solve different problems.

## Securing model and API endpoints
tags: azure.sql-ai-security
> - Calls to models from T-SQL use a **database scoped credential**; prefer `IDENTITY = 'Managed Identity'` with `SECRET = '{"resourceid":"https://cognitiveservices.azure.com"}'` over API keys in `HTTPEndpointHeaders`.
> - Give the database's managed identity the **Cognitive Services OpenAI User** role on the Azure OpenAI resource; keep keys, if any, in Key Vault.
> - **Data API builder** (REST, GraphQL, MCP): authentication provider **EntraId** (or AppService, StaticWebApps), entity **permissions** per role, **database policies** (`@claims`, `@item`) and **field** include or exclude lists.
> - Use `host.mode: production` (the default; the Simulator provider works only in development), set `graphql.allow-introspection` to false if clients don't need it, restrict **CORS** origins, and keep connection strings in `@env()` or `@akv()` references.

On Azure SQL Database, `sp_invoke_external_rest_endpoint` can only reach allow-listed Azure domains (Azure OpenAI, Functions, Logic Apps, Storage, Key Vault, API Management and others); route anything else through API Management.
