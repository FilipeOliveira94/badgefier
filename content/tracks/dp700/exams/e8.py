from common import Q

# Every question cites the specific public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
REVIEWED = "2026-12"  # a person worked through every question against its cited source (see CONTRIBUTING.md)

TITLE = "Practice Exam 8"
CASE_NAME = "Alpine Ski House"
CASE = """
**Overview.** Alpine Ski House sells lift passes and rentals online. Its Fabric workspace ASH-Data runs on an F64 capacity and follows a medallion design with Bronze, Silver and Gold lakehouses.

**Existing environment.**
- The web shop's own application emits clickstream events as JSON over HTTPS. It cannot use Event Hubs SDKs other than through a connection string it is given.
- Orders are stored in an Azure Cosmos DB for NoSQL account.
- A nightly pipeline runs three notebooks, Bronze → Silver → Gold. About once a week a notebook fails with a transient network error and succeeds when rerun by hand.
- Power BI reports read the Gold tables in Direct Lake mode.

**Requirements.**
- Clickstream events must be available for analysis within seconds.
- Marketing needs a live count of distinct sessions per minute.
- Orders must be available in OneLake in near real time with no pipeline to maintain.
- Data scientists must be able to read Gold tables with Spark but must not change any item in ASH-Data.
- Transient notebook failures must be recovered automatically.
- Gold tables must be laid out for the fastest Direct Lake reads.
"""

ESCUSTOM = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/add-source-custom-app"
DCOUNT = "https://learn.microsoft.com/en-us/kusto/query/dcount-aggregation-function?view=microsoft-fabric"
COSMOS = "https://learn.microsoft.com/en-us/fabric/mirroring/azure-cosmos-db"
SHARE = "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sharing"
ACTS = "https://learn.microsoft.com/en-us/fabric/data-factory/activity-overview"
VORDER = "https://learn.microsoft.com/en-us/fabric/data-engineering/delta-optimization-and-v-order"
STARTER = "https://learn.microsoft.com/en-us/fabric/data-engineering/spark-compute"
ENV = "https://learn.microsoft.com/en-us/fabric/data-engineering/create-and-use-environment"
MPE = "https://learn.microsoft.com/en-us/fabric/security/security-managed-private-endpoints-overview"
SJD = "https://learn.microsoft.com/en-us/fabric/data-engineering/spark-job-definition"
DPAPI = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/pipeline-automation-fabric"
DPASSIGN = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/assign-pipeline"
GITFLOW = "https://learn.microsoft.com/en-us/fabric/cicd/manage-deployment"
VARLIB = "https://learn.microsoft.com/en-us/fabric/cicd/variable-library/variable-library-overview"
AUDIT = "https://learn.microsoft.com/en-us/fabric/admin/track-user-activities"
OLSEC = "https://learn.microsoft.com/en-us/fabric/onelake/onelake-security"
ROLES = "https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces"
DDM = "https://learn.microsoft.com/en-us/fabric/data-warehouse/dynamic-data-masking"
SWITCH = "https://learn.microsoft.com/en-us/fabric/data-factory/switch-activity"
SCRIPT = "https://learn.microsoft.com/en-us/fabric/data-factory/script-activity"
GETMETA = "https://learn.microsoft.com/en-us/fabric/data-factory/get-metadata-activity"
STAR = "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema"
DELTAB = "https://docs.delta.io/latest/delta-batch.html"
DFG2 = "https://learn.microsoft.com/en-us/fabric/data-factory/dataflows-gen2-overview"
SHORTCUT = "https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts"
REST = "https://learn.microsoft.com/en-us/fabric/data-factory/connector-rest-copy-activity"
DYN = "https://learn.microsoft.com/en-us/kusto/query/scalar-data-types/dynamic?view=microsoft-fabric"
TODATE = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.to_date.html"
OVER = "https://learn.microsoft.com/en-us/sql/t-sql/queries/select-over-clause-transact-sql"
MERGE = "https://docs.delta.io/latest/delta-update.html"
SS = "https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html"
MAPPING = "https://learn.microsoft.com/en-us/kusto/management/mappings?view=microsoft-fabric"
ESPROC = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/process-events-using-event-processor-editor"
WSMON = "https://learn.microsoft.com/en-us/fabric/fundamentals/workspace-monitoring-overview"
PIPERUN = "https://learn.microsoft.com/en-us/fabric/data-factory/monitor-pipeline-runs"
SPARKMON = "https://learn.microsoft.com/en-us/fabric/data-engineering/spark-detail-monitoring"
CAPNOTE = "https://learn.microsoft.com/en-us/fabric/admin/service-admin-premium-capacity-notifications"
SHOWQ = "https://learn.microsoft.com/en-us/kusto/management/show-queries-command?view=microsoft-fabric"
CONN = "https://learn.microsoft.com/en-us/fabric/data-factory/data-source-management"
NBACT = "https://learn.microsoft.com/en-us/fabric/data-factory/notebook-activity"
TUNE = "https://spark.apache.org/docs/latest/sql-performance-tuning.html"
LIMITS = "https://learn.microsoft.com/en-us/kusto/concepts/query-limits?view=microsoft-fabric"
VACUUM = "https://docs.delta.io/latest/delta-utility.html"
PART = "https://docs.delta.io/latest/best-practices.html"
KQLBP = "https://learn.microsoft.com/en-us/kusto/query/best-practices?view=microsoft-fabric"
TYPES = "https://learn.microsoft.com/en-us/fabric/data-warehouse/data-types"
NEE = "https://learn.microsoft.com/en-us/fabric/data-engineering/native-execution-engine-overview"

