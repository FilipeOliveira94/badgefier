---
id: dbx-da-dashboards
title: AI/BI dashboards, visualizations and alerts
platform: databricks
summary: Dashboard datasets, pages and widgets, visualization choice, filters and parameters, publishing and data permissions, sharing, embedding, schedules and subscriptions, SQL alerts.
verified: 2026-12
---
AI/BI dashboards (formerly Lakeview) are the current Databricks dashboards. You build datasets on the **Data** tab, lay out widgets on **pages**, then **publish** a snapshot that others view.

## Datasets, pages and widgets
tags: dbx.dashboards
> - **Datasets** come from a UC table, view, **metric view**, an uploaded file or a **SQL query**; one dashboard can have many datasets (limit 100) and up to **15 pages**.
> - **Widgets**: visualizations, **text** (Markdown), **images**, and **filters**; up to 100 widgets per page.
> - Dashboard queries are **read-only** (no CREATE/INSERT/DELETE).
> - Viewers can access every column of a dataset, even unused ones: avoid `SELECT *` and select only what they should see.
> - **Custom calculations** add calculated fields without editing the dataset SQL.

## Choosing visualizations
tags: dbx.dashboards
> - **Counter**: one KPI (with optional comparison). **Line**: trend over time. **Bar**: compare categories. **Pie**: parts of a whole with few categories, never time series.
> - **Scatter**: relationship between two numbers; **bubble** adds size. **Histogram**: distribution in bins; **box**: spread and outliers.
> - **Heatmap**: values over two categorical dimensions; **pivot**: cross-tab; **funnel**: drop-off across stages; **sankey**: flows; **combo**: bars and lines with dual axes; **choropleth/point map**: geography.
> - In the SQL editor or a notebook, click **+** above the results > **Visualization**; the notebook **data profile** gives quick column statistics.

## Filters and parameters
tags: dbx.dashboards
> - **Field filters** filter dataset columns without changing SQL (fast; small datasets filter in the browser). **Parameter filters** substitute a value into the query (`:region`) and re-run it; use them in subqueries or before a join.
> - Scope: **global** (all pages), **page-level**, **widget-level** (fixed by the author). **Cross-filtering**: click a bar to filter other charts on the same dataset.
> - Parameter types: string, numeric, date, date and time; date range creates `:p.min` and `:p.max`. Multi-select: `array_contains(:p, col)`.
> - Test parameters with their **default values** (the dashboard runs with them when no value is picked). Selections are kept in the URL.
> - In the SQL editor, named markers `:name` replace the legacy `{{ }}` syntax; `IDENTIFIER(:tbl)` parameterizes object names.

Filters change what is displayed, not what users may access: use row filters and column masks for security.

## Publishing and data permissions
tags: dbx.dashboards, dbx.security
> - **Publish** creates a snapshot; editing the draft does not change it until you publish again.
> - **Share data permissions** (embedded credentials, default): viewers query with the **publisher's** permissions. **Individual data permissions**: each viewer needs access to the data.
> - Dashboard ACLs: **CAN VIEW / CAN RUN / CAN EDIT / CAN MANAGE**; editing the draft needs CAN EDIT; dashboards inherit folder permissions.
> - Share with users, groups, **All workspace users**, or **anyone in my account** (account users without workspace access get CAN RUN); **Copy link** gives the URL.
> - Published dashboards have **Ask Genie**: a companion Genie Agent built from the datasets (uses publisher credentials when embedded credentials are on).

## Embedding dashboards
tags: dbx.dashboards
> - Only **published** dashboards can be embedded; admins first set the allowed **embedding surfaces** (domains).
> - **Basic embedding**: iframe from the Share dialog; viewers sign in with Databricks accounts.
> - **Embedding for external users**: viewers have no Databricks account; the app authenticates with a **service principal** (OAuth token valid one hour); Ask Genie is not available there.

## Schedules and subscriptions
tags: dbx.dashboards
> - A **schedule** refreshes the published dashboard (frequency + time zone, or Quartz cron) on a chosen SQL warehouse and warms the result cache.
> - **Subscribers** (up to 100 per schedule) get a **PDF snapshot** by email (optional CSV/Excel attachments) or a PNG + link in **Slack/Teams**; admins create notification destinations first.
> - Editors can add anyone; CAN VIEW users can subscribe only themselves.
> - Pause keeps the settings but stops refreshes and emails; **Run now** runs once without changing the cadence.

## SQL alerts
tags: dbx.dashboards, dbx.monitoring
> - An **alert** runs its own query on a **schedule** on a chosen SQL warehouse and evaluates a **condition**: a column's first value or an aggregate (SUM, AVG ...) compared with an operator to a **threshold**.
> - States: **OK**, **TRIGGERED**, **ERROR** (new alerts have no UNKNOWN). Set the **empty result state** for queries that return no rows.
> - Notify **users** or **notification destinations** (email, Slack, Teams, webhook, PagerDuty) created by admins; optional **Notify on OK**, repeat frequency and a custom template.
> - Alerts can query **metric views** and can run as a task in **Lakeflow Jobs**.
