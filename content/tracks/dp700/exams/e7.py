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
  ["@pipeline()?.TriggerEvent?.FileName", "@pipeline()?.TriggerEvent?.FolderPath", "@item().name", "@activity('GetFolder').output.itemName"],
  "A", "Storage event triggers fill built-in trigger parameters with the file name and folder path parsed from the event, so the Copy source can name exactly that file. The folder path alone would match every file in the folder, and item() has a value only inside a loop.", case=True, source=TRIG, rev=2,
  why=["The trigger parameter holds the name of the file that fired the event.", "The folder part of the event says where the file landed, not which file it is.", "item() is the current element of a ForEach loop, and this pipeline doesn't loop over a list.", "Get Metadata on the folder returns the folder's own name as itemName."]),
Q('ws', 's', "Spark notebook code must read the firewall-enabled storage account directly by its abfss path. What should you set up?",
  ["A managed private endpoint from the workspace to the storage account", "Allow public network access on the storage account", "An on-premises data gateway in the storage account's VNet", "Trusted workspace access with a resource instance rule"],
  "A", "Fabric Spark reaches a firewall-enabled storage account through a managed private endpoint, approved by the storage account's admin; the firewall stays on. Trusted workspace access serves shortcuts, pipelines, semantic models, COPY and AzCopy, not Spark code that reads the account directly.", case=True, source=MPE, rev=2,
  why=["Private connection from the workspace's managed network; the firewall stays on.", "Opening the firewall breaks the requirement.", "Gateways serve pipelines and dataflows, not Spark notebooks.", "Trusted access covers shortcuts, pipelines, semantic models, COPY and AzCopy, not direct Spark reads."]),
Q('sec', 's', "How should you meet the clinician access requirement?",
  ["An RLS filter predicate joining ClinicianHospital on USER_NAME()", "Dynamic data masking on every column in Patients", "A view per hospital, shared with each hospital's clinicians", "Column-level security that hides the HospitalId column"],
  "A", "Row-level security filters rows per user at query time using a predicate function and a security policy.", case=True, source=RLS,
  why=["Rows filtered by the caller's hospital.", "Masking hides values; clinicians would still see every patient row.", "Views per hospital are hard to maintain and leave the base table open.", "Hiding a column doesn't filter rows."]),
Q('sec', 's', "Items derived from Patients inherit its label. Compliance now also requires that only the ClinicalAnalytics group can open any Fabric item that carries that label, in any workspace, including items created later. What should you implement?",
  ["A Purview protection policy tied to the label", "Access control settings added to the label itself", "A Purview DLP policy that restricts access by label", "A label publishing policy scoped to the group"],
  "A", "A protection policy is linked to a sensitivity label: users and groups named in it keep their access to items with that label, and everyone else is blocked. Because the Patients label flows to derived items, they fall under the same policy. A DLP policy can also restrict access, but only to data owners or to the whole organization, and publishing a label only makes it available to apply.", case=True, source=PROTECT, rev=2,
  why=["Access to every item with the label is limited to the listed group.", "A label's own access control works on .pbix files and supported exports, not on opening items in Fabric.", "DLP can limit an item to its data owners or to members of the organization, not to a group you name.", "Publishing decides who can apply the label, not who can open an item that carries it."]),
Q('orch', 's', "How should the nightly pipeline skip the notebook when no files arrived?",
  ["Get Metadata on the folder, then an If Condition around the notebook", "A storage event trigger on the folder in place of the nightly schedule", "Get Metadata on the folder, then a Filter activity before the notebook", "Get Metadata on the folder, with the notebook on its On success path"],
  "A", "Get Metadata returns the folder contents (or last modified); If Condition branches on that output. Get Metadata and Filter both succeed when nothing new arrived, so placing the notebook after either of them doesn't skip it.", case=True, source=GETMETA,
  why=["Check, then branch.", "It starts a run for each file that lands, several times an hour, so the build is no longer nightly.", "Filter returns a shorter list and succeeds even when it's empty, so the notebook still runs.", "Get Metadata succeeds on a folder with no new files, so the notebook always runs."]),
