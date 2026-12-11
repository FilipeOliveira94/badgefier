---
id: gcp-orchestration
title: Orchestration, CI/CD and migrations on Google Cloud
platform: gcp
summary: Managed Service for Apache Airflow (Cloud Composer) DAGs, Workflows, Cloud Scheduler, Dataform scheduling and CI/CD; migration services from Storage Transfer Service to Datastream and the BigQuery Migration Service.
verified: 2026-12
---
Orchestration decides **when** and **in what order** work runs; migration questions test picking the right **transfer** service for the data size, source and downtime budget.

## Managed Airflow (Cloud Composer)
tags: gcp.orchestration
> - **Managed Service for Apache Airflow** (formerly Cloud Composer; Gen 3 runs Airflow 2 and 3) runs DAGs written in **Python**.
> - DAG files live in the environment's **Cloud Storage bucket** (`dags/`); the GKE cluster runs schedulers, triggerers and workers.
> - Use **Google Cloud operators** (`BigQueryInsertJobOperator`, `DataprocSubmitJobOperator`, Dataflow operators); heavy work belongs in the service, not on Airflow workers.
> - Tasks should be **idempotent**, with **retries**; one DAG per file; keep parse time low.

Airflow strengths: schedules, dependencies across many systems, **backfills** and re-runs, sensors and deferrable operators that wait for external events, and email or callback alerts on failure.

## Workflows, Scheduler and event triggers
tags: gcp.orchestration
> - **Workflows**: serverless, YAML/JSON, calls Google APIs (connectors) and HTTP services in order; low latency; billed per step; can wait up to a year.
> - Choose **Workflows** for chaining services and APIs; choose **Managed Airflow** for batch ETL/ELT DAGs with backfills.
> - **Cloud Scheduler** runs cron jobs (trigger a workflow, a Dataflow template, an HTTP endpoint).
> - **Eventarc** and Cloud Storage or Pub/Sub events start work when data arrives.

## Scheduling SQL and CI/CD
tags: gcp.orchestration, gcp.pipelines
> - **Scheduled queries** (through BigQuery Data Transfer Service) run SQL on a schedule.
> - **Dataform**: Git repository, release configuration + **workflow configuration** schedule; also callable from Airflow or Workflows.
> - CI/CD: keep pipeline code in Git, test and build with **Cloud Build**, store images in **Artifact Registry**, deploy Dataflow **Flex Templates** and DAG files per environment.
> - Promote the same artifact from dev to prod projects; parameterize project IDs and datasets.

## Moving files and bulk data
tags: gcp.migration
> - **gcloud storage**: under about **1 TB** or ad hoc copies.
> - **Storage Transfer Service**: large or recurring transfers from **S3, Azure Blob**, HTTP, other buckets, HDFS or on-prem file systems (with agents).
> - **Transfer Appliance**: when a network upload would take **more than a week**; ship the device, Google uploads to your bucket.
> - **BigQuery Data Transfer Service**: scheduled loads into BigQuery from SaaS, other clouds and warehouses.

## Database and warehouse migrations
tags: gcp.migration, gcp-db.migrate
> - **Database Migration Service**: into **Cloud SQL** or **AlloyDB**; homogeneous (MySQL → Cloud SQL for MySQL) or heterogeneous (Oracle → PostgreSQL with **conversion workspaces**); **continuous** migration with CDC keeps downtime low.
> - **Datastream**: serverless **CDC** from MySQL, PostgreSQL, Oracle, SQL Server, AlloyDB, MongoDB, Spanner, Salesforce into **BigQuery** or Cloud Storage, with backfill.
> - **BigQuery Migration Service**: assessment, **SQL translation** (batch, interactive, API) from Teradata, Redshift, Snowflake, Oracle, Netezza, Hive/Spark, plus data validation.
> - Plan: assess sources and users, migrate in waves, run old and new in parallel, **validate** row counts and aggregates before cutover.
