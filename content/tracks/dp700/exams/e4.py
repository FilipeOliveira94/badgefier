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
  "A", "Dedupe within the batch first (MERGE fails if multiple source rows match one target row), then upsert with a 'newer' condition.", case=True),
Q('batch','s', "How should analysts meet the Gold-build requirement?",
  ["Query LH_Orders tables from WH_Gold by using three-part names (LH_Orders.dbo.orders) in INSERT...SELECT/CTAS statements","Copy data with a pipeline Copy activity","Export to CSV and use COPY INTO","Create a Dataflow Gen2"],
  "A", "Within the same workspace, a warehouse can query the lakehouse SQL endpoint via cross-database three-part names.", case=True),
Q('stream','s', "Which design meets the clickstream requirement with the least code?",
  ["An eventstream with a Join (or lookup) to reference data and a Group by operator with a 1-minute tumbling window, sent to an eventhouse","A Spark notebook that polls the Event Hub every minute","A Dataflow Gen2 scheduled every minute","A pipeline with a ForEach over events"],
  "A", "Eventstream operators handle joins and windowed aggregations without code, and eventhouse provides KQL access.", case=True),
Q('orch','s', "How should you meet the Airflow requirement?",
  ["Create an Apache Airflow job in Fabric and deploy the existing DAGs to it","Convert every DAG to a Dataflow Gen2","Run Airflow on a VM and call Fabric APIs","Use notebookutils.notebook.runMultiple()"],
  "A", "Fabric's Apache Airflow job (data workflows) runs existing DAGs as a managed service.", case=True),
Q('orch','s', "Which pipeline activities move a landing file to archive after processing? (Pick the best combination.)",
  ["Copy activity (landing -> archive) followed by a Delete activity on the landing file","Get Metadata only","Script activity","Set variable followed by Wait"],
  "A", "Pipelines move files by copying then deleting the source (or using a notebook with notebookutils.fs.mv).", case=True),
Q('mon','s', "Which should you use to meet the alert requirement?",
  ["An Activator rule on the eventstream that fires when no events are received for 10 minutes","An eventhouse retention policy","A deployment pipeline rule","The Capacity Metrics app"],
  "A", "Activator can detect absence of data ('no events for a period') and act.", case=True),

# ---- D1
Q('ws','s', "You need to configure the compute used by Apache Airflow jobs in a workspace. Where is this done?",
  ["Workspace settings > Data workflow (Apache Airflow) settings, choosing a starter or custom pool","Spark settings > Environment","Capacity settings > Notebooks","Domain settings"],
  "A", "Data workflow workspace settings control the pool used for Airflow jobs."),
Q('ws','s', "A notebook must use 3 executors with 28 GB each for one session only, without changing the workspace pool defaults. What should you put in the first cell?",
  ["%%configure with a JSON body specifying executor memory/cores/number","spark.conf.set at the end of the notebook","%pip install","A parameter cell"],
  "A", "%%configure sets session-level Spark configuration before the session starts."),
Q('alm','s', "You need to assign an existing workspace to the Test stage of a deployment pipeline. Which role do you need?",
  ["Admin of the workspace (and pipeline admin)","Viewer of the workspace","Contributor of the capacity that hosts the workspace","Member of the domain"],
  "A", "Assigning a workspace to a pipeline stage requires workspace admin rights."),
Q('alm','yn', "For each statement about Fabric Git integration, select Yes if true.",
  ["GitHub repositories are supported.","Each item is stored in its own folder with definition files in the repository.","Sensitivity labels and workspace permissions are stored in Git."],
  "YYN", "Azure DevOps and GitHub are supported. Items are serialized to folders; permissions and labels are not part of Git."),
Q('alm','s', "A SQL database in Fabric must be developed with versioned schema and deployed through CI/CD with build validation. What should you use?",
  ["A SQL database project (SDK-style .sqlproj) built to a dacpac and published","Dataflow Gen2","Lakehouse shortcuts","OneLake file explorer"],
  "A", "Database projects provide source-controlled schema, build validation and dacpac deployment."),
Q('sec','s', "An Azure DevOps service principal must read and write items in a workspace through the Fabric REST APIs. What should you do?",
  ["Allow service principals to use Fabric APIs in tenant settings and add the service principal to the workspace with an appropriate role (e.g., Contributor)","Add it as a guest user","Grant it the Viewer role only","Share each item with Reshare permission"],
  "A", "Service principals need the tenant setting enabled and a workspace role."),