Q('opt', 's', "Silver needs the date and decimal columns of the lab CSV files with those types. How should Spark read the files to meet the performance requirement?",
  ["Pass an explicit schema to spark.read", "Set inferSchema to true and samplingRatio to 0.1", "Set header to true and leave inferSchema off", "Set inferSchema to true and cache the DataFrame"],
  "A", "With an explicit schema Spark skips the extra pass that inferSchema needs to work out column types, and the columns still arrive with the right types. A lower samplingRatio only reduces the rows used in that pass. With inferSchema off and no schema, every column is a string.", case=True, source=CSV,
  why=["No inference pass over the data.", "A sample uses fewer rows, but Spark still makes an extra pass over the files to infer types.", "The header gives only column names; every column is read as a string.", "Caching saves later reads, but the inference pass has already run by then."]),

# ---------------- domain 1
Q('ws', 's', "A heavy nightly Spark job needs more nodes than other workloads, while daytime notebooks should stay small. What should you configure?",
  ["A custom pool with autoscale for that job", "A larger capacity SKU for the whole day long", "High concurrency mode for the nightly job", "More shuffle partitions in every notebook"],
  "A", "Custom pools set node size and autoscale limits; jobs select them through their environment.", source=POOLS,
  why=["Right-sized compute for that job only.", "Paying for a bigger capacity all day is wasteful.", "High concurrency shares sessions; it doesn't add nodes.", "Partitions don't add compute."]),
Q('ws', 's', "Your notebooks need a feature from a newer Apache Spark version. Where do you choose it?",
  ["The Fabric runtime version", "The capacity settings in the Admin portal page", "The lakehouse properties", "The notebook's language selector"],
  "A", "Each Fabric runtime bundles specific Spark, Delta and Python versions; you select it per environment or workspace.", source=RUNTIME,
  why=["Runtime = Spark version.", "Capacity settings don't pick Spark versions.", "Lakehouses don't choose runtimes.", "Language (PySpark, Scala, SQL) isn't the Spark version."]),
Q('alm', 's', "Developers edit a warehouse in the Fabric portal. The team wants every change to a table, view or procedure kept as a SQL file with its author and earlier versions, and a colleague must approve it before release. What should you use?",
  ["Git integration for the warehouse", "A deployment pipeline with its deployment history", "SQL audit logs that record schema changes", "Warehouse snapshots after each change"],
  "A", "Warehouses in Git integration are represented as a SQL database project, so each object is a file with its commit history, and schema changes go through branches and pull requests. Audit logs record a change only after it was made, and deployment history covers deployments, not single changes.", source=WHSC,
  why=["Schema as code in the repo.", "The history lists past deployments and their notes; it keeps no SQL files and has no approval of each change.", "Audit logs show who ran a statement, after it ran; nobody approves it and there are no object files.", "A snapshot is a read-only view of the warehouse at a point in time, not a set of SQL files to review."]),
Q('alm', 'yn', "Your team promotes a lakehouse, its notebooks and a semantic model from a Dev workspace to a Test workspace with a deployment pipeline. Test already holds last month's versions of the same items and its own lakehouse data. Neither workspace is connected to Git. For each statement, select Yes if it is true.",
  ["Deploying a lakehouse copies the item definition, not the data in its tables.", "Deploying to a stage overwrites the definitions of the paired items in that stage.", "A workspace must be connected to Git before it can be used in a deployment pipeline."],
  "YYN", "Pipelines move item definitions between paired items; Git integration is optional and separate.", source=DPINTRO,
  why=["Yes: data stays put in each stage.", "Yes: the target item is updated to match.", "No: Git and deployment pipelines are independent."]),
