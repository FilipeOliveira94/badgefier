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
PROTECT = "https://learn.microsoft.com/en-us/fabric/governance/protection-policies-overview"
OLSECOV = "https://learn.microsoft.com/en-us/fabric/onelake/security/get-started-security"
OLDIAG = "https://learn.microsoft.com/en-us/fabric/onelake/onelake-diagnostics-overview"
SETVAR = "https://learn.microsoft.com/en-us/fabric/data-factory/set-variable-activity"
FACTS = "https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-fact-tables"
ESLAKE = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/add-destination-lakehouse"
SCTRANSFORM = "https://learn.microsoft.com/en-us/fabric/onelake/shortcuts/transformations"
MIRROR = "https://learn.microsoft.com/en-us/fabric/mirroring/overview"
ONPREMSC = "https://learn.microsoft.com/en-us/fabric/onelake/create-on-premises-shortcut"
UNIONBN = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.unionByName.html"
STRAGG = "https://learn.microsoft.com/en-us/sql/t-sql/functions/string-agg-transact-sql"
WHEN = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.when.html"
QACCEL = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/query-acceleration-overview"
SSAPI = "https://spark.apache.org/docs/latest/streaming/apis-on-dataframes-and-datasets.html"
PRUNS = "https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-runs"
LHSHORT = "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-shortcuts"
DLWORKS = "https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-how-it-works"
DLOVER = "https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview"
EVHOUSE = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/eventhouse"
BATCHPOL = "https://learn.microsoft.com/en-us/kusto/management/batching-policy?view=microsoft-fabric"
MERGEPERF = "https://docs.delta.io/latest/delta-update.html"

