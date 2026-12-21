from common import Q

# Exam-level fallback source: these questions were written from the official skills outline and the
# Microsoft Fabric documentation. New questions must pass source="<specific docs URL>" to Q().
VERIFIED = "2026-12"
SOURCE = "https://learn.microsoft.com/credentials/certifications/resources/study-guides/dp-700"

TITLE = "Practice Exam 2"
CASE_NAME = "Fabrikam Logistics"
CASE = """
**Overview.** Fabrikam Logistics operates 6,000 trucks. It uses a Fabric F128 capacity.

**Existing environment.**
- Each truck sends a GPS/telemetry event every 5 seconds to an Azure Event Hub. Devices retry on network loss, so the same event (same EventId) can be sent more than once.
- Shipment and customer master data lives in Snowflake.
- Engineers store Fabric item definitions in GitHub.

**Requirements.**
- Telemetry must be ingested with no code and stored where operators can run ad-hoc queries over billions of rows in seconds.
- Fleet managers must receive a Teams message when a truck reports speed = 0 for more than 30 minutes while on a route.
- Reporting must count each EventId only once.
- Shipment data from Snowflake must be available in OneLake with minimal ETL development and near-real-time latency.
- The operations team must be able to create and edit items in the Ops workspace but must not be able to add people or change permissions.
- Each engineer must develop features in isolation from the shared Dev workspace before merging.
"""