Q('sec','s', "A user has the Viewer role in a workspace with a warehouse. What can the user do by default?",
  ["Connect to the warehouse and read data via SQL","Create new tables","Share the warehouse","Edit stored procedures"],
  "A", "Viewers get read access to data through the SQL endpoint/warehouse but can't create or share."),
Q('sec','s', "Analysts must see only rows where SalesRep equals their login in a warehouse table, while managers in role Managers see all rows. Which predicate logic is appropriate?",
  ["WHERE @SalesRep = USER_NAME() OR IS_ROLEMEMBER('Managers') = 1","WHERE @SalesRep = 'Managers'","WHERE USER_NAME() IS NULL","WHERE 1 = 0"],
  "A", "Typical RLS predicate: match the current user or bypass for a privileged role."),
Q('orch','s', "A pipeline must process every .csv file in a folder, skipping other files. Which activity sequence should you use?",
  ["Get Metadata (childItems) -> Filter (endswith '.csv') -> ForEach -> Copy","Lookup -> Wait","Until -> Delete","Web -> Switch"],
  "A", "Get Metadata lists files, Filter selects CSVs, ForEach iterates."),
Q('orch','s', "A pipeline must run a T-SQL statement that returns a result set (e.g., row counts) against a warehouse and use the result later. Which activity should you use?",
  ["Script activity","Stored procedure activity only","Copy activity","Dataflow activity"],
  "A", "Script activity runs DML/DDL/queries and returns result sets to later activities. The Stored procedure activity doesn't return result sets."),
Q('orch','s', "In a notebook you need to list files in the lakehouse Files/landing folder. Which call should you use?",
  ["notebookutils.fs.ls('Files/landing')","os.listdir('/landing')","spark.catalog.listTables('landing')","notebookutils.notebook.exit('Files/landing')"],
  "A", "notebookutils.fs provides file system utilities for OneLake/ADLS paths."),
Q('ws','s', "Users want to open and browse OneLake files from Windows File Explorer. Which setting must allow this?",
  ["The tenant setting allowing users to access OneLake data with apps external to Fabric (used by OneLake file explorer)","Workspace high concurrency","Domain default sensitivity label","Spark autotune"],
  "A", "External-app access to OneLake must be enabled for tools like OneLake file explorer."),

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
Q('load','s', "You're loading a large fact table daily. Only rows for the last 3 days can change. What loading pattern should you use?",
  ["Incrementally reload the last 3 days (delete/replace that window and insert)","Full reload of all history","Append everything daily","Truncate the dimension tables"],
  "A", "A sliding-window incremental reload handles late changes while avoiding full reloads."),
Q('load','s', "When preparing a fact table for a dimensional model, how should you link facts to an SCD Type 2 customer dimension?",
  ["Surrogate key of the row valid on the transaction date","Use the customer's business key only","Use the current row's surrogate key for all historical facts","Store the customer name in the fact"],
  "A", "Facts reference the dimension version valid at the event time (point-in-time surrogate key lookup)."),
Q('xf','s', "In a warehouse you need sales totals per Region, per Region+Product and a grand total in one query. What should you use?",
  ["GROUP BY GROUPING SETS ((Region, Product), (Region), ())","GROUP BY Region, Product","DISTINCT","UNION of two GROUP BYs without total"],
  "A", "GROUPING SETS (or ROLLUP) returns multiple aggregation levels in one query."),
Q('xf','s', "You need a running total of Amount by OrderDate per customer in T-SQL. Which expression should you use?",
  ["SUM(Amount) OVER (PARTITION BY CustomerId ORDER BY OrderDate ROWS UNBOUNDED PRECEDING)","SUM(Amount) GROUP BY OrderDate","COUNT(*) OVER ()","MAX(Amount) OVER (PARTITION BY OrderDate)"],
  "A", "Windowed SUM with ORDER BY and frame gives a running total."),
Q('xf','s', "In KQL you need hourly averages for the last 7 days with missing hours filled with 0, for charting. What should you use?",
  ["make-series avg(Temp) default=0 on Timestamp from ago(7d) to now() step 1h","summarize avg(Temp) by bin(Timestamp, 1h)","top 168 by Timestamp","render piechart"],
  "A", "make-series creates a regular series and fills empty bins with the default value."),
