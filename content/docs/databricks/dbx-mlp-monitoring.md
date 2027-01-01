---
id: dbx-mlp-monitoring
title: Monitoring ML in production - drift tests, data profiling and endpoint health
platform: databricks
summary: Statistical drift tests for numeric and categorical data, choosing a profile type, baseline versus consecutive drift, granularities and slices, custom metrics, alerts, the components of a monitoring pipeline, inference tables and serving endpoint health metrics.
verified: 2026-12
---
Data profiling is the current name of **Lakehouse Monitoring** (the exam guide still uses the old name). The associate doc lists the profile types and output tables; this doc is about reading the numbers and wiring them into alerts and retraining.

## Drift tests and significance
tags: dbx.ml-monitoring
> - **Numeric** columns: **KS test** (statistic and p-value), **Wasserstein distance**, **PSI**.
> - **Categorical** columns: **chi-squared test** (statistic and p-value), **total variation**, **L-infinity** and **Jensen-Shannon** distance.
> - A **small p-value** (for example below 0.05) means the two distributions are unlikely to be the same; with very large samples even tiny, harmless shifts become "significant", so also look at a **distance** and its business impact.
> - **PSI**: below 0.1 no significant change, 0.1 to 0.2 moderate, 0.2 or more significant.

Distances (Wasserstein, JS, TV) measure **how far** distributions moved; tests measure **how sure** we are that they moved. Jensen-Shannon is bounded and symmetric, so it is easy to threshold across columns. L-infinity is the largest change in any single category's share, good for catching one category that suddenly dominates.

## Choosing a profile type
tags: dbx.ml-monitoring
> - **Snapshot**: the table as a whole at each refresh (a dimension or feature table without a time column; up to 4 TB).
> - **Time series**: a table with a timestamp column; metrics per **time window** (`granularities` such as 1 hour, 1 day, 1 week).
> - **Inference**: model request logs with `timestamp`, `model_id`, `prediction`, optional `label` and `problem_type` (classification or regression); adds **model quality** and fairness metrics, sliced per model id.
> - One profile per table; metrics land in `<table>_profile_metrics` and `<table>_drift_metrics`, with a generated dashboard.

Refreshes run on serverless compute, on demand or on a cron schedule. The first refresh of a time series or inference profile only looks at the last 30 days; enabling change data feed lets later refreshes process only new rows.

## Baseline versus consecutive drift
tags: dbx.ml-monitoring
> - **CONSECUTIVE** drift compares each window with the **previous** window: catches sudden changes, but slow drift can stay below the threshold every week.
> - **BASELINE** drift compares each window with a **baseline table** (for example the training data or a validated period); catches gradual drift and is generated only when a baseline is set.
> - The baseline should have the same columns as the monitored table (for inference tables, the training features and the model's predictions on them).
> - Drift values are current window minus the comparison window.

## Granularities and slices
tags: dbx.ml-monitoring
> - **Granularities** set window sizes; several can be computed at once (1 day for ops dashboards, 1 week for model reviews).
> - **`slicing_exprs`** compute every metric per subset: `"country"` gives one slice per value, `"amount > 1000"` gives true and false slices. The whole table has null `slice_key` and `slice_value`.
> - Inference profiles slice by **`model_id`** automatically, so two model versions can be compared on one table.
> - Too many slice values multiply cost and dashboard noise: slice on columns with few distinct values.

Use slices to find drift or a quality drop hidden in the overall number (one region, one device type) and to compute fairness metrics, which appear for Boolean slices on classification problems.

## Custom metrics for monitoring
tags: dbx.ml-monitoring
> - **Aggregate** metrics are SQL expressions over the profiled columns (`avg(CASE WHEN ...)`), stored in the profile table.
> - **Derived** metrics combine aggregate metrics without rescanning data.
> - **Drift** custom metrics compare a metric between windows (`{{current_df}}` and `{{base_df}}`), stored in the drift table.
> - Metrics over several columns use `input_columns=[":table"]`; their rows have `column_name = ":table"`.

Typical professional cases: an **expected cost** of errors weighted by order value, the share of predictions above a decision threshold, or a calibration gap between mean predicted probability and observed rate.

## Alerts on drift and quality
tags: dbx.ml-monitoring, dbx.ml-retrain
> - Alerts are **Databricks SQL alerts** on a query over the profile or drift metrics table.
> - Conditions: a statistic out of range (null share above 5%), drift above a threshold (`js_distance > 0.2` against baseline), a quality metric falling (`f1_score < 0.8`).
> - Destinations: email (default), **webhooks**, Slack or PagerDuty; a webhook can start a retraining job.
> - Refresh failures can email up to five addresses through the profile's notification settings.

## Monitoring pipeline components
tags: dbx.ml-monitoring, dbx.ml-health
> - **Logging**: inference tables capture requests and responses; batch jobs write predictions with a timestamp and model version.
> - **Drift detection**: data profiling on the (unpacked) inference table, against a baseline and between windows.
> - **Model performance**: join delayed **ground-truth labels** to the logged predictions, then profile quality metrics.
> - **Model health**: endpoint latency, error rate and resource use, plus failed requests in the logs.

The raw inference table stores JSON `request` and `response` strings; a scheduled job unpacks them into a flat table (features, prediction, model id, timestamp), joins labels when they arrive, and that processed table gets the inference profile.

## Inference tables
tags: dbx.ml-health, dbx.ml-monitoring
> - **AI Gateway-enabled inference tables** (marked legacy; AI Gateway is now Unity Gateway) log requests and responses of a serving endpoint to a Unity Catalog Delta table (custom models, external models, provisioned throughput).
> - Columns include `request_id`, `event_time`, `status_code`, `latency_ms`, `request`, `response`, `requester` and the destination model.
> - Rows can take **up to an hour** to appear; payloads above **10 MiB** are not logged (flagged in `logging_error_codes`).
> - Enable them on a new or existing endpoint in the Serving UI or with the REST API; you need `CREATE TABLE`, `USE CATALOG` and `USE SCHEMA` on the target.

Do not rename, change or delete the inference table: logging can stop. Use it for quality monitoring, debugging and as new training data.

## Endpoint health
tags: dbx.ml-health
> - The Serving UI shows **latency**, **request rate**, **error rate** (4xx and 5xx), **CPU usage** and **memory usage** for the last 14 days.
> - **Build logs** explain failed container builds (often missing packages); **service logs** show stdout and stderr from the model server (use `logging.warning` for immediate output).
> - Export health metrics to **Prometheus** or **Datadog** through the metrics export API for long-term dashboards and paging.
> - Rising latency with high CPU or provisioned concurrency at its limit points to scaling (larger workload size, no scale-to-zero, route optimisation); rising 4xx points to callers sending the wrong schema.

Health metrics say whether the endpoint works; they say nothing about whether predictions are right. That needs inference tables plus labels.