Q('alm', 's', "The same notebook was changed in your workspace and in the connected branch. Git integration shows a conflict. Which is a supported way to resolve it?",
  ["Pick the version to keep in the conflict dialog", "Commit your version to overwrite the branch", "Run Update to merge both versions line by line", "Save a copy of the notebook and commit the copy"],
  "A", "Conflicts can be resolved in the UI by picking the workspace or branch version, or in Git by merging and then updating. Until then Commit is disabled for the item, and Update asks you to resolve the conflict first.", source=CONFLICT,
  why=["Pick a side, then commit/update.", "Commit is disabled while the item has a conflict.", "Update doesn't merge the two; it leads to Resolve Conflicts, where you keep one version of the item.", "The copy is a new item; the original notebook stays in conflict."]),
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
Q('orch', 's', "A partner uploads a control file at an unpredictable time each night. Once started, a pipeline must look for it every 5 minutes for up to 3 hours and continue as soon as it is there. What should you use?",
  ["Until, with a Get Metadata check and a Wait inside", "ForEach over 36 items, with Get Metadata and a Wait", "If Condition on Get Metadata, with a Wait on false", "Get Metadata with exists and 36 retries, 5 minutes apart"],
  "A", "Until repeats its inner activities until the expression is true (or it times out). Retries run only after a failure, and Get Metadata doesn't fail on a missing file when the exists field is requested: it returns exists: false.", source=UNTIL,
  why=["Loops until the condition holds.", "ForEach goes through all 36 items, so the pipeline can't continue as soon as the file is there.", "If Condition is evaluated once; after the Wait nothing looks for the file again.", "With exists requested, a missing file returns false and the activity succeeds, so it never retries."]),
Q('orch', 's', "Five pipelines repeat the same load logic with different table names. You want the logic in one place. What should you do?",
  ["A parameterized child pipeline called by Invoke pipeline", "A pipeline template used to create all five pipelines", "A variable library that the five pipelines read", "A deployment pipeline that updates all five pipelines"],
  "A", "Invoke pipeline (Execute pipeline) calls a parameterized child pipeline, so logic is written once and each caller passes its table name. A template saves typing at the start, but the pipelines made from it are independent copies.", source=INVOKE,
  why=["Reuse through a parameterized child.", "A template gives each pipeline its own copy, so a later fix must be made in all five.", "A variable library shares values such as table names, not activities.", "It moves items from one stage to the next; the five pipelines keep their own copies of the logic."]),
Q('orch', 'dd', "A Lookup named GetMax returns a single row with a column MaxDate. Complete the Copy source query expression.\n```\nSELECT * FROM dbo.Sales\nWHERE ModifiedAt > '@{activity('GetMax').output.{{1}}.MaxDate}'\n  AND Region = '@{pipeline().{{2}}.Region}'\n```",
  [["firstRow", "value", "rows", "result"], ["parameters", "variables", "globals", "settings"]],
  "AA", "With First row only, Lookup output is under output.firstRow; pipeline parameters are read with pipeline().parameters.", source=EXPR),

# ---------------- domain 2
Q('load', 's', "Insurance claims move through filing, assessment, approval and payment over several weeks. A report must list every open and closed claim once, with the days spent between stages already stored in the fact table. Which fact table type should you build?",
  ["An accumulating snapshot fact table", "A transaction fact table with one row per stage event", "A nightly periodic snapshot fact table", "A transaction fact table loaded when a claim is paid"],
  "A", "An accumulating snapshot has one row per process instance, with a date key per milestone; the row is loaded after the first event and updated as each milestone occurs, and measures hold the durations between them. Rows of a transaction fact are complete when inserted and never updated, so it needs either one row per stage or a load after the last stage.", source=FACTS, rev=2,
  why=["One row per claim, updated at each milestone, with durations.", "A claim gets a new row at each stage, so it appears several times and the days aren't stored.", "Each night adds another row for the same claim, so it isn't listed once.", "Claims that haven't been paid are missing, and the report needs the open ones too."]),
Q('load', 's', "Product reports read a fact table with one row per order line. Finance now also needs daily totals per store. What should you do?",
  ["Keep the line grain and aggregate from it", "Change the fact grain to one row per day per store", "Add one total row per store and day to the fact table", "Add a column with the store's daily total to each line"],
  "A", "Keep the lowest grain; coarser views can always be derived from it, never the reverse. A fact table should hold rows of one grain only: totals stored next to the lines, as rows or as a column, are counted again when the table is summed.", source=STAR,
  why=["Detail preserved, totals derived.", "The product reports lose the order lines they read.", "Mixing two grains in one table makes sums count the sales twice.", "The total repeats on every line of the day, so summing it overstates sales."]),
