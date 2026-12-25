from common import Q

# Exam-level fallback source: these questions were written from the official skills outline and the
# Microsoft Fabric documentation. New questions must pass source="<specific docs URL>" to Q().
VERIFIED = "2026-12"
SOURCE = "https://learn.microsoft.com/credentials/certifications/resources/study-guides/dp-700"

TITLE = "Practice Exam 4"
CASE_NAME = "Tailspin Toys"
CASE = """
**Overview.** Tailspin Toys sells online. Its data team has five data engineers (PySpark, some Airflow experience) and eight analysts (T-SQL).

**Existing environment.**
- Web clickstream events are published to an Azure Event Hub (8 partitions).
- Order data lands every hour as JSON files in a lakehouse Files/landing/orders folder. Files can contain the same order more than once with different update timestamps.
- Existing orchestration is written as Apache Airflow DAGs that the team wants to keep.
- One workspace (TT-Data) with a lakehouse named LH_Orders and a warehouse named WH_Gold.

**Requirements.**
- Orders must be processed into a Silver Delta table keeping only the latest version of each order.
- Analysts must build Gold tables in WH_Gold from LH_Orders data by using T-SQL only, without copying data with pipelines.
- Clickstream events must be enriched with a product lookup and aggregated per product every minute, and the aggregates must be queryable with KQL.
- Existing Airflow DAGs must run inside Fabric with minimal rework.
- After processing, each landing file must be moved to Files/archive.
- The team wants an alert if no clickstream events arrive for 10 minutes.
"""

