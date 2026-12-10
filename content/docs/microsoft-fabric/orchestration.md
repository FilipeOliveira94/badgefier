---
id: fabric-orchestration
title: Orchestration with pipelines and notebooks
platform: microsoft-fabric
summary: Pipeline activities, expressions, notebookutils, triggers, variable libraries.
verified: 2026-12
---
**Pipelines** move data and orchestrate with no code (connectors, gateway, retries, dependencies, monitoring). **Notebooks** hold code: complex transformations, Python libraries, ML, MERGE logic. **Apache Airflow jobs** run existing Airflow DAGs inside Fabric.

## Pipeline activities
tags: fabric.orchestration
> - Lookup → `output.firstRow` or `output.value` (max **5,000 rows / 4 MB**).
> - ForEach → items array, `@item()`; parallel unless Sequential; batch count ≤ 50.
> - Script returns result sets; Stored procedure doesn't.
> - Parameters are read-only; variables change during a run.

| Activity | Use / gotcha |
| --- | --- |
| Copy | Move data; partition option, degree of parallelism and intelligent throughput optimization (ITO) for speed; fault tolerance can skip incompatible rows and log them |
| Copy job (item) | Simple bulk/incremental/CDC copy without building a pipeline |
| Lookup | First row only → `output.firstRow.col`; otherwise `output.value`. Max 5,000 rows / 4 MB |
| ForEach | Items = an array; current item = `@item().col`; batch count default 20, max 50 |
| Get Metadata | `childItems` lists files; combine with Filter → ForEach |
| If Condition / Switch | Two branches / many cases on one value |
| Until, Wait | Loop until a condition; pause |
| Set / Append variable | Change variables during a run |
| Invoke pipeline | Call a child pipeline with parameters; "Wait on completion" |
| Notebook | Base parameters override the notebook's parameter cell |
| Script | Runs T-SQL and returns result sets |
| Semantic model refresh | Refresh a model after loading |
| Delete | Delete files (move = Copy + Delete) |
| Fail | End the run as failed with a message |
| Office 365 Outlook / Teams | Notifications, usually on a failure path |

## Expressions
tags: fabric.orchestration
> - `@pipeline().parameters.p`, `@variables('v')`, `@pipeline().RunId`, `@pipeline().TriggerTime`.
> - Notebook exit value: `@activity('nb').output.result.exitValue`.
> - `@if(equals(a, b), x, y)`, `@concat(...)`, `formatDateTime(utcNow(), 'yyyy/MM/dd')`.

- `@pipeline().parameters.p` · `@variables('v')` · `@pipeline().RunId` · `@pipeline().TriggerTime`
- `@activity('Lookup1').output.value` · `@activity('Lookup1').output.firstRow.col`
- `@activity('nb').output.result.exitValue`
- `@concat('raw/', formatDateTime(utcNow(), 'yyyy/MM/dd'))` · `@addDays(utcNow(), -1)`
- `@if(equals(pipeline().parameters.full, true), 'full', 'incr')`
- Interpolation inside strings: `"SELECT * FROM t WHERE d > '@{variables('wm')}'"`

## Pipeline or notebook
tags: fabric.orchestration
> - Pipeline: no-code movement, many tables via metadata (Lookup → ForEach → Copy), gateway sources, scheduling.
> - Notebook: custom Python, ML, nested JSON, complex MERGE logic.

Both combine well: pipelines orchestrate notebooks and pass parameters; notebooks return values with `notebookutils.notebook.exit()`.

## notebookutils
tags: fabric.orchestration, fabric.spark
> - `notebook.run()` one notebook; `notebook.runMultiple(dag)` many in parallel with dependencies, **one session**.
> - `notebook.exit(value)` returns a value to the caller/pipeline.
> - Parameter cell + base parameters pass values in from pipelines.

| Call | Purpose |
| --- | --- |
| `notebookutils.notebook.run('nb', 600, {'p': 1})` | Run one notebook in the same session |
| `notebookutils.notebook.runMultiple(dag)` | Run many notebooks in parallel with dependencies |
| `notebookutils.notebook.exit('value')` | Return a value |
| `notebookutils.fs.ls / cp / mv / rm` | File operations on OneLake/ADLS paths |
| `%run nb` | Inline another notebook's code |
| `%%configure` (first cell) | Session Spark config: executor memory/cores/count |

## Triggers and stage-aware settings
tags: fabric.orchestration, fabric.lifecycle
> - Schedules support time zones; event triggers react to Blob/OneLake file events.
> - **Variable library** = per-stage values for pipelines.
> - **Rerun from failed activity** in the monitoring hub.

- **Schedule** per pipeline with a time zone.
- **Event-based triggers** on Azure Blob Storage events or OneLake events.
- **Variable libraries** hold value sets per deployment stage that pipelines read at run time.
- **Retry** and **retry interval** per activity handle transient failures.
