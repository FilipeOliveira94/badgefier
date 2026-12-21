from common import Q

# Exam-level fallback source: these questions were written from the official skills outline and the
# Microsoft Fabric documentation. New questions must pass source="<specific docs URL>" to Q().
VERIFIED = "2026-12"
SOURCE = "https://learn.microsoft.com/credentials/certifications/resources/study-guides/dp-700"

TITLE = "Practice Exam 1"
CASE_NAME = "Litware Retail"
CASE = """
**Overview.** Litware Retail runs 400 stores. It has one Fabric F64 capacity and three workspaces: LW-Dev, LW-Test and LW-Prod, linked by a deployment pipeline.

**Existing environment.**
- Sales transactions live in an Azure SQL Database (2 TB, OLTP). Every table has a primary key.
- Suppliers drop CSV product files into an Azure Data Lake Storage Gen2 account at irregular times. The storage account has its public network access restricted by a firewall.
- Store sensors (temperature, door open/close) send events to Azure Event Hubs, about 20,000 events per second.

**Planned architecture.**
- A Bronze lakehouse and a Silver lakehouse, maintained by data engineers who use PySpark.
- A Gold warehouse used by data analysts who only write T-SQL.

**Requirements.**
- Sales data must be available in Fabric with near-real-time latency and minimal development effort.
- Data duplication must be minimized when reading the supplier files.
- Supplier files must be processed as soon as they arrive.
- Analysts must only see Gold rows for the region they are assigned to. Analysts are workspace Viewers.
- The Customer.Email column must be obfuscated for analysts.
- Sensor data must be queryable with sub-second latency for the last 30 days and retained for one year.
- Notebooks deployed to LW-Test must automatically use the Bronze lakehouse in LW-Test.
"""

