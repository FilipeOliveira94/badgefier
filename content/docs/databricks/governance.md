---
id: dbx-governance
title: Unity Catalog governance and security
platform: databricks
summary: Securable hierarchy, managed vs external tables, GRANT/REVOKE and privilege inheritance, row filters and column masks, ABAC policies with governed tags, lineage and audit.
verified: 2026-12
---
Unity Catalog governs every data asset in one place: **metastore → catalog → schema → table/view/volume/function/model**. Permissions are granted to users, groups or service principals, preferably **groups**.

## Managed and external tables
tags: dbx.governance
> - **Managed table**: UC manages the data files in managed storage; `DROP TABLE` deletes the data (recoverable with `UNDROP` for 7 days); gets predictive optimization.
> - **External table**: data at a path you manage, registered through an **external location** (storage credential + path); `DROP TABLE` removes only metadata.
> - Convert external to managed with `ALTER TABLE ... SET MANAGED`.

Prefer managed tables unless other tools must write the files directly. Storage credentials and external locations are themselves securables that admins grant.

## Privileges
tags: dbx.governance
> - To read a table you need `USE CATALOG` on the catalog, `USE SCHEMA` on the schema and `SELECT` on the table.
> - `MODIFY` allows insert/update/delete; `CREATE TABLE` on a schema allows creating tables.
> - Privileges **inherit downward**: `SELECT` on a catalog applies to all current and future tables in it.
> - `GRANT SELECT ON TABLE t TO \`analysts\``; `REVOKE ... FROM ...`; `SHOW GRANTS ON ...`.
> - The **owner** of an object has all privileges on it and can grant them.

## Row filters and column masks
tags: dbx.governance, dbx.security
> - A **row filter** is a SQL UDF returning BOOLEAN, bound with `ALTER TABLE t SET ROW FILTER f ON (col)`; rows where it returns FALSE are hidden.
> - A **column mask** is a SQL UDF returning the value or a masked value, bound with `ALTER TABLE t ALTER COLUMN c SET MASK m`; one mask per column.
> - Use `is_account_group_member('group')` inside the function to vary results by group.
> - Can't be applied to views; time travel and clones aren't supported on tables with them.

Dynamic views are the older alternative: a view that uses `is_account_group_member` in its `WHERE` or `CASE` expressions.

## ABAC policies and governed tags
tags: dbx.governance, dbx.security
> - **Governed tags** describe data (e.g. `pii = ssn`); only authorized users can assign them.
> - **ABAC policies** (row filter or column mask policies) attach at catalog, schema or table level and apply automatically to every table or column with matching tags, including new ones.
> - One policy replaces many per-table filters/masks and scales with tagging.

## Lineage and audit
tags: dbx.governance
> - Column-level **lineage** is captured automatically for queries on UC data.
> - **System tables** (`system.access.audit`, `system.billing.usage`, `system.lakeflow.*`) give audit, cost and job history you can query with SQL.
