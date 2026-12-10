---
id: dbx-jobs
title: Lakeflow Jobs
platform: databricks
summary: Tasks and dependencies, control flow (retries, If/else, For each, Run if), triggers (scheduled, file arrival, table update, continuous), repair runs and monitoring.
verified: 2026-12
---
**Lakeflow Jobs** (formerly Workflows) orchestrates tasks as a DAG. A job has tasks, compute, parameters, triggers, notifications and permissions.

## Tasks and dependencies
tags: dbx.jobs
> - Task types: notebook, Python script, Python wheel, JAR, **SQL** (query, file, alert), **dashboard**, **pipeline**, dbt, run job, If/else condition, For each.
> - `depends_on` builds the DAG; tasks without dependencies run in parallel.
> - Pass values between tasks with **task values** (`dbutils.jobs.taskValues.set/get`) and job parameters.

## Control flow
tags: dbx.jobs
> - **Retries**: per task, with count and minimum interval; also a timeout per task.
> - **If/else condition** task branches on a comparison of values (e.g. task values, parameters).
> - **For each** task loops a nested task over a list, with a concurrency setting.
> - **Run if** on a task: `All succeeded` (default), `At least one succeeded`, `None failed`, `All done`, `At least one failed`, `All failed`.

Use `All done` for cleanup or notification tasks that must run whatever happens upstream.

## Triggers
tags: dbx.jobs
> - **Scheduled** (cron-like, time zone aware) for time-based runs.
> - **File arrival**: runs when new files land in a Unity Catalog external location or volume.
> - **Table update**: runs when source tables change.
> - **Continuous**: starts a new run as soon as the previous one ends; can't be combined with other triggers.
> - **None** (manual): Run now, API or an external orchestrator.

Prefer **data-driven triggers** (file arrival, table update) when data arrives irregularly: no wasted runs, lower latency. Prefer **schedules** for fixed reporting windows.

## Monitoring and repair
tags: dbx.jobs, dbx.optimize
> - The **Runs** view shows status, duration and a matrix of task results over time: compare durations with past runs to spot regressions.
> - **Repair run** re-runs only failed and skipped tasks (and their dependents) instead of the whole job.
> - Notifications by email or webhook on start, success, failure or duration over a threshold.
> - Default max concurrent runs is 1; extra runs queue.