QS = [
Q('batch','s', "You need to bring the Azure SQL Database sales data into Fabric. The solution must meet the sales data requirement. What should you use?",
  ["A Copy job scheduled every 15 minutes","Database mirroring","A Dataflow Gen2 with incremental refresh","An eventstream with an Azure SQL Database CDC source writing to the Bronze lakehouse"],
  "B", "Mirroring replicates Azure SQL DB into OneLake as Delta in near real time with no pipelines to build; tables need primary keys, which they have.", case=True),
Q('batch','s', "You plan to create a OneLake shortcut to the supplier files. The storage account firewall blocks the connection. What should you configure so the shortcut works without opening the storage account to public networks?",
  ["An on-premises data gateway in the storage account VNet","A managed private endpoint for the workspace Spark settings","A workspace identity for the workspace and a resource instance rule on the storage account (trusted workspace access)","A SAS token with a longer expiry"],
  "C", "Trusted workspace access uses the workspace identity plus a resource instance rule so Fabric shortcuts, pipelines and COPY can reach firewall-enabled ADLS Gen2.", case=True),
Q('orch','s', "You need to meet the requirement for processing supplier files. What should you configure on the ingestion pipeline?",
  ["A schedule trigger that runs every minute","A storage event trigger on the BlobCreated event","An Until activity that polls the folder with Get Metadata","A tumbling window trigger"],
  "B", "Event-based triggers fire the pipeline when a file is created, satisfying 'as soon as they arrive' without polling.", case=True),
Q('sec','s', "You need to implement the regional restriction for analysts in the Gold warehouse. What should you create?",
  ["A dynamic data masking rule on the Region column","A OneLake data access role on the Tables folder","An inline table-valued function that compares Region to the user's mapping, plus a security policy with a FILTER predicate","A GRANT SELECT on a column list that excludes Region"],
  "C", "Warehouse RLS = predicate function + CREATE SECURITY POLICY ... ADD FILTER PREDICATE. Fabric supports filter (not block) predicates.", case=True),
Q('sec','yn', "To meet the email requirement, you add dynamic data masking with the email() function to Customer.Email in the Gold warehouse. The data engineers who load the table are workspace Contributors, and one analyst plans to look up customers with a WHERE filter on Email. For each statement, select Yes if true.",
  ["Analysts (workspace Viewers) see a value such as aXXX@XXXX.com.","A user in the workspace Contributor role sees the unmasked email.","Masking prevents an analyst from running WHERE Email = 'x@y.com' to infer values."],
  "YYN", "Viewers get masked output. Admin/Member/Contributor have elevated rights and see real data. DDM only obfuscates results; predicates still work, so inference attacks are possible.", case=True),
Q('batch','s', "Which store should you use for the sensor data?",
  ["The Bronze lakehouse with a Delta table partitioned by day","An eventhouse KQL database with a caching policy of 30 days and a retention policy of 365 days","The Gold warehouse with a clustered columnstore table","A mirrored database"],
  "B", "Eventhouse is built for high-rate telemetry; the hot cache gives low-latency queries over 30 days and retention keeps 1 year.", case=True),
Q('alm','s', "You need to meet the notebook requirement for LW-Test. What should you do?",
  ["Add a parameter cell with the lakehouse ID to each notebook","Set a default lakehouse deployment rule in the Test stage","Use autobinding by renaming the Test lakehouse","Attach the lakehouse in an environment and publish it"],
  "B", "Deployment rules are set on the target stage; notebooks support a default-lakehouse rule so they bind to the Test lakehouse after deployment.", case=True),

# ---- Domain 1 standalone
Q('ws','s', "Data engineers complain that notebook sessions take minutes to start. They use no custom libraries and default Spark settings. The workspace uses a custom pool with 3 medium nodes. What should you do to minimize session start time?",
  ["Increase the custom pool to 10 nodes","Switch the workspace default pool to the Starter pool","Enable high concurrency mode for pipelines","Enable the native execution engine"],
  "B", "Starter pools keep pre-warmed clusters, so sessions start in seconds; custom pools are provisioned on demand.", ),
Q('ws','s', "A workspace has managed private endpoints configured. Spark sessions now take several minutes to start. What is the most likely cause?",
  ["The capacity is throttled","Starter pools are not supported in workspaces with a managed virtual network, so sessions use on-demand clusters","V-Order is enabled","The default environment has too many libraries"],
  "B", "A managed VNet (needed for managed private endpoints) disables starter pools, so every session spins up a fresh cluster."),
Q('ws','s', "All notebooks in a workspace must use a custom .whl library and Spark property spark.sql.shuffle.partitions=64. You need the least administrative effort. What should you do?",
  ["Add %pip install to every notebook","Create an environment with the library and property, publish it, and set it as the workspace default environment","Upload the .whl to the lakehouse Files folder","Create a custom pool with the property"],
  "B", "Environments bundle libraries, Spark properties and runtime; setting one as workspace default applies it to all notebooks and Spark job definitions."),
Q('alm','yn', "Workspace LW-Dev is connected to the main branch of an Azure DevOps Git repository. A teammate plans to restore last week's Bronze table rows from the repository history, and a second team wants LW-Dev to follow a release branch alongside main. For each statement, select Yes if true.",
  ["Notebook code and metadata are committed to the repository.","Delta table data in a lakehouse is committed to the repository.","A workspace can be connected to only one branch at a time."],
  "YNY", "Git stores item definitions (notebook code, lakehouse metadata), never the data. A workspace syncs with one branch/folder at a time."),
Q('alm','m2', "LW-Dev, LW-Test and LW-Prod are linked by a deployment pipeline. Before each release, the release manager must review what differs between Test and Prod, and after deployment the Prod semantic model must read from the Prod data source instead of the Test one. Which two deployment pipeline capabilities meet these needs? Each correct answer is part of the solution.",
  ["Deployment rules that change a semantic model data source per stage","Copy of lakehouse table data from Dev to Test","Comparison of item differences between two stages","Resolution of merge conflicts between Git branches","Automatic creation of Azure DevOps release pipelines"],
  "AC", "Pipelines compare stages and apply deployment rules. They deploy metadata only, not data, and don't do Git merges."),
Q('sec','s', "A data scientist who is not a workspace member must read lakehouse Delta tables from her own notebooks. She must not be able to edit items. What should you do?",
  ["Add her to the workspace Viewer role","Share the lakehouse and select 'Read all Apache Spark data'","Share the lakehouse and select 'Read all SQL endpoint data'","Grant SELECT on the SQL analytics endpoint"],
  "B", "ReadAll ('Read all Apache Spark data') grants OneLake file access for Spark. ReadData only covers the SQL endpoint. Viewer alone doesn't give Spark/OneLake read."),
Q('sec','s', "In a warehouse, analysts must only see CustomerID, Name and City in dbo.Customer. Which statement should you run?",
  ["GRANT SELECT ON dbo.Customer(CustomerID, Name, City) TO [Analysts];","DENY SELECT ON dbo.Customer TO [Analysts];","ALTER TABLE dbo.Customer ALTER COLUMN Phone ADD MASKED WITH (FUNCTION='default()');","CREATE SECURITY POLICY ColPolicy ON dbo.Customer(CustomerID, Name, City);"],
  "A", "Column-level security is a GRANT with a column list."),
Q('sec','yn', "Litware wants analysts to find trusted Gold semantic models quickly. A report author who can edit one model wants to mark it Promoted, and a workspace Admin wants to mark another Certified, although nobody has configured certification in the tenant. For each statement, select Yes if true.",
  ["Any user with write permission on an item can mark it Promoted.","Any workspace Admin can mark an item Certified without tenant configuration.","Endorsed items get a badge that helps users find trusted content in the OneLake catalog."],
  "YNY", "Promotion needs only write access. Certification (and Master data) must be enabled by a Fabric admin and limited to authorized reviewers."),
Q('orch','s', "A pipeline Notebook activity named nbScore runs a notebook that ends with notebookutils.notebook.exit(str(row_count)). A later If Condition must test the value. Which expression returns it?",
  ["@activity('nbScore').output.firstRow.row_count","@activity('nbScore').output.result.exitValue","@pipeline().parameters.row_count","@variables('nbScore')"],
  "B", "The exit value of a notebook is exposed as output.result.exitValue."),
Q('orch','s', "You must run 6 notebooks from a driver notebook. Some depend on others and they should share one Spark session to minimize start-up cost. What should you use?",
  ["Six Notebook activities in a pipeline","notebookutils.notebook.runMultiple() with a DAG definition","%run for each notebook in sequence","A Spark job definition"],
  "B", "runMultiple executes notebooks in parallel within the same session and honors dependencies defined in the DAG."),
Q('orch','s', "You need to copy 300 tables from an on-premises SQL Server through a data gateway every night with no code. The list of tables is stored in a control table. What is the best approach?",
  ["A notebook that loops with JDBC","A pipeline with a Lookup on the control table and a ForEach that runs a parameterized Copy activity","A Dataflow Gen2 with 300 queries","A mirrored database"],
  "B", "Metadata-driven pipeline: Lookup -> ForEach -> Copy with dynamic table names. No code, gateway supported."),
Q('orch','s', "A Copy activity must write to a folder like raw/2026/12/13/ based on the run date. Which expression should you use for the folder path?",
  ["@concat('raw/', formatDateTime(utcNow(), 'yyyy/MM/dd'), '/')","@{'raw/' + utcNow('yyyy/MM/dd')}","concat('raw/', getdate())","@pipeline().TriggerTime('yyyy/MM/dd')"],
  "A", "Pipeline expressions use @ functions; formatDateTime(utcNow(), format) builds the date path."),
Q('ws','s', "Business users must be able to browse data items in the OneLake catalog grouped by business area (Sales, Finance, HR), and each area needs its own admins. What should you configure?",
  ["Workspace folders","Domains with domain admins, and assign workspaces to the domains","Sensitivity labels per area","Separate capacities per area"],
  "B", "Domains logically group workspaces by business area and support delegated domain admin settings."),

# ---- Domain 2 standalone
Q('load','s', "You implement a watermark-based incremental load from a SQL source table that has a LastModified column. What is the correct activity order in the pipeline?",
  ["Copy -> Lookup new watermark -> Lookup old watermark -> Stored procedure","Lookup old watermark -> Lookup new watermark -> Copy rows between the two -> Update watermark","Lookup new watermark -> Copy all rows -> Delete old rows","Stored procedure -> Copy -> Lookup old watermark"],
  "B", "Read last watermark, read current max, copy the delta range, then persist the new watermark."),
Q('xf','s', "You upsert a DataFrame df into the Delta table silver.customer on customer_id. Which code completes the merge?\n```\nfrom delta.tables import DeltaTable\nt = DeltaTable.forName(spark, 'silver.customer')\nt.alias('t').merge(df.alias('s'), 't.customer_id = s.customer_id')\\\n  ____\n```",
  [".whenMatchedDelete().execute()",".whenMatchedUpdateAll().whenNotMatchedInsertAll().execute()",".insertAll().updateAll()",".whenNotMatchedBySourceUpdateAll().execute()"],
  "B", "Upsert = update when matched, insert when not matched, then execute()."),
Q('load','m2', "You convert DimCustomer to a Type 2 slowly changing dimension. Which two columns should you add? Each correct answer is part of the solution.",
  ["A surrogate key","A foreign key to FactSales","Effective start and end date columns","A 'previous city' column","A hash of the whole fact row"],
  "AC", "SCD2 keeps history as new rows, so you need a surrogate key and validity dates (often with an IsCurrent flag). A 'previous value' column is Type 3."),
Q('load','s', "Sales facts sometimes arrive with a CustomerID that doesn't exist yet in DimCustomer. The customer details arrive hours later. You must not lose fact rows. What should you do?",
  ["Discard the fact rows and reload them tomorrow","Insert an inferred (placeholder) member in DimCustomer with the business key and update it when the details arrive","Assign the fact to surrogate key -1 permanently","Load the facts only after a full reload of the dimension"],
  "B", "Late-arriving dimension pattern: create an inferred member so facts get a valid surrogate key, then update it later."),
Q('xf','s', "A Bronze DataFrame has duplicate orders. You need to keep only the most recent record per order_id based on updated_at. Which approach should you use?",
  ["df.dropDuplicates()","df.distinct()","row_number() over Window.partitionBy('order_id').orderBy(col('updated_at').desc()), then filter rn == 1","df.groupBy('order_id').count()"],
  "C", "dropDuplicates/distinct don't let you choose which duplicate survives; row_number ordered by updated_at desc keeps the latest."),
Q('batch','s', "A finance team knows Power Query and needs to pull data from 40 SaaS connectors, apply simple transformations and land it in a warehouse with no code. What should you recommend?",
  ["Notebook","Dataflow Gen2","Spark job definition","T-SQL stored procedures"],
  "B", "Dataflow Gen2 is the low-code Power Query option with broad connectors and warehouse/lakehouse destinations."),
Q('batch','yn', "An engineer adds two shortcuts to the Silver lakehouse: one in the Files section to a Delta folder in ADLS Gen2, and one to a table in another team's Fabric lakehouse. Analysts query Silver through the SQL analytics endpoint, and a cleanup script deletes shortcuts nobody uses. For each statement, select Yes if true.",
  ["A shortcut to a Delta folder created in the Files section appears as a table in the SQL analytics endpoint.","Deleting a shortcut deletes the data in the target location.","A shortcut to a table in another Fabric lakehouse authorizes access by using the identity of the user who queries it."],
  "NNY", "Only shortcuts at the top level of Tables are discovered as tables. Deleting a shortcut removes only the pointer. OneLake (internal) shortcuts pass through the calling user's identity."),
Q('batch','s', "You must load 3 TB of Parquet files from ADLS Gen2 into a Fabric warehouse table with the highest throughput by using T-SQL. What should you use?",
  ["INSERT ... SELECT FROM OPENROWSET","COPY INTO","BULK INSERT","A cursor that loops through files"],
  "B", "COPY INTO is the high-throughput ingestion statement for warehouse from ADLS/Blob."),
Q('xf','s', "In an eventhouse table Telemetry(DeviceId, Timestamp, Temp), you need the event count per device per 5-minute window for the last hour. Which KQL query should you use?",
  ["Telemetry | where Timestamp > ago(1h) | summarize count() by DeviceId, bin(Timestamp, 5m)","Telemetry | where Timestamp > ago(1h) | extend w = 5m | count by DeviceId","Telemetry | top 5 by Timestamp | summarize by DeviceId","Telemetry | summarize count() by DeviceId | where Timestamp > ago(5m)"],
  "A", "bin() buckets timestamps into fixed (tumbling) intervals inside summarize."),
Q('xf','s', "You need the latest reading (all columns) per device from Telemetry. Which KQL should you use?",
  ["Telemetry | summarize max(Timestamp) by DeviceId","Telemetry | summarize arg_max(Timestamp, *) by DeviceId","Telemetry | distinct DeviceId","Telemetry | order by Timestamp desc | take 1"],
  "B", "arg_max(Timestamp, *) returns the full row with the maximum timestamp per group. max() returns only the timestamp."),
Q('stream','s', "A Spark structured streaming job computes 5-minute tumbling aggregates. Events can arrive up to 10 minutes late; older events must be dropped and state kept bounded. What should you add?",
  [".withWatermark('event_time', '10 minutes') before groupBy(window('event_time','5 minutes'))",".trigger(once=True)",".outputMode('complete')","A checkpoint location only"],
  "A", "A watermark tells Spark how long to wait for late data and lets it purge old state."),
Q('stream','s', "In an eventstream you need the average temperature over the last 5 minutes, recalculated every 1 minute. Which window type should you use in the Group by operation?",
  ["Tumbling","Hopping","Session","Snapshot"],
  "B", "Hopping windows have a fixed size (5 min) and hop interval (1 min), so windows overlap. Tumbling windows don't overlap."),
Q('stream','s', "You must apply a Python ML model to each streaming event from Event Hubs and write results to a Delta table, with full control over the code. Which engine should you use?",
  ["Eventstream with no-code operators","Spark structured streaming in a notebook or Spark job definition","KQL update policy","Dataflow Gen2"],
  "B", "Custom code (Python/ML) over streams writing to Delta is a Spark structured streaming use case."),
Q('xf','s', "In PySpark you need to replace null quantity with 0 and null region with 'Unknown'. Which code should you use?",
  ["df.na.drop()","df.fillna({'quantity': 0, 'region': 'Unknown'})","df.replace(None, 0)","df.dropna(subset=['quantity','region'])"],
  "B", "fillna with a dict sets per-column defaults; dropna removes rows instead."),

# ---- Domain 3 standalone
Q('opt','s', "A lakehouse Delta table receives micro-batch appends every minute and now has 80,000 small Parquet files. Queries are slow. What should you run first?",
  ["VACUUM with RETAIN 0 HOURS","OPTIMIZE on the table","ANALYZE TABLE","REFRESH TABLE"],
  "B", "OPTIMIZE compacts small files (bin-packing). VACUUM only deletes unreferenced files."),
Q('opt','yn', "Auditors sometimes query a Silver Delta table as it was up to five days ago by using time travel. To save storage, an engineer wants to run VACUUM on it every night with a 24-hour retention. For each statement, select Yes if true.",
  ["The default retention threshold is 7 days.","VACUUM removes files that are still referenced by the current table version.","Running VACUUM with a short retention can prevent time travel to older versions."],
  "YNY", "VACUUM deletes only unreferenced files older than the retention (default 168 h); this removes old versions needed for time travel."),
Q('opt','s', "Power BI reports use Direct Lake on a lakehouse table written by Spark without V-Order. You need to improve read performance for these reports. Which command should you run?",
  ["OPTIMIZE sales VORDER","VACUUM sales","DESCRIBE HISTORY sales","CACHE TABLE sales"],
  "A", "OPTIMIZE ... VORDER rewrites files with V-Order, which the Direct Lake/VertiPaq engine reads faster."),
Q('opt','s', "A Spark job joins a 2-billion-row fact DataFrame to a 5 MB country DataFrame. The Spark UI shows a large shuffle. What should you do?",
  ["Repartition the fact to 2,000 partitions","Use broadcast(country) in the join","Cache the fact DataFrame","Convert both to pandas"],
  "B", "Broadcasting the small side avoids shuffling the large table."),
Q('opt','s', "In the Spark UI one task of a join stage runs 40 minutes while others finish in seconds. One customer_id holds 30% of the rows. What should you do?",
  ["Increase the driver memory","Handle the skew, e.g. enable AQE skew-join handling or salt the skewed key","Disable adaptive query execution","Reduce spark.sql.shuffle.partitions to 1"],
  "B", "A single long task indicates data skew. AQE skew join splits skewed partitions; salting spreads the hot key."),
Q('opt','s', "A pipeline Copy activity reads a 900-million-row Azure SQL table into a lakehouse and is slow. The table has an integer key. What should you configure to increase throughput?",
  ["Set the source partition option to 'Dynamic range' on the key and increase the degree of copy parallelism","Add a Wait activity","Change the sink to CSV","Lower intelligent throughput optimization to Standard"],
  "A", "Partitioned (dynamic range) reads let the copy run multiple parallel queries against the source."),
Q('opt','s', "A ForEach activity iterates over 120 tables and runs a Copy activity. It takes hours because items run one after another. What should you change?",
  ["Clear 'Sequential' and set Batch count (up to 50)","Add a Wait activity inside the loop","Use an Until activity instead","Set the activity retry to 0"],
  "A", "ForEach runs in parallel when not sequential; batch count controls concurrency (default 20, max 50)."),
Q('mon','s', "You need to find the warehouse queries that ran the longest over the past 30 days with the least effort. What should you query?",
  ["sys.dm_exec_requests filtered on total_elapsed_time","queryinsights.long_running_queries","sys.dm_exec_connections","The Spark history server"],
  "B", "Query insights views keep historical query data; DMVs show only what is running now."),
Q('mon','s', "Users report interactive delays across several workspaces on the same capacity. You need to identify which items consume the most capacity units over time. What should you use?",
  ["Monitoring hub with a filter on each workspace","Microsoft Fabric Capacity Metrics app","Admin portal > Tenant settings","Lakehouse table maintenance"],
  "B", "The Capacity Metrics app shows CU consumption per item and throttling/overage."),
Q('mon','s', "A daily semantic model refresh fails occasionally. The data engineering lead and two analysts (not owners) must receive an email when it fails. What should you configure?",
  ["A Teams activity in a pipeline","In the semantic model scheduled refresh settings, add them under failure notification contacts","An Activator rule on a report visual","Workspace monitoring"],
  "B", "Scheduled refresh settings let you send refresh failure notifications to the owner and to specified contacts."),
Q('err','s', "Data in an eventhouse table is missing. You suspect batches failed due to a mapping error. Which command should you run?",
  [".show ingestion failures",".show tables",".show table T policy retention",".show materialized-views"],
  "A", ".show ingestion failures lists failed ingestion operations with error details."),
Q('err','s', "This statement fails in a Fabric warehouse:\n```\nCREATE TABLE dbo.Customer (Id INT, Name NVARCHAR(100), Created DATETIME);\n```\nWhat should you change?",
  ["Add a clustered index","Use VARCHAR and DATETIME2 instead of NVARCHAR and DATETIME","Add PRIMARY KEY CLUSTERED","Use CREATE EXTERNAL TABLE"],
  "B", "Fabric warehouse doesn't support nvarchar or datetime; use varchar (UTF-8 collation) and datetime2."),
Q('err','s', "A Spark notebook creates a new Delta table in a lakehouse. Seconds later an analyst can't see it in the SQL analytics endpoint. What is the most likely reason?",
  ["The table needs V-Order","Metadata sync hasn't processed the new table yet","Delta tables are never exposed to the SQL endpoint","The analyst lacks Build permission"],
  "B", "The SQL endpoint syncs Delta metadata asynchronously; new tables can lag briefly. You can trigger a metadata refresh."),
Q('err','s', "A Dataflow Gen2 refresh fails with a connection error to an on-premises SQL Server. Cloud sources in the same dataflow work. What should you check first?",
  ["The staging lakehouse","That an on-premises data gateway is installed, online and selected for the connection","The Spark pool size","The dataflow's incremental refresh settings"],
  "B", "On-premises sources require an on-premises data gateway bound to the connection."),
Q('err','s', "A notebook runs fine interactively but, when run from a pipeline, fails with 'Table or view not found: sales'. What is the most likely cause?",
  ["The pipeline uses a different Spark runtime","The notebook relies on a default lakehouse that isn't resolved in the run context; attach a default lakehouse or use fully qualified names/paths","The table is V-Ordered","High concurrency mode is off"],
  "B", "Unqualified table names resolve against the default lakehouse; ensure it's set (or pass it via parameters) for pipeline runs."),
Q('opt','s', "An eventstream writes to a lakehouse destination and creates thousands of tiny Parquet files per hour. What should you change in the destination settings?",
  ["Increase 'Minimum rows' and 'Maximum duration' so events are batched into larger files","Switch to a derived stream","Add a Filter operator","Change the input format to JSON"],
  "A", "The lakehouse destination batches by minimum rows/maximum duration; larger values produce fewer, bigger files."),
]

# Interactive-format questions (ordering, dropdowns in code), each with its own source.
from formats import FOR_EXAM
QS += FOR_EXAM(1)

# Dropped to keep the exam at 50 questions after the format questions were added (overlapping topics).
DROP = [3, 20, 21]
