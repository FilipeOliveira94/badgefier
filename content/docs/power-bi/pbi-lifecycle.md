---
id: pbi-lifecycle
title: Power BI lifecycle: projects, XMLA endpoint, reusable assets and impact analysis
platform: power-bi
summary: Power BI Desktop projects (.pbip), deployment rules for semantic models, XMLA read/write, templates (.pbit), data source files (.pbids), shared semantic models, lineage and impact analysis.
verified: 2026-12
---
Fabric Git integration and deployment pipelines (see the Fabric lifecycle doc) work on Power BI items too. This doc covers the Power BI side: the text formats, the XMLA endpoint and the files teams reuse.

## Power BI Desktop projects (.pbip)
tags: pbi.lifecycle, fabric.lifecycle
> - **File > Save as > Power BI Project (.pbip)** saves the report and model as folders of text files.
> - `<name>.SemanticModel` holds the model as **TMDL** in `/definition`; `<name>.Report` holds the report (entry `definition.pbir`).
> - Default **.gitignore** excludes `cache.abf` (local data) and `localSettings.json`.
> - Use with Git: diffs, pull requests, merges; Fabric Git integration uses the same folder format.

- PBIX ↔ PBIP conversion is only through Save as.
- Keep the root folder short (Windows 260-character path limit); don't save directly to OneDrive/SharePoint.
- Sensitivity labels aren't kept in project files.
- Publishing a project from Desktop also uploads the local data cache; Git integration and REST APIs deploy metadata only (refresh afterwards).

## Deployment pipelines for semantic models
tags: pbi.lifecycle, fabric.lifecycle
> - **Deployment rules** live on the **target stage** and need item **ownership**.
> - Semantic models support **data source rules** and **parameter rules**; reports have none.
> - Rules apply at the **next deployment**.
> - Prefer **parameters** (server, database) + parameter rules; data source rules only cover some sources and not parameterized ones.

- Deployment copies metadata, not data: refresh the model in the target stage after the first deployment.
- A report deployed with its model is rebound to the model in the same stage (autobinding).
- For Direct Lake on OneLake models, use M parameters and parameter rules rather than data source rules.

## XMLA endpoint
tags: pbi.lifecycle
> - Connect tools with `powerbi://api.powerbi.com/v1.0/myorg/<Workspace>` (Premium/Fabric capacity or PPU).
> - **Read only** (default): DAX Studio, Excel, SSMS queries. **Read write** (capacity setting): Tabular Editor, ALM Toolkit, Visual Studio, TMSL scripts.
> - Writing via XMLA to a Desktop-authored model blocks **downloading the .pbix**: keep the source file.
> - Contributor+ = write (database admin); **Build** = read through XMLA, RLS enforced.

- Uses: deploy models from Visual Studio/Tabular Editor, metadata-only changes with ALM Toolkit (keeps partitions), partition-level refresh, OLS and advanced properties.
- Credentials can't be deployed through XMLA: set them in the model settings, then refresh.
- XMLA refreshes have no 48-per-day limit and no scheduled-refresh timeout.

## Reusable assets
tags: pbi.lifecycle
> - **.pbit** (template): report pages, model, queries and parameters, **no data**; opening it prompts for parameters, then loads data with the user's credentials.
> - **.pbids** (data source file): JSON with **one** connection (no credentials, no tables); opens Navigator in Desktop.
> - **Shared semantic model**: one certified model reused by many reports (live connection), Build permission.
> - Export .pbids from **Data source settings**; export .pbit from **File > Export**.

| Goal | Use |
| --- | --- |
| Same layout and measures, each team loads its own data | .pbit with parameters |
| Point authors at the approved server and database | .pbids |
| One governed set of measures for many reports | Shared semantic model (endorsed) |
| Extend a shared model with local tables | Composite model (DirectQuery to the semantic model) |

## Lineage and impact analysis
tags: pbi.lifecycle, fabric.governance
> - **Lineage view** shows how items connect: sources → lakehouse/warehouse/dataflow → semantic model → reports.
> - **Impact analysis** (from lineage or the item's details): child items vs **all downstream** items, grouped by type or workspace.
> - **Notify contacts** emails the contact lists of affected workspaces.
> - Needs **write** permission on the item; items you can't access show as Limited access.

Run impact analysis before renaming a column, changing a data type or removing a table, then notify owners of affected reports.