Q('xf','s', "In KQL you need the 95th percentile latency per endpoint. Which query is correct?",
  ["Requests | summarize percentile(LatencyMs, 95) by Endpoint","Requests | top 95 by LatencyMs","Requests | summarize max(LatencyMs)*0.95 by Endpoint","Requests | where LatencyMs > 95"],
  "A", "percentile() aggregation computes percentiles."),
Q('xf','s', "Telemetry arrives late; the table has EventTime (device time). You need to see when each row was actually ingested. What should you use?",
  ["ingestion_time() (with the IngestionTime policy enabled)","now()","EventTime","bin(EventTime, 1h)"],
  "A", "ingestion_time() returns the ingestion timestamp, useful to detect late-arriving data."),
Q('xf','s', "A PySpark UDF that upper-cases a column is slow on 1 billion rows. What should you do?",
  ["Replace it with the built-in function F.upper()","Increase driver memory","Use collect() and Python loops","Add more UDFs"],
  "A", "Built-in functions run in the JVM/native engine and avoid Python serialization overhead."),
Q('stream','s', "A Spark notebook must read events from an eventstream. Which eventstream feature exposes a Kafka-compatible endpoint you can read with Spark?",
  ["Custom endpoint destination (Kafka protocol)","Activator destination","Derived stream to eventhouse","Sample data source"],
  "A", "Custom endpoints expose Event Hubs/Kafka/AMQP-compatible connection details for external consumers like Spark."),
Q('stream','s', "You need to combine two streams with the same schema (EU and US orders) into one stream in an eventstream. Which operator should you use?",
  ["Union","Join","Expand","Group by"],
  "A", "Union merges streams with matching fields; Join correlates on keys."),
Q('stream','s', "An eventhouse must query Delta tables stored in ADLS via OneLake shortcuts with better performance. What should you enable?",
  ["Query acceleration on the OneLake shortcut in the KQL database","A retention policy","An update policy","A materialized view on the shortcut"],
  "A", "Query acceleration indexes and caches shortcut data for faster KQL queries."),
Q('stream','yn', "For each statement about Spark structured streaming output modes, select Yes if true.",
  ["Append mode writes only new rows to the sink.","Complete mode rewrites the full aggregated result every trigger.","Append mode with an aggregation requires a watermark."],
  "YYY", "Append emits new rows; complete rewrites all results; aggregations in append mode need a watermark to finalize windows."),

# ---- D3
Q('mon','s', "You need to monitor the history and duration of semantic model refreshes, including which refreshes failed. Where should you look?",
  ["The semantic model's refresh history (or the monitoring hub)","Query insights","Spark history server","Eventstream data insights"],
  "A", "Refresh history shows status, start/end and errors per refresh."),
Q('mon','s', "You need to monitor ingestion volume, latency and failures for an eventhouse over time. What should you use?",
  ["The eventhouse monitoring/system overview with ingestion metrics, or workspace monitoring logs","Pipeline run history","Deployment pipeline history","Git log"],
  "A", "Eventhouse exposes ingestion metrics and, with workspace monitoring, detailed logs."),
Q('mon','yn', "For each statement about capacity throttling, select Yes if true.",
  ["Smoothing spreads background job consumption over 24 hours.","Interactive requests can be delayed when future capacity is overused beyond the allowed window.","Throttling only affects Spark jobs."],
  "YYN", "Fabric smooths background usage over 24h; overage leads to interactive delay, then rejection; it affects all workloads on the capacity."),
Q('err','s', "COPY INTO from a CSV fails because the first row contains column names. What should you add?",
  ["WITH (FILE_TYPE = 'CSV', FIRSTROW = 2)","WITH (FILE_TYPE = 'PARQUET')","MAXERRORS = 0","A clustered index"],
  "A", "FIRSTROW = 2 skips the header row."),
Q('err','s', "A user steps away from a notebook for half an hour and, on returning, must rerun every cell because the variables are gone. What setting controls this?",
  ["The session timeout (idle) setting for notebooks","The starter pool's maximum node count","Dynamic executor allocation in the environment","'Reserve maximum cores for active Spark jobs'"],
  "A", "Interactive Spark sessions expire after the workspace's Spark session timeout (default 20 minutes), which can be adjusted in the Jobs settings.", source="https://learn.microsoft.com/en-us/fabric/data-engineering/workspace-admin-settings"),
Q('err','s', "A MERGE into a Delta table fails: 'Cannot perform Merge as multiple source rows matched and attempted to modify the same target row'. What should you do?",
  ["Deduplicate the source on the merge key before MERGE","Run VACUUM","Enable optimize write","Increase executors"],
  "A", "Each target row must be matched by at most one source row; dedupe the source."),