QS = [
# ---------------- case study
Q('batch', 's', "A storage event trigger now starts the Bronze load pipeline each time a lab file is created. Because files arrive several times an hour, each run must copy only the file that started it. How should you set the Copy activity's source file name?",
  ["@pipeline()?.TriggerEvent?.FileName", "A wildcard of *.csv on the container's root folder", "@pipeline().RunId", "@formatDateTime(utcNow(), 'yyyy/MM/dd')"],
  "A", "Storage event triggers fill built-in trigger parameters with the file name and folder path parsed from the event, so the Copy source can name exactly that file. A wildcard would recopy every file in the container on every run, several times an hour.", case=True, source=TRIG, rev=2,
  why=["The trigger parameter holds the name of the file that fired the event.", "Every run would copy all files again, not just the new one.", "The run ID identifies the run, not a file.", "A date folder picks up the whole day's files, not the triggering one."]),
Q('ws', 's', "Spark notebook code must read the firewall-enabled storage account directly by its abfss path. What should you set up?",
  ["A managed private endpoint from the workspace to the storage account", "Allow public network access on the storage account", "An on-premises data gateway in the storage account's VNet", "Trusted workspace access with a resource instance rule"],
  "A", "Fabric Spark reaches a firewall-enabled storage account through a managed private endpoint, approved by the storage account's admin; the firewall stays on. Trusted workspace access serves shortcuts, pipelines, semantic models, COPY and AzCopy, not Spark code that reads the account directly.", case=True, source=MPE, rev=2,
  why=["Private connection from the workspace's managed network; the firewall stays on.", "Opening the firewall breaks the requirement.", "Gateways serve pipelines and dataflows, not Spark notebooks.", "Trusted access covers shortcuts, pipelines, semantic models, COPY and AzCopy, not direct Spark reads."]),
Q('sec', 's', "How should you meet the clinician access requirement?",
  ["An RLS filter predicate joining ClinicianHospital on USER_NAME()", "Dynamic data masking on every column in Patients", "A view per hospital, shared with each hospital's clinicians", "Column-level security that hides the HospitalId column"],
  "A", "Row-level security filters rows per user at query time using a predicate function and a security policy.", case=True, source=RLS,
  why=["Rows filtered by the caller's hospital.", "Masking hides values; clinicians would still see every patient row.", "Views per hospital are hard to maintain and leave the base table open.", "Hiding a column doesn't filter rows."]),
Q('sec', 's', "Items derived from Patients inherit its label. Compliance now also requires that only the ClinicalAnalytics group can open any Fabric item that carries that label, in any workspace, including items created later. What should you implement?",
  ["A Purview protection policy tied to the label", "Row-level security on every derived warehouse table", "Certified endorsement limited to ClinicalAnalytics", "Dynamic data masking on the labeled columns"],
  "A", "A protection policy is linked to a sensitivity label: users and groups named in it keep their access to items with that label, and everyone else is blocked. Because the Patients label flows to derived items, they fall under the same policy. RLS filters rows inside one table and must be built table by table.", case=True, source=PROTECT, rev=2,
  why=["Access to every item with the label is limited to the listed group.", "RLS filters rows per table; it doesn't block opening items, and each table needs its own policy.", "Endorsement marks quality; it grants or blocks nothing.", "Masking hides values but leaves the items open."]),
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
Q('alm', 'yn', "Your team promotes a lakehouse, its notebooks and a semantic model from a Dev workspace to a Test workspace with a deployment pipeline. Test already holds last month's versions of the same items and its own lakehouse data. Neither workspace is connected to Git. For each statement, select Yes if it is true.",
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
Q('sec', 's', "A lakehouse was shared with the Auditors group with the Read all permission. You then created a OneLake security role that grants Auditors Read on Files/finance only, but they can still read every folder from Spark. What should you change?",
  ["Remove Auditors from DefaultReader, or edit that role", "Give Auditors the Contributor role in the workspace instead", "Add a deny rule for the other folders to the finance role", "Apply dynamic data masking to the lakehouse's other folders"],
  "A", "Every lakehouse has a DefaultReader role that gives anyone with the ReadAll permission access to all of its data. Roles add up, so the finance role restricts nothing while DefaultReader still covers the group. OneLake security has only Grant roles, so a deny rule isn't an option.", source=OLSECOV, rev=2,
  why=["DefaultReader is what still grants them every folder.", "Contributors read and write all data; access would grow, not shrink.", "OneLake security supports only Grant roles, not deny.", "Masking applies to warehouse columns, not lakehouse folders."]),
Q('sec', 's', "After a suspected leak, security must list which users read files in the Bronze lakehouse through the ADLS-compatible OneLake API last month, with file paths and caller IP addresses. A workspace admin turned on diagnostic events six weeks ago. Where should you look?",
  ["The OneLake diagnostic events in the chosen lakehouse", "The Fabric audit log searched in Microsoft Purview", "The OneLake operations on the Capacity Metrics app's compute page", "The Monitoring hub's list of Spark application runs"],
  "A", "OneLake diagnostics, enabled per workspace, writes data access events as JSON files to a chosen lakehouse, including the principal, the resource path, the caller IP and the operation for every API read. The Fabric audit log records control-plane activity, such as role, shortcut and sharing changes, not each file read.", source=OLDIAG, rev=2,
  why=["Per-operation data access events with user, path and IP.", "The audit log covers control-plane activity, not each file read.", "The Metrics app shows capacity use, not who read which file.", "Spark runs aren't API reads by users, and the hub shows no file paths."]),
Q('sec', 's', "Analysts must query every table in the sales schema of a warehouse, including tables added later, and nothing else. What should you do?",
  ["GRANT SELECT ON SCHEMA::sales to the analysts' group", "GRANT SELECT on each sales table, repeated when tables are added", "Add the analysts to the workspace Viewer role", "Share the warehouse with Read all data"],
  "A", "A schema-level grant covers current and future tables in that schema.", source="https://learn.microsoft.com/en-us/sql/t-sql/statements/grant-schema-permissions-transact-sql",
  why=["One grant, includes new tables.", "Works but must be repeated for every new table.", "Viewer grants access beyond the schema.", "Read all data covers every schema."]),
Q('orch', 's', "A parent pipeline calls a child pipeline with Invoke pipeline and waits for it to finish. The child counts the files it loaded, and the parent must skip its Gold step when the count is 0. How should the child hand the count back?",
  ["A Set variable activity that sets a pipeline return value", "A parent pipeline variable with the same name, set by the child", "notebookutils.notebook.exit with the count, called in the child", "A child pipeline parameter that the child overwrites at the end"],
  "A", "Set variable can write a pipeline return value instead of a variable; it becomes part of the Invoke pipeline activity's output, which an If Condition in the parent can read. Variables are scoped to one pipeline, and parameters only carry values into a run.", source=SETVAR, rev=2,
  why=["The return value reaches the parent through the activity output.", "Variables belong to one pipeline; the child can't set the parent's.", "notebook.exit returns a value from a notebook, not from a pipeline.", "Parameters are inputs; a run can't send a new value back through them."]),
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
Q('load', 's', "Insurance claims move through filing, assessment, approval and payment over several weeks. Analysts need, for each claim, the days between stages, and the claim's row must be updated as each stage is reached. Which fact table type should you build?",
  ["An accumulating snapshot fact table", "A transaction fact table with one row per stage event", "A periodic snapshot fact table loaded every night", "A factless fact table of claim stage events"],
  "A", "An accumulating snapshot has one row per process instance, with a date key per milestone; the row is updated as each milestone occurs, and measures hold the durations between them. One row per stage event (a transaction fact) is never updated, so the durations have to be worked out at query time.", source=FACTS, rev=2,
  why=["One row per claim, updated at each milestone, with durations.", "Rows are inserted and never updated; durations need extra work.", "Nightly snapshots record status per day, not milestone dates per claim.", "With no measures, the durations aren't stored."]),
Q('load', 's', "A fact table records one row per order line. A new requirement needs daily totals per store. What should you do?",
  ["Keep the line grain and aggregate from it", "Change the fact grain to one row per day per store", "Delete order lines older than one day", "Store the totals in the store dimension"],
  "A", "Keep the lowest grain; coarser views can always be derived from it, never the reverse.", source=STAR,
  why=["Detail preserved, totals derived.", "Changing grain loses detail other reports need.", "Deleting history breaks reporting.", "Dimensions describe; facts measure."]),
Q('load', 's', "Gold tables must be refreshed from Silver by processing only rows inserted, updated or deleted since the last run. Silver is a Delta table. What should you enable?",
  ["Change data feed on the Silver table", "Z-ORDER on the Silver table's key column", "VACUUM with a 0-hour retention", "Column mapping by name on the Silver table"],
  "A", "Delta change data feed records row-level changes per version, so downstream jobs read only what changed.", source=CDF,
  why=["Row-level change records per version.", "Z-ORDER is a layout optimization.", "VACUUM removes files; zero retention is unsafe.", "Column mapping allows renames, not change tracking."]),
Q('load', 'm2', "Click events from Azure Event Hubs must land continuously in a lakehouse Delta table and be queryable a few minutes after they arrive. Which two methods meet the need? Each correct answer is a complete solution.",
  ["An eventstream with an Event Hubs source and a lakehouse destination", "A Spark structured streaming job that reads the hub and writes to the table", "A Copy job that copies the hub's captured files once an hour", "A mirrored database configured on the Event Hubs namespace", "A COPY INTO statement run every minute against the lakehouse table"],
  "AB", "Both are streaming loads: an eventstream writes events to a lakehouse table continuously, and a structured streaming query appends each micro-batch to Delta. An hourly copy is a batch load and misses the few-minute target.", source=ESLAKE, rev=2,
  why=["No-code continuous load into a lakehouse table.", "Code-based continuous load into Delta.", "Hourly batches can't meet a few-minute latency.", "Mirroring replicates databases, not event hubs.", "COPY INTO loads warehouse tables, not lakehouse tables, and isn't a stream."]),
Q('batch', 's', "You need a simple scheduled incremental copy of 30 tables from Azure SQL to a lakehouse, with no orchestration logic. What is the simplest choice?",
  ["A Copy job with incremental copy", "A pipeline with Lookup, ForEach and Copy activities", "A notebook per table", "An eventstream per table"],
  "A", "Copy job handles multi-table full and incremental copies with a schedule and no pipeline authoring.", source=COPYJOB,
  why=["Built for simple bulk and incremental copies.", "Works, but needs orchestration you don't need.", "Code per table is more work.", "Eventstreams are for event data."]),
Q('batch', 's', "A partner drops daily CSV files with identical columns into an ADLS Gen2 folder. Analysts want them as one Delta table in the lakehouse that picks up new files on its own, and you must not build or schedule any ETL item. What should you create?",
  ["A table shortcut with a CSV file transformation", "A shortcut in Files that analysts read with spark.read.csv", "A mirrored database pointed at the storage account", "A Dataflow Gen2 that loads the folder into a new table"],
  "A", "Shortcut transformations convert the CSV, Parquet or JSON files behind a table shortcut into a managed Delta table and keep it in sync by polling the source every two minutes. A Files shortcut exposes the raw files only, so there is no Delta table.", source=SCTRANSFORM, rev=2,
  why=["Delta table kept in sync with the folder, no pipeline.", "Raw files only; each reader parses the CSVs again.", "Mirroring replicates databases, not file folders.", "A dataflow needs a schedule to pick up new files."]),
Q('batch', 's', "You plan to mirror a 20 TB Azure SQL Database into a workspace on an F64 capacity. Finance asks what the replication itself will cost in OneLake storage and capacity units. Which statement is correct?",
  ["Replica storage up to 64 TB is free, and replication uses no capacity units", "Replica storage is billed at OneLake rates, and replication uses capacity units", "Replica storage is free, but replication consumes capacity units continuously", "Replication is free only while the capacity is paused outside business hours"],
  "A", "Mirroring gives 1 TB of free replica storage per capacity unit (64 TB on an F64), and the background compute that replicates data doesn't consume capacity. Queries over the mirrored data through SQL, Spark or Power BI are charged normally, and a paused capacity stops replication.", source=MIRROR, rev=2,
  why=["Free storage per CU and free replication compute.", "Storage is free up to the per-CU limit, and replication compute is free.", "Replication compute doesn't consume capacity units.", "A paused capacity stops replication, and storage is then billed."]),
Q('batch', 's', "Parquet files sit in an S3-compatible object store in your own data center, reachable only from the corporate network. Analysts must query them from a lakehouse without copying the data into OneLake. What should you set up?",
  ["An S3 compatible shortcut that uses an on-premises data gateway", "A managed private endpoint from the workspace to the object store", "A Copy job that copies the files every night through a gateway", "Trusted workspace access with a resource instance rule on the store"],
  "A", "Shortcuts to S3, S3-compatible and Google Cloud Storage locations can go through an on-premises data gateway, so OneLake reaches on-premises or network-restricted storage without copying the data. Managed private endpoints and trusted workspace access target Azure resources.", source=ONPREMSC, rev=2,
  why=["Gateway gives the shortcut network access; data stays in place.", "Managed private endpoints connect Spark to Azure resources, not a data center store.", "A nightly copy duplicates the data, which the requirement rules out.", "Trusted workspace access applies to Azure Storage accounts only."]),
Q('xf', 's', "Monthly sales extracts are loaded into DataFrames. Since March, each extract has an extra discount column and a different column order. You must combine old and new months into one DataFrame, with discount null for the older months. Which call should you use?",
  ["old.unionByName(new, allowMissingColumns=True)", "old.union(new)", "old.join(new, on=['order_id'], how='full_outer')", "old.unionByName(new)"],
  "A", "unionByName matches columns by name, so the new column order doesn't matter, and allowMissingColumns=True fills columns missing on one side with null. union matches by position and fails or misaligns when the columns differ.", source=UNIONBN, rev=2,
  why=["Matches by name and fills the missing discount with null.", "Positional union fails on the extra column or mixes up columns.", "A join pairs rows side by side instead of stacking months.", "Without allowMissingColumns the extra column raises an error."]),
Q('xf', 's', "In KQL, you need to enrich each event with its device's location from a small Devices table. Which operator is designed for this fact-to-dimension pattern?",
  ["lookup", "union", "mv-expand", "distinct"],
  "A", "lookup extends a fact table with columns from a dimension table, optimized for that pattern.", source=KLOOKUP,
  why=["Fact-to-dimension enrichment.", "union stacks rows.", "mv-expand splits arrays into rows.", "distinct removes duplicates."]),
Q('xf', 's', "A report needs one row per order from warehouse tables, with all of the order's product names in a single comma-separated column, sorted alphabetically. The query groups by OrderId. Which expression should you use for that column?",
  ["STRING_AGG(ProductName, ', ') WITHIN GROUP (ORDER BY ProductName)", "CONCAT_WS(', ', ProductName) with ORDER BY ProductName at the end", "STRING_SPLIT(ProductName, ',') applied in a CROSS APPLY", "MAX(ProductName) OVER (PARTITION BY OrderId ORDER BY ProductName DESC)"],
  "A", "STRING_AGG is an aggregate that concatenates the group's values with a separator, and WITHIN GROUP (ORDER BY …) sets their order. CONCAT_WS joins values within one row, so it can't gather the products of several rows.", source=STRAGG, rev=2,
  why=["Aggregates the group's names into one ordered string.", "Works on one row's values; a final ORDER BY sorts rows, not names.", "Splits a string into rows, the opposite direction.", "Returns one name per row, not a list."]),
Q('xf', 'dd', "In a customer DataFrame, some rows have region NULL and others an empty or blank string. Both must become 'Unknown', and other values must stay as they are. Complete the PySpark.\n```python\ndf = df.withColumn('region',\n    F.{{1}}(F.col('region').isNull() | (F.trim('region') == ''), 'Unknown')\n     .{{2}}(F.col('region')))\n```",
  [["when", "coalesce", "lit", "expr"], ["otherwise", "alias", "cast", "over"]],
  "AA", "when returns 'Unknown' where the condition holds, and otherwise keeps the original value everywhere else. fillna or coalesce would replace only NULLs and leave blank strings in place.", source=WHEN, rev=2),
Q('stream', 's', "In an eventstream you need the average temperature per sensor every 1 minute before writing to the eventhouse. What should you add?",
  ["Group by with a 1-minute tumbling window", "A Filter operator on the temperature field", "A Manage fields operator on the stream", "A Union operator with a second stream"],
  "A", "Group by aggregates events over time windows such as tumbling windows.", source=ESPROC,
  why=["Windowed aggregation.", "Filter drops events; no aggregation.", "Manage fields renames or removes columns.", "Union merges streams."]),
Q('stream', 's', "Hourly batch jobs write a 2 TB Delta table of device metadata to a lakehouse. A few analysts join it in KQL queries about once a week, and the speed of those queries doesn't matter. The data must not be stored a second time. What should you use in the eventhouse?",
  ["A OneLake shortcut to the table, queried with external_table()", "An eventstream that ingests the table into a native KQL table", "A pipeline that copies the table into a KQL table every hour", "A shortcut with a query acceleration policy caching all of the data"],
  "A", "A OneLake shortcut in a KQL database reads the Delta table in place as an external table. Native tables and query acceleration give faster queries, but both store the data again in the eventhouse, which the requirement rules out and the weekly workload doesn't need.", source=QACCEL, rev=2,
  why=["Reads the Delta table in place; slower queries are acceptable here.", "Ingesting makes a second copy in the eventhouse.", "Hourly copies duplicate the data and add a job to run.", "Acceleration caches the data in the eventhouse, a second copy the weekly queries don't need."]),
Q('stream', 's', "A structured streaming query reads order events (orders, from readStream) and must add attributes from a product table read with spark.read (products). Orders with no matching product must be kept, and the query must not keep any join state. Which join should you use?",
  ["orders.join(products, 'product_id', 'left_outer')", "products.join(orders, 'product_id', 'left_outer')", "orders.join(products, 'product_id', 'full_outer')", "A stream-stream join after reading products with readStream"],
  "A", "A join between a stream and a static DataFrame isn't stateful, so no state or watermark is needed. With the stream on the left, inner and left outer joins are supported; a left outer join with the static side on the left, and full outer joins, aren't supported. Reading products as a stream would make the join stateful.", source=SSAPI, rev=2,
  why=["Stream-left outer join with a static table: supported and stateless.", "Static-left outer join with a stream isn't supported.", "Full outer stream-static joins aren't supported.", "Stream-stream joins keep state, which the requirement rules out."]),
Q('stream', 'order', "Sensor events must land in a new eventhouse table and be queried from a lakehouse notebook without copying them. Put the steps in order.",
  ["Create the table in the eventhouse's KQL database", "Turn on OneLake availability for the table", "Create a shortcut in the lakehouse to the table", "Query the shortcut table from the notebook"],
  None, "Table-level OneLake availability needs the table to exist; it then exposes the table as Delta in OneLake, and a lakehouse shortcut to that path makes it a table for Spark.", source=OLAVAIL, rev=2),

# ---------------- domain 3
Q('mon', 's', "Last night a pipeline ran a parameterized notebook that produced wrong totals. The notebook was edited this morning. You need the exact code and parameter values that last night's run used. Where should you look?",
  ["The Item snapshots tab of that run's Spark application", "The version history of the notebook in the notebook editor", "The notebook's item details in the Capacity Metrics app", "The Git commit history of the workspace's connected branch"],
  "A", "The Spark application's monitoring page has an Item snapshots tab that keeps the notebook code and parameter values as they were at execution time, and shows the pipeline and activity that triggered the run. Version history keeps saved versions of the notebook but not the values a pipeline passed to one run.", source=SPARKMON, rev=2,
  why=["Code and parameter values captured at run time.", "Saved versions don't record the parameters a pipeline passed.", "The Metrics app shows capacity use, not code.", "Commits show definitions that were committed, not run-time values."]),
Q('mon', 's', "The operations group must get an email whenever the nightly scheduled run of a load pipeline fails. The pipeline definition must not change, and developers' on-demand test runs must not send mail. What should you configure?",
  ["Failure notifications in the pipeline's Schedule settings", "An Office 365 Outlook activity on the last activity's failure path", "Capacity notifications in the capacity's settings", "Refresh failure contacts in the workspace's settings"],
  "A", "A pipeline's Schedule pane has a Failure notifications list of users or groups who get an email when a scheduled run fails; on-demand runs send nothing, and no activity is added. An Outlook activity changes the pipeline and fires on every failed run, including test runs.", source=PRUNS, rev=2,
  why=["Emails on failed scheduled runs only, with no change to the pipeline.", "Adds an activity, and it also mails on failed test runs.", "Capacity notifications track CU usage, not pipeline failures.", "Workspaces have no refresh failure contact setting; that's a semantic model setting."]),
Q('mon', 's', "A Direct Lake semantic model on the Gold lakehouse still shows yesterday's numbers. The nightly notebook updated the Delta tables at 02:00, and the refresh history shows no failures. Last week a colleague changed the model's refresh settings. What is the most likely cause?",
  ["Keep your Direct Lake data up to date is off and no refresh ran", "The Delta tables need V-Order before Direct Lake can read them", "The model fell back to DirectQuery, which caches results for a day", "Direct Lake models reload data only once a day, at midnight"],
  "A", "Direct Lake queries see the Delta tables as of the last framing. With automatic updates on (the default) the model reframes when the tables change; with it off, new data stays hidden until a manual, scheduled or API refresh. Nothing fails, so the history shows no errors.", source=DLWORKS, rev=2,
  why=["Without automatic updates or a refresh, the model keeps the old frame.", "V-Order speeds reads but isn't required.", "DirectQuery fallback returns the latest data, not a cached day.", "There's no fixed daily reload; framing follows changes or refreshes."]),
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
Q('err', 's', "You create a shortcut at the top level of a lakehouse's Tables section, pointing to an ADLS Gen2 folder where a partner job writes Parquet files. The shortcut is created without errors, but it doesn't show up as a table in Spark SQL or the SQL analytics endpoint. What is the most likely cause?",
  ["The folder holds Parquet files with no Delta log", "Shortcuts in Tables must sit in a subfolder of a schema", "The SQL analytics endpoint needs a restart after each new shortcut", "ADLS Gen2 shortcuts can only be created in the Files section"],
  "A", "A shortcut in Tables is registered as a table only when its target holds a Delta table; plain Parquet or CSV folders aren't recognized. Put such a shortcut under Files and read it with Spark, or convert the data to Delta. Tables shortcuts sit at the top level, and ADLS shortcuts are allowed there.", source=LHSHORT, rev=2,
  why=["Only Delta targets are registered as tables.", "Tables shortcuts are created at the top level, not in subfolders.", "There's no restart; Delta shortcuts appear on their own.", "ADLS shortcuts are supported in both Tables and Files."]),
Q('err', 's', "A notebook fails in the pipeline with ModuleNotFoundError for a library that works when you run the notebook interactively. What is the most likely cause?",
  ["The library was installed inline, not in the environment", "The pipeline run attaches a different lakehouse", "The capacity is throttling background jobs", "The notebook has no parameter cell"],
  "A", "Inline installs last only for that session; scheduled runs need the library in the attached environment.", source=POOLS,
  why=["Session-only install.", "Lakehouses don't hold Python modules.", "Throttling causes delays, not missing modules.", "Parameters don't install libraries."]),
Q('opt', 's', "An eventhouse serves an alerting app whose queries must return within a second. Traffic stops for several hours each night, and the first queries each morning take several seconds longer than usual. What should you configure?",
  ["Capacity Planner, to keep it always active", "A longer hot period in the table's caching policy", "A materialized view over the most queried table", "A shorter MaximumBatchingTimeSpan for ingestion"],
  "A", "An eventhouse suspends when it isn't in use to save cost, and reactivating it adds a few seconds of latency. Capacity Planner keeps it always active for time-sensitive workloads. The delay comes from waking the service, not from where the data is cached.", source=EVHOUSE, rev=2,
  why=["Always active, so there's no reactivation delay.", "Cache settings don't stop the service from suspending.", "A view speeds a query but can't avoid the wake-up delay.", "Batching affects ingestion latency, not first-query latency."]),
Q('opt', 's', "A low-volume eventhouse table receives a few hundred rows per minute through queued ingestion. Rows become queryable about five minutes after they are sent, and the requirement is under one minute. What should you change?",
  ["Lower the IngestionBatching policy's time limit", "Extend the hot period in the table's caching policy", "Raise MaximumRawDataSizeMB in the table's batching policy", "Add an update policy that copies the rows to a second table"],
  "A", "Queued ingestion batches small data until a time, count or size limit is reached; the default time limit is five minutes. With little data, the time limit is what seals each batch, so lowering MaximumBatchingTimeSpan (for example to 20-30 seconds) cuts the delay.", source=BATCHPOL, rev=2,
  why=["The five-minute time limit is what delays these batches.", "Caching affects query speed, not when rows arrive.", "A bigger size limit makes batches wait longer, not shorter.", "An update policy runs after ingestion and adds work."]),
Q('opt', 's', "A daily MERGE upserts yesterday's rows into a 3 TB Delta table partitioned by event_date. The source holds only yesterday's data, yet the merge reads every partition of the target. What should you do?",
  ["Add yesterday's event_date to the merge condition", "Run VACUUM on the target table before each merge", "Raise spark.sql.shuffle.partitions for the merge job", "Cache the whole target table in memory before merging"],
  "A", "By default MERGE searches the whole target for matches. Adding known constraints, such as the partition value, to the match condition limits the search to the relevant partitions and also lowers the chance of conflicts with concurrent writers.", source=MERGEPERF, rev=2,
  why=["Limits the match search to yesterday's partition.", "VACUUM removes old files; the merge still scans every partition.", "More partitions don't reduce what is read.", "Caching 3 TB is impractical and still scans everything."]),
Q('opt', 's', "Dev notebooks are slowing down production workloads that share the same capacity. What should you do?",
  ["Assign the Dev workspace to a separate capacity", "Turn off V-Order in Dev", "Delete old Dev notebooks", "Move Dev items into the Prod workspace"],
  "A", "Workspaces are assigned to capacities; separating them isolates the workloads.", source=WSSET,
  why=["Separate capacity, no contention.", "V-Order isn't what's consuming capacity.", "Old items don't use capacity when idle.", "That makes contention worse."]),
Q('opt', 'yn', "A Direct Lake on OneLake semantic model on an F64 capacity reads a Gold table that now has 7,000 Parquet files and as many row groups, and the model's refresh fails. For each statement, select Yes if it is true.",
  ["Compacting the table with OPTIMIZE to under 5,000 files and row groups lets the refresh succeed.", "Until the table is fixed, report queries fall back to DirectQuery and still return results.", "Moving the workspace to an F128 capacity fixes the refresh without changing the table."],
  "YNN", "On F64 and F128 a Direct Lake table may have up to 5,000 Parquet files and 5,000 row groups. Direct Lake on OneLake has no DirectQuery fallback: past a guardrail its refresh fails and the model can't be queried until the table is optimized (Direct Lake on SQL would fall back).", source=DLOVER, rev=2,
  why=["Yes: compaction brings the table back within the guardrails.", "No: Direct Lake on OneLake doesn't fall back; the model can't be queried.", "No: F128 has the same 5,000-file limit as F64."]),
]