Q('load', 's', "Gold tables must be refreshed from Silver by processing only rows inserted, updated or deleted since the last run. Silver is a Delta table. What should you enable?",
  ["Change data feed on the Silver table", "Z-ORDER on the Silver table's key column", "VACUUM with a 0-hour retention", "Column mapping by name on the Silver table"],
  "A", "Delta change data feed records row-level changes per version, so downstream jobs read only what changed.", source=CDF,
  why=["Row-level change records per version.", "Z-ORDER is a layout optimization.", "VACUUM removes files; zero retention is unsafe.", "Column mapping allows renames, not change tracking."]),
Q('load', 'm2', "Click events from Azure Event Hubs must land continuously in a lakehouse Delta table and be queryable a few minutes after they arrive. Which two methods meet the need? Each correct answer is a complete solution.",
  ["An eventstream with an Event Hubs source and a lakehouse destination", "A Spark structured streaming job that reads the hub and writes to the table", "A Copy job that copies the hub's captured files once an hour", "A mirrored database configured on the Event Hubs namespace", "A COPY INTO statement run every minute against the lakehouse table"],
  "AB", "Both are streaming loads: an eventstream writes events to a lakehouse table continuously, and a structured streaming query appends each micro-batch to Delta. An hourly copy is a batch load and misses the few-minute target.", source=ESLAKE, rev=2,
  why=["No-code continuous load into a lakehouse table.", "Code-based continuous load into Delta.", "Hourly batches can't meet a few-minute latency.", "Mirroring replicates databases, not event hubs.", "COPY INTO loads warehouse tables, not lakehouse tables, and isn't a stream."]),
Q('batch', 's', "Thirty Azure SQL tables must be copied into an existing lakehouse every night. After the first run only new and changed rows should move, and you don't want to build the logic that tracks the last copied row. What is the simplest choice?",
  ["A Copy job with incremental copy", "A pipeline with a ForEach and a Copy activity", "A lakehouse shortcut to each Azure SQL table", "A mirrored Azure SQL database"],
  "A", "Copy job handles multi-table full and incremental copies with a schedule and no pipeline authoring, and it remembers where the last successful run stopped. Mirroring needs no tracking logic either, but it creates a separate mirrored database that replicates all the time.", source=COPYJOB,
  why=["Built for simple bulk and incremental copies.", "Copies the tables, but you'd have to build the tracking of the last copied row yourself.", "Shortcuts point to files and tables in storage; Azure SQL Database isn't a supported source.", "Mirroring replicates continuously into its own item, not into an existing lakehouse every night."]),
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
Q('stream', 's', "Sensors send a reading to an eventstream every few seconds. The eventhouse must get one average temperature per sensor for each minute, and no reading may count in two averages. What should you add?",
  ["Group by with a 1-minute tumbling window", "Group by with a 1-minute hopping window and a 10-second hop", "Aggregate with a 1-minute average", "Group by with a session window and a 1-minute timeout"],
  "A", "Group by aggregates events over time windows. Tumbling windows have a fixed length and don't overlap, so each reading falls into exactly one average. Hopping windows overlap when the hop is shorter than the window, and the Aggregate operator recalculates with every new event.", source=ESPROC,
  why=["Fixed windows that don't overlap: one result per sensor and minute.", "The windows overlap, so each reading counts in several averages.", "Aggregate outputs a new average every time an event arrives, not one per minute.", "Readings arrive every few seconds, so the session doesn't close after each minute."]),
Q('stream', 's', "Hourly batch jobs write a 2 TB Delta table of device metadata to a lakehouse. A few analysts join it in KQL queries about once a week, and the speed of those queries doesn't matter. The data must not be stored a second time. What should you use in the eventhouse?",
  ["A OneLake shortcut to the table, queried with external_table()", "A database shortcut in the eventhouse to the lakehouse", "OneLake availability turned on for the KQL database", "A OneLake shortcut with a query acceleration policy"],
  "A", "A OneLake shortcut in a KQL database reads the Delta table in place as an external table. Query acceleration makes those queries faster, but it caches the data in the eventhouse and that storage is billed, which the requirement rules out and the weekly workload doesn't need.", source=QACCEL, rev=2,
  why=["Reads the Delta table in place; slower queries are acceptable here.", "Database shortcuts point to another KQL or Azure Data Explorer database, not to a lakehouse.", "It works the other way: it exposes eventhouse tables to other engines as Delta.", "Acceleration caches the data in the eventhouse, a second copy the weekly queries don't need."]),
