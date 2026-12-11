---
id: azure-data-powerbi
title: Data visualization with Power BI (Azure Data Fundamentals)
platform: azure
summary: Power BI Desktop, service and mobile; reports vs dashboards; semantic models with relationships, measures and hierarchies; choosing the right visual.
verified: 2026-12
---
The last part of DP-900 covers Power BI at a user level: which tool does what, what a data model contains and which chart answers which question.

## Power BI capabilities
tags: powerbi.basics
> - **Power BI Desktop** (Windows): connect to sources, shape data with **Power Query**, build the model and author **reports**.
> - **Power BI service** (cloud): publish, share in **workspaces** and **apps**, scheduled refresh, **dashboards**, alerts, subscriptions, row-level security.
> - **Power BI Mobile**: view reports and dashboards on phones and tablets.
> - **Report**: one or more interactive pages built on one semantic model. **Dashboard**: a single page of **tiles pinned** from reports, created **only in the service**, can span several models.
> - **Paginated reports** (Report Builder) are for pixel-perfect printable output such as invoices.

Typical flow: Desktop (get data, model, report) → publish to the service → share via app or workspace → consume in browser, Teams or mobile.

## Data models in Power BI
tags: powerbi.model, modeling
> - A **semantic model** is a set of related tables used for analysis.
> - **Fact** tables store numeric events; **dimension** tables store the entities to filter and group by, each with a unique key. Most models have a **date** dimension.
> - **Relationships** are usually **one-to-many** from dimension to fact; filters flow from the one side to the many side (single direction by default).
> - **Measures** are DAX calculations evaluated at query time in the context of filters; **calculated columns** are computed per row at refresh.
> - **Hierarchies** (Year → Quarter → Month, Category → Product) let users **drill down** and up.

## Choosing visualizations
tags: powerbi.visuals
> - **Column/bar**: compare values across categories. **Line**: trend over time.
> - **Pie/donut**: parts of a whole with few categories. **Treemap**: hierarchical parts of a whole as nested rectangles.
> - **Card**: one key number. **KPI**/**gauge**: progress toward a target.
> - **Table**: exact values; **matrix**: rows and columns with subtotals and drill-down.
> - **Scatter**: correlation between two numeric values. **Map/filled map**: geographic data. **Slicer**: on-page filter.

AI visuals: **key influencers** finds factors driving a result; **decomposition tree** drills into a measure across dimensions in any order.
