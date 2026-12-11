---
id: dbx-da-model-security
title: Data modeling, metric views and securing data for analysts
platform: databricks
summary: Star, snowflake and data vault models in the medallion layers, metric views, the Unity Catalog namespace, privileges, ownership, workspace object permissions and PII protection.
verified: 2026-12
---
The analyst exam asks which model suits a layer, how a metric view keeps KPIs consistent, and how Unity Catalog and workspace permissions keep data safe when you share queries, dashboards and Genie Agents.

## Star, snowflake and data vault
tags: modeling, dbx.modeling
> - **Star schema**: one **fact** table (measures, foreign keys) + **denormalized dimension** tables; fewest joins, best for BI and dashboards.
> - **Snowflake schema**: dimensions split into normalized sub-dimensions (product → category → department); less redundancy, more joins.
> - **Data vault**: **hubs** (business keys), **links** (relationships between hubs), **satellites** (descriptive attributes and history); flexible and auditable, built for integrating many changing sources.
> - Declare `PRIMARY KEY` / `FOREIGN KEY` constraints (informational) so tools and Genie understand relationships.

## Models in the medallion architecture
tags: modeling, dbx.modeling
> - **Bronze**: raw data as ingested, appended; analysts generally shouldn't query it.
> - **Silver**: cleaned, deduplicated, typed, joined; often **3NF or data vault**.
> - **Gold**: business-level, aggregated, **dimensional (star) models** and data marts; serves dashboards, Genie and BI tools; materialized views are common here.

## Unity Catalog metric views
tags: dbx.modeling, dbx.governance
> - A **metric view** defines **measures** (aggregations) and **dimensions/fields** once, in YAML: `CREATE VIEW mv WITH METRICS LANGUAGE YAML AS $$ ... $$`, or with the Catalog Explorer editor.
> - Query with `SELECT region, MEASURE(revenue) FROM mv GROUP BY region`; `SELECT *` is not allowed.
> - Unlike a standard view, the grouping isn't fixed: ratios and distinct counts stay correct at any grain.
> - Used by SQL, dashboards, **Genie Agents**, **alerts** and external BI tools; optional **materialization** pre-aggregates and the engine rewrites queries to use it.
> - Creating one needs `SELECT` on the source, `CREATE TABLE` + `USE SCHEMA` on the target schema, `USE CATALOG`.

## Three-level namespace and privileges
tags: dbx.governance, dbx.security
> - Objects are addressed as **catalog.schema.object** (table, view, volume, function, model); a metastore sits above catalogs.
> - Reading a table needs `USE CATALOG` + `USE SCHEMA` + `SELECT`; changing rows needs `MODIFY`; creating needs `CREATE TABLE` on the schema; running a UDF needs `EXECUTE`.
> - Privileges **inherit** downward (grant SELECT on a schema = all its tables, now and future). `BROWSE` lets users see metadata without reading data.
> - Grant to **groups**, not individuals: `GRANT SELECT ON SCHEMA sales.gold TO \`analysts\``.

## Ownership and workspace object permissions
tags: dbx.governance, dbx.security
> - Every UC object has one **owner** with all privileges, who can grant them; transfer with `ALTER TABLE t OWNER TO \`team\``. Prefer a **group** owner so work doesn't stop when a person leaves.
> - `MANAGE` lets a non-owner manage grants on an object.
> - Workspace objects (folders, queries, dashboards, alerts, Genie Agents, notebooks) use **ACLs**: CAN VIEW / CAN RUN / CAN EDIT / CAN MANAGE; objects **inherit folder permissions**.
> - SQL warehouses: CAN USE to run queries, CAN MONITOR to see queries and profiles, CAN MANAGE to configure.
> - Sharing a dashboard or query does not grant data: data access still follows UC privileges (unless shared with embedded credentials).

## Protecting PII
tags: dbx.security, dbx.privacy, dbx.governance
> - **Column mask**: a SQL UDF bound to a column (`ALTER TABLE t ALTER COLUMN email SET MASK mask_email`) returns masked values to users outside a group.
> - **Row filter**: a boolean UDF (`ALTER TABLE t SET ROW FILTER f ON (region)`) hides rows.
> - **Dynamic view**: a view using `is_account_group_member()` to filter or redact; don't also grant access to the base table.
> - **Governed tags + ABAC policies** mask every column tagged (e.g. `pii`) across a catalog automatically.
> - Keep PII out of tag values and comments; share curated gold views instead of raw tables.
