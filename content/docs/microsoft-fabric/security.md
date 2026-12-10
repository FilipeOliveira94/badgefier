---
id: fabric-security
title: Security and governance in Fabric
platform: microsoft-fabric
summary: Workspace roles, item permissions, RLS/CLS/OLS/masking, OneLake security, labels, endorsement, domains.
verified: 2026-12
---
Three layers: **workspace role** (everything in the workspace), **item permission** (one item, for people outside the workspace), **data-level security** (rows, columns, objects, folders). Pick the narrowest layer that meets the requirement.

## Workspace roles
tags: fabric.security
> - **Admin**: everything, incl. delete workspace and add Admins.
> - **Member**: add Members/Contributors/Viewers, share items.
> - **Contributor**: create/edit/run items; **can't** share or manage access.
> - **Viewer**: read; SQL read only (no Spark/OneLake file access); sees masked data.

| Can… | Admin | Member | Contributor | Viewer |
| --- | --- | --- | --- | --- |
| Delete workspace, add Admins, change workspace settings | Yes | No | No | No |
| Add Members, Contributors, Viewers | Yes | Yes | No | No |
| Share items / manage item permissions | Yes | Yes | No | No |
| Create, edit, delete, run, schedule items | Yes | Yes | Yes | No |
| Read data via SQL (warehouse, SQL analytics endpoint) | Yes | Yes | Yes | Yes |
| Read lakehouse files/tables via Spark or OneLake | Yes | Yes | Yes | No |
| See unmasked data behind dynamic data masking | Yes | Yes | Yes | No |

## Item permissions
tags: fabric.security
> - **ReadData** = T-SQL access to all objects.
> - **ReadAll** = OneLake/Spark file access.
> - **Build** = create reports on the semantic model. **Reshare** = share onward.
> - SQL security does **not** apply to ReadAll/Spark access.

| Permission | Lakehouse label | Warehouse label | Grants |
| --- | --- | --- | --- |
| Read | (default) | (default) | See and connect to the item; no data by itself |
| ReadData | Read all SQL endpoint data | Read all data using SQL | SELECT on all objects through T-SQL |
| ReadAll | Read all Apache Spark data | Read all OneLake data | Read Delta/Parquet files with Spark, OneLake APIs, shortcuts |
| Build | Build reports on the default semantic model | Build reports | Create reports on the model |
| Reshare | Share | Share | Recipient can share it onward |

A user with ReadAll or a Contributor+ role reads files directly and **bypasses** T-SQL security (RLS, CLS, masking). SQL-only consumers should get ReadData, never ReadAll.

## SQL security: RLS, CLS, OLS, masking
tags: fabric.security, fabric.warehouse
> - **RLS**: inline TVF `WITH SCHEMABINDING` + `CREATE SECURITY POLICY ... ADD FILTER PREDICATE` (filter only).
> - **CLS**: `GRANT SELECT ON t (c1, c2)`.
> - **OLS**: schema grant + `DENY` on the exception; DENY wins.
> - **DDM**: `email()`, `default()`, `partial()`, `random()`; `GRANT UNMASK`. Masking ≠ hiding (inference possible).

```
CREATE FUNCTION sec.fn_region(@Region varchar(20))
RETURNS TABLE WITH SCHEMABINDING AS
RETURN SELECT 1 AS ok
WHERE @Region = USER_NAME() OR IS_ROLEMEMBER('Managers') = 1;

CREATE SECURITY POLICY sec.RegionPolicy
ADD FILTER PREDICATE sec.fn_region(Region) ON dbo.Sales
WITH (STATE = ON);
```

| Need | Implement |
| --- | --- |
| Hide columns | `GRANT SELECT ON dbo.T (c1, c2) TO role` |
| Hide objects | `GRANT SELECT ON SCHEMA::sales TO role; DENY SELECT ON sales.Secret TO role;` |
| Expose a view, not its table | Grant the view only (ownership chaining) |
| Obfuscate | `ALTER TABLE dbo.T ALTER COLUMN Email ADD MASKED WITH (FUNCTION = 'email()')` |
| See real values | `GRANT UNMASK TO user` |

Masked columns still filter on real values (`WHERE Email = 'x@y.com'`). If a column must not be visible at all, use CLS.

## OneLake security
tags: fabric.security
> - OneLake data access roles grant read on **specific folders/tables** of a lakehouse.
> - Use for "HR can read only Files/hr" with Spark/OneLake access.

OneLake security applies to Spark and OneLake API access, complementing SQL-level security for T-SQL access.

## Governance features
tags: fabric.governance, fabric.security
> - **Sensitivity labels** (Purview): classify, flow downstream, persist on export; don't grant access.
> - **Endorsement**: Promoted = anyone with write; Certified/Master data = authorized reviewers.
> - **Domains** group workspaces; one domain per workspace; domain admins.
> - **Workspace identity** + resource instance rule = trusted access to firewalled ADLS Gen2.

- **Sensitivity labels** come from Microsoft Purview Information Protection; a tenant setting must allow applying them. Labels are inherited downstream (semantic model → report) and persist on export to Excel/PDF/PowerPoint.
- **Endorsement**: *Promoted* by anyone with write permission; *Certified* and *Master data* only by reviewers a Fabric admin authorizes.
- **Domains** group workspaces by business area, have domain admins, support subdomains and drive filtering in the OneLake catalog.
- **Service principals** need the tenant setting allowing them to call Fabric APIs, plus a workspace role.
- **Trusted workspace access**: a workspace identity and a resource instance rule on the storage account let shortcuts, pipelines and COPY INTO reach firewall-protected ADLS Gen2.
