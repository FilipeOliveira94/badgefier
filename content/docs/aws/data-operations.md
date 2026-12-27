---
id: aws-data-operations
title: Orchestration, operations and data quality on AWS
platform: aws
summary: Step Functions vs MWAA vs EventBridge vs Glue workflows, Athena and QuickSight for analysis, CloudWatch and CloudTrail monitoring, Glue Data Quality and DataBrew.
verified: 2026-12
---
Orchestrate with the lightest tool that handles your dependencies; monitor with CloudWatch (metrics, logs, alarms) and audit with CloudTrail.

## Orchestration
tags: aws.orchestration
> - **Step Functions**: serverless state machines; retries, catch, parallel and map states; direct service integrations.
> - **MWAA**: managed Apache Airflow when you need Airflow DAGs and operators.
> - **EventBridge**: schedules and event rules (for example, S3 object created → start a workflow).
> - **Glue workflows/triggers**: chain Glue crawlers and jobs.

Step Functions `Retry` handles transient errors with backoff; `Catch` routes failures to a handler (for example, SNS notification). The Map state fans out over items (Distributed Map for very large sets in S3). Express workflows suit high-volume, short runs.

## Analysis and querying
tags: aws.operations, sql
> - **Athena**: serverless SQL over S3; pay per data scanned; workgroups set limits and result locations.
> - **Redshift**: complex, high-concurrency BI SQL.
> - **AWS Quick Sight** (formerly Amazon QuickSight): dashboards; SPICE in-memory engine.
> - Athena federated queries reach other stores through connectors.

Athena workgroups can enforce per-query data-scanned limits and separate costs by team. CTAS writes query results as new tables (Parquet, partitioned).

## Monitoring and logging
tags: aws.monitoring
> - **CloudWatch**: metrics, logs, alarms, dashboards; Logs Insights to query logs.
> - **CloudTrail**: who called which API, when (audit); data events for S3 object-level access.
> - Alarms → SNS for notifications; EventBridge rules react to job state changes (Glue job FAILED).

Glue, Lambda, Step Functions and EMR publish metrics and logs to CloudWatch. For a failed Glue job, check the CloudWatch log group for the job run (driver and executor logs).

## Data quality
tags: aws.quality
> - **AWS Glue Data Quality**: rules in DQDL (completeness, uniqueness, ranges); evaluate in pipelines or on catalog tables; stop or flag on failure.
> - **Glue DataBrew**: visual profiling and cleaning recipes, no code.
> - Validate early (ingest/bronze), quarantine bad records, and alert.

Data quality rulesets can run inside Glue ETL jobs and route failing records to a separate location.

## Sampling, skew and capacity choices
tags: aws.operations, aws.quality
> - Athena `TABLESAMPLE BERNOULLI (p)` samples rows; `SYSTEM` samples segments. DataBrew projects sample first, last or random n rows.
> - Redshift distribution skew shows in **SVV_TABLE_INFO** (`skew_rows`); fix with a better distribution key.
> - Provisioned vs serverless: steady 24/7 load → provisioned (reserved nodes, provisioned DynamoDB/Kinesis); spiky load → serverless/on-demand.
> - Athena **capacity reservations** give a workgroup dedicated DPUs and predictable cost.

Other operational tools: MWAA task and scheduler logs in CloudWatch Logs, MWAA worker autoscaling up to max workers, EMR log archiving to an S3 log URI, CloudWatch Logs retention per log group, `STL_LOAD_ERRORS` for COPY failures, Athena `EXPLAIN ANALYZE` for per-stage stats, and Redshift `PIVOT`/`UNPIVOT` and `ROLLUP` for reshaping and subtotals.
