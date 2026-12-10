---
id: azure-dbx-operations
title: Running and operating workloads on Azure Databricks
platform: azure
summary: Notebook orchestration and error handling, notebooks vs declarative pipelines, job alerts and automatic restarts, Git branching and testing strategy, bundle deployment, cluster cost monitoring, Spark UI and query profile, caching, Delta maintenance, and Azure Monitor logs and alerts.
verified: 2026-12
---
Operating Azure Databricks means running pipelines reliably (dependencies, retries, alerts), shipping code safely (Git, tests, bundles), and keeping cost and performance in check (system tables, Spark UI, Delta maintenance, Azure Monitor).

## Notebook pipelines and error handling
tags: azure.dbx-pipelines
> - `%run` inlines another notebook (shares functions/variables); `dbutils.notebook.run(path, timeout, args)` runs it as a separate ephemeral job and returns the `dbutils.notebook.exit` string.
> - A failed child run raises an exception (`WorkflowException`): wrap calls in try/except to retry or log, then re-raise so the job fails.
> - Precedence in a notebook is just code order; in a job it's **task dependencies** plus **Run if** conditions.
> - Pass small values between job tasks with **task values** (`dbutils.jobs.taskValues`), parameters through widgets.
> - Write idempotently (MERGE or overwrite) so reruns and repairs don't duplicate data.

Choose **Lakeflow Spark Declarative Pipelines** when you want dependency order, incremental processing, retries and expectations handled for you; choose **notebooks in a job** for custom logic, external APIs or fine control of each step.

## Job alerts and automatic restarts
tags: azure.dbx-jobs, dbx.jobs
> - Notifications on **start, success, failure, duration warning, streaming backlog** to email, Slack, Teams, PagerDuty or webhooks (admins create system destinations).
> - Job-level failure alerts aren't sent for retried tasks; use **task-level** notifications or "mute until last retry".
> - **Duration warning** needs a run-duration threshold on the job or task.
> - **Retries** per task (count, interval); timeout applies to each attempt.
> - **Continuous** jobs restart automatically with exponential backoff; job retry policies aren't allowed there. Pipelines started by jobs retry recoverable errors and restart the cluster when needed.

## Git branching and pull requests
tags: azure.dbx-devops, dbx.cicd
> - Each developer works in their **own Git folder** and own **feature branch** (e.g. `feature/...`); never commit straight to `main`.
> - Commit, push, then open the **pull request in the Git provider** (Azure DevOps, GitHub, GitLab, Bitbucket) for review.
> - Resolve conflicts in the Git folder: keep current, take incoming or edit, **Mark as resolved**, then **Continue merge** (or Abort).
> - Use `.gitignore` for outputs and environment files; never commit secrets.

Pull often: small merges conflict less. Switching branches in a shared folder affects everyone using it.

## Testing strategy
tags: azure.dbx-devops
> - **Unit tests**: pytest on functions kept in `.py` files, with small synthetic data (fixtures); fast, run on every change.
> - **Integration tests**: components together against real Databricks resources in a **test catalog/schema**, never production.
> - **End-to-end tests**: run the whole pipeline on prepared input and check outputs; run in the deployment pipeline or off-peak.
> - **UAT**: business users validate against acceptance criteria in a **staging** environment that mirrors production.

## Deploying bundles
tags: azure.dbx-devops, dbx.cicd
> - Bundles are now **Declarative Automation Bundles** (formerly Databricks Asset Bundles); `databricks.yml` + `targets`.
> - CLI: `databricks bundle validate`, `plan`, `deploy -t <target>`, `run -t <target> <key>`, `destroy`, `generate` (from an existing job or pipeline).
> - `mode: development` prefixes names and pauses schedules; `mode: production` checks the Git branch and expects `run_as` / permissions (a service principal).
> - Bundles can also be deployed from the workspace UI (Deployments pane), as the current user.
> - Automate deployment from Azure DevOps or GitHub Actions with a service principal and the CLI; deployed jobs can then be triggered with the Jobs REST API (`run-now`).

## Cluster consumption and cost
tags: azure.dbx-monitor
> - `system.billing.usage` (DBUs by SKU, `usage_metadata.cluster_id`/`job_id`, `custom_tags`); join `system.billing.list_prices` for list cost.
> - `system.compute.node_timeline` shows CPU/memory utilization of classic compute; low utilization means oversized clusters.
> - Levers: job compute instead of all-purpose for schedules, auto termination, autoscaling, pools, spot workers, compute policies with max DBU/hour.
> - Tags on compute appear in usage records and Azure cost reports.

## Spark UI, query profile and caching
tags: azure.dbx-monitor, spark-perf
> - Spark UI path: jobs timeline → longest stage → look for **skew** (max task time far above median) or **spill** (disk spill metrics) → I/O bound?
> - **Query profile** (SQL warehouses, serverless) shows the operator DAG with time spent, rows, memory peak and pruning.
> - Skew: AQE skew join handling, salting, filtering hot keys; spill: more memory per task or fewer rows per partition; shuffle: broadcast small tables, filter early.
> - **Disk cache** caches remote Parquet/Delta files on worker SSDs automatically; Spark `cache()` keeps DataFrames in memory and must be managed manually.
> - Restarting a long-running cluster picks up fixes and clears leaked memory; repair or restart failed job runs from the run page.

## Delta maintenance
tags: azure.dbx-monitor, delta
> - `OPTIMIZE` compacts small files and applies clustering; `OPTIMIZE FULL` reclusters everything after key changes.
> - `VACUUM` deletes unreferenced files older than the retention (default 7 days); `DRY RUN` lists them; shorter retention is blocked by a safety check.
> - **Predictive optimization** runs OPTIMIZE, VACUUM and ANALYZE automatically on UC managed tables (billed as serverless jobs).
> - Log files are cleaned up separately after checkpoints (30 days by default).

## Azure Monitor: log streaming and alerts
tags: azure.dbx-monitor
> - Add a **diagnostic setting** on the Azure Databricks workspace to stream diagnostic logs (jobs, clusters, notebooks, Unity Catalog...) to a **Log Analytics workspace** (or storage / Event Hubs).
> - Query them with **KQL** in tables such as `DatabricksJobs`.
> - A **log search alert rule** runs a KQL query on a schedule (evaluation frequency), compares the result with a threshold and fires an **action group** (email, SMS, webhook, Logic App, Function).
> - Use Databricks job notifications for per-job alerts; Azure Monitor alerts for cross-workspace or security events kept with other Azure logs.
