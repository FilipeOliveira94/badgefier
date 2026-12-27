---
id: dbx-pro-observability
title: Monitoring and alerting on Databricks
platform: databricks
summary: System tables for cost, audit and job monitoring, pipeline event logs, Databricks SQL alerts, job notifications and the Jobs API and CLI.
verified: 2026-12
---
Know which source answers which question: **system tables** for history across the account, the **pipeline event log** for one pipeline's health and data quality, **job run views and APIs** for live status, and **alerts/notifications** to push problems to people.

## System tables
tags: dbx.monitoring
> - Read-only Unity Catalog tables under `system`: `system.billing.usage` and `list_prices` (cost), `system.access.audit` (who did what), `system.access.table_lineage`, `system.compute.clusters` / `node_timeline` / `warehouse_events`, `system.lakeflow.jobs`, `job_run_timeline`, `job_task_run_timeline`, `pipelines`, `system.query.history`, `system.storage.predictive_optimization_operations_history`.
> - Access: `USE CATALOG` on `system` plus `USE SCHEMA` and `SELECT` on the schemas (granted by an admin).
> - Default retention **395 days** for most tables (billing usage indefinite); not real-time.
> - To cost each job or pipeline, join `billing.usage` with `list_prices` on `sku_name` and the period the price was valid, then group by `usage_metadata.job_id`, `dlt_pipeline_id` or custom tags.

## Pipeline event log
tags: dbx.monitoring, dbx.pipelines
> - Every pipeline writes an event log; query it with `event_log('<pipeline_id>')` or publish it to a named UC table in pipeline settings.
> - `flow_progress` events: row counts, **data quality** (`details:flow_progress.data_quality.expectations` - passed/failed per expectation; `dropped_records`) and **backlog** (`metrics.backlog_bytes`).
> - `update_progress` (update state), `user_action`, `flow_definition` (lineage), `cluster_resources` (autoscaling, classic compute).
> - By default only the pipeline run-as user can query it; share through a view.

## Databricks SQL alerts
tags: dbx.monitoring
> - An alert runs **its own query on a schedule** and evaluates a condition; states **OK**, **TRIGGERED**, **ERROR**.
> - Notifications go to subscribers (users or admin-configured notification destinations such as webhooks) when the state changes.
> - Use cases: business metric thresholds, failed-row counts from the event log, cost spikes from `system.billing.usage`, failed jobs from `system.lakeflow`.
> - An alert can run as a **job task**; downstream tasks can branch on its result.

## Jobs notifications and monitoring
tags: dbx.monitoring, dbx.jobs
> - Notifications on **start, success, failure, duration warning** (needs an expected duration) and **streaming backlog**; to email or system destinations (up to three per event).
> - Mute notifications for skipped or canceled runs; "until last retry" for tasks.
> - The **Runs** tab and matrix view show history (60 days); jobs deployed by a bundle are read-only in the UI.
> - Programmatic: Jobs REST API and CLI (`databricks jobs list-runs`, `get-run`, `get-run-output`, `run-now`, `repair-run`), Python SDK.

`run-now` in the CLI waits for the run to finish by default (`--no-wait` returns immediately, `--timeout` default 20 minutes). For long-term history beyond 60 days use `system.lakeflow` tables.
