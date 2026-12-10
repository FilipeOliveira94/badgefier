---
id: fabric-monitoring
title: Monitoring and alerts in Fabric
platform: microsoft-fabric
summary: Which tool shows what (monitoring hub, Capacity Metrics, query insights, DMVs), throttling, and alert options.
verified: 2026-12
---
Pick the monitoring tool by **scope** (one run vs whole capacity) and **time** (now vs history). Pick the alert by **what is being watched**: data and events → Activator; one activity → failure path; a model refresh → refresh settings.

## Monitoring tools
tags: fabric.monitoring
> - **Monitoring hub**: status/history of runs; filter; rerun pipeline from failed activity.
> - **Capacity Metrics app**: CU use per item, 14 days, throttling.
> - **queryinsights.\***: warehouse query **history** (~30 days). **DMVs**: what runs **now**.
> - **Spark UI / history server**: stages, tasks, skew, driver logs.

| Tool | Shows | Typical stem |
| --- | --- | --- |
| Monitoring hub | Status, duration and history of pipelines, notebooks, Spark job definitions, dataflows, semantic model refreshes. Filters by type/status/time. Rerun a pipeline from the failed activity. | "see all failed pipeline runs in the last 24 h" |
| Spark application details | Spark UI, Spark history server, jobs/stages/tasks, shuffle, spill, driver and executor logs (stderr has the Python stack trace) | "one task runs much longer", "find the stack trace" |
| Capacity Metrics app | Capacity unit (CU) use per item and operation for 14 days, smoothing, overage, throttling | "which item uses the most capacity" |
| `queryinsights` views | Completed warehouse/SQL endpoint queries, ~30 days: `exec_requests_history`, `exec_sessions_history`, `long_running_queries`, `frequently_run_queries` | "longest queries over the past month" |
| DMVs | Live: `sys.dm_exec_connections`, `sys.dm_exec_sessions`, `sys.dm_exec_requests`; `KILL <session_id>` | "a query is blocking right now" |
| Workspace monitoring | An eventhouse of logs for the workspace's items, queried with KQL | "query detailed operation logs with KQL" |
| Pipeline run view | Per-activity input/output; Copy shows rows read/written, throughput, duration | "how many rows did the copy write" |
| Dataflow Gen2 refresh history | Per-table/activity status, duration and error | "which query in the dataflow failed" |
| Semantic model refresh history | Each refresh's start, end, status, error | "history of model refreshes" |
| Eventstream data insights + runtime logs | Per-node event counts, errors, destination problems | "events arrive but nothing lands" |
| Eventhouse | `.show ingestion failures`, `.show commands`, `.show queries`, ingestion metrics | "rows are missing after ingestion" |
| Mirrored database → Monitor replication | Status and rows replicated per table | "is mirroring replicating?" |

## Capacity smoothing and throttling
tags: fabric.monitoring, fabric.capacity
> - Background jobs are smoothed over **24 h**, interactive over at least 5 min.
> - Overuse: ≤10 min no throttling → 10–60 min **interactive delay** → 60 min–24 h **interactive rejection** → >24 h **background rejection**.
> - Throttling affects every workload on the capacity.

| Future capacity already used | Effect |
| --- | --- |
| Up to 10 minutes | Overage protection, no throttling |
| 10 to 60 minutes | Interactive delay |
| 60 minutes to 24 hours | Interactive rejection |
| Over 24 hours | Background rejection too |

Fixes: scale the capacity, move background jobs to quieter hours, optimize the heaviest item found in the Capacity Metrics app.

## Alerts and notifications
tags: fabric.alerts
> - Data/event condition, or **no events** for N minutes → **Activator** rule.
> - Any job fails across a workspace → Real-Time hub **job events** → Activator.
> - One activity fails → Outlook/Teams activity on its **On fail** path (+ **Fail** activity to keep the run failed).
> - Model refresh fails → **failure notification contacts** in refresh settings.

| Need | Use |
| --- | --- |
| A streaming value crosses a threshold, or a state lasts N minutes | Activator rule on the eventstream; actions: email, Teams, run a pipeline/notebook |
| No events arrive for N minutes | Activator rule (absence of data) |
| A KPI in a Power BI visual crosses a value | Set alert on the visual → Activator |
| Any job in the workspace fails | Real-Time hub job events → Activator |
| A file lands in OneLake or Blob storage → run a pipeline | Event-based trigger |
| A specific activity fails → email/Teams | Outlook or Teams activity on the **On fail** path |
| Send email and still mark the run failed | On fail path: Outlook → **Fail** activity |
| Scheduled refresh fails → owner + others | Refresh settings → failure notification contacts |
| Transient errors | Activity retry count + retry interval |

Handling a failure path makes the pipeline run succeed unless it ends with a Fail activity.