QS = [
# ---------------- case study
Q('stream', 's', "How should you ingest the clickstream events?",
  ["An eventstream with a custom endpoint source", "A Copy job that polls the web server logs hourly", "A OneLake shortcut to the web server's log disk", "A Dataflow Gen2 that calls the app's API every hour"],
  "A", "A custom endpoint source gives the app an Event Hubs-compatible connection string, and events arrive in seconds.", case=True, source=ESCUSTOM,
  why=["Apps send directly; seconds of latency.", "Hourly polling misses the latency requirement.", "Shortcuts don't point at a web server's disk.", "Hourly refresh is batch."]),
Q('xf', 's', "Which KQL query gives marketing the distinct sessions per minute?",
  ["Clicks | summarize dcount(SessionId) by bin(Timestamp, 1m)", "Clicks | summarize count() by bin(Timestamp, 1m)", "Clicks | distinct SessionId | count", "Clicks | summarize dcount(SessionId) by Timestamp"],
  "A", "dcount gives distinct session counts; bin groups them into 1-minute buckets.", case=True, source=DCOUNT,
  why=["Distinct sessions per minute.", "Counts clicks, not sessions.", "One number for all time.", "Groups by exact timestamp, not per minute."]),
Q('batch', 's', "How should you bring the orders into OneLake?",
  ["Mirror the Azure Cosmos DB account", "Copy the container nightly with a pipeline", "Create a shortcut to the Cosmos DB account", "Stream the change feed with a custom notebook"],
  "A", "Mirroring Azure Cosmos DB replicates it into OneLake in near real time without pipelines.", case=True, source=COSMOS,
  why=["Managed, continuous, no pipeline.", "Nightly isn't near real time, and it's a pipeline.", "Shortcuts don't target Cosmos DB.", "A custom notebook is code to maintain."]),
Q('sec', 's', "How should you give the data scientists access?",
  ["Share Gold with Read all with Apache Spark", "The Contributor role on the ASH-Data workspace", "The Member role on the ASH-Data workspace", "Share Gold with the Read permission only"],
  "A", "Item sharing with Read all with Apache Spark lets them read the files with Spark without any workspace role.", case=True, source=SHARE,
  why=["Spark read access, no edit rights.", "Contributors can change items.", "Members can change and share items.", "Read alone doesn't grant the data."]),
Q('orch', 's', "How should you recover from the transient notebook failures?",
  ["A retry policy on each Notebook activity", "A Wait activity before each Notebook activity", "Run the pipeline twice every night", "Wrap the three notebooks in a ForEach loop"],
  "A", "Activities have a retry policy (count and interval) that reruns them automatically after a failure.", case=True, source=ACTS,
  why=["Automatic rerun on failure.", "Waiting doesn't retry anything.", "A second run duplicates work and still needs manual checks.", "ForEach iterates; it doesn't retry."]),
Q('opt', 's', "How should you write the Gold tables?",
  ["With V-Order enabled, compacted with OPTIMIZE", "As CSV files in the Files section", "Partitioned by OrderId", "With VACUUM RETAIN 0 HOURS after every write"],
  "A", "Direct Lake reads Parquet most efficiently when it is V-Ordered and in well-sized files.", case=True, source=VORDER,
  why=["Fabric-optimized Parquet in right-sized files.", "Direct Lake reads Delta tables, not CSV.", "High-cardinality partitions create tiny files.", "Zero retention is unsafe and doesn't speed reads."]),

# ---------------- domain 1
Q('ws', 's', "Analysts run short notebooks without special libraries and want sessions to start within seconds. Which compute should they use?",
  ["The workspace starter pool", "A custom pool with one large node", "A Spark job definition", "A pool with autoscale set to 100 nodes"],
  "A", "Starter pools keep pre-warmed clusters, so sessions start in seconds with no setup.", source=STARTER,
  why=["Pre-warmed, fast start.", "Custom pools need to spin up on demand.", "SJDs run batch code, not interactive notebooks.", "Autoscale limits don't speed start-up."]),
Q('ws', 's', "You added a library to an environment, but notebooks attached to it can't import it. What did you most likely forget?",
  ["To publish the environment", "To restart the capacity", "To commit the environment to Git", "To deploy the environment to Test"],
  "A", "Environment changes take effect after you publish them.", source=ENV,
  why=["Unpublished changes aren't used.", "Capacities don't need restarting.", "Git commit isn't required to use it.", "Deploying to Test doesn't affect Dev."]),
Q('ws', 's', "Spark notebooks must read an Azure SQL Database that only allows private network access. What should you create?",
  ["A managed private endpoint in the workspace", "A OneLake shortcut to the database", "A public IP allow rule for all Fabric regions", "A starter pool in the database's region"],
  "A", "Managed private endpoints let Fabric Spark reach sources behind firewalls through private links.", source=MPE,
  why=["Private connectivity for Spark.", "Shortcuts don't target SQL databases.", "Opening public access breaks the requirement.", "Pool location doesn't create private connectivity."]),
Q('ws', 's', "A Python script with a main entry point must run on a schedule as a batch Spark job, not as a notebook. Which item should you create?",
  ["A Spark job definition", "A Dataflow Gen2 with a schedule", "An environment with the script attached", "A KQL queryset with a schedule"],
  "A", "Spark job definitions run main files (.py, .jar) as batch Spark applications.", source=SJD,
  why=["Batch Spark from a main file.", "Dataflows run Power Query.", "Environments configure, they don't run.", "KQL querysets run KQL."]),
Q('alm', 's', "Your release process in Azure DevOps must trigger a Fabric deployment from Test to Prod automatically. What should you use?",
  ["The Fabric deployment pipelines REST APIs", "Git integration Update on the Prod workspace", "A Fabric pipeline with a Copy activity", "A Dataflow Gen2 refresh"],
  "A", "Deployment pipelines can be automated through REST APIs from tools such as Azure DevOps.", source=DPAPI,
  why=["API-driven deployments.", "Update syncs Git to a workspace; it isn't a stage deployment.", "Copy moves data, not items.", "Refreshing a dataflow doesn't deploy."]),
Q('alm', 's', "You try to assign a workspace to the Prod stage of a new deployment pipeline, but it isn't allowed. What is the most likely reason?",
  ["It belongs to another deployment pipeline", "The workspace contains notebooks and lakehouses", "The workspace is connected to a Git branch", "The workspace has more than 100 items"],
  "A", "A workspace can be assigned to only one deployment pipeline.", source=DPASSIGN,
  why=["One workspace, one pipeline.", "Notebooks are supported items.", "Git-connected workspaces can be in pipelines.", "Item count isn't the limit here."]),
Q('alm', 'order', "A team uses Git for development and a deployment pipeline for release. Put the steps of shipping a change in order.",
  ["Branch out to a feature workspace", "Make the change and commit it to the feature branch", "Open a pull request and merge it into main", "Update the Dev workspace from main", "Deploy from Dev to Test with the deployment pipeline"],
  None, "Develop in isolation, merge through a PR, sync Dev from main, then promote with the pipeline.", source=GITFLOW),
Q('alm', 'yn', "For each statement about variable libraries, select Yes if it is true.",
  ["A variable can hold different values in different value sets, such as one per stage.", "Exactly one value set is active at a time.", "Every variable must have the same value in all stages."],
  "YYN", "Value sets exist so the same item can resolve different values per stage.", source=VARLIB,
  why=["Yes: that's the purpose of value sets.", "Yes: one active set.", "No: that would defeat the purpose."]),
Q('sec', 's', "Compliance needs a record of which users exported data from Fabric reports last month. Where should you look?",
  ["The Purview audit log", "The Monitoring hub's run history", "The Capacity Metrics app", "The Git commit history of the workspace"],
  "A", "Fabric user activities are recorded in the audit log, searchable in Microsoft Purview.", source=AUDIT,
  why=["User activity audit trail.", "Run history, not user actions.", "Capacity usage only.", "Definition changes only."]),
Q('sec', 's', "You defined row-level security on a lakehouse table through its SQL analytics endpoint. A user reading the table in a Spark notebook sees all rows. Why?",
  ["SQL endpoint rules apply only to SQL queries", "RLS needs a warehouse restart to take effect", "Spark ignores security on Delta tables by design", "The user lacks the Viewer workspace role"],
  "A", "Permissions granted in a compute engine apply only to that engine; Spark reads OneLake directly.", source=OLSEC,
  why=["Engine-specific security.", "No restart exists or is needed.", "Spark reads Delta tables directly.", "A missing role would block access, not show all rows."]),
Q('sec', 's', "Which workspace role is required to delete the workspace?",
  ["Admin", "Member", "Contributor", "Viewer"],
  "A", "Only Admins can update or delete the workspace and manage all access.", source=ROLES,
  why=["Full control including deletion.", "Members manage content and sharing, not deletion.", "Contributors edit content only.", "Viewers only view."]),
Q('sec', 's', "Analysts may see email addresses only as aXXX@XXXX.com. Which masking function should you apply to the Email column?",
  ["email()", "default()", "random()", "partial(0, \"XXXX\", 0)"],
  "A", "email() shows the first letter and a constant domain suffix.", source=DDM,
  why=["The email-shaped mask.", "default() fully masks with XXXX.", "random() is for numeric columns.", "This partial() hides everything, losing the shape."]),
Q('orch', 's', "A pipeline must run a different Copy activity depending on a parameter whose values are 'full', 'incremental' or 'cdc'. Which activity fits best?",
  ["Switch", "If Condition", "Until", "Filter"],
  "A", "Switch routes to one of several cases based on an expression's value.", source=SWITCH,
  why=["Multiple cases on one value.", "Two branches only.", "Loops until a condition.", "Filters an array."]),
Q('orch', 's', "A pipeline step must run a T-SQL statement that rebuilds a warehouse table before reports refresh. Which activity should you use?",
  ["Script activity", "Lookup activity", "Web activity", "Set variable activity"],
  "A", "The Script activity runs SQL statements (DML or DDL) against a database or warehouse.", source=SCRIPT,
  why=["Runs SQL commands.", "Lookup reads a result set, it isn't meant for rebuilds.", "Web calls HTTP endpoints.", "Set variable stores values."]),
Q('orch', 'dd', "A Get Metadata activity named GetFiles lists a folder. Complete the ForEach items and the Copy source file name.\n```\nForEach items:     @activity('GetFiles').output.{{1}}\nCopy file name:    @{{2}}().name\n```",
  [["childItems", "value", "firstRow", "files"], ["item", "pipeline", "activity", "variables"]],
  "AA", "Get Metadata returns childItems; inside ForEach, item() is the current element.", source=GETMETA),

# ---------------- domain 2
Q('load', 's', "Orders have an order date and a ship date. Both must be analysed by calendar attributes. What should you do?",
  ["Use one Date dimension related to both columns as role-playing dimensions", "Create two identical date tables with different names in the source", "Store year, month and day columns on the fact table", "Keep only the order date"],
  "A", "One date dimension can play several roles (order date, ship date) through separate relationships.", source=STAR,
  why=["One dimension, several roles.", "Duplicate tables add maintenance.", "Denormalizing calendar attributes bloats facts.", "Dropping the ship date loses analysis."]),
Q('load', 's', "You must report stock on hand at the end of each day for every product. Which fact table type fits?",
  ["A periodic snapshot fact table", "A transaction fact table of stock movements only", "An accumulating snapshot fact table", "A factless fact table"],
  "A", "Periodic snapshots record a measure's state at regular intervals, like daily stock levels.", source=STAR,
  why=["State per period.", "Movements need summing over all history for each day.", "Accumulating snapshots track a process's milestones.", "Factless tables record events without measures."]),
Q('load', 's', "A customer's misspelled name is corrected in the source. History of the old spelling has no value. How should the dimension handle it?",
  ["Overwrite the attribute (Type 1)", "Add a new row with new validity dates (Type 2)", "Add a PreviousName column (Type 3)", "Create a new customer key"],
  "A", "Type 1 overwrites attributes when history doesn't matter, such as corrections.", source=STAR,
  why=["Just fix the value.", "Type 2 keeps history you don't need.", "Type 3 keeps a previous value you don't need.", "A new key would split the customer's facts."]),
Q('load', 'm2', "A dimension in a lakehouse is fully reloaded each night. Readers must never see a half-loaded table. Which two approaches are atomic? Each correct answer is a complete solution.",
  ["df.write.mode('overwrite').saveAsTable('dim_customer')", "CREATE OR REPLACE TABLE dim_customer AS SELECT …", "DELETE FROM dim_customer, then INSERT in a second job", "DROP TABLE, then recreate and load it", "TRUNCATE in one notebook cell and append in the next"],
  "AB", "A single Delta write (overwrite or CREATE OR REPLACE) commits atomically; multi-step approaches expose an empty or partial table.", source=DELTAB,
  why=["One commit replaces the data.", "One commit replaces table and data.", "Two commits: readers see an empty table between them.", "The table is missing between the steps.", "Two commits again."]),
Q('batch', 's', "Business users must combine an Excel file in SharePoint with a CSV export using low-code transformations and load the result into a warehouse. What should you use?",
  ["Dataflow Gen2", "A Spark job definition", "An eventstream", "Database mirroring"],
  "A", "Dataflow Gen2 offers Power Query's low-code transformations and many connectors, with warehouse destinations.", source=DFG2,
  why=["Low-code, many connectors.", "Code-first.", "For event streams.", "Replicates databases only."]),
Q('batch', 's', "A Silver lakehouse in another workspace already holds the tables you need. You must use them in your Gold lakehouse without copying. What should you create?",
  ["An internal OneLake shortcut to the Silver tables", "A Copy job between the lakehouses", "A mirrored database of the Silver lakehouse", "A Dataflow Gen2 with Silver as source"],
  "A", "OneLake shortcuts can reference tables in other lakehouses across workspaces with no data movement.", source=SHORTCUT,
  why=["No copy, always current.", "Copies the data.", "Mirroring is for external databases.", "Dataflows copy the data."]),
Q('batch', 's', "A Copy activity reads a REST API that returns 100 records per page with a next-page link in the response. What should you configure?",
  ["Pagination rules on the REST source", "A higher degree of copy parallelism", "Staging on the sink", "A Lookup activity before the copy"],
  "A", "The REST connector's pagination rules follow next-page links until all pages are read.", source=REST,
  why=["Follows the next-page link.", "Parallelism doesn't follow links.", "Staging affects the sink.", "Lookup reads one result set."]),
Q('xf', 's', "A KQL table has a dynamic column Payload holding JSON. You need the user field as a string column. Which expression should you use?",
  ["extend User = tostring(Payload.user)", "extend User = Payload", "project User = strcat(Payload)", "where Payload has 'user'"],
  "A", "Dynamic values are accessed with dot notation and cast with tostring().", source=DYN,
  why=["Extract and cast.", "Keeps the whole object.", "strcat concatenates strings.", "Filters rows; extracts nothing."]),
Q('xf', 's', "A string column order_dt holds values like '10/12/2026' (day/month/year). How should you convert it to a date in PySpark?",
  ["F.to_date('order_dt', 'dd/MM/yyyy')", "F.to_date('order_dt')", "F.col('order_dt').cast('int')", "F.date_format('order_dt', 'yyyy-MM-dd')"],
  "A", "to_date with an explicit pattern parses non-ISO date strings correctly.", source=TODATE,
  why=["Explicit pattern, correct parsing.", "Default parsing expects yyyy-MM-dd and returns NULL here.", "Casting to int fails on this format.", "date_format formats dates; it doesn't parse this string."]),
Q('xf', 'dd', "Compute a running total of sales by date in a warehouse. Complete the T-SQL.\n```sql\nSELECT SaleDate, Amount,\n  {{1}}(Amount) OVER (ORDER BY SaleDate ROWS BETWEEN {{2}} PRECEDING AND CURRENT ROW) AS RunningTotal\nFROM dbo.DailySales;\n```",
  [["SUM", "COUNT", "AVG", "MAX"], ["UNBOUNDED", "1", "CURRENT", "0"]],
  "AA", "SUM over a frame from UNBOUNDED PRECEDING to the current row is a running total.", source=OVER),
Q('xf', 's', "In Spark SQL, rows from updates must update matching target rows and insert the rest. Which statement should you use?",
  ["MERGE INTO target USING updates ON …", "INSERT OVERWRITE target SELECT * FROM updates", "UPDATE target SET … FROM updates WHERE …", "INSERT INTO target SELECT * FROM updates"],
  "A", "MERGE performs upserts in a single statement on Delta tables.", source=MERGE,
  why=["Update and insert in one statement.", "Replaces everything.", "Doesn't insert new rows.", "Inserts duplicates for existing keys."]),
Q('stream', 's', "Why does a structured streaming query need a checkpoint location?",
  ["To let a restarted query resume where it stopped", "To store the output table's Parquet data files", "To cache the source data in executor memory", "To define the watermark delay for late data"],
  "A", "Checkpoints store offsets and state, enabling recovery and exactly-once processing with idempotent sinks.", source=SS,
  why=["Recovery and progress tracking.", "Data goes to the sink, not the checkpoint.", "Checkpoints are on storage, not a cache.", "The watermark is set in code."]),
Q('stream', 's', "JSON events ingested into an eventhouse table land with wrong column assignments. What should you define?",
  ["A JSON ingestion mapping", "A retention policy on the table", "A materialized view over the table", "A hot caching policy on the database"],
  "A", "Ingestion mappings tell the eventhouse which JSON path goes to which column.", source=MAPPING,
  why=["Maps fields to columns.", "Retention controls deletion.", "Materialized views aggregate after ingestion.", "Caching controls hot data."]),
Q('stream', 's', "Each event carries an array of line items. Before the eventhouse destination, you need one event per line item. Which eventstream operator should you use?",
  ["Expand", "Group by", "Union", "Join"],
  "A", "Expand creates a new row for each element of an array field.", source=ESPROC,
  why=["One row per array element.", "Aggregates over windows.", "Merges streams.", "Combines two streams on a condition."]),

# ---------------- domain 3
Q('mon', 's', "You need to query detailed operation logs of items in a workspace with KQL, including past days. What should you enable?",
  ["Workspace monitoring", "The Capacity Metrics app", "Git integration", "High concurrency mode"],
  "A", "Workspace monitoring stores logs and metrics in an eventhouse database that you query with KQL.", source=WSMON,
  why=["Logs in an eventhouse, queryable with KQL.", "Shows capacity usage, not detailed logs.", "Versions definitions.", "Shares Spark sessions."]),
Q('mon', 's', "You need the number of rows read and written by each Copy activity in yesterday's pipeline run. Where should you look?",
  ["The pipeline run's activity output", "The Capacity Metrics app", "The lakehouse SQL analytics endpoint", "Workspace settings > Data Factory"],
  "A", "Pipeline run monitoring shows each activity's details and output, including rows copied.", source=PIPERUN,
  why=["Per-activity output metrics.", "CU usage only.", "Shows table data, not run metrics.", "Configuration only."]),
Q('mon', 's', "A Spark notebook failed with a Python exception deep in a UDF. Where can you find the full stack trace from the executors?",
  ["The Spark application's logs", "The Capacity Metrics app", "The deployment pipeline's history", "The Delta table history"],
  "A", "Spark application monitoring exposes driver and executor logs.", source=SPARKMON,
  why=["Driver and executor logs.", "Usage, not errors.", "Deployments only.", "Table versions only."]),
Q('mon', 's', "Capacity admins want an email when the capacity exceeds 80% of its available units. What should they configure?",
  ["Capacity notifications in the capacity settings", "A Monitoring hub filter", "An Activator rule on a lakehouse table", "A Fail activity in every pipeline"],
  "A", "Capacity settings let admins set notification thresholds on usage.", source=CAPNOTE,
  why=["Built-in usage notifications.", "Filters only show runs.", "There's no table with live CU usage here.", "Pipelines don't know capacity usage."]),
Q('mon', 's', "You need to see recent KQL queries on an eventhouse database with their duration and resource use. Which command should you run?",
  [".show queries", ".show tables", ".show ingestion mappings", ".show extents"],
  "A", ".show queries lists completed and running queries with timings and resources.", source=SHOWQ,
  why=["Query history with metrics.", "Lists tables.", "Lists mappings.", "Lists data shards."]),
Q('err', 's', "A scheduled pipeline started failing with an authentication error on its source connection. The password was rotated yesterday. What should you do?",
  ["Update the stored connection's credentials", "Recreate the pipeline from scratch", "Increase the Copy activity timeout", "Assign the workspace to a larger capacity"],
  "A", "Connections store credentials centrally; update them there after rotation.", source=CONN,
  why=["Fix the stored credential.", "The pipeline isn't the problem.", "Timeouts don't fix authentication.", "Capacity doesn't affect authentication."]),
Q('err', 's', "A Notebook activity is cancelled after exactly 12 hours although the notebook is still working. What should you change?",
  ["The Notebook activity's timeout", "The activity's number of retries", "The notebook's parameter cell", "The workspace's capacity SKU"],
  "A", "Activities have a timeout; when it elapses the run is cancelled.", source=NBACT,
  why=["Raise the timeout.", "Retries restart after failure; they don't extend runs.", "Parameters don't affect timeouts.", "SKU doesn't change activity timeouts."]),
Q('err', 's', "One task of a join stage runs for an hour while the others finish in a minute. One key holds most rows. What should you do?",
  ["Salt the hot key or use AQE skew handling", "Increase the driver node's memory", "Reduce the number of executors", "Convert both tables to CSV first"],
  "A", "Skew fixes spread the hot key's rows over more tasks.", source=TUNE,
  why=["Spreads the hot key.", "The driver isn't the bottleneck.", "Fewer executors slow everything down.", "Format doesn't fix skew."]),
Q('err', 's', "A KQL query that returns raw rows fails because the result is too large. The analyst only needs totals per day. What should you do?",
  ["Summarize by day instead of raw rows", "Run the same query from a notebook instead", "Increase the caching policy", "Add a retention policy"],
  "A", "Query results have size limits; returning aggregates keeps results small.", source=LIMITS,
  why=["Smaller result, same answer.", "The limit is on the result, not the client.", "Caching doesn't change result size.", "Retention deletes data."]),
Q('err', 's', "A long-running query fails with FileNotFoundException on a Delta table after another job ran VACUUM with a short retention. What should you do?",
  ["Keep VACUUM retention above the longest read", "Run OPTIMIZE before every long query", "Disable the transaction log", "Partition the table by date"],
  "A", "VACUUM can delete files that long-running readers still need; keep the retention above their duration.", source=VACUUM,
  why=["Readers keep their files.", "OPTIMIZE adds files; it doesn't protect readers.", "The log can't be disabled.", "Partitioning doesn't prevent deletions."]),
Q('opt', 's', "A large Delta table is partitioned by EventDate. Which query benefits from partition pruning?",
  ["… WHERE EventDate = '2026-12-01'", "… WHERE UserId = 42", "… ORDER BY EventDate DESC", "SELECT COUNT(*) FROM the table"],
  "A", "Filters on the partition column let the engine read only matching partitions.", source=PART,
  why=["Reads one partition.", "Not the partition column.", "Sorting reads everything.", "No filter, no pruning."]),
Q('opt', 's', "A KQL query joins two large tables and then filters on the last hour. How should you rewrite it?",
  ["Filter on time before the join", "Add take 100 at the end of the query", "Use union instead of join", "Move the time filter after a sort"],
  "A", "Filtering early, especially on time, reduces the data the join processes.", source=KQLBP,
  why=["Less data into the join.", "take happens after the expensive join.", "union doesn't combine columns.", "Sorting first is more work."]),
Q('opt', 's', "A warehouse table defines every text column as varchar(8000) although values are under 50 characters. What should you do?",
  ["Right-size them, e.g. varchar(50)", "Change the columns to nvarchar(max)", "Convert the columns to char(8000)", "Leave them; size has no effect"],
  "A", "Right-sized data types reduce memory grants and improve performance.", source=TYPES,
  why=["Right-sized types.", "Even larger and wider.", "Fixed width wastes space.", "Oversized types do cost performance."]),
Q('opt', 's', "A Spark join between a 2 TB fact table and a 5 MB dimension shuffles both sides. What should you do?",
  ["Broadcast the dimension with a broadcast hint", "Repartition both tables to 10,000 partitions", "Collect the fact table to the driver", "Write the dimension as CSV"],
  "A", "Broadcasting the small table avoids shuffling the large one.", source=TUNE,
  why=["No shuffle of the fact table.", "More partitions add overhead.", "2 TB on the driver fails.", "Format doesn't change the join strategy."]),
Q('opt', 'yn', "For each statement about the Fabric Spark native execution engine, select Yes if it is true.",
  ["It speeds up Spark SQL and DataFrame queries without code changes.", "You must rewrite notebooks in C++ to use it.", "Operators it doesn't support fall back to the standard Spark engine."],
  "YNY", "It's enabled per environment or session and runs supported operators natively, falling back otherwise.", source=NEE,
  why=["Yes: no code changes.", "No: it uses Spark APIs.", "Yes: automatic fallback."]),
]
