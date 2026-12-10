Most DP-700 questions hinge on one phrase in the stem. Read these until they're automatic.

| If the stem says… | Think first of… |
| --- | --- |
| "near real time" + Azure SQL / Snowflake / SQL Server / Cosmos DB + "minimal effort" | Mirroring |
| App with no connector writes change files | Open mirroring |
| "without copying / duplicating data" (files) | OneLake shortcut |
| "no code" + many tables + control table | Pipeline: Lookup → ForEach → Copy |
| "incremental" + "least effort" + no notebooks | Copy job (incremental or CDC mode) |
| Power Query / business users / 100+ connectors | Dataflow Gen2 |
| "highest throughput" load into a warehouse with T-SQL | COPY INTO |
| Custom Python, ML, complex logic | Notebook (Spark) |
| Events, no code, routing, simple aggregates | Eventstream |
| Sub-second ad-hoc queries over logs/telemetry | Eventhouse + KQL |
| Latest row per key (KQL) | `arg_max(Timestamp, *) by Key` |
| Several notebooks, dependencies, one session | `notebookutils.notebook.runMultiple()` |
| Value from notebook to pipeline | `notebookutils.notebook.exit()` → `output.result.exitValue` |
| Pipeline passes a value into a notebook | Parameter cell + base parameters |
| Queries running now (warehouse) | `sys.dm_exec_requests` / `sys.dm_exec_sessions` |
| Queries in the past (warehouse) | `queryinsights.*` views |
| Bad cardinality estimates after a big load | `UPDATE STATISTICS` |
| Which item consumes capacity / throttling | Capacity Metrics app |
| Status/history of runs | Monitoring hub |
| Alert / react to a condition in data or events | Activator |
| Many small files | OPTIMIZE (existing) / optimize write (new writes) |
| Direct Lake read speed | V-Order |
| Read Delta files from Spark, no workspace role | Share item with ReadAll ("Read all Apache Spark data") |
| Create and edit but not manage access | Contributor role |
| Git changes merged, bring them into the workspace | Update (source control pane) |
| Warehouse schema CI/CD | SQL database project → dacpac → SqlPackage |
| Same pipeline, different connection per stage | Variable library |
| Notebook/semantic model points to stage-specific source | Deployment rule |
| Can't create custom Spark pool | Capacity admin: allow customized workspace pools |
