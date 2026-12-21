from common import Q

# Every question cites the specific public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"

TITLE = "Practice Exam 7"
CASE_NAME = "Proseware Health"
CASE = """
**Overview.** Proseware Health runs six hospitals. Its Fabric tenant has a workspace PH-Clinical on an F128 capacity with a Bronze and a Silver lakehouse and a warehouse, WH_Clinical.

**Existing environment.**
- Laboratory systems drop CSV files with lab results into an ADLS Gen2 container at irregular times, several times an hour.
- The storage account has its firewall enabled and allows no public network access.
- WH_Clinical.dbo.Patients has a HospitalId column. Each clinician belongs to one hospital, recorded in dbo.ClinicianHospital.
- The Patients data is labeled Highly Confidential in Microsoft Purview.

**Requirements.**
- New lab files must be loaded into Bronze as soon as they arrive, not on a fixed schedule.
- Spark notebooks must read the storage account without opening it to public networks.
- Clinicians must see only patients of their own hospital when querying WH_Clinical.
- Data derived from Patients must keep its protection when it is used downstream.
- The nightly Silver build must skip the transformation notebook when no new lab files arrived that day.
- Lab CSV reads in Spark must not spend time scanning files to work out column types.
"""

TRIG = "https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-storage-event-triggers"
TRUSTED = "https://learn.microsoft.com/en-us/fabric/security/security-trusted-workspace-access"
MPE = "https://learn.microsoft.com/en-us/fabric/security/security-managed-private-endpoints-overview"
RLS = "https://learn.microsoft.com/en-us/fabric/data-warehouse/row-level-security"
LABELS = "https://learn.microsoft.com/en-us/fabric/governance/information-protection"
GETMETA = "https://learn.microsoft.com/en-us/fabric/data-factory/get-metadata-activity"
CSV = "https://spark.apache.org/docs/latest/sql-data-sources-csv.html"
POOLS = "https://learn.microsoft.com/en-us/fabric/data-engineering/create-custom-spark-pools"
RUNTIME = "https://learn.microsoft.com/en-us/fabric/data-engineering/runtime"
WHSC = "https://learn.microsoft.com/en-us/fabric/data-warehouse/source-control"
DPINTRO = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines"
CONFLICT = "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/conflict-resolution"
DDM = "https://learn.microsoft.com/en-us/fabric/data-warehouse/dynamic-data-masking"
OLSEC = "https://learn.microsoft.com/en-us/fabric/onelake/onelake-security"
DEVSET = "https://learn.microsoft.com/en-us/fabric/admin/service-admin-portal-developer"
NBPARAM = "https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook"
UNTIL = "https://learn.microsoft.com/en-us/fabric/data-factory/until-activity"
INVOKE = "https://learn.microsoft.com/en-us/fabric/data-factory/invoke-pipeline-activity"
EXPR = "https://learn.microsoft.com/en-us/fabric/data-factory/expression-language"
STAR = "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema"
CDF = "https://docs.delta.io/latest/delta-change-data-feed.html"
TSQL = "https://learn.microsoft.com/en-us/fabric/data-warehouse/ingest-data-tsql"
COPYJOB = "https://learn.microsoft.com/en-us/fabric/data-factory/what-is-copy-job"
SHORTCUT = "https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts"
SNOW = "https://learn.microsoft.com/en-us/fabric/mirroring/snowflake"
STORE = "https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-data-store"
LAG = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.lag.html"
KLOOKUP = "https://learn.microsoft.com/en-us/kusto/query/lookup-operator?view=microsoft-fabric"
GROUPBY = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.groupBy.html"
ESPROC = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/process-events-using-event-processor-editor"
MVIEW = "https://learn.microsoft.com/en-us/kusto/management/materialized-views/materialized-view-overview?view=microsoft-fabric"
SS = "https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html"
OLAVAIL = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-house-onelake-availability"
SPARKMON = "https://learn.microsoft.com/en-us/fabric/data-engineering/spark-detail-monitoring"
METRICS = "https://learn.microsoft.com/en-us/fabric/enterprise/metrics-app-compute-page"
HUB = "https://learn.microsoft.com/en-us/fabric/admin/monitoring-hub"
ACTIVATOR = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/data-activator/activator-introduction"
TYPES = "https://learn.microsoft.com/en-us/fabric/data-warehouse/data-types"
SCHEMA = "https://docs.delta.io/latest/delta-batch.html"
TXN = "https://learn.microsoft.com/en-us/fabric/data-warehouse/transactions"
VORDER = "https://learn.microsoft.com/en-us/fabric/data-engineering/delta-optimization-and-v-order"
TUNE = "https://spark.apache.org/docs/latest/sql-performance-tuning.html"
PERSIST = "https://spark.apache.org/docs/latest/rdd-programming-guide.html"
MAINT = "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-table-maintenance"
WSSET = "https://learn.microsoft.com/en-us/fabric/fundamentals/workspaces"