QS = [
Q('stream','s', "Which should you use to ingest the telemetry?",
  ["A Spark structured streaming notebook writing to a lakehouse","An eventstream from Event Hubs into an eventhouse","A pipeline Copy activity on a 1-minute schedule","Dataflow Gen2"],
  "B", "Eventstream is the no-code streaming ingestion option; eventhouse supports fast ad-hoc KQL over very large telemetry.", case=True),
Q('mon','s', "Which should you use to meet the fleet manager alert requirement?",
  ["A Power BI subscription","An Activator rule on the stream that triggers when speed = 0 persists for 30 minutes and sends a Teams message","A pipeline with a Wait activity","A KQL function"],
  "B", "Activator monitors events/conditions (including duration conditions) and triggers actions like Teams/email.", case=True),
Q('xf','s', "You need to meet the reporting requirement for duplicate events in the eventhouse with minimal query-time cost. What should you create?",
  ["A materialized view: Telemetry | summarize arg_max(IngestTime, *) by EventId","A retention policy of 1 day","An update policy that drops the EventId column","A stored function that uses distinct * at query time"],
  "A", "A deduplication materialized view (arg_max/take_any by key) maintains a deduped result incrementally, cheaper than deduping at every query.", case=True),
Q('batch','s', "How should you bring the Snowflake shipment data into Fabric?",
  ["Mirroring for Snowflake","A Dataflow Gen2 full refresh every hour","A OneLake shortcut to Snowflake","Export CSV from Snowflake to ADLS and use COPY INTO"],
  "A", "Mirroring continuously replicates Snowflake tables into OneLake as Delta with minimal development.", case=True),
Q('sec','s', "Which workspace role should you assign to the operations team?",
  ["Viewer","Contributor","Member","Admin"],
  "B", "Contributors can create, edit and delete items but cannot add users or manage permissions. Members can share and add users.", case=True),
Q('alm','s', "Which Git feature should engineers use to meet the isolation requirement?",
  ["Commit directly to main from the Dev workspace","Branch out to a new workspace","Deployment pipeline backward deployment","Export items as .pbip files and email them"],
  "B", "'Branch out' creates a feature branch and a new (private) workspace synced to it, which is later merged via pull request.", case=True),

# ---- D1
Q('sec','yn', "For each statement about Fabric workspace roles, select Yes if true.",
  ["A Member can add users with the Contributor role.","A Contributor can share an item with a user outside the workspace.","Only an Admin can delete the workspace."],
  "YNY", "Members can add Members/Contributors/Viewers and share. Contributors can't reshare/manage access. Deleting the workspace is Admin-only."),
Q('ws','s', "A lakehouse has shortcuts to Amazon S3. Repeated reads incur egress costs. You need to reduce the costs with minimal changes. What should you enable?",
  ["Shortcut caching in the workspace OneLake settings","V-Order","A managed private endpoint","Mirroring for S3"],
  "A", "OneLake shortcut caching stores remote files (S3, GCS, S3-compatible, on-prem) locally for a configurable retention, cutting egress."),
Q('ws','s', "Several analysts run notebooks interactively at the same time with the same libraries. You need to minimize session start time and compute by sharing Spark sessions across notebooks. What should you enable?",
  ["High concurrency mode for notebooks","Autoscale on the custom pool","Dynamic executor allocation","The native execution engine"],
  "A", "High concurrency mode lets multiple notebooks (same user, same environment) share one Spark session."),
Q('ws','s', "A workspace admin can't create a custom Spark pool in workspace settings; only the Starter pool is listed. What should you do?",
  ["Ask the capacity admin to enable 'Customized workspace pools' for the capacity","Upgrade the runtime to 1.3","Create an environment","Assign the workspace to a domain"],
  "A", "Creating custom pools requires the capacity-level setting allowing customized workspace pools."),
Q('alm','s', "A colleague merged a pull request into main. Your workspace is connected to main and the source control pane shows incoming changes. What should you do?",
  ["Commit","Update all","Disconnect and reconnect Git","Deploy from the deployment pipeline"],
  "B", "Update pulls the latest branch state into the workspace; Commit pushes workspace changes to Git."),
Q('alm','s', "You must deploy schema changes (tables, views, stored procedures) to a Fabric warehouse from Azure DevOps with source-controlled DDL. What should you use?",
  ["A SQL database project that builds a .dacpac, deployed with SqlPackage","A Dataflow Gen2","Deployment rules","A notebook running DDL from a CSV file"],
  "A", "Database projects (.sqlproj) build a dacpac that SqlPackage can publish to a warehouse, enabling CI/CD of schema."),
Q('sec','s', "HR users must read only the Files/hr folder of a lakehouse through Spark and OneLake, not the other folders. What should you configure?",
  ["Row-level security on the SQL analytics endpoint tables","A OneLake security role granting Read on Files/hr","Dynamic data masking","Workspace Viewer role"],
  "B", "OneLake security roles provide folder/file-level access control for lakehouse data."),
Q('sec','s', "In a warehouse, the role SalesReaders must read every table in the sales schema except sales.Commission. Which is the best approach?",
  ["GRANT SELECT ON SCHEMA::sales TO SalesReaders; DENY SELECT ON sales.Commission TO SalesReaders;","GRANT CONTROL ON DATABASE TO SalesReaders;","Create RLS on sales.Commission","Mask every column of sales.Commission"],
  "A", "Object-level security: grant at schema scope and deny the exception; DENY overrides GRANT."),
Q('sec','s', "You need to apply Microsoft Purview sensitivity labels to Fabric items. What is required?",
  ["Labels published in Microsoft Purview Information Protection and the Fabric tenant setting that allows users to apply sensitivity labels","A Fabric F64 or higher capacity only","A deployment pipeline","Endorsing each item as Certified"],
  "A", "Sensitivity labels come from Purview Information Protection and must be enabled in Fabric tenant settings."),
Q('orch','s', "A notebook must accept a run_date parameter from a pipeline. What should you do in the notebook?",
  ["Toggle 'parameter cell' on a cell that defines run_date with a default, then set a base parameter run_date in the Notebook activity","Read sys.argv[1]","Store run_date in an environment","Use %run with the parameter"],
  "A", "The parameter cell holds defaults; the pipeline's base parameters override them at run time."),
Q('orch','s', "A Lookup activity named GetTables returns many rows (First row only = false). How should you set the ForEach Items property?",
  ["@activity('GetTables').output.value","@activity('GetTables').output.firstRow","@activity('GetTables').output.count","@item().value"],
  "A", "With 'First row only' off, Lookup returns rows in output.value (an array)."),
Q('orch','s', "A parent pipeline must pass a region parameter to a child pipeline and wait for it to finish. What should you use?",
  ["An Invoke pipeline activity with 'Wait on completion' and a parameter value","A Set variable activity","A schedule trigger on the child","A Web activity"],
  "A", "Invoke pipeline (Execute pipeline) passes parameters to the child and can wait on completion."),
Q('orch','m2', "Which two scenarios favor a notebook over a pipeline Copy activity? Each correct answer is a complete solution.",
  ["Flattening deeply nested JSON with custom business logic in Python","Copying 50 tables as-is from on-premises SQL Server through a gateway","Applying an ML model to score records","Copying files between two ADLS containers with no transformation","Running a stored procedure in a warehouse"],
  "AC", "Notebooks suit code-heavy transformation and ML; pipelines suit no-code data movement and orchestration."),

# ---- D2
Q('batch','s', "You need to incrementally copy new and changed rows from an Azure SQL table into a lakehouse table every hour with the least development effort and no notebooks. What should you use?",
  ["A Copy job in incremental copy mode with a watermark column","A Spark notebook with JDBC","Dataflow Gen1","An eventstream"],
  "A", "Copy job natively supports incremental copy (watermark/CDC) with a simple wizard."),
Q('batch','yn', "You configure mirroring for an Azure SQL Database. For each statement, select Yes if true.",
  ["Mirrored data is stored in OneLake in Delta format.","Users can run INSERT statements against the mirrored database's SQL analytics endpoint.","The Azure SQL logical server needs a system-assigned managed identity enabled."],
  "YNY", "Mirrored data lands as Delta; the SQL analytics endpoint is read-only; Azure SQL mirroring requires SAMI on the server."),
Q('batch','s', "A partner application can't be mirrored with a built-in connector. It can write Parquet files with change markers. What should you use to replicate it into Fabric with minimal custom ETL?",
  ["Open mirroring, writing files to the mirrored database landing zone","A OneLake shortcut","An eventstream custom endpoint","Dataflow Gen2"],
  "A", "Open mirroring lets any app write change files to a landing zone that Fabric merges into Delta tables."),
Q('batch','s', "A Dataflow Gen2 loads a daily snapshot of a small reference table into a lakehouse table. Each run must leave only the latest snapshot. Which destination update method should you choose?",
  ["Append","Replace","Merge","Incremental refresh"],
  "B", "Replace overwrites the table each refresh; Append would accumulate snapshots."),
Q('load','s', "Source tables Product, Subcategory and Category are normalized. You're building a star schema. What should you do?",
  ["Keep three dimension tables linked in a snowflake","Denormalize them into one DimProduct with subcategory and category attributes","Put category attributes in the fact table","Create a bridge table"],
  "B", "Star schemas flatten hierarchies into a single dimension to simplify and speed up queries."),
Q('xf','s', "In a warehouse, you need to create a new table of daily sales totals from dbo.Sales in a single statement. What should you use?",
  ["CREATE TABLE dbo.DailySales AS SELECT CAST(OrderDate AS DATE) AS d, SUM(Amount) AS total FROM dbo.Sales GROUP BY CAST(OrderDate AS DATE);","SELECT ... INTO #temp","CREATE VIEW only","MERGE dbo.DailySales"],
  "A", "CTAS creates and populates a table in one statement."),
Q('xf','s', "Raw JSON events land in an eventhouse table RawEvents. You need parsed, typed rows to be written automatically to the table Events as data arrives. What should you configure?",
  ["An update policy on Events running a function over RawEvents","A materialized view over RawEvents that runs summarize count()","A caching policy","A continuous export"],
  "A", "Update policies transform data at ingestion time from a source table into a target table."),
Q('xf','s', "A DataFrame has a column items that is an array of structs. You need one row per item. Which function should you use?",
  ["explode('items')","flatten('items')","split('items')","collect_list('items')"],
  "A", "explode turns each array element into its own row."),
Q('stream','m2', "Which two are valid destinations for a Fabric eventstream? Each correct answer is a complete solution.",
  ["Eventhouse (KQL database)","Fabric Activator","Dataflow Gen2","Power BI paginated report","Spark job definition"],
  "AB", "Eventstream destinations include eventhouse, lakehouse, Activator, derived streams and custom endpoints."),
Q('stream','s', "You need to group clickstream events per user into windows that close after 10 minutes of inactivity. Which window type should you use?",
  ["Tumbling","Hopping","Session","Snapshot"],
  "C", "Session windows group events separated by gaps shorter than the timeout."),
Q('stream','s', "In Spark structured streaming you need 10-minute windows that start every 5 minutes. Which expression should you use?",
  ["window('ts', '10 minutes', '5 minutes')","window('ts', '5 minutes', '10 minutes')","session_window('ts', '10 minutes')","bin('ts', 10m)"],
  "A", "window(timeColumn, windowDuration, slideDuration) creates sliding windows."),
Q('stream','s', "A Spark structured streaming query writing to Delta was stopped. On restart it must resume from where it left off without reprocessing or losing data. What must be configured?",
  ["A checkpointLocation for the writeStream","outputMode('complete')","trigger(processingTime='0 seconds')","A larger cluster"],
  "A", "The checkpoint stores offsets and state, enabling exactly-once resume with Delta sinks."),
Q('stream','s', "Which streaming engine is the best fit for low-latency ad-hoc time-series analysis over logs with a query language optimized for that purpose?",
  ["Eventhouse with KQL","Warehouse with T-SQL","Lakehouse with Spark SQL","Dataflow Gen2"],
  "A", "KQL databases are designed for time-series/log analytics with very low query latency."),
Q('xf','s', "In PySpark you need total revenue and order count per country. Which code should you use?",
  ["df.groupBy('country').agg(F.sum('revenue').alias('rev'), F.count('*').alias('orders'))","df.select('country').sum('revenue')","df.groupBy('revenue').count()","df.agg('country')"],
  "A", "groupBy + agg with multiple aggregate expressions."),

# ---- D3
Q('mon','s', "You need to see the status and duration of all pipeline, notebook and dataflow runs across the workspaces you can access from one place. What should you use?",
  ["Monitoring hub","Capacity Metrics app","OneLake catalog","Admin monitoring workspace only"],
  "A", "Monitoring hub centralizes run history for Fabric items."),
Q('mon','s', "You need stage-level details (task durations, shuffle read/write, spills) for a completed notebook run. Where should you look?",
  ["The Spark UI / Spark history server for the application, opened from the monitoring hub","The Capacity Metrics app","Query insights","The lakehouse table properties"],
  "A", "Spark UI/history server shows jobs, stages and tasks with shuffle and spill metrics."),
Q('mon','s', "You need to query detailed logs of operations in your workspace (e.g., eventhouse queries, semantic model events) by using KQL and keep them for analysis. What should you enable?",
  ["Workspace monitoring","Git integration","Shortcut caching","Endorsement"],
  "A", "Workspace monitoring creates a monitoring eventhouse with logs queryable in KQL."),
Q('err','s', "A Copy activity from CSV to a warehouse fails because a few rows have values that can't be converted to INT. You must load valid rows and log bad ones. What should you configure?",
  ["Fault tolerance: skip incompatible rows and log them","Retry count = 5","A Wait activity","Change the sink to a lakehouse Files folder in CSV format"],
  "A", "Copy activity fault tolerance can skip incompatible rows and write them to a log location."),
Q('err','s', "A notebook fails with an out-of-memory error on the driver. The code runs df.collect() on a 300-million-row DataFrame before writing. What should you do?",
  ["Remove collect() and write the DataFrame directly with df.write","Increase spark.sql.shuffle.partitions","Enable V-Order","Use a Starter pool"],
  "A", "collect() pulls all data to the driver; keep processing distributed."),
Q('err','s', "An eventstream shows incoming events, but nothing arrives in the eventhouse destination. What should you check first?",
  ["The destination's runtime logs/data insights for ingestion or schema mapping errors","The capacity region","The Git connection","Workspace domain"],
  "A", "Eventstream exposes data insights and runtime logs per node to diagnose destination errors such as mapping/schema mismatches.", source="https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/monitor"),
Q('err','s', "An analyst runs UPDATE dbo.Orders SET Status='X' on a lakehouse SQL analytics endpoint and gets an error. Why?",
  ["The SQL analytics endpoint is read-only for Delta tables; use Spark or a warehouse for DML","UPDATE requires a clustered index","The table needs statistics","The analyst needs the Viewer role"],
  "A", "The lakehouse SQL endpoint supports reads (and views/functions/security), not DML on tables."),
Q('err','s', "Two concurrent warehouse transactions update rows in the same table; one fails with a snapshot isolation update conflict. What should you do?",
  ["Add retry logic or serialize the updates to the same table","Add a clustered index","Disable statistics","Switch to READ UNCOMMITTED"],
  "A", "Fabric warehouse uses snapshot isolation with table-level conflict detection for writes; retry or avoid concurrent writers on the same table."),
Q('opt','s', "Warehouse queries became slow after a large data load; the plans show poor cardinality estimates. What should you do?",
  ["Run UPDATE STATISTICS (or create statistics) on the affected columns","Run VACUUM","Enable V-Order","Add more nodes"],
  "A", "Stale statistics lead to bad estimates; refresh them after big loads."),
Q('opt','s', "You're designing warehouse tables. Which choice improves query performance?",
  ["Using the narrowest data types that fit (e.g., VARCHAR(50), INT) instead of VARCHAR(8000) and BIGINT everywhere","Storing all columns as VARCHAR(MAX)","Avoiding statistics","Using DECIMAL(38,18) for all numbers"],
  "A", "Smaller types reduce I/O and memory, improving performance.", source="https://learn.microsoft.com/en-us/fabric/data-warehouse/guidelines-warehouse-performance"),
Q('opt','s', "A team runs heavy Spark SQL and DataFrame workloads. You want faster execution without code changes. What should you enable in the environment?",
  ["The native execution engine","Dynamic data masking","Shortcut caching","High concurrency for pipelines"],
  "A", "The native execution engine (vectorized, C++) accelerates Spark SQL/DataFrame queries on Delta/Parquet without code changes."),
Q('opt','s', "Spark writes to a Delta table produce many small files on every run. You want larger files at write time with minimal changes. What should you enable?",
  ["Optimize write (spark.microsoft.delta.optimizeWrite.enabled)","VACUUM","Z-ORDER","Caching"],
  "A", "Optimize write coalesces data before writing to produce fewer, larger files."),
Q('opt','s', "In an eventhouse, most queries target the last 7 days but data is retained for 2 years. Queries over recent data are slower than expected. What should you check?",
  ["The table caching policy (hot cache period)","The update policy","The OneLake availability setting","The workspace role"],
  "A", "Data inside the hot cache period is on local SSD/memory; ensure the hot window covers the queried range."),
Q('opt','yn', "A 4-billion-row Delta table is queried mostly with WHERE event_date = ... and WHERE customer_id = .... For each statement, select Yes if true.",
  ["Partitioning the table by event_date enables partition pruning for date filters.","Partitioning by customer_id (2 million values) is a good choice.","Z-ORDER BY customer_id can improve data skipping for customer_id filters."],
  "YNY", "Partition on low-cardinality columns like date; high-cardinality partitioning creates too many small files. Z-order clusters data for skipping on high-cardinality columns."),
Q('sec','s', "A report author who is not a member of workspace W1 must create new Power BI reports on a semantic model in W1. Which permission should you grant on the semantic model?",
  ["Build","Write","Reshare only","ReadAll"],
  "A", "Build permission lets users create new content on top of a semantic model."),
Q('opt','m2', "Which two actions reduce the small-file problem in a Delta table? Each correct answer is a complete solution.",
  ["Run OPTIMIZE on the table","Enable optimize write for the writing jobs","Run VACUUM with the default retention","Partition by a high-cardinality column such as order_id","Run REFRESH TABLE"],
  "AB", "OPTIMIZE compacts existing files; optimize write prevents new small files. VACUUM only deletes unreferenced files; high-cardinality partitions create more small files."),
Q('err','s', "A ForEach Items property is set to @activity('GetList').output and the run fails: 'The function length expects its parameter to be an array or a string'. GetList is a Lookup with First row only = false. What should you change?",
  ["Set Items to @activity('GetList').output.value","Set First row only = true","Wrap the expression in string()","Set the ForEach to sequential"],
  "A", "Lookup returns an object; the row array is in output.value."),
]

# Interactive-format questions (ordering, dropdowns in code), each with its own source.
from formats import FOR_EXAM
QS += FOR_EXAM(2)

# Dropped to keep the exam at 50 questions after the format questions were added (overlapping topics).
DROP = [10, 19, 29]
