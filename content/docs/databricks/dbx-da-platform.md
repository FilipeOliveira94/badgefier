---
id: dbx-da-platform
title: Databricks for data analysts - platform, discovery and import
platform: databricks
summary: Platform components an analyst meets, Catalog Explorer, certified and tagged data, lineage, Marketplace and the ways to bring data in (upload, read_files, Auto Loader, Lakeflow Connect, OpenSharing).
verified: 2026-12
---
The Data Analyst Associate exam expects you to know what each platform piece is for, how to find trusted data in Unity Catalog and how data reaches a table you can query. You don't build pipelines on this exam; you pick the right tool and read the result.

## Platform components for analysts
tags: dbx.platform, dbx.discovery
> - **Databricks SQL**: SQL editor, queries, **SQL warehouses**, AI/BI dashboards, alerts. **Genie Agents** (formerly Genie spaces) answer natural-language questions; **Genie Code** (formerly Databricks Assistant) helps write and fix code.
> - **Unity Catalog** governs data and AI assets; **Delta Lake** is the default table format (ACID, history, time travel).
> - **Lakeflow**: Lakeflow Connect (ingestion), **Lakeflow Spark Declarative Pipelines** (streaming tables and materialized views), **Lakeflow Jobs** (orchestration).
> - **Lakebase**: a fully managed **Postgres** (OLTP) database for low-latency apps; it can sync Unity Catalog tables into Postgres; compute autoscales and can scale to zero; branches for dev/test.
> - **AI functions** (`ai_query`, `ai_classify`, `ai_summarize`, ...) call LLMs from SQL; **Photon** is the vectorized engine behind SQL warehouses.

The "Data Intelligence" part means the platform uses Unity Catalog metadata (descriptions, lineage, usage) to power Genie, search and Genie Code. The exam guide also names Mosaic AI (building and serving models and agents); analysts mainly touch AI through AI functions and Genie.

## Databricks Marketplace
tags: dbx.discovery, dbx.sharing
> - An open exchange of **datasets, notebooks, AI models**, agent skills and MCP servers from providers.
> - Built on **OpenSharing** (formerly Delta Sharing): no data copy; shared data shows up as a **read-only catalog**.
> - Some listings are **instant access** (accept terms), others need **provider approval**; **private exchanges** limit listings to invited consumers.
> - Requesting access needs a workspace; Unity Catalog gives the deepest integration.

## Catalog Explorer and certified data
tags: dbx.discovery, dbx.governance
> - **Catalog Explorer** shows catalogs, schemas, tables, views, volumes, functions and models with details, sample data, permissions, history and **lineage**.
> - **Certified / deprecated** is the system governed tag **`system.certification_status`** (values `certified`, `deprecated`); certified shows a check mark, deprecated a restricted icon.
> - Assign it with the object's menu (**Assign certification**) or `SET TAG ON TABLE t \`system.certification_status\` = \`certified\``; needs **ASSIGN** on the tag plus APPLY TAG (or ownership).
> - Search with `certificationStatus:certified` or the Certification status filter; Genie One favours certified assets.

Certification applies to catalogs, schemas, tables, views, metric views, volumes, functions, models, dashboards, Genie Agents and notebooks.

## Tags and governed tags
tags: dbx.discovery, dbx.governance
> - **Governed tags** are account-level tags with allowed keys and values; only principals with **ASSIGN** on the tag can apply them (lock icon). **System tags** are predefined by Databricks (wrench icon).
> - Apply in Catalog Explorer (Tags > Add tags) or SQL: `ALTER TABLE t SET TAGS ('domain' = 'sales')`, `ALTER TABLE t ALTER COLUMN c SET TAGS ('pii' = 'email')` (one column per command).
> - Up to **50 tags per object**; keys are case-sensitive; tags are plain text, so never put secrets in them.
> - Workspace search finds objects by tag, including tags inherited from the catalog or schema.

## Lineage, including external lineage
tags: dbx.discovery, dbx.governance
> - Unity Catalog captures **table- and column-level lineage** automatically for queries run on Databricks (notebooks, jobs, dashboards, SQL).
> - In Catalog Explorer open the table's **Lineage** tab > **See lineage graph**; click a column to see its upstream columns.
> - **External lineage**: register outside systems (e.g. Salesforce upstream, Tableau downstream) as external metadata linked to UC objects so the graph shows the full path.
> - Viewing lineage needs at least **BROWSE** on the catalog; programmatic access via `system.access.table_lineage` and `column_lineage`.

Use lineage for impact analysis ("which dashboards break if I change this column?") and to judge whether a source is trustworthy.

## Uploading files in the workspace UI
tags: dbx.ingest, dbx.discovery
> - **New > Add or upload data > Create or modify a table**: CSV, TSV, JSON, Avro, Parquet, Excel and text; up to **10 files**, **under 2 GB** total; zip/tar not supported.
> - Creates a **managed Delta table** (or **overwrites** an existing one); needs a running compute resource and `CREATE TABLE` on the schema.
> - Options: header row, delimiter, auto-detect column types (off = all STRING), edit column names and types in the preview.
> - **Upload files to a volume** instead when you want to keep the raw file (up to 5 GB per file in the UI; needs `WRITE VOLUME`).

## Ways to bring data in
tags: dbx.ingest
> - **Files in cloud storage (S3)**: an **external location** + `read_files`, `COPY INTO` (idempotent batch) or **Auto Loader** (incremental, exactly once; `STREAM read_files` in a streaming table).
> - **SaaS and databases**: **Lakeflow Connect** managed connectors (Salesforce, Workday, SQL Server ...) load incrementally into UC tables with no code.
> - **Other organizations**: **OpenSharing** (formerly Delta Sharing) shares and **Marketplace** listings; read-only, no copy.
> - **APIs and apps**: push data through REST APIs (for example the SQL Statement Execution API or a custom notebook), or query in place with **Lakehouse Federation**.
> - **One-off small files**: the upload UI.