QS = [
# ---------------- case study
Q('batch', 's', "How should you meet the lab file loading requirement?",
  ["A pipeline with a storage event trigger on file creation in the container", "A pipeline scheduled every 15 minutes that copies the whole container", "A OneLake shortcut that the Silver notebook reads once a night", "A Dataflow Gen2 with incremental refresh every hour"],
  "A", "Event-based triggers start a pipeline when a file is created, so each file loads as it arrives.", case=True, source=TRIG,
  why=["Runs on each file arrival.", "A schedule is exactly what the requirement rules out.", "Nightly reads are not 'as soon as they arrive'.", "Hourly refresh is still a schedule."]),
Q('ws', 's', "Spark notebook code must read the firewall-enabled storage account directly by its abfss path. What should you set up?",
  ["A managed private endpoint from the workspace to the storage account", "Allow public network access on the storage account", "An on-premises data gateway in the storage account's VNet", "Trusted workspace access with a resource instance rule"],
  "A", "Fabric Spark reaches a firewall-enabled storage account through a managed private endpoint, approved by the storage account's admin; the firewall stays on. Trusted workspace access serves shortcuts, pipelines, semantic models, COPY and AzCopy, not Spark code that reads the account directly.", case=True, source=MPE, rev=2,
  why=["Private connection from the workspace's managed network; the firewall stays on.", "Opening the firewall breaks the requirement.", "Gateways serve pipelines and dataflows, not Spark notebooks.", "Trusted access covers shortcuts, pipelines, semantic models, COPY and AzCopy, not direct Spark reads."]),
Q('sec', 's', "How should you meet the clinician access requirement?",
  ["An RLS filter predicate joining ClinicianHospital on USER_NAME()", "Dynamic data masking on every column in Patients", "A view per hospital, shared with each hospital's clinicians", "Column-level security that hides the HospitalId column"],
  "A", "Row-level security filters rows per user at query time using a predicate function and a security policy.", case=True, source=RLS,
  why=["Rows filtered by the caller's hospital.", "Masking hides values; clinicians would still see every patient row.", "Views per hospital are hard to maintain and leave the base table open.", "Hiding a column doesn't filter rows."]),
Q('sec', 's', "How should you keep Patients' protection on derived data?",
  ["Sensitivity label inheritance to downstream items", "Dynamic data masking on every downstream table", "Certified endorsement on the Patients table", "A separate workspace for all derived tables"],
  "A", "Sensitivity labels flow downstream to items created from labeled data, and protection travels with exports.", case=True, source=LABELS,
  why=["Labels propagate to derived items.", "Masking isn't protection that travels with the data.", "Endorsement signals quality, not protection.", "A workspace boundary doesn't label the data."]),
Q('orch', 's', "How should the nightly pipeline skip the notebook when no files arrived?",
  ["Get Metadata on the folder, then an If Condition around the notebook", "A Wait activity that pauses until new files appear", "A ForEach over the folder that runs zero times", "A Fail activity at the very start of the pipeline"],
  "A", "Get Metadata returns the folder contents (or last modified); If Condition branches on that output.", case=True, source=GETMETA,
  why=["Check, then branch.", "Wait pauses for a fixed time; it doesn't check for files.", "A ForEach over nothing doesn't express the condition clearly or skip later steps.", "Fail would stop every run."]),
Q('opt', 's', "How should you meet the CSV read performance requirement?",
  ["Pass an explicit schema to spark.read", "Set inferSchema to true and samplingRatio to 1.0", "Convert each CSV to JSON before reading", "Read the files with pandas on the driver"],
  "A", "With an explicit schema Spark skips the extra pass that inferSchema needs to work out column types.", case=True, source=CSV,
  why=["No inference pass over the data.", "Full sampling makes inference scan everything.", "JSON still needs inference and adds a step.", "pandas runs on one node and doesn't scale."]),

# ---------------- domain 1
Q('ws', 's', "A heavy nightly Spark job needs more nodes than other workloads, while daytime notebooks should stay small. What should you configure?",
  ["A custom pool with autoscale for that job", "A larger capacity SKU for the whole day long", "High concurrency mode for the nightly job", "More shuffle partitions in every notebook"],
  "A", "Custom pools set node size and autoscale limits; jobs select them through their environment.", source=POOLS,
  why=["Right-sized compute for that job only.", "Paying for a bigger capacity all day is wasteful.", "High concurrency shares sessions; it doesn't add nodes.", "Partitions don't add compute."]),
Q('ws', 's', "Your notebooks need a feature from a newer Apache Spark version. Where do you choose it?",
  ["The Fabric runtime version", "The capacity settings in the Admin portal page", "The lakehouse properties", "The notebook's language selector"],
  "A", "Each Fabric runtime bundles specific Spark, Delta and Python versions; you select it per environment or workspace.", source=RUNTIME,
  why=["Runtime = Spark version.", "Capacity settings don't pick Spark versions.", "Lakehouses don't choose runtimes.", "Language (PySpark, Scala, SQL) isn't the Spark version."]),
Q('alm', 's', "Warehouse table, view and procedure definitions must be versioned and reviewed in pull requests. What should you use?",
  ["Git integration for the warehouse", "A deployment pipeline with three stages", "Daily CSV exports of INFORMATION_SCHEMA views", "User-defined restore points on the warehouse"],
  "A", "Warehouses in Git integration are represented as a SQL database project, so schema changes go through branches and PRs.", source=WHSC,
  why=["Schema as code in the repo.", "Pipelines deploy, they don't version or review.", "Exports are not reviewable code.", "Restore points recover data; they aren't source control."]),
Q('alm', 'yn', "For each statement about deployment pipelines, select Yes if it is true.",
  ["Deploying a lakehouse copies the item definition, not the data in its tables.", "Deploying to a stage overwrites the definitions of the paired items in that stage.", "A workspace must be connected to Git before it can be used in a deployment pipeline."],
  "YYN", "Pipelines move item definitions between paired items; Git integration is optional and separate.", source=DPINTRO,
  why=["Yes: data stays put in each stage.", "Yes: the target item is updated to match.", "No: Git and deployment pipelines are independent."]),
Q('alm', 's', "The same notebook was changed in your workspace and in the connected branch. Git integration shows a conflict. Which is a supported way to resolve it?",
  ["Pick the version to keep in the conflict dialog", "Delete the notebook from the workspace and recreate it", "Switch the workspace to a new capacity", "Deploy the notebook with a deployment pipeline"],
  "A", "Conflicts can be resolved in the UI by picking the workspace or branch version, or in Git by merging and then updating.", source=CONFLICT,
  why=["Pick a side, then commit/update.", "Recreating loses history and doesn't resolve the branch.", "Capacity doesn't affect Git state.", "Pipelines don't touch Git conflicts."]),
Q('sec', 's', "A user with the Contributor workspace role sees unmasked values in a column that has a masking rule. Why?",
  ["Contributor and higher workspace roles can see unmasked data", "The masking rule only applies to Spark queries", "Masking applies only after the warehouse restarts", "Contributors bypass row-level security, which disables masking"],
  "A", "Admin, Member and Contributor roles (and UNMASK or CONTROL permissions) see unmasked data; masking targets lower-privileged readers.", source=DDM,
  why=["Elevated roles see real values.", "Masking applies to T-SQL queries on the warehouse.", "There's no restart requirement.", "RLS and masking are separate features."]),
Q('sec', 's', "A group must read only the Files/finance folder of a lakehouse from Spark. They must not see other folders. What should you use?",
  ["A OneLake security role that grants Read on Files/finance", "The Viewer workspace role", "Dynamic data masking on the folder", "A shortcut to the folder in another lakehouse with Contributor access"],
  "A", "OneLake security roles grant data access to specific tables or folders, enforced when reading OneLake.", source=OLSEC,
  why=["Folder-level data access.", "Viewer doesn't give Spark access to chosen folders only.", "Masking applies to warehouse columns, not folders.", "Contributor would expose far more."]),
Q('sec', 's', "A service principal must call Fabric REST APIs, but every call is rejected even though it has a workspace role. What should a Fabric admin check?",
  ["The tenant setting for service principal API access", "The capacity's smoothing and overage settings", "The lakehouse's SQL analytics endpoint permissions", "The deployment pipeline's stage rules"],
  "A", "Service principal access to Fabric APIs is controlled by a tenant setting in the Admin portal.", source=DEVSET,
  why=["Tenant setting gates SP API use.", "Smoothing is about CU usage.", "Endpoint permissions are item-level, after API access.", "Deployment rules don't affect API auth."]),
Q('sec', 's', "Analysts must query every table in the sales schema of a warehouse, including tables added later, and nothing else. What should you do?",
  ["GRANT SELECT ON SCHEMA::sales to the analysts' group", "GRANT SELECT on each sales table, repeated when tables are added", "Add the analysts to the workspace Viewer role", "Share the warehouse with Read all data"],
  "A", "A schema-level grant covers current and future tables in that schema.", source="https://learn.microsoft.com/en-us/sql/t-sql/statements/grant-schema-permissions-transact-sql",
  why=["One grant, includes new tables.", "Works but must be repeated for every new table.", "Viewer grants access beyond the schema.", "Read all data covers every schema."]),
Q('orch', 's', "A pipeline passes a run date to a notebook. Inside the notebook, how should the value be received?",
  ["A parameter cell plus a base parameter on the activity", "Read it from a lakehouse file the pipeline writes first", "Use notebookutils.notebook.exit to request the value", "Declare a pipeline variable with the same name in the notebook"],
  "A", "Values in the Notebook activity's base parameters override variables defined in the notebook's parameter cell.", source=NBPARAM,
  why=["The supported parameter mechanism.", "A file hand-off is fragile.", "exit returns a value to the caller; it doesn't receive one.", "Pipeline variables don't exist inside notebooks."]),
Q('orch', 's', "A pipeline must keep checking every 5 minutes until a control file appears, then continue. Which activity is designed for this?",
  ["Until, with a Get Metadata check and a Wait inside", "ForEach over a list of 288 items", "Switch on the file name", "If Condition with a Wait in the false branch"],
  "A", "Until repeats its inner activities until the expression is true (or it times out).", source=UNTIL,
  why=["Loops until the condition holds.", "A fixed list isn't a condition loop.", "Switch picks a branch once.", "If Condition evaluates once."]),
Q('orch', 's', "Five pipelines repeat the same load logic with different table names. You want the logic in one place. What should you do?",
  ["A parameterized child pipeline called by Invoke pipeline", "Copy the activities into each pipeline", "Put the logic in a Dataflow Gen2 without parameters", "Use a Set variable activity for each table"],
  "A", "Invoke pipeline (Execute pipeline) calls a parameterized child pipeline, so logic is written once.", source=INVOKE,
  why=["Reuse through a parameterized child.", "Copies must be fixed five times.", "Without parameters the dataflow can't vary the table.", "Variables don't reuse logic."]),
Q('orch', 'dd', "A Lookup named GetMax returns a single row with a column MaxDate. Complete the Copy source query expression.\n```\nSELECT * FROM dbo.Sales\nWHERE ModifiedAt > '@{activity('GetMax').output.{{1}}.MaxDate}'\n  AND Region = '@{pipeline().{{2}}.Region}'\n```",
  [["firstRow", "value", "rows", "result"], ["parameters", "variables", "globals", "settings"]],
  "AA", "With First row only, Lookup output is under output.firstRow; pipeline parameters are read with pipeline().parameters.", source=EXPR),

# ---------------- domain 2
Q('load', 's', "Which columns does a Type 2 slowly changing dimension typically add to track history?",
  ["ValidFrom, ValidTo and IsCurrent", "PreviousValue only", "A computed hash of all columns only", "LoadBatchId only"],
  "A", "Type 2 keeps every version as a row, with validity dates and a current-row flag.", source=STAR,
  why=["Versions with date ranges and a current flag.", "A previous-value column is Type 3.", "A hash detects change but doesn't store history.", "A batch id records loading, not validity."]),
Q('load', 's', "A fact table records one row per order line. A new requirement needs daily totals per store. What should you do?",
  ["Keep the line grain and aggregate from it", "Change the fact grain to one row per day per store", "Delete order lines older than one day", "Store the totals in the store dimension"],
  "A", "Keep the lowest grain; coarser views can always be derived from it, never the reverse.", source=STAR,
  why=["Detail preserved, totals derived.", "Changing grain loses detail other reports need.", "Deleting history breaks reporting.", "Dimensions describe; facts measure."]),
Q('load', 's', "Gold tables must be refreshed from Silver by processing only rows inserted, updated or deleted since the last run. Silver is a Delta table. What should you enable?",
  ["Change data feed on the Silver table", "Z-ORDER on the Silver table's key column", "VACUUM with a 0-hour retention", "Column mapping by name on the Silver table"],
  "A", "Delta change data feed records row-level changes per version, so downstream jobs read only what changed.", source=CDF,
  why=["Row-level change records per version.", "Z-ORDER is a layout optimization.", "VACUUM removes files; zero retention is unsafe.", "Column mapping allows renames, not change tracking."]),
Q('load', 'm2', "You must load warehouse tables from a lakehouse in the same workspace using only T-SQL, without pipelines. Which two methods work? Each correct answer is a complete solution.",
  ["CREATE TABLE AS SELECT reading the lakehouse table by three-part name", "INSERT INTO ... SELECT from the lakehouse table by three-part name", "BULK INSERT from the lakehouse SQL analytics endpoint", "A Spark notebook writing directly to the warehouse table files", "sp_rename on the lakehouse table"],
  "AB", "Warehouses can query lakehouse SQL endpoints in the same workspace by three-part name, so CTAS and INSERT…SELECT both work.", source=TSQL,
  why=["CTAS with cross-database query.", "INSERT…SELECT with cross-database query.", "BULK INSERT isn't the cross-item path here.", "Not T-SQL, and warehouse files aren't written by Spark.", "Renaming moves nothing."]),
Q('batch', 's', "You need a simple scheduled incremental copy of 30 tables from Azure SQL to a lakehouse, with no orchestration logic. What is the simplest choice?",
  ["A Copy job with incremental copy", "A pipeline with Lookup, ForEach and Copy activities", "A notebook per table", "An eventstream per table"],
  "A", "Copy job handles multi-table full and incremental copies with a schedule and no pipeline authoring.", source=COPYJOB,
  why=["Built for simple bulk and incremental copies.", "Works, but needs orchestration you don't need.", "Code per table is more work.", "Eventstreams are for event data."]),
Q('batch', 's', "A shortcut points to an Amazon S3 bucket. Repeated Spark reads of the same files cost cross-cloud egress. What should you do?",
  ["Enable OneLake shortcut caching", "Replace the shortcut with a daily full copy", "Convert the bucket to a Fabric warehouse", "Read the files with a smaller Spark pool"],
  "A", "Shortcut caching keeps recently read files from S3/GCS in OneLake, reducing egress.", source=SHORTCUT,
  why=["Cached reads avoid repeated egress.", "A full copy duplicates storage and is still egress daily.", "Warehouses can't point at S3 buckets.", "Pool size doesn't reduce data transfer."]),
Q('batch', 's', "Snowflake tables must be available in OneLake in near real time, without building pipelines. What should you use?",
  ["A mirrored Snowflake database", "A shortcut to Snowflake", "A Copy job scheduled every minute", "A Dataflow Gen2 with the Snowflake connector"],
  "A", "Mirroring replicates Snowflake tables into OneLake continuously.", source=SNOW,
  why=["Continuous managed replication.", "Shortcuts don't target Snowflake tables.", "Per-minute copies are still a pipeline to run.", "Dataflows are scheduled batch."]),
Q('batch', 's', "Application logs arrive continuously and engineers run ad hoc time-series queries over the last weeks with sub-second response. Which store fits best?",
  ["Eventhouse", "Warehouse", "Lakehouse Files folder", "SQL database"],
  "A", "Eventhouses (KQL) are built for streaming, time-series and log analytics.", source=STORE,
  why=["Designed for logs and time series.", "Better for relational, batch-loaded data.", "Raw files offer no indexed queries.", "Transactional OLTP, not log analytics."]),
Q('xf', 's', "For each meter reading you need the difference from the same meter's previous reading. Which PySpark function do you apply over a window partitioned by meter and ordered by time?",
  ["lag", "lead", "first", "row_number"],
  "A", "lag returns the previous row's value in the window.", source=LAG,
  why=["Previous row.", "Next row.", "First row of the window, not the previous one.", "A sequence number, not a value."]),
Q('xf', 's', "In KQL, you need to enrich each event with its device's location from a small Devices table. Which operator is designed for this fact-to-dimension pattern?",
  ["lookup", "union", "mv-expand", "distinct"],
  "A", "lookup extends a fact table with columns from a dimension table, optimized for that pattern.", source=KLOOKUP,
  why=["Fact-to-dimension enrichment.", "union stacks rows.", "mv-expand splits arrays into rows.", "distinct removes duplicates."]),
Q('xf', 's', "In a warehouse you need a new table built from a SELECT over existing tables in one statement. What should you use?",
  ["CREATE TABLE AS SELECT", "SELECT ... INTO a temporary file", "ALTER TABLE ... ADD", "MERGE with only WHEN MATCHED"],
  "A", "CTAS creates and fills a table from a query in one step.", source=TSQL,
  why=["Create and load in one statement.", "Files aren't warehouse tables.", "ALTER changes structure, no data.", "MERGE needs an existing target."]),
Q('xf', 'dd', "Total sales per region, with the result column named `total`. Complete the PySpark.\n```python\nresult = (df.{{1}}('region')\n            .agg(F.{{2}}('amount').alias('total')))\n```",
  [["groupBy", "orderBy", "partitionBy", "select"], ["sum", "count", "max", "collect_list"]],
  "AA", "groupBy defines the groups; sum adds the amounts per group.", source=GROUPBY),
Q('stream', 's', "In an eventstream you need the average temperature per sensor every 1 minute before writing to the eventhouse. What should you add?",
  ["Group by with a 1-minute tumbling window", "A Filter operator on the temperature field", "A Manage fields operator on the stream", "A Union operator with a second stream"],
  "A", "Group by aggregates events over time windows such as tumbling windows.", source=ESPROC,
  why=["Windowed aggregation.", "Filter drops events; no aggregation.", "Manage fields renames or removes columns.", "Union merges streams."]),
Q('stream', 's', "Dashboards repeatedly query hourly event counts per device over billions of rows. You want the aggregate maintained automatically as data arrives. What should you create?",
  ["A materialized view of hourly counts", "An update policy that deletes raw events", "A stored function called by the dashboard", "A retention policy of one hour"],
  "A", "Materialized views keep aggregations up to date as data is ingested.", source=MVIEW,
  why=["Pre-aggregated and kept current.", "Deleting raw data loses detail.", "Functions recompute on every query.", "Retention would delete data after an hour."]),
Q('stream', 's', "A structured streaming job must upsert each micro-batch into a Delta table by key. What should you use?",
  ["foreachBatch running a Delta MERGE", "outputMode('complete') writing to the table", "A continuous trigger on the query", "writeStream with mode('overwrite')"],
  "A", "foreachBatch gives you each micro-batch as a DataFrame so you can run a MERGE.", source=SS,
  why=["MERGE per micro-batch.", "Complete mode rewrites the full aggregate result, not keyed upserts.", "Triggers set timing, not write semantics.", "Overwrite replaces everything."]),
Q('stream', 'order', "Sensor events must land in a new eventhouse table and be queried from a lakehouse notebook without copying them. Put the steps in order.",
  ["Create the table in the eventhouse's KQL database", "Turn on OneLake availability for the table", "Create a shortcut in the lakehouse to the table", "Query the shortcut table from the notebook"],
  None, "Table-level OneLake availability needs the table to exist; it then exposes the table as Delta in OneLake, and a lakehouse shortcut to that path makes it a table for Spark.", source=OLAVAIL, rev=2),

# ---------------- domain 3
Q('mon', 's', "A Spark job's one stage runs far longer than the others. You need to see task duration spread and spill for that stage. Where should you look?",
  ["The Spark application's monitoring page", "The Capacity Metrics app", "The deployment pipeline's history", "The lakehouse table properties"],
  "A", "Spark application monitoring shows jobs, stages, tasks and executors, including skew and spill.", source=SPARKMON,
  why=["Stage and task level details.", "CU usage per item, not task timings.", "Deployments aren't job runs.", "Table properties don't show execution."]),
Q('mon', 's', "Capacity usage spiked yesterday at 14:00. You need the item and operation that consumed the most capacity units then. What should you use?",
  ["The Capacity Metrics app's compute page", "The Monitoring hub sorted by duration", "Workspace settings > License info", "The warehouse's query insights"],
  "A", "The Metrics app breaks CU usage down by item and operation over time.", source=METRICS,
  why=["CU per item and operation at a time point.", "Duration isn't CU consumption.", "License info shows the assignment, not usage.", "Query insights cover one warehouse only."]),
Q('mon', 's', "You need the refresh history and error details of a Dataflow Gen2 over the last week. Where is the quickest place to look?",
  ["The Monitoring hub, filtered to the dataflow", "The Capacity Metrics app", "The lakehouse SQL analytics endpoint", "Git integration history"],
  "A", "The Monitoring hub lists refresh runs with status, duration and error details.", source=HUB,
  why=["Run history with details.", "Usage, not run outcomes.", "Endpoints show data, not refreshes.", "Git shows definition changes."]),
Q('mon', 's', "Operations wants a Teams message whenever more than five orders in an hour have status Failed in a KQL table. What should you set up?",
  ["An Activator alert on an hourly KQL count", "A Monitoring hub view of the eventhouse", "A deployment rule on the eventhouse", "A capacity notification in the Admin portal"],
  "A", "Activator can run on KQL queries (for example from a Real-Time dashboard) and alert when a condition is met.", source=ACTIVATOR,
  why=["Condition on data → Teams alert.", "The hub tracks runs, not data values.", "Deployment rules change connections.", "Capacity notifications are about CU usage."]),
Q('mon', 's', "A notebook session has been running idle for hours and is holding capacity. You need to stop it now. What should you do?",
  ["Cancel the run in the Monitoring hub", "Delete the notebook", "Pause the whole capacity", "Remove the user from the workspace's roles"],
  "A", "The Monitoring hub lists active runs and lets you cancel them.", source=HUB,
  why=["Cancel just that run.", "Deleting the item is destructive and may not end the session.", "Pausing stops every workload.", "Removing access doesn't end the running session cleanly."]),
Q('err', 's', "A Copy activity into a lakehouse table fails because a source column is named `Order Date` with a space. You must keep the name. What should you do?",
  ["Enable Delta column mapping by name on the table", "Convert the table to CSV", "Set the Copy activity's degree of parallelism to 1", "Run OPTIMIZE before the copy"],
  "A", "Delta tables need column mapping mode 'name' to allow spaces and special characters in column names.", source="https://docs.delta.io/latest/delta-column-mapping.html",
  why=["Column mapping allows such names.", "CSV files aren't Delta tables.", "Parallelism doesn't change naming rules.", "OPTIMIZE compacts files only."]),
Q('err', 's', "A Copy activity into a warehouse fails with 'String or binary data would be truncated'. What is the most likely fix?",
  ["Widen the target varchar column", "Switch the source file format to Parquet", "Increase the Copy activity's degree of parallelism", "Enable staging in the Copy activity"],
  "A", "The target column is shorter than incoming values; widen it (or trim values deliberately).", source=TYPES,
  why=["Fixes the length mismatch.", "Format doesn't change value lengths.", "Parallelism affects speed only.", "Staging doesn't change column sizes."]),
Q('err', 's', "Appending a DataFrame with a new column to a Delta table fails with a schema mismatch. The new column is expected. What should you do?",
  ["Write with option('mergeSchema', 'true')", "Write with mode('overwrite') every time", "Drop the new column before writing", "Run VACUUM on the table first"],
  "A", "mergeSchema lets the append add new columns to the table schema.", source=SCHEMA,
  why=["Evolves the schema on append.", "Overwrite replaces all data.", "The column is expected, so dropping it loses data.", "VACUUM is unrelated to schema."]),
Q('err', 's', "Two pipeline runs execute UPDATE statements on the same warehouse table at the same time, and one fails with an update conflict. Why?",
  ["Snapshot isolation: the first commit wins, the other must retry", "The warehouse doesn't support UPDATE statements", "The table has more columns than the update limit", "Two pipelines can never write the same warehouse"],
  "A", "Under snapshot isolation, the first transaction to commit wins and the other is rolled back with a conflict error.", source=TXN,
  why=["First commit wins; retry the other.", "UPDATE is supported.", "Column count isn't the cause.", "Warehouses have this behaviour."]),
Q('err', 's', "A notebook fails in the pipeline with ModuleNotFoundError for a library that works when you run the notebook interactively. What is the most likely cause?",
  ["The library was installed inline, not in the environment", "The pipeline run attaches a different lakehouse", "The capacity is throttling background jobs", "The notebook has no parameter cell"],
  "A", "Inline installs last only for that session; scheduled runs need the library in the attached environment.", source=POOLS,
  why=["Session-only install.", "Lakehouses don't hold Python modules.", "Throttling causes delays, not missing modules.", "Parameters don't install libraries."]),
Q('opt', 's', "Many small Spark writes create lots of tiny files in a Delta table. You want larger files written in the first place. What should you enable?",
  ["Optimize write", "VACUUM after each write", "Z-ORDER on every column", "A smaller Spark pool"],
  "A", "Optimize write reduces the number of files by producing bigger files at write time.", source=VORDER,
  why=["Fewer, larger files on write.", "VACUUM deletes old files; it doesn't merge.", "Z-ORDER on everything is useless and slow.", "Pool size doesn't control file size."]),
Q('opt', 's', "A notebook joins small tables and spends most of its time in a shuffle with 200 tiny tasks. What should you change?",
  ["Fewer shuffle partitions, or AQE coalescing", "Increase the executor count to 200", "Disable adaptive query execution", "Repartition the tables to 2,000 partitions"],
  "A", "Too many shuffle partitions for small data creates overhead; AQE can coalesce them automatically.", source=TUNE,
  why=["Fewer, bigger tasks for small data.", "More executors add overhead here.", "AQE is what fixes this.", "Even more partitions makes it worse."]),
Q('opt', 's', "A notebook reuses the same filtered DataFrame in five separate aggregations, recomputing the filter each time. What should you do?",
  ["Persist the filtered DataFrame", "Collect the DataFrame to the driver", "Write it to CSV and read it back each time", "Increase the driver node's memory"],
  "A", "persist/cache keeps the computed DataFrame for reuse instead of recomputing its lineage.", source=PERSIST,
  why=["Compute once, reuse.", "Collecting large data overloads the driver.", "Disk round-trips are slower than caching.", "Memory alone doesn't stop recomputation."]),
Q('opt', 's', "Dev notebooks are slowing down production workloads that share the same capacity. What should you do?",
  ["Assign the Dev workspace to a separate capacity", "Turn off V-Order in Dev", "Delete old Dev notebooks", "Move Dev items into the Prod workspace"],
  "A", "Workspaces are assigned to capacities; separating them isolates the workloads.", source=WSSET,
  why=["Separate capacity, no contention.", "V-Order isn't what's consuming capacity.", "Old items don't use capacity when idle.", "That makes contention worse."]),
Q('opt', 'yn', "For each statement about lakehouse table maintenance, select Yes if it is true.",
  ["OPTIMIZE compacts small files into larger ones.", "VACUUM removes files that are no longer referenced and older than the retention period.", "V-Order can only be applied together with Z-ORDER."],
  "YYN", "OPTIMIZE compacts, VACUUM cleans up, and V-Order and Z-ORDER are independent.", source=MAINT,
  why=["Yes: bin compaction.", "Yes: unreferenced and past retention.", "No: they are independent options."]),
]