Q('err','s', "A pipeline Script activity fails with 'Login failed' against a warehouse in another workspace. What should you check first?",
  ["The connection's authentication and that the identity has access to the target warehouse","The ForEach batch count","The lakehouse table format","The eventstream throughput"],
  "A", "Login failures are authentication/permission issues on the connection identity."),
Q('err','s', "A Dataflow Gen2 refresh to a warehouse destination fails during the load step with an error referencing staging. Which statement is true?",
  ["Dataflow Gen2 uses staging artifacts (lakehouse/warehouse) to load data, so staging must work for queries writing to the warehouse","Staging is never used","Staging only applies to KQL destinations","Staging requires a gateway"],
  "A", "Staging lakehouse/warehouse are used for compute and loading; errors there break warehouse loads."),
Q('opt','s', "An app inserts single rows into a warehouse table thousands of times per minute, and performance degrades. What should you do?",
  ["Batch the inserts (e.g., stage to files/lakehouse and load in bulk with COPY INTO or INSERT...SELECT)","Add more singleton INSERTs","Enable DDM","Use NVARCHAR"],
  "A", "Warehouses are optimized for set-based/bulk loads; trickle inserts create many small files and overhead."),
Q('opt','s', "Which option automatically tunes Spark configurations (e.g., shuffle partitions, broadcast threshold) per query based on history?",
  ["Autotune","V-Order","Optimize write","High concurrency"],
  "A", "Autotune uses ML to adjust selected Spark settings for repeated queries."),
Q('opt','s', "Dashboards repeatedly run the same expensive aggregation over a large eventhouse table. What should you create to optimize?",
  ["A materialized view with the aggregation","A larger retention period","A continuous export","An update policy that drops rows"],
  "A", "Materialized views precompute aggregations and update incrementally."),
Q('opt','s', "Deletes and updates on a large Delta table rewrite many files, slowing writes. Which Delta feature reduces this rewrite cost?",
  ["Deletion vectors","V-Order","VACUUM","Z-ORDER"],
  "A", "Deletion vectors mark deleted rows without rewriting whole Parquet files."),
Q('opt','s', "A warehouse query that filters on a date range scans the whole fact table. Queries rerun with the same parameters return identical results. Which feature can return repeated results faster without rewriting the query?",
  ["Result set caching","Query insights views","A zero-copy table clone","A warehouse snapshot"],
  "A", "Result set caching serves repeated identical query results from cache.", source="https://learn.microsoft.com/en-us/fabric/data-warehouse/result-set-caching"),
Q('opt','s', "A pipeline copies 2,000 small files one by one with a ForEach and a Copy per file. What is a better design?",
  ["A single Copy activity with a wildcard/folder path copying all files at once","Increase the retry count","A Wait activity per file","Sequential ForEach"],
  "A", "One Copy over a folder/wildcard avoids per-activity overhead."),
Q('sec','m2', "Which two actions can a user with the workspace Contributor role perform? Each correct answer is a complete solution.",
  ["Create and edit a notebook","Schedule a pipeline","Add a user to the workspace as Viewer","Delete the workspace","Change the workspace's capacity assignment"],
  "AB", "Contributors can create/edit/run/schedule items; managing access and workspace-level settings need Member/Admin."),
Q('orch','s', "A pipeline must run every day at 02:00 local time in São Paulo, regardless of UTC. What should you do?",
  ["Create a schedule on the pipeline with the time zone set to (UTC-03:00) Brasilia","Use a Wait activity until 02:00","Run it at 02:00 UTC","Use a tumbling window trigger with offset"],
  "A", "Fabric schedules let you choose the time zone."),
Q('opt','s', "A Bronze staging Delta table is written every 5 minutes and read only once by a downstream notebook. Write latency is the priority. Which option is reasonable?",
  ["Disable V-Order for that table's writes","Run OPTIMIZE VORDER after every write","Partition by event_id","Run VACUUM RETAIN 0 HOURS after each write"],
  "A", "V-Order adds write cost for read benefits; for write-heavy, rarely-read staging data, skipping it is reasonable."),
]

# Interactive-format questions (ordering, dropdowns in code), each with its own source.
from formats import FOR_EXAM
QS += FOR_EXAM(4)

# Dropped to keep the exam at 50 questions after the format questions were added (overlapping topics).
DROP = [13, 19, 20]
