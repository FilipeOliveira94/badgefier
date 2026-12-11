---
id: sql-ai-integration
title: Integrating SQL databases with Azure services
platform: azure
summary: Data API builder configuration for REST, GraphQL and MCP (entities, relationships, caching, pagination, filtering, deployment), Azure Monitor and Application Insights, and reacting to data changes with CES, CDC, change tracking, Azure Functions and Logic Apps.
verified: 2026-12
---
**Data API builder (DAB)** turns tables, views and stored procedures into REST, GraphQL and MCP endpoints from one JSON configuration file, with no API code to write. Change feeds then let other services react when rows change.

## Data API builder configuration
tags: azure.sql-ai-integ
> - `dab-config.json` sections: **`data-source`** (database-type `mssql`, connection string from **`@env('...')`** or **`@akv('...')`**), **`runtime`** (rest, graphql, mcp, host, cache, pagination, telemetry) and **`entities`**.
> - Build it with the CLI: `dab init` (data source and runtime), `dab add` (an entity with source, type and permissions), `dab update`, `dab validate`, `dab start`.
> - Defaults: REST at **`/api`**, GraphQL at **`/graphql`**, MCP at **`/mcp`**; `host.mode` is **production** unless set to development.
> - **`autoentities`** (SQL Server family) exposes objects that match name patterns at startup instead of listing each entity.

## Entities, permissions and relationships
tags: azure.sql-ai-integ
> - Each entity has a `source` (`object`, `type`: `table`, `view` or `stored-procedure`), optional `rest` and `graphql` settings, and **`permissions`** (role plus actions `create`, `read`, `update`, `delete`, `execute` or `*`).
> - **Views need a key**: mark it with `fields[].primary-key` (DAB 2.0) or the older `key-fields`.
> - Stored procedures: `parameters`, REST `methods` (for example `["GET"]`) and GraphQL `operation` (`query` or `mutation`); the action is **`execute`**.
> - **Relationships** (`cardinality` `one` or `many`, `target.entity`, source and target fields, `linking.object` for many-to-many) let GraphQL return nested objects in one request.

Roles: `anonymous` and `authenticated` are built in; custom roles come from the identity provider and are chosen with the `X-MS-API-ROLE` header.

## Querying: pagination, filtering, caching
tags: azure.sql-ai-integ
> - REST: `GET /api/Book?$select=id,title&$filter=year ge 1970&$orderby=title&$first=10`; one row by key with `/api/Book/id/42`.
> - Pagination is keyset based: the response has **`nextLink`** with an **`$after`** token; GraphQL uses `first`, `after`, and returns `hasNextPage` and `endCursor`. Default page size **100**.
> - GraphQL filters use a `filter` argument (`{ year: { gte: 1970 } }`) and `orderBy`.
> - **Caching**: turn on `runtime.cache` and the entity `cache` (`enabled`, `ttl-seconds`, level `L1` in memory or `L1L2` with a distributed cache); caching applies to reads.

## Deploying Data API builder
tags: azure.sql-ai-integ
> - DAB runs as a container image or .NET tool; common hosts are **Azure Container Apps** and **Azure App Service**.
> - Ship the config file with the container and keep secrets out of it: `@env()` for app settings, `@akv()` for **Azure Key Vault**.
> - Connect to the database with a **managed identity** (`Authentication=Active Directory Managed Identity` or Default in the connection string).
> - Run `dab validate` in CI to catch config errors before deployment.

## Monitoring with Azure Monitor
tags: azure.sql-ai-integ
> - **Application Insights**: request, dependency and exception telemetry for the API tier; DAB sends it with `runtime.telemetry.application-insights.connection-string` (OpenTelemetry also supported).
> - **Log Analytics**: send Azure SQL **diagnostic settings** (query store runtime stats, errors, blocks, deadlocks, timeouts) and audit logs to a workspace; query with KQL and alert.
> - **Metrics** (CPU, DTU or vCore percentage, storage, connections) need no setup and drive metric alerts.
> - Use Application Insights for "which API call is slow", Log Analytics for "which query or error in the database".

## Reacting to data changes
tags: azure.sql-ai-integ, azure.sql-ai-models
> - **Change event streaming (CES)**: the engine **pushes** row changes as JSON events to **Azure Event Hubs** (or Fabric Eventstream); at-least-once delivery, full recovery model; can't be combined with CDC on the same database.
> - **Change data capture (CDC)**: reads the log into **change tables** with before and after values and full history; consumers poll the change tables.
> - **Change tracking**: records **which rows** changed (keys and operation, net changes) with low overhead; no old values; read with `CHANGETABLE(CHANGES ...)`.
> - **Azure Functions SQL trigger** uses **change tracking** (enable it on the database and table) and polls in batches; **Logic Apps** SQL connector triggers start workflows when rows are created or modified.

| Need | Choose |
| --- | --- |
| Stream every change to Event Hubs in near real time with no polling code | CES |
| Keep the old and new values of each change for audit or ETL | CDC |
| Know which rows changed since the last sync, cheaply | Change tracking |
| Run code (for example re-embed a row) when a row changes | Azure Functions SQL trigger |
| Low-code workflow on new rows (email, approval, call an API) | Logic Apps |