QS = [
Q('xf','s', "Which code processes a new batch of orders into silver.orders correctly?",
  ["Deduplicate the batch with row_number() by order_id ordered by updated_at desc, then MERGE into silver.orders on order_id updating only when the source is newer","Append the batch to silver.orders","Overwrite silver.orders with the batch","Use df.dropDuplicates() then append"],
  "A", "Dedupe within the batch first (MERGE fails if multiple source rows match one target row), then upsert with a 'newer' condition. dropDuplicates doesn't look at the timestamp, and an append ignores the orders that are already in the table.", case=True),
Q('batch','s', "How should analysts meet the Gold-build requirement?",
  ["Query LH_Orders tables from WH_Gold by using three-part names (LH_Orders.dbo.orders) in INSERT...SELECT/CTAS statements","Copy data with a pipeline Copy activity","Export to CSV and use COPY INTO","Create a Dataflow Gen2"],
  "A", "Within the same workspace, a warehouse can query the lakehouse SQL endpoint via cross-database three-part names, for example in a CREATE TABLE AS SELECT. No shortcut, linked server or pipeline is needed.", case=True),
Q('stream','s', "Which design meets the clickstream requirement with the least code?",
  ["An eventstream with a Join (or lookup) to reference data and a Group by operator with a 1-minute tumbling window, sent to an eventhouse","A Spark notebook that polls the Event Hub every minute","A Dataflow Gen2 scheduled every minute","A pipeline with a ForEach over events"],
  "A", "Eventstream operators handle joins and windowed aggregations without code, and eventhouse provides KQL access.", case=True),
Q('orch','s', "How should you meet the Airflow requirement?",
  ["Create an Apache Airflow job in Fabric and deploy the existing DAGs to it","Convert every DAG to a Dataflow Gen2","Run Airflow on a VM and call Fabric APIs","Use notebookutils.notebook.runMultiple()"],
  "A", "Fabric's Apache Airflow job (data workflows) runs existing DAGs as a managed service. The DAG that runMultiple accepts only describes notebooks and their order.", case=True),
Q('orch','s', "Which pipeline activities move a landing file to archive after processing? (Pick the best combination.)",
  ["Copy activity (landing -> archive) followed by a Delete activity on the landing file","Get Metadata only","Script activity","Set variable followed by Wait"],
  "A", "Pipelines move files by copying then deleting the source (or using a notebook with notebookutils.fs.mv).", case=True),
Q('mon','s', "Which should you use to meet the alert requirement?",
  ["An Activator rule on the eventstream that fires when no events are received for 10 minutes","An eventhouse retention policy","A deployment pipeline rule","The Capacity Metrics app"],
  "A", "Activator can detect absence of data ('no events for a period') and act. Rules on each event and update policies need an event to run at all.", case=True),

# ---- D1
Q('ws','s', "You need to configure the compute used by Apache Airflow jobs in a workspace. Where is this done?",
  ["Workspace settings > Data Factory > Apache Airflow Runtime Settings","Spark settings > Environment","Capacity settings > Notebooks","Domain settings"],
  "A", "Apache Airflow Runtime Settings, in the Data Factory section of the workspace settings, set the default pool for Airflow jobs: the starter pool or a custom pool.", rev=2,
  source="https://learn.microsoft.com/en-us/fabric/data-factory/apache-airflow-jobs-workspace-settings"),
Q('ws','s', "A notebook must use 3 executors with 28 GB each for one session only, without changing the workspace pool defaults. What should you put in the first cell?",
  ["%%configure with a JSON body specifying executor memory/cores/number","spark.conf.set at the end of the notebook","%pip install","A parameter cell"],
  "A", "%%configure sets session-level Spark configuration before the session starts. Executor memory, cores and count are fixed at that point, so code that runs in the session can't change them."),
Q('alm','s', "You need to assign an existing workspace to the Test stage of a deployment pipeline. Which role do you need?",
  ["Admin of the workspace (and pipeline admin)","Viewer of the workspace","Contributor of the capacity that hosts the workspace","Member of the domain"],
  "A", "Assigning a workspace to a pipeline stage requires workspace admin rights."),
Q('alm','yn', "A team will put its Fabric workspace under source control. The company hosts code on GitHub, reviewers want to diff each notebook and pipeline on its own, and the security lead hopes Git history will show who had workspace access and which labels were set. For each statement, select Yes if true.",
  ["GitHub repositories are supported.","Each item is stored in its own folder with definition files in the repository.","Sensitivity labels and workspace permissions are stored in Git."],
  "YYN", "Azure DevOps and GitHub are supported. Items are serialized to folders; permissions and labels are not part of Git."),
Q('alm','s', "A deployment pipeline deploys a lakehouse and a Direct Lake semantic model (Direct Lake on SQL) together from Dev to Test. After the deployment, reports in Test still show Dev data. What should you do?",
  ["Set a data source rule on the Test model for the Test lakehouse","Redeploy both items with Select related so autobinding links them","Refresh the semantic model in the Test stage after every deployment","Connect the Test workspace to Git and update it from the Dev branch"],
  "A", "Deployment pipelines rebind most items to their paired items in the target stage, but a Direct Lake semantic model keeps pointing at the lakehouse in the source stage. For Direct Lake on SQL, a data source rule binds the Test model to the Test lakehouse on every deployment. Redeploying or refreshing keeps the Dev binding, and Git holds definitions, not per-stage bindings.",
  source="https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/understand-the-deployment-process", rev=2,
  why=["A data source rule rebinds the Direct Lake model to the Test lakehouse on each deployment.", "Direct Lake models aren't autobound, even when deployed with related items.", "A refresh reads from the same Dev lakehouse binding.", "Git holds item definitions; it doesn't rebind data sources per stage."]),
Q('sec','s', "An Azure DevOps service principal must create and update items in a workspace through the Fabric REST APIs. The tenant currently blocks service principals from these APIs. What should you do?",
  ["Allow service principals to use Fabric APIs in tenant settings and add the service principal to the workspace with an appropriate role (e.g., Contributor)","Add it as a guest user","Grant it the Viewer role only","Share each item with Reshare permission"],
  "A", "Service principals need the tenant setting enabled and a workspace role that can write, such as Contributor. The two are separate: the setting opens the APIs, and the role decides what the service principal can do in the workspace."),
Q('sec','s', "Auditors get the Viewer role in a workspace and nothing else. What can they do with its warehouse?",
  ["Connect to the warehouse and read data via SQL", "Connect, but query only the tables granted to them", "Read data via SQL and see all users' running queries", "Read its tables in OneLake with Spark, but not with SQL"],
  "A", "Viewers get read access to data through the SQL endpoint/warehouse but can't create or share. Reading the files with Spark needs ReadAll, and seeing everyone's queries needs the Admin role."),
Q('sec','s', "Analysts must see only rows where SalesRep equals their login in a warehouse table, while managers in role Managers see all rows. Which predicate logic is appropriate?",
  ["WHERE @SalesRep = USER_NAME() OR IS_ROLEMEMBER('Managers') = 1","WHERE @SalesRep = 'Managers'","WHERE USER_NAME() IS NULL","WHERE 1 = 0"],
  "A", "Typical RLS predicate: match the current user or bypass for a privileged role."),
Q('orch','s', "A pipeline must process every .csv file in a folder, skipping other files. Which activity sequence should you use?",
  ["Get Metadata (childItems) -> Filter (endswith '.csv') -> ForEach -> Copy","Lookup -> Wait","Until -> Delete","Web -> Switch"],
  "A", "Get Metadata lists the folder's files in childItems, Filter keeps the CSV files, and ForEach runs a Copy for each. The Filter has to come before the loop, so that the loop receives only the files you want."),
Q('orch','s', "A pipeline must run a T-SQL statement that returns a result set (e.g., row counts) against a warehouse and use the result later. Which activity should you use?",
  ["Script activity","Stored procedure activity only","Copy activity","Dataflow activity"],
  "A", "Script activity runs DML/DDL/queries and returns result sets to later activities. The Stored procedure activity doesn't return result sets."),
Q('orch','s', "In a notebook you need to list files in the lakehouse Files/landing folder. Which call should you use?",
  ["notebookutils.fs.ls('Files/landing')", "os.listdir('/Files/landing')", "notebookutils.lakehouse.listTables('landing')", "notebookutils.fs.head('Files/landing')"],
  "A", "notebookutils.fs provides file system utilities for OneLake/ADLS paths: ls lists a folder and head previews a file. Python's os module needs the local mount path instead."),
Q('ws','s', "Users want to open and browse OneLake files from Windows File Explorer. Which setting must allow this?",
  ["The tenant setting allowing users to access OneLake data with apps external to Fabric (used by OneLake file explorer)","Workspace high concurrency","Domain default sensitivity label","Spark autotune"],
  "A", "External-app access to OneLake must be enabled for tools like OneLake file explorer. It is a tenant setting of its own, separate from external data sharing and from API access for service principals."),

# ---- D2
Q('batch','s', "A lakehouse should organize tables into sales, hr and finance namespaces queried as sales.orders, etc. What should you use?",
  ["A lakehouse with schemas enabled","Three workspaces","Subfolders in Files","Domains"],
  "A", "Schema-enabled lakehouses support multiple schemas under Tables."),
Q('batch','s', "Which data store is best for an operational app that needs row-level OLTP inserts/updates with low latency, while also making the data available for analytics in OneLake automatically?",
  ["SQL database in Fabric","Eventhouse","Lakehouse","Warehouse"],
  "A", "SQL database in Fabric is the OLTP store and automatically replicates data to OneLake."),
Q('batch','s', "A Copy activity loads files into a warehouse table. Which sink option should you enable to maximize throughput for large loads?",
  ["Use the COPY command (bulk load via COPY statement)","Insert row by row","Pre-copy script with DELETE","Disable staging and use INSERT VALUES"],
  "A", "Copy into a warehouse uses the COPY statement for high-throughput bulk loading."),
Q('load','s', "A sales system can correct a sale up to three days after its date, and it doesn't mark which rows changed. You load a fact table of 2 billion rows every day, and it must include all corrections by the next day with as little work as possible. What loading pattern should you use?",
  ["Incrementally reload the last 3 days (delete/replace that window and insert)","Full reload of all history","Append everything daily","Truncate the dimension tables"],
  "A", "Nothing older than three days can change, so replacing that window catches every correction and leaves the rest of the table alone. A full reload or MERGE does much more work for the same result."),
Q('load','s', "You load a month of sales into a fact table. DimCustomer is a Type 2 slowly changing dimension, and each sale must show the customer's region at the time of the sale. Which key should each fact row store?",
  ["Surrogate key of the row valid on the transaction date", "Surrogate key of the customer's current row", "Business key that all the customer's rows share", "Surrogate key of the customer's first row"],
  "A", "Facts reference the dimension version valid at the event time (point-in-time surrogate key lookup). The load joins on the business key and on the row's validity dates to find it."),
Q('xf','s', "In a warehouse you need, in one query, sales totals per Region, totals per Region and Product, and a grand total, with no other totals. What should you use?",
  ["GROUP BY GROUPING SETS ((Region, Product), (Region), ())", "GROUP BY GROUPING SETS ((Region), (Product), ())", "GROUP BY ROLLUP (Product, Region)", "GROUP BY CUBE (Region, Product)"],
  "A", "GROUPING SETS returns exactly the levels you list. ROLLUP (Region, Product) would give the same three, but the order of the columns matters, and CUBE adds a level for Product alone."),
Q('xf','s', "You need a running total of Amount by OrderDate per customer in T-SQL. Which expression should you use?",
  ["SUM(Amount) OVER (PARTITION BY CustomerId ORDER BY OrderDate ROWS UNBOUNDED PRECEDING)","SUM(Amount) GROUP BY OrderDate","COUNT(*) OVER ()","MAX(Amount) OVER (PARTITION BY OrderDate)"],
  "A", "The partition restarts the total for each customer, the order puts the orders in sequence, and the frame from UNBOUNDED PRECEDING adds up everything so far."),
Q('xf','s', "In KQL you need hourly averages for the last 7 days with missing hours filled with 0, for charting. What should you use?",
  ["make-series avg(Temp) default=0 on Timestamp from ago(7d) to now() step 1h","summarize avg(Temp) by bin(Timestamp, 1h)","top 168 by Timestamp","render piechart"],
  "A", "make-series creates a regular series and fills empty bins with the default value."),
Q('xf','s', "In KQL you need the 95th percentile latency per endpoint. Which query is correct?",
  ["Requests | summarize percentile(LatencyMs, 95) by Endpoint", "Requests | summarize percentile(LatencyMs, 0.95) by Endpoint", "Requests | summarize avg(LatencyMs) + 2 * stdev(LatencyMs) by Endpoint", "Requests | extend p95 = percentile(LatencyMs, 95) | distinct Endpoint, p95"],
  "A", "percentile(LatencyMs, 95) inside summarize computes the value for each endpoint. The second argument is a number from 0 to 100, and aggregation functions can't be used in extend."),
Q('xf','s', "A Telemetry table has EventTime, set by the device, and readings often reach the eventhouse hours later. For each row, you need the delay between the reading and its arrival in the table. What should you compare EventTime with?",
  ["ingestion_time() (with the IngestionTime policy enabled)","now()","EventTime","bin(EventTime, 1h)"],
  "A", "ingestion_time() returns the ingestion timestamp, useful to detect late-arriving data. Subtracting EventTime from it gives the delay of each row."),
Q('xf','s', "A PySpark UDF that upper-cases a column is slow on 1 billion rows. Which change removes the cost of sending each value to Python?",
  ["Replace it with the built-in function F.upper()", "Rewrite it as a pandas UDF", "Give the session more executors", "Cache the DataFrame before the UDF"],
  "A", "Built-in functions run in the JVM/native engine and avoid Python serialization overhead. A pandas UDF reduces that overhead with Arrow batches but doesn't remove it."),
Q('stream','s', "A Spark notebook must read events from an eventstream. Which eventstream feature exposes a Kafka-compatible endpoint you can read with Spark?",
  ["Custom endpoint destination (Kafka protocol)","Activator destination","Derived stream to eventhouse","Sample data source"],
  "A", "Custom endpoints expose Event Hubs/Kafka/AMQP-compatible connection details for external consumers like Spark."),
Q('stream','s', "An eventstream receives EU orders from one event hub and US orders from another, with the same fields. The eventhouse must get one row for every order of both. Which operator should you put before the destination?",
  ["Union", "Join", "Manage fields", "Group by"],
  "A", "Union merges streams with matching fields and passes on every event. Join combines the fields of events that match on a condition."),
Q('stream','s', "An eventhouse must query Delta tables stored in ADLS via OneLake shortcuts with better performance. What should you enable?",
  ["Query acceleration on the OneLake shortcut in the KQL database","A retention policy","An update policy","A materialized view on the shortcut"],
  "A", "Query acceleration indexes and caches shortcut data for faster KQL queries."),
Q('stream','yn', "A structured streaming job counts orders per 10-minute window and writes to a Delta table that a report reads. The team is choosing between append and complete output modes and wants to know what the windowed count needs to run in append mode. For each statement, select Yes if true.",
  ["Append mode writes only new rows to the sink.","Complete mode rewrites the full aggregated result every trigger.","Append mode with an aggregation requires a watermark."],
  "YYY", "Append emits new rows; complete rewrites all results; aggregations in append mode need a watermark to finalize windows."),

# ---- D3
Q('mon','s', "Report users say that yesterday's numbers arrived late. You want to see when the last refreshes of the semantic model started and ended, and why any of them failed. Where should you look?",
  ["The semantic model's refresh history (or the monitoring hub)","Query insights","Spark history server","Eventstream data insights"],
  "A", "Refresh history shows status, start/end and errors per refresh. The lineage view shows only the last refresh time."),
Q('mon','s', "An eventhouse is loaded by an eventstream and by several pipelines. You want to follow the volume, latency and failures of everything it takes in, week after week. What should you use?",
  ["The eventhouse monitoring/system overview with ingestion metrics, or workspace monitoring logs","Pipeline run history","Deployment pipeline history","Git log"],
  "A", "Eventhouse exposes ingestion metrics and, with workspace monitoring, detailed logs. They cover every way data gets in, while an eventstream's insights and the failures command each show only a part."),
Q('mon','yn', "A capacity runs nightly pipelines and Spark jobs, and Power BI reports during the day. After a heavy night of background jobs, report users see slow visuals in the morning, and someone claims only Spark can be throttled. For each statement, select Yes if true.",
  ["Smoothing spreads background job consumption over 24 hours.","Interactive requests can be delayed when future capacity is overused beyond the allowed window.","Throttling only affects Spark jobs."],
  "YYN", "Fabric smooths background usage over 24h; overage leads to interactive delay, then rejection; it affects all workloads on the capacity."),
Q('err','s', "COPY INTO from a CSV fails because the first row contains column names. What should you add?",
  ["WITH (FILE_TYPE = 'CSV', FIRSTROW = 2)", "WITH (FILE_TYPE = 'CSV', ROWTERMINATOR = '0x0A')", "WITH (FILE_TYPE = 'CSV', HEADER_ROW = TRUE)", "WITH (FILE_TYPE = 'CSV', FIRSTROW = 1)"],
  "A", "FIRSTROW is the number of the first row to load, so 2 skips the header row."),
Q('err','s', "A user steps away from a notebook for half an hour and, on returning, must rerun every cell because the variables are gone. What setting controls this?",
  ["The session timeout (idle) setting for notebooks", "High concurrency mode for notebooks", "Dynamic executor allocation in the environment", "The timeout of the pipeline's Notebook activity"],
  "A", "Interactive Spark sessions expire after the workspace's Spark session timeout (default 20 minutes), which can be adjusted in the Jobs settings. Variables live in the session, so they are lost with it.", source="https://learn.microsoft.com/en-us/fabric/data-engineering/workspace-admin-settings"),
Q('err','s', "You create an ADLS Gen2 shortcut to a container in a partner's storage account, which belongs to the partner's own Microsoft Entra tenant. The connection fails when you authenticate with your organizational account. The partner will set up whatever access method you ask for. What should you do?",
  ["Recreate the connection with a SAS token or a service principal","Use workspace identity authentication for the connection instead","Ask the partner for Storage Blob Data Owner instead of Reader","Configure trusted workspace access on the partner's storage account"],
  "A", "ADLS shortcuts to a storage account in another Microsoft Entra tenant must authenticate with a service principal or a SAS token; organizational account and workspace identity authentication don't work across tenants. A stronger storage role doesn't change the authentication kind, and trusted workspace access gets through storage firewalls, not tenant boundaries.",
  source="https://learn.microsoft.com/en-us/fabric/onelake/create-adls-shortcut", rev=2,
  why=["SAS tokens and service principals are the supported methods across tenants.", "Workspace identity doesn't work across tenants either.", "The role isn't the problem; the authentication kind is.", "Trusted workspace access passes storage firewalls; it doesn't cross tenants."]),
Q('err','s', "A pipeline Script activity fails with 'Login failed' against a warehouse in another workspace. What should you check first?",
  ["The connection's authentication and that the identity has access to the target warehouse","The ForEach batch count","The lakehouse table format","The eventstream throughput"],
  "A", "'Login failed' comes from the server after the connection is made, so the network works and the identity was refused. Check which credentials the connection uses and whether that identity has access to the other workspace or its warehouse."),
Q('err','s', "A Dataflow Gen2 refresh to a warehouse destination fails during the load step with an error referencing staging. Which statement is true?",
  ["Dataflow Gen2 uses staging artifacts (lakehouse/warehouse) to load data, so staging must work for queries writing to the warehouse","Staging is never used","Staging only applies to KQL destinations","Staging requires a gateway"],
  "A", "Data for a warehouse is first written to the dataflow's staging items and then loaded, so errors there break warehouse loads. For lakehouse destinations the data is written directly by default."),
Q('opt','s', "An app inserts single rows into a warehouse table thousands of times per minute, and performance degrades. What should you do?",
  ["Batch the inserts (e.g., stage to files/lakehouse and load in bulk with COPY INTO or INSERT...SELECT)","Add more singleton INSERTs","Enable DDM","Use NVARCHAR"],
  "A", "Warehouses are optimized for set-based/bulk loads; trickle inserts create many small files and overhead. Collect the rows first, then load them with COPY INTO or INSERT ... SELECT."),
Q('opt','s', "A team runs the same Spark SQL queries in scheduled notebooks every day and spends hours hand-tuning shuffle partitions and the broadcast threshold for each query. They want Spark to adjust these settings for them, query by query, as it learns from earlier runs. What should they enable?",
  ["Autotune","V-Order","Optimize write","High concurrency"],
  "A", "Autotune uses ML to adjust selected Spark settings for repeated queries."),
Q('opt','s', "Dashboards run the same expensive aggregation over a large eventhouse table that receives rows all day. Each result must include the newest rows without aggregating the whole table again. What should you create?",
  ["A materialized view with the aggregation", "A stored function with the aggregation", "A continuous export of the aggregation", "A longer hot cache period for the table"],
  "A", "Materialized views precompute aggregations and update incrementally. A query on the view combines the stored result with the rows that arrived since, so it is always up to date."),
Q('opt','s', "Deletes and updates on a large Delta table rewrite many files, slowing writes. Which Delta feature reduces this rewrite cost?",
  ["Deletion vectors","V-Order","VACUUM","Z-ORDER"],
  "A", "Deletion vectors mark deleted rows without rewriting whole Parquet files."),
Q('opt','s', "A warehouse is loaded once a night. Each morning, 200 people open the same report, and each time the same query scans the whole fact table. Which feature lets the later openings skip the scan, with no change to the query?",
  ["Result set caching", "Statistics on the filter columns", "Data clustering on the date column", "A warehouse snapshot"],
  "A", "Result set caching keeps the result of the first run and returns it for the same query until the data changes, so later runs don't scan the table.", source="https://learn.microsoft.com/en-us/fabric/data-warehouse/result-set-caching"),
Q('opt','s', "A pipeline copies 2,000 small files with a ForEach and one Copy per file. Most of the run time is the start-up of each Copy. Which design avoids it?",
  ["A single Copy activity with a wildcard/folder path copying all files at once","Increase the retry count","A Wait activity per file","Sequential ForEach"],
  "A", "One Copy over a folder/wildcard avoids per-activity overhead: it starts once and copies the files in parallel."),
Q('sec','m2', "Field analysts have no access to a workspace yet. They must upload CSV files to the Files/landing folder of a lakehouse that uses OneLake security, from Spark or OneLake file explorer, but must not change any other folder, table or item. Which two actions should you take? Each correct answer is part of the solution.",
  ["Create a OneLake security role with ReadWrite on Files/landing", "Give the analysts' group the Viewer role in the workspace", "Give the analysts' group the Contributor role in the workspace", "Grant the group INSERT in the lakehouse's SQL analytics endpoint", "Set a write ACL on Files/landing for the group in Azure Storage Explorer"],
  "AB", "A OneLake security role with ReadWrite grants write access to the chosen folder only, and it applies to users who have Read on the item, such as workspace Viewers. Contributors already have write access to every item, so a folder role couldn't limit them. OneLake ignores storage ACLs, and SQL grants don't reach files.",
  source="https://learn.microsoft.com/en-us/fabric/onelake/security/data-access-control-model", rev=2,
  why=["Yes: ReadWrite lets the role's members write in Files/landing only.", "Yes: Viewers get Read on the item, which ReadWrite builds on, and no other write rights.", "Contributors can write to every item, so access isn't limited to the folder.", "The endpoint is read-only and covers tables, not the Files section.", "OneLake never accepts access control set through the Azure Storage APIs."]),
Q('orch','s', "A pipeline must run every day at 02:00 local time in São Paulo, regardless of UTC. What should you do?",
  ["Create a schedule on the pipeline with the time zone set to (UTC-03:00) Brasilia","Use a Wait activity until 02:00","Run it at 02:00 UTC","Use a tumbling window trigger with offset"],
  "A", "Fabric schedules let you choose the time zone."),
Q('opt','s', "A notebook adds rows to a Bronze staging Delta table every 5 minutes, and another notebook reads them only once. The write must finish as fast as possible. Which option is reasonable?",
  ["Disable V-Order for that table's writes", "Enable deletion vectors for that table", "Enable auto compaction for that table", "Enable optimize write for that table"],
  "A", "V-Order adds write cost for read benefits; for write-heavy, rarely-read staging data, skipping it is reasonable. Optimize write and auto compaction also trade write time for faster reads."),
]

# Interactive-format questions (ordering, dropdowns in code), each with its own source.
from formats import FOR_EXAM
QS += FOR_EXAM(4)

# Dropped to keep the exam at 50 questions after the format questions were added (overlapping topics).
DROP = [13, 19, 20]
