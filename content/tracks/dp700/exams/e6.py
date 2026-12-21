from common import Q

# Every question cites the specific public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"

TITLE = "Practice Exam 6"
CASE_NAME = "Fabrikam Logistics"
CASE = """
**Overview.** Fabrikam Logistics runs 3,000 trucks. Its data platform uses one Fabric F64 capacity and three workspaces, FL-Dev, FL-Test and FL-Prod, linked by a deployment pipeline.

**Existing environment.**
- Each truck sends a GPS and engine reading every second to Azure Event Hubs.
- Shipments live in an on-premises SQL Server 2019 database. An on-premises data gateway is installed.
- A gold warehouse, WH_Gold, holds a Drivers table with a PhoneNumber column.
- Notebooks in each stage attach a lakehouse named LH_Silver; each stage has its own copy.

**Requirements.**
- The operations dashboard must show truck positions within seconds of the reading.
- Raw readings must be kept for 90 days; the last 7 days must be served from hot cache.
- Dispatchers must be notified when a truck's engine temperature exceeds 110 °C.
- Shipments must be loaded into the lakehouse once a night as a full snapshot.
- Analysts must be able to query Drivers, but must see phone numbers only in obfuscated form.
- When notebooks are deployed to FL-Test and FL-Prod, they must use that stage's LH_Silver without manual edits.
"""

ROLES = "https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces"
DDM = "https://learn.microsoft.com/en-us/fabric/data-warehouse/dynamic-data-masking"
CLS = "https://learn.microsoft.com/en-us/fabric/data-warehouse/column-level-security"
ENDORSE = "https://learn.microsoft.com/en-us/fabric/governance/endorsement-overview"
RULES = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/create-rules"
GIT = "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/intro-to-git-integration"
GITFLOW = "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/git-get-started"
DEPLOY = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/deploy-content"
VARLIB = "https://learn.microsoft.com/en-us/fabric/cicd/variable-library/variable-library-overview"
ENV = "https://learn.microsoft.com/en-us/fabric/data-engineering/create-and-use-environment"
HC = "https://learn.microsoft.com/en-us/fabric/data-engineering/configure-high-concurrency-session-notebooks"
DOMAINS = "https://learn.microsoft.com/en-us/fabric/governance/domains"
SHARE = "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sharing"
FOREACH = "https://learn.microsoft.com/en-us/fabric/data-factory/foreach-activity"
ACTS = "https://learn.microsoft.com/en-us/fabric/data-factory/activity-overview"
NBU = "https://learn.microsoft.com/en-us/fabric/data-engineering/notebook-utilities"
EXPR = "https://learn.microsoft.com/en-us/fabric/data-factory/expression-language"
STAR = "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema"
INCR = "https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse"
COPYINTO = "https://learn.microsoft.com/en-us/fabric/data-warehouse/ingest-data-copy"
MERGE = "https://docs.delta.io/latest/delta-update.html"
SHORTCUT = "https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts"
MIRROR = "https://learn.microsoft.com/en-us/fabric/mirroring/overview"
COPYACT = "https://learn.microsoft.com/en-us/fabric/data-factory/copy-data-activity"
STORE = "https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-data-store"
GW = "https://learn.microsoft.com/en-us/fabric/data-factory/how-to-access-on-premises-data"
PYNA = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.fillna.html"
EXPLODE = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.explode.html"
ROWNUM = "https://learn.microsoft.com/en-us/sql/t-sql/functions/row-number-transact-sql"
BIN = "https://learn.microsoft.com/en-us/kusto/query/bin-function?view=microsoft-fabric"
ES = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/overview"
ESROUTE = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/route-events-based-on-content"
SS = "https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html"
UPDPOL = "https://learn.microsoft.com/en-us/kusto/management/update-policy?view=microsoft-fabric"
RET = "https://learn.microsoft.com/en-us/kusto/management/retention-policy?view=microsoft-fabric"
ACTIVATOR = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/data-activator/activator-introduction"
HUB = "https://learn.microsoft.com/en-us/fabric/admin/monitoring-hub"
THROTTLE = "https://learn.microsoft.com/en-us/fabric/enterprise/throttling"
QI = "https://learn.microsoft.com/en-us/fabric/data-warehouse/query-insights"
LOOKUP = "https://learn.microsoft.com/en-us/fabric/data-factory/lookup-activity"
SPARKCOLLECT = "https://spark.apache.org/docs/latest/rdd-programming-guide.html"
CONC = "https://docs.delta.io/latest/concurrency-control.html"
VACUUM = "https://docs.delta.io/latest/delta-utility.html"
VORDER = "https://learn.microsoft.com/en-us/fabric/data-engineering/delta-optimization-and-v-order"
MAINT = "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-table-maintenance"
STATS = "https://learn.microsoft.com/en-us/fabric/data-warehouse/statistics"
PART = "https://docs.delta.io/latest/best-practices.html"

