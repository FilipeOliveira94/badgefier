---
id: dbx-pro-deploy
title: Debugging, repairing and deploying on Databricks
platform: databricks
summary: Diagnose failures with the Spark UI, driver and compute logs, system tables and query profiles; repair runs and parameter overrides; bundle deployment modes, presets, run_as and Git-based CI/CD.
verified: 2026-12
---
Debugging questions give a symptom and ask for the **first place to look** or the **cheapest recovery**; deployment questions test what bundle modes and targets actually enforce.

## Where to look when something fails
tags: dbx.debug, dbx.optimize
> - **Driver logs** (stdout, stderr, log4j) for exceptions and `print` output; the **compute event log** for lifecycle events (start, termination, edits).
> - **Spark UI** for slow stages, skew, spill and failed tasks; worker logs from there.
> - **Query profile** for SQL and serverless queries (operators, pruning, join types).
> - **System tables** (`system.lakeflow.job_task_run_timeline`, `system.compute.node_timeline`, `system.query.history`) for patterns across many runs.
> - Classic compute can deliver logs to a storage location; run history is kept 60 days.

## Repair runs and parameter overrides
tags: dbx.debug, dbx.jobs
> - **Repair** reruns only unsuccessful tasks and their dependents (multi-task jobs), with the **current** job and task settings - fix the code or config, then repair.
> - Parameters entered in the repair dialog **override** values for the repaired tasks.
> - Repaired tasks restart from the beginning: make tasks idempotent (`MERGE`, overwrite by partition) so reruns don't duplicate data.
> - CLI/API: `databricks jobs repair-run RUN_ID --rerun-all-failed-tasks` or `rerun_tasks`; `run-now` with job parameters in `--json` for a one-off override.
> - For single-task jobs, use Run now instead of repair.

## Bundle deployment modes and presets
tags: dbx.cicd
> - `mode: development`: prefixes names with `[dev <user>]`, **pauses** schedules and triggers, allows concurrent runs, marks pipelines as development, allows `--cluster-id` overrides, disables the deployment lock.
> - `mode: production`: checks pipelines aren't in development mode, checks the Git **branch** matches the target's, refuses cluster overrides; without a service principal it requires `run_as` and `permissions` and forbids per-user paths.
> - **Presets** (`name_prefix`, `trigger_pause_status`, `jobs_max_concurrent_runs`, `pipelines_development`, `tags`) customize a target; individual resource settings win over presets.
> - Set `run_as` to a **service principal** for production.
> - `databricks bundle generate` creates YAML from an existing job or pipeline; `bundle deployment bind` links it to the bundle.

## Git folders and CI/CD workflow
tags: dbx.cicd
> - Develop in a **Git folder** on a feature branch; open a pull request in the Git provider.
> - CI (e.g. GitHub Actions) on the PR: unit tests + `databricks bundle validate`; on merge: `bundle deploy -t staging`, integration tests, then `bundle deploy -t prod`.
> - `databricks bundle validate` checks the configuration; `databricks bundle plan` shows the actions a deploy would take on the target's resources, without making them. A deploy removes a job it created earlier when the job is no longer in the bundle.
> - CI authenticates as a **service principal** (OAuth / workload identity federation), never a personal token.
> - A production Git folder can be updated by CI (`databricks repos update` to a branch or tag), but bundles are the recommended deployment unit.