Q('stream', 's', "A structured streaming query reads order events (orders, from readStream) and must add attributes from a product table read with spark.read (products). Orders with no matching product must be kept, and the query must not keep any join state. Which join should you use?",
  ["orders.join(products, 'product_id', 'left_outer')", "products.join(orders, 'product_id', 'left_outer')", "orders.join(products, 'product_id', 'full_outer')", "A stream-stream join after reading products with readStream"],
  "A", "A join between a stream and a static DataFrame isn't stateful, so no state or watermark is needed. With the stream on the left, inner and left outer joins are supported; a left outer join with the static side on the left, and full outer joins, aren't supported. Reading products as a stream would make the join stateful.", source=SSAPI, rev=2,
  why=["Stream-left outer join with a static table: supported and stateless.", "Static-left outer join with a stream isn't supported.", "Full outer stream-static joins aren't supported.", "Stream-stream joins keep state, which the requirement rules out."]),
Q('stream', 'order', "Sensor events must land in a new eventhouse table and be queried from a lakehouse notebook without copying them. Put the steps in order.",
  ["Create the table in the eventhouse's KQL database", "Turn on OneLake availability for the table", "Create a shortcut in the lakehouse to the table", "Query the shortcut table from the notebook"],
  None, "Table-level OneLake availability needs the table to exist; it then exposes the table as Delta in OneLake, and a lakehouse shortcut to that path makes it a table for Spark.", source=OLAVAIL, rev=2),

# ---------------- domain 3
Q('mon', 's', "Last night a pipeline ran a parameterized notebook that produced wrong totals. The notebook was edited this morning. You need the exact code and parameter values that last night's run used. Where should you look?",
  ["The Item snapshots tab of that run's Spark application", "The version history of the notebook in the notebook editor", "The notebook activity's input in the pipeline run's details", "The Spark history server page of that run's application"],
  "A", "The Spark application's monitoring page has an Item snapshots tab that keeps the notebook code and parameter values as they were at execution time, and shows the pipeline and activity that triggered the run. Version history keeps saved versions of the notebook but not the values a pipeline passed to one run, and the pipeline run shows the values but not the code.", source=SPARKMON, rev=2,
  why=["Code and parameter values captured at run time.", "Saved versions don't record the parameters a pipeline passed.", "The input shows the parameter values that were passed, but not the notebook's code.", "It shows jobs, stages and Spark settings, not the notebook's code and parameters."]),
Q('mon', 's', "The operations group must get an email whenever the nightly scheduled run of a load pipeline fails. The pipeline definition must not change, and developers' on-demand test runs must not send mail. What should you configure?",
  ["Failure notifications in the pipeline's Schedule settings", "An Office 365 Outlook activity on the last activity's failure path", "Capacity notifications in the capacity's settings", "Refresh failure contacts in the workspace's settings"],
  "A", "A pipeline's Schedule pane has a Failure notifications list of users or groups who get an email when a scheduled run fails; on-demand runs send nothing, and no activity is added. An Outlook activity changes the pipeline and fires on every failed run, including test runs.", source=PRUNS, rev=2,
  why=["Emails on failed scheduled runs only, with no change to the pipeline.", "Adds an activity, and it also mails on failed test runs.", "Capacity notifications track CU usage, not pipeline failures.", "Workspaces have no refresh failure contact setting; that's a semantic model setting."]),
Q('mon', 's', "A Direct Lake semantic model on the Gold lakehouse still shows yesterday's numbers. The nightly notebook updated the Delta tables at 02:00, and the refresh history shows no failures. Last week a colleague changed the model's refresh settings. What is the most likely cause?",
  ["Keep your Direct Lake data up to date is off and no refresh ran", "The Delta tables need V-Order before Direct Lake can read them", "The model fell back to DirectQuery, which caches results for a day", "Direct Lake models reload data only once a day, at midnight"],
  "A", "Direct Lake queries see the Delta tables as of the last framing. With automatic updates on (the default) the model reframes when the tables change; with it off, new data stays hidden until a manual, scheduled or API refresh. Nothing fails, so the history shows no errors.", source=DLWORKS, rev=2,
  why=["Without automatic updates or a refresh, the model keeps the old frame.", "V-Order speeds reads but isn't required.", "DirectQuery fallback returns the latest data, not a cached day.", "There's no fixed daily reload; framing follows changes or refreshes."]),