QS = [
# ---------------- case study
Q('stream', 's', "How should you ingest the truck readings to meet the dashboard requirement?",
  ["An eventstream with an Azure Event Hubs source and an eventhouse destination", "A Copy job that copies new Event Hubs data into the eventhouse every hour", "A Dataflow Gen2 that reads Event Hubs on a five-minute refresh schedule", "A pipeline Copy activity triggered every minute that appends to a lakehouse"],
  "A", "Eventstreams ingest continuously from Event Hubs and land events in an eventhouse within seconds; scheduled copies add minutes of latency.", case=True, source=ES,
  why=["Continuous ingestion; seconds of latency.", "Hourly batches miss the seconds-latency requirement.", "A refresh schedule is batch, not streaming.", "Even a per-minute schedule is batch and lands in the wrong store for live KQL dashboards."]),
Q('opt', 's', "Which policies should you set on the readings table in the eventhouse?",
  ["Retention policy 90 days and caching policy 7 days", "Retention policy 7 days and caching policy 90 days", "Caching policy 90 days only; retention follows the cache", "Retention policy 97 days and no caching policy"],
  "A", "Retention controls how long data is kept (90 days); the caching policy controls how much recent data stays in hot cache (7 days).", case=True, source=RET,
  why=["Keeps 90 days, serves the last 7 from hot cache.", "Swapped: data would be deleted after 7 days.", "Retention is a separate policy; the cache does not control deletion.", "Without a caching policy the hot window is not limited to 7 days; the sum of days is meaningless."]),
Q('mon', 's', "How should you notify dispatchers about engine temperature?",
  ["An Activator rule on the readings stream for temperature > 110", "An alert in the Monitoring hub on the eventstream", "A daily pipeline that queries the eventhouse and runs a Fail activity", "A Capacity Metrics app view filtered to the eventhouse item"],
  "A", "Activator evaluates conditions on streaming data and sends email or Teams notifications per object (truck).", case=True, source=ACTIVATOR,
  why=["Activator watches event values per truck and notifies in near real time.", "The Monitoring hub tracks item runs, not data values.", "A daily query is far too late and a Fail activity is not a notification.", "The Metrics app shows capacity consumption, not engine readings."]),
Q('batch', 's', "How should you load the shipments data?",
  ["A pipeline Copy activity that uses the on-premises data gateway, scheduled nightly", "A OneLake shortcut that points to the SQL Server database", "A notebook that connects to SQL Server over JDBC from Fabric Spark", "An eventstream with a SQL Server source writing to the lakehouse"],
  "A", "Pipelines reach on-premises sources through the on-premises data gateway; a nightly schedule gives the full snapshot.", case=True, source=GW,
  why=["Gateway-backed Copy activity reaches on-premises SQL Server on a schedule.", "Shortcuts target storage (OneLake, ADLS, S3, GCS…), not SQL Server databases.", "Fabric Spark cannot reach a private on-premises server without the gateway.", "A streaming source does not match a nightly full snapshot."]),
Q('sec', 's', "How should you meet the phone number requirement?",
  ["Add a dynamic data masking rule to Drivers.PhoneNumber", "Grant SELECT on every Drivers column except PhoneNumber", "Create a row-level security policy on the Drivers table", "Apply a Highly Confidential sensitivity label to WH_Gold"],
  "A", "Dynamic data masking returns obfuscated values to users without UNMASK, while still letting them query the column.", case=True, source=DDM,
  why=["Analysts can query the column but see a masked value.", "Column-level security blocks the column entirely; the requirement asks for obfuscated values.", "RLS filters rows, not column values.", "Labels classify and protect content; they don't mask values in queries."]),
Q('alm', 's', "How should you meet the notebook deployment requirement?",
  ["Default lakehouse deployment rules for the notebooks in Test and Prod", "A separate Git branch per stage, each with its own notebook copy", "A Set variable activity that switches the lakehouse at run time", "Recreate the notebooks in each stage after every deployment run"],
  "A", "Deployment rules for notebooks can rebind the default lakehouse per stage, so deployed notebooks use that stage's LH_Silver.", case=True, source=RULES,
  why=["A notebook rule swaps the default lakehouse on deployment.", "Branches per stage don't rebind lakehouses and add merge overhead.", "Set variable changes pipeline variables, not a notebook's attached lakehouse.", "Manual recreation is exactly what the requirement forbids."]),

# ---------------- domain 1: implement and manage
Q('ws', 's', "All notebooks in a workspace must use the same custom Python library and the same Spark properties without each author installing them. What should you do?",
  ["An environment with both, set as the workspace default", "A %pip install line in the first cell of each notebook", "The library wheel uploaded to the lakehouse Files folder", "A custom Spark pool with more and larger nodes"],
  "A", "An environment bundles libraries and Spark properties; set as the workspace default it applies to every notebook and Spark job.", source=ENV,
  why=["One environment, applied workspace-wide.", "Inline installs are per session and rely on every author remembering.", "Files in the lakehouse are not installed libraries.", "Pool size has nothing to do with libraries or properties."]),
Q('ws', 's', "A data engineer runs several notebooks one after another and wants them to share one Spark session to avoid start-up time and save capacity. What should you enable?",
  ["High concurrency mode for notebooks", "Autoscale on the starter pool", "Dynamic allocation of executors", "A separate custom pool per notebook"],
  "A", "High concurrency mode lets multiple notebooks share a single Spark session, so later notebooks start immediately.", source=HC,
  why=["Notebooks share one session; no new start-up.", "Autoscale changes node count, not session sharing.", "Dynamic allocation scales executors inside a session.", "Separate pools mean separate sessions and more start-ups."]),
Q('ws', 's', "Your organization wants to group the finance workspaces under one governance boundary and let a finance admin manage some settings for them. What should you use?",
  ["A Fabric domain with the finance workspaces assigned to it", "A deployment pipeline that contains the finance workspaces", "A workspace identity for each finance workspace", "A Git repository shared by the finance workspaces"],
  "A", "Domains group workspaces by business area and let domain admins manage delegated settings.", source=DOMAINS,
  why=["Domains are the governance grouping with delegated admins.", "Pipelines promote content between stages; they don't govern.", "Workspace identity is for authentication to sources.", "Git is source control, not governance."]),
Q('alm', 's', "A colleague committed changes to the branch your workspace is connected to. The source control pane shows updates are available. What should you do to bring them into your workspace?",
  ["Select Update in the source control pane", "Select Commit in the source control pane", "Disconnect and reconnect the workspace to Git", "Deploy the workspace with a deployment pipeline"],
  "A", "Update pulls the branch's latest commits into the workspace; Commit goes the other way.", source=GITFLOW,
  why=["Update syncs branch → workspace.", "Commit syncs workspace → branch.", "Reconnecting is unnecessary and can force conflict handling.", "Deployment pipelines don't read from Git branches."]),
Q('alm', 'yn', "For each statement about Fabric Git integration, select Yes if it is true.",
  ["A workspace is connected to one branch at a time.", "Commit saves workspace item changes to the connected branch.", "Rows stored in lakehouse tables are committed to the repository."],
  "YYN", "Git integration stores item definitions (metadata and code), not data; one workspace maps to one branch.", source=GIT,
  why=["Yes: one workspace, one branch (you can switch).", "Yes: commit pushes item definitions.", "No: only definitions are versioned, never table data."]),
Q('alm', 's', "You changed two of the twenty items in the Test stage. You need to move only those two items to Prod. What should you do?",
  ["Compare the stages and select only the changed items before deploying", "Deploy all items; unchanged items are skipped automatically", "Export the two items as .pbix files and import them", "Create a new pipeline that contains only the two items"],
  "A", "Deployment pipelines support selective deployment: pick the items to deploy after comparing stages.", source=DEPLOY,
  why=["Selective deployment moves just what you pick.", "Deploy all overwrites every item in Prod.", "Export/import bypasses the pipeline and doesn't apply to most Fabric items.", "A new pipeline is unnecessary overhead."]),
Q('alm', 's', "A pipeline must use a different storage account and folder in each stage. You want values defined once per stage and picked up automatically after deployment, without editing the pipeline. What should you use?",
  ["A variable library with one value set per stage", "Pipeline parameters with default values", "A Set variable activity at the start of the pipeline", "A separate copy of the pipeline per stage"],
  "A", "Variable libraries hold named values with value sets per stage; items reference them and pick the active set.", source=VARLIB,
  why=["Values per stage, resolved automatically.", "Defaults are the same in every stage unless edited.", "Set variable hard-codes values in the pipeline itself.", "Copies drift apart and defeat promotion."]),
Q('sec', 's', "A user must create and edit items in a workspace but must not share items or add people to the workspace. Which role should you assign?",
  ["Contributor", "Member", "Admin", "Viewer"],
  "A", "Contributors create and edit content; sharing and adding members starts at Member.", source=ROLES,
  why=["Edit content, no permission management.", "Members can share and add Contributors/Viewers.", "Admins control everything including access.", "Viewers can't create or edit items."]),
Q('sec', 's', "HR_Readers must query dbo.Employees in a warehouse but must never be able to select the Salary column. What should you do?",
  ["GRANT SELECT on every column except Salary", "A default() masking function on Salary", "A security policy with a filter predicate", "Share the warehouse with Read all data permission"],
  "A", "Column-level security grants SELECT on specific columns; querying Salary then fails for that group.", source=CLS,
  why=["Column grants block Salary entirely.", "Masking still lets them select the column (obfuscated).", "Filter predicates restrict rows, not columns.", "Read all data grants every table and column."]),
Q('sec', 's', "A sales semantic model passed the BI team's quality review. It must be shown to meet the organization's quality standards and to be ready for use across the organization, and only people approved by the Fabric admin may apply that mark. Which endorsement should you apply?",
  ["Certified", "Promoted", "Featured", "Master data"],
  "A", "Certified means an authorized reviewer found the item meets the organization's quality standards and is ready for use; only users the admin specifies can certify. Master data is also admin-restricted, but it marks a core source of business data, not a passed quality review. Anyone with write access can Promote.", source=ENDORSE,
  why=["Certified needs admin-authorized certifiers and signals a passed quality review.", "Promoted can be applied by item contributors.", "Featured is a home-page placement, not endorsement.", "Master data marks a core source of business data such as customer lists or product codes, not a passed quality review."]),
Q('sec', 's', "An analyst must read a lakehouse's tables through the SQL analytics endpoint only. She must not read the underlying files with Spark. How should you share the lakehouse?",
  ["Read all with SQL analytics endpoint only", "The Contributor role on the workspace", "Read all with Apache Spark only", "Read only, with no additional permission boxes ticked"],
  "A", "Read all with SQL analytics endpoint grants SQL access to all tables; Read all with Apache Spark grants OneLake/Spark file access, which she must not have.", source=SHARE,
  why=["SQL access without file-level access.", "Contributor gives far more, including Spark.", "That is exactly the Spark/OneLake access she must not have.", "Read alone connects but grants no table data."]),
Q('orch', 's', "A ForEach copies 40 tables from a source that can't handle concurrent queries. What should you change?",
  ["Select Sequential on the ForEach activity", "Set the batch count to 40", "Wrap the Copy activity in an Until loop", "Add a Wait activity before the ForEach"],
  "A", "Sequential runs one iteration at a time; otherwise ForEach runs iterations in parallel up to the batch count.", source=FOREACH,
  why=["One table at a time.", "A higher batch count increases parallelism.", "Until repeats until a condition; it doesn't serialize ForEach.", "Waiting before the loop doesn't change concurrency inside it."]),
Q('orch', 's', "A Teams notification activity must run only when the preceding Copy activity fails. Which dependency condition should you use?",
  ["Upon failure", "Upon completion", "Upon skip", "Upon success"],
  "A", "Upon failure runs the next activity only if the previous one failed.", source=ACTS,
  why=["Runs only on failure.", "Runs on success or failure.", "Runs only when the previous activity didn't run.", "Runs only on success."]),
Q('orch', 's', "You need to run six notebooks in one Spark session where some depend on others, defined as a dependency graph from a driver notebook. What should you use?",
  ["notebookutils.notebook.runMultiple with a DAG definition", "notebookutils.notebook.run called six times in a loop", "Six Notebook activities in a pipeline ForEach", "notebookutils.fs.cp to copy outputs between notebooks"],
  "A", "runMultiple accepts a DAG (activities with dependencies) and runs them in the current session, in parallel where possible.", source=NBU,
  why=["Dependencies + shared session in one call.", "run in a loop is sequential and has no dependency model.", "ForEach in a pipeline can't express dependencies between iterations.", "fs.cp copies files; it doesn't orchestrate."]),
Q('orch', 'dd', "A Copy activity's sink file name must look like `sales_20261210.parquet` for the run date. Complete the expression.\n```\n@{{1}}('sales_', {{2}}(utcNow(), 'yyyyMMdd'), '.parquet')\n```",
  [["concat", "join", "union", "coalesce"], ["formatDateTime", "addDays", "startOfDay", "ticks"]],
  "AA", "concat joins strings; formatDateTime formats utcNow() as yyyyMMdd.", source=EXPR),

# ---------------- domain 2: ingest and transform
Q('load', 's', "A sales row arrives for customer C-981 before the customer exists in DimCustomer. The fact must still load and later point to the right customer. What should you do?",
  ["Insert an inferred member row now and complete it later", "Drop the sales row and reload it in next week's run", "Load the fact row with a permanent NULL CustomerKey", "Map it to the Unknown member and never revisit the row"],
  "A", "An inferred (placeholder) member keeps referential integrity now and is completed when the real record arrives.", source=STAR,
  why=["Keeps the key and fixes the attributes later.", "Dropping loses data and delays reporting.", "NULL keys break joins and relationships.", "The Unknown member loses which customer it was."]),
Q('load', 's', "You implement watermark-based incremental loading from a source table. Which column is the best watermark?",
  ["LastModifiedUtc, set on every insert and update", "CreatedDate, set only when the row is inserted", "CustomerName, which is unique per row", "A random GUID primary key"],
  "A", "The watermark must increase whenever a row changes; LastModified captures inserts and updates.", source=INCR,
  why=["Moves forward on every change.", "Misses updates to existing rows.", "Names aren't ordered by change time.", "GUIDs have no order."]),
Q('load', 'order', "You load a daily file into a warehouse star schema. Put the steps in order.",
  ["Load the file into a staging table with COPY INTO", "Check staging row counts and reject bad rows", "Insert new and changed dimension rows", "Insert fact rows, looking up surrogate keys from the dimensions", "Truncate the staging table"],
  None, "Stage, validate, then dimensions before facts (facts need the surrogate keys), and clean staging last.", source=COPYINTO),
Q('load', 'm2', "A Spark job merges a daily file into a Delta table. Rerunning it for the same file must not create duplicates. Which two actions should you take? Each correct answer is part of the solution.",
  ["Deduplicate the source on the business key before merging", "MERGE on the business key with whenMatchedUpdate and whenNotMatchedInsert", "Write the file with mode('append')", "Increase spark.sql.shuffle.partitions to 2000", "Disable the Delta transaction log"],
  "AB", "MERGE on the key makes reruns update instead of insert; deduplicating the source avoids multiple matches for one target row.", source=MERGE,
  why=["Multiple source rows per key make MERGE fail or duplicate.", "Upsert by key is idempotent.", "Append adds the same rows again on every rerun.", "Partition count affects performance only.", "The log can't be disabled and is what makes Delta reliable."]),
Q('batch', 's', "Parquet files in an ADLS Gen2 container must be queryable from Spark and the SQL analytics endpoint without copying them into OneLake. What should you create?",
  ["A OneLake shortcut in the lakehouse", "A Copy job that copies the files nightly", "A mirrored database for the storage account", "A Dataflow Gen2 with a lakehouse destination"],
  "A", "Shortcuts reference external storage in place; Delta folders under Tables appear as tables.", source=SHORTCUT,
  why=["No copy; data stays in ADLS.", "Copying is what must be avoided.", "Mirroring replicates databases, not storage folders.", "Dataflows copy data into the destination."]),
Q('batch', 's', "An Azure SQL Database must be replicated into Fabric continuously with no pipelines to build or schedule. What should you use?",
  ["Database mirroring", "A pipeline with a Copy activity every five minutes", "A OneLake shortcut to the database", "A Spark structured streaming job"],
  "A", "Mirroring keeps a near real-time Delta replica in OneLake without pipelines.", source=MIRROR,
  why=["Continuous, managed, no pipeline.", "Scheduled copies are pipelines to build and run.", "Shortcuts don't point at SQL databases.", "Spark streaming has no built-in Azure SQL change feed source here."]),
Q('batch', 's', "You must load 2 TB of Parquet files from ADLS Gen2 into a lakehouse table once, quickly and with no code. What should you use?",
  ["A pipeline Copy activity", "A Dataflow Gen2 with Power Query steps", "A notebook with a pandas read loop", "An eventstream with a custom endpoint"],
  "A", "The Copy activity is built for high-throughput bulk movement without code.", source=COPYACT,
  why=["Bulk, scalable, no code.", "Dataflows suit transformation-heavy, smaller loads.", "pandas runs on one node and is code.", "Eventstreams are for event streams, not bulk files."]),
Q('batch', 's', "A workload needs multi-table transactions and full T-SQL DML (INSERT, UPDATE, DELETE) on relational data. Which store should you choose?",
  ["Warehouse", "Lakehouse SQL analytics endpoint", "Eventhouse", "Semantic model"],
  "A", "The warehouse supports T-SQL DML and multi-table transactions; the lakehouse SQL endpoint is read-only.", source=STORE,
  why=["Full DML with transactions.", "The SQL endpoint is read-only.", "Eventhouses use KQL and are optimized for append-heavy telemetry.", "Semantic models serve reports, not DML."]),
Q('xf', 's', "In a PySpark DataFrame, NULL quantities must become 0 and NULL regions must become 'Unknown'. Which call does this?",
  ["df.fillna({'qty': 0, 'region': 'Unknown'})", "df.dropna(subset=['qty', 'region'])", "df.na.replace(0, 'Unknown')", "df.filter('qty IS NOT NULL')"],
  "A", "fillna with a dict sets a replacement value per column.", source=PYNA,
  why=["Per-column replacements.", "dropna removes rows instead of filling.", "replace swaps values, not NULLs, and mixes types here.", "filter removes rows with NULL qty."]),
Q('xf', 'dd', "Keep the latest row per OrderId in a warehouse staging table. Complete the T-SQL.\n```sql\nWITH r AS (\n  SELECT *, {{1}}() OVER ({{2}} OrderId ORDER BY UpdatedAt DESC) AS rn\n  FROM stg.Orders)\nSELECT * FROM r WHERE rn = 1;\n```",
  [["ROW_NUMBER", "RANK", "NTILE", "COUNT"], ["PARTITION BY", "GROUP BY", "ORDER BY", "CLUSTER BY"]],
  "AA", "ROW_NUMBER gives a unique sequence per partition; RANK could return ties with rn = 1.", source=ROWNUM),
Q('xf', 's', "In KQL, you need the number of events in each 5-minute interval. Which query should you use?",
  ["Events | summarize count() by bin(Timestamp, 5m)", "Events | summarize count() by Timestamp", "Events | take 5 | count", "Events | where Timestamp > ago(5m) | count"],
  "A", "bin() rounds timestamps down to 5-minute buckets so summarize counts per interval.", source=BIN,
  why=["Buckets of 5 minutes.", "Groups by exact timestamp, not intervals.", "take returns 5 arbitrary rows.", "Counts only the last 5 minutes, once."]),
Q('xf', 's', "A DataFrame column `items` holds an array per order. You need one row per item. Which function should you use?",
  ["explode", "collect_list", "flatten", "array_contains"],
  "A", "explode turns each array element into its own row.", source=EXPLODE,
  why=["One row per element.", "collect_list does the reverse: rows to an array.", "flatten merges nested arrays but keeps one row.", "array_contains returns a boolean."]),
Q('stream', 's', "An eventstream must send error events to one eventhouse table and all other events to a lakehouse. What should you do?",
  ["Add two Filter operators on separate branches, each leading to its destination", "Create two eventstreams that read the same source independently", "Send everything to the lakehouse and delete errors with a notebook", "Use a derived stream as the only destination"],
  "A", "Eventstreams route content by branching the stream through operators such as Filter to different destinations.", source=ESROUTE,
  why=["Content-based routing inside one eventstream.", "Duplicates ingestion and cost for no benefit.", "After-the-fact cleanup isn't routing.", "A derived stream alone doesn't split by content."]),
Q('stream', 's', "A structured streaming job runs on a schedule. Each run must process all data that arrived since the last run, then stop. Which trigger should you use?",
  ["trigger(availableNow=True)", "trigger(processingTime='1 minute')", "trigger(continuous='1 second')", "No trigger, with awaitTermination()"],
  "A", "availableNow processes everything available (in batches) and then stops, which suits scheduled incremental runs.", source=SS,
  why=["Process the backlog, then stop.", "Runs forever, every minute.", "Continuous mode runs forever with low latency.", "The default runs continuous micro-batches until stopped."]),
Q('stream', 's', "Other teams must be able to discover and consume your eventstream's cleaned events in the Real-Time hub. What should you add?",
  ["A derived stream after the transformation operators", "A custom endpoint source", "A lakehouse destination", "A second eventstream with the same source"],
  "A", "A derived stream publishes the transformed stream so others can find and use it in the Real-Time hub.", source=ES,
  why=["Publishes the processed stream.", "A custom endpoint is an input/output for apps, not a shared stream.", "A lakehouse stores data at rest.", "Re-reading the source repeats the work."]),
Q('stream', 's', "Raw JSON events land in RawEvents in an eventhouse. A typed table must be populated automatically on every ingestion. What should you create?",
  ["An update policy on the typed table", "A materialized view over RawEvents", "A retention policy on RawEvents", "A pipeline that runs a KQL query every hour"],
  "A", "Update policies run a function on newly ingested data in the source table and write the results to the target table.", source=UPDPOL,
  why=["Transform on ingestion.", "Materialized views aggregate; they don't populate a typed table.", "Retention controls deletion only.", "Hourly batches are neither automatic per ingestion nor immediate."]),

# ---------------- domain 3: monitor and optimize
Q('mon', 's', "You need to see which notebook and pipeline runs failed in the last 24 hours across the workspaces you can access. What should you use?",
  ["The Monitoring hub", "The Capacity Metrics app", "The lakehouse table history", "Workspace settings > Spark settings"],
  "A", "The Monitoring hub lists item runs with status, duration and time filters.", source=HUB,
  why=["Central list of runs with filters.", "The Metrics app shows capacity usage, not run outcomes.", "Table history lists Delta versions.", "Spark settings configure pools."]),
Q('mon', 's', "A capacity has been overloaded long enough that background jobs, such as scheduled pipelines, are now rejected. Which throttling stage is this?",
  ["Background rejection, after 24 hours of future capacity is consumed", "Interactive delay, after 10 minutes of future capacity is consumed", "Interactive rejection, after 60 minutes of future capacity is consumed", "Overage protection, before any smoothing applies"],
  "A", "Stages: interactive delay (10 min), interactive rejection (60 min), background rejection (24 h).", source=THROTTLE,
  why=["The last stage rejects background work.", "Only slows interactive requests.", "Rejects interactive requests, not background.", "Not a Fabric throttling stage."]),
Q('mon', 's', "When a nightly pipeline fails, the data team must get an email with the error message. What should you do?",
  ["An Outlook activity on the failure path, sending the error output", "A Fail activity at the end of the pipeline, with a message", "Diagnostic logs enabled for the whole workspace", "A second schedule that reruns the pipeline each night"],
  "A", "Outlook (or Teams) activities can send messages on an Upon failure path, including @activity(...).error.message.", source=ACTS,
  why=["Sends the email with the error detail.", "Fail marks the run failed; it notifies no one.", "Logs record events but don't email the team.", "Rerunning doesn't notify anyone."]),
Q('mon', 's', "You need the slowest warehouse queries of the last week without setting anything up first. What should you query?",
  ["queryinsights.long_running_queries", "sys.dm_exec_requests", "INFORMATION_SCHEMA.TABLES", "The Monitoring hub's notebook runs"],
  "A", "Query insights views are built in and keep query history, including aggregated long-running queries.", source=QI,
  why=["Built-in history of long-running queries.", "Shows only currently running requests.", "Lists tables, not queries.", "Notebook runs aren't warehouse queries."]),
Q('err', 's', "A notebook fails with an out-of-memory error on the driver at `rows = df.collect()` for a 200-million-row DataFrame. What should you do?",
  ["Write the DataFrame to a table instead of collecting it", "Increase spark.sql.shuffle.partitions to 2000", "Cache the DataFrame before calling collect()", "Repartition the DataFrame to a single partition"],
  "A", "collect() brings every row to the driver; keep large results distributed and write them out.", source=SPARKCOLLECT,
  why=["Avoids pulling data onto the driver.", "Shuffle partitions don't change driver memory.", "Caching doesn't shrink what collect returns.", "One partition makes the problem worse."]),
Q('err', 's', "A Lookup activity's query matches 20,000 rows, but the downstream ForEach only ever processes 5,000 of them. Every row must be processed. What should you do?",
  ["Process the rows in batches of at most 5,000", "Enable First row only on the Lookup activity", "Increase the Lookup activity timeout", "Replace ForEach with an If Condition"],
  "A", "Lookup returns at most the first 5,000 rows (and fails above 4 MB of output); larger sets must be split into batches.", source=LOOKUP,
  why=["Each batch stays under the 5,000-row limit.", "First row only returns one row.", "Timeout doesn't change the row limit.", "If Condition doesn't iterate."]),
Q('err', 's', "Two scheduled Spark jobs write to the same Delta table at the same time and one fails with ConcurrentAppendException. Each job processes a different region. What should you do?",
  ["Partition by region and scope each job's write to its region", "Run both jobs on a larger pool with more executors", "Disable optimistic concurrency control on the table", "Rewrite both jobs to write the table with pandas"],
  "A", "Delta's optimistic concurrency conflicts when writers may touch the same files; disjoint partitions and explicit predicates avoid the conflict.", source=CONC,
  why=["Writes touch disjoint partitions.", "More executors don't change conflicts.", "Concurrency control can't be turned off.", "pandas can't write Delta transactions safely at scale."]),
Q('err', 's', "After running VACUUM with the default retention, a query using VERSION AS OF 40 fails. Version 40 is ten days old. Why?",
  ["VACUUM deleted the files version 40 needed", "VERSION AS OF only works on warehouse tables", "The transaction log was truncated by OPTIMIZE", "Time travel requires Z-ORDER on the table"],
  "A", "VACUUM removes unreferenced files older than the retention (7 days by default), so older versions can't be read.", source=VACUUM,
  why=["Files for old versions are gone.", "Delta time travel works on lakehouse tables.", "OPTIMIZE rewrites files; VACUUM deletes them.", "Z-ORDER is unrelated to time travel."]),
Q('opt', 's', "Which feature applies special sorting and compression when writing Parquet, improving reads by the SQL analytics endpoint and Power BI Direct Lake?",
  ["V-Order", "Z-ORDER", "Auto-compaction", "Low shuffle merge"],
  "A", "V-Order is a write-time Parquet optimization that speeds up reads by Fabric engines.", source=VORDER,
  why=["Write-time optimization for Fabric readers.", "Z-ORDER co-locates values for data skipping.", "Auto-compaction combines small files.", "Low shuffle merge speeds MERGE operations."]),
Q('opt', 's', "A lakehouse table has thousands of small files and queries have slowed down. What should you run?",
  ["OPTIMIZE on the table", "VACUUM with RETAIN 0 HOURS", "ANALYZE TABLE on the table", "REFRESH TABLE on the table"],
  "A", "OPTIMIZE compacts small files into larger ones (bin-packing).", source=MAINT,
  why=["Compacts the files.", "VACUUM deletes old files and zero retention is unsafe.", "Statistics don't reduce the file count.", "REFRESH only invalidates cached metadata."]),
Q('opt', 's', "Most queries filter a large Delta table on DeviceId, a high-cardinality column. Partitioning by it would create too many folders. What should you do?",
  ["Run OPTIMIZE with ZORDER BY (DeviceId)", "Partition the table by DeviceId", "Increase the number of output files", "Convert the table to CSV"],
  "A", "Z-ordering clusters similar values in the same files so min/max statistics let readers skip files.", source=MAINT,
  why=["Clusters by DeviceId for skipping.", "High-cardinality partitions create tiny files.", "More files make reads slower.", "CSV has no statistics or skipping."]),
Q('opt', 's', "After a large load, warehouse queries that join a fact to a dimension choose poor plans. What should you do?",
  ["Update statistics on the join columns", "Add a clustered columnstore index", "Recreate the warehouse from a backup", "Disable automatic statistics creation"],
  "A", "The optimizer uses statistics for cardinality estimates; stale statistics after big loads lead to bad plans.", source=STATS,
  why=["Fresh statistics, better estimates.", "Fabric warehouse manages storage format itself.", "Rebuilding is unnecessary.", "Turning statistics off makes plans worse."]),
Q('opt', 'yn', "For each statement about partitioning a Delta table, select Yes if it is true.",
  ["Partitioning by a low-cardinality column that queries filter on lets readers skip whole partitions.", "Partitioning by a high-cardinality column such as CustomerId is recommended for large tables.", "Partitions that each hold very little data cause a small-files problem."],
  "YNY", "Partition only on low-cardinality filter columns with enough data per partition.", source=PART,
  why=["Yes: partition pruning.", "No: it creates a huge number of tiny partitions.", "Yes: too little data per partition means many small files."]),
]