Q('mon', 's', "Operations wants a Teams message whenever more than five orders in an hour have status Failed in a KQL table. What should you set up?",
  ["An Activator alert on an hourly KQL count", "An Activator alert on each order with status Failed", "A pipeline Teams activity on the load's failure path", "A dashboard tile that shows the failed orders per hour"],
  "A", "Activator can run on KQL queries (for example from a Real-Time dashboard) and alert when a condition is met. The condition is on a count per hour, so the query has to count the failed orders first; an alert on each failed order would send a message for every one.", source=ACTIVATOR,
  why=["Condition on data → Teams alert.", "It sends a message for every failed order, not when an hour has more than five.", "It runs when the load itself fails; orders with status Failed can load without any error.", "A tile shows the count to whoever opens the dashboard; it sends nothing by itself."]),
Q('mon', 's', "A notebook session that a colleague left open has been idle for hours and still uses capacity. You administer the workspace. The session must end now, and other jobs on the capacity must keep running. What should you do?",
  ["Cancel the run in the Monitoring hub", "Lower the Spark session timeout in the workspace settings", "Pause and resume the capacity", "End the session from the Capacity Metrics app"],
  "A", "The Monitoring hub lists active runs and lets you cancel them, so only that session ends. The Capacity Metrics app shows what uses the capacity but is a report, and pausing the capacity stops everyone's work.", source=HUB,
  why=["Cancel just that run.", "The timeout sets how long interactive sessions last by default; it's not a way to end one session now.", "Pausing stops every workload on the capacity, and other jobs must keep running.", "The app reports capacity use; it can't end a session."]),
Q('err', 's', "A Copy activity into a lakehouse table fails because a source column is named `Order Date` with a space. You must keep the name. What should you do?",
  ["Enable Delta column mapping by name on the table", "Convert the table to CSV", "Set the Copy activity's degree of parallelism to 1", "Run OPTIMIZE before the copy"],
  "A", "Delta tables need column mapping mode 'name' to allow spaces and special characters in column names.", source="https://docs.delta.io/latest/delta-column-mapping.html",
  why=["Column mapping allows such names.", "CSV files aren't Delta tables.", "Parallelism doesn't change naming rules.", "OPTIMIZE compacts files only."]),
Q('err', 's', "A Copy activity loads names from an nvarchar(50) column in Azure SQL into a varchar(50) column in a warehouse. Rows with Japanese names fail with 'String or binary data would be truncated'. The names must be loaded in full. What should you change?",
  ["Widen the target varchar column", "Change the target to nvarchar(50)", "Change the target to char(50)", "Allow data truncation in the Copy activity's mapping"],
  "A", "The target column is shorter than incoming values. In a warehouse, varchar(n) counts bytes in UTF-8, and a Japanese character takes three, so a name of 20 characters already needs 60 bytes. Widen the column; nvarchar isn't available in a Fabric warehouse.", source=TYPES,
  why=["More bytes, so the longer UTF-8 values fit.", "Fabric warehouses don't support nvarchar; varchar already stores Unicode as UTF-8.", "char(50) also holds 50 bytes, so the same names don't fit.", "At best this cuts values to fit, and the names must be loaded in full."]),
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
  ["Lower the IngestionBatching policy's time limit", "Raise the ingestion concurrency in the capacity policy", "Lower MaximumRawDataSizeMB in the batching policy to 100", "Set a higher minimum capacity in Capacity Planner"],
  "A", "Queued ingestion batches small data until a time, count or size limit is reached; the default time limit is five minutes. With little data, the time limit is what seals each batch, so lowering MaximumBatchingTimeSpan (for example to 20-30 seconds) cuts the delay. 100 MB is the lowest size limit allowed, and this table doesn't come near it.", source=BATCHPOL, rev=2,
  why=["The five-minute time limit is what delays these batches.", "The batches wait to be sealed, not for a free ingestion slot.", "A few hundred rows a minute don't reach 100 MB, so the time limit still seals each batch.", "More compute doesn't make a batch close sooner."]),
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
