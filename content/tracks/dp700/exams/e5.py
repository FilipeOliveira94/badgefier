from common import Q

# Exam-level fallback source: these questions were written from the official skills outline and the
# Microsoft Fabric documentation. New questions must pass source="<specific docs URL>" to Q().
VERIFIED = "2026-12"
SOURCE = "https://learn.microsoft.com/credentials/certifications/resources/study-guides/dp-700"

TITLE = "Practice Exam 5"
CASE_NAME = "Woodgrove Bank"
CASE = """
**Overview.** Woodgrove Bank is building a regulated analytics platform in Fabric (F256 capacity).

**Existing environment.**
- Customer and account data is in an on-premises SQL Server 2022 database. An on-premises data gateway is installed.
- The Risk team keeps curated tables in Azure Databricks Unity Catalog.
- Workspaces: WB-Risk, WB-Gold-Dev, WB-Gold-Test, WB-Gold-Prod.

**Requirements.**
- Customer and account data must be replicated to OneLake continuously with minimal development.
- Fabric users must query the Databricks Unity Catalog tables without copying the data.
- Every item in WB-Risk must be classified as Confidential, and reports built on WB-Risk data must carry the same classification.
- The Gold lakehouse is queried by branch analysts through the SQL analytics endpoint. Each analyst must see only rows for their branch.
- Business users must be able to identify the official, trusted Gold lakehouse.
- Gold development happens in WB-Gold-Dev connected to Git; Test and Prod are updated only through a deployment pipeline.
"""

QS = [
Q('batch','s', "How should you meet the customer data replication requirement?",
  ["Mirroring for SQL Server via the data gateway","A nightly full Copy activity through the gateway","A OneLake shortcut to SQL Server","An eventstream with a sample data source"],
  "A", "Fabric mirroring supports SQL Server (2016+) via the gateway for continuous replication.", case=True),
Q('batch','s', "How should you meet the Databricks requirement?",
  ["Create a mirrored Azure Databricks catalog item (Unity Catalog mirroring)","Copy the tables with a pipeline every hour","Export to CSV and load with COPY INTO","Use open mirroring with full snapshots"],
  "A", "Mirrored Azure Databricks catalog surfaces Unity Catalog tables in Fabric via shortcuts, without copying data. Open mirroring and dataflows both store a copy in OneLake.", case=True),
Q('sec','s', "How should you meet the classification requirement for WB-Risk?",
  ["Apply the Confidential sensitivity label to the items (or use a default label) and rely on downstream inheritance","Endorse items as Certified","Put WB-Risk in its own domain only","Use DDM on all columns"],
  "A", "Sensitivity labels classify items and are inherited by downstream content such as reports. Protection and DLP policies act on labels or on sensitive data that they find; they don't label the items.", case=True),
Q('sec','yn', "You implement RLS on the Gold lakehouse SQL analytics endpoint. For each statement, select Yes if true.",
  ["RLS defined in the SQL analytics endpoint is enforced for T-SQL queries against the endpoint.","A user granted 'Read all Apache Spark data' (ReadAll) can bypass the SQL RLS by reading the Delta files with Spark.","Branch analysts should be workspace Contributors."],
  "YYN", "SQL-level security only governs the SQL endpoint; OneLake/Spark access bypasses it. Give analysts minimal access (e.g., share with ReadData or Viewer), not Contributor.", case=True),
Q('sec','s', "Some teams keep their own copies of the Gold tables and mark them as ready to share. Business users must be able to see that the Gold lakehouse, unlike those copies, was checked by authorized reviewers against the organization's quality standards. How should you meet the trusted lakehouse requirement?",
  ["Endorse the Gold lakehouse as Certified (by an authorized reviewer)","Add a description to the lakehouse","Pin it in the workspace","Apply DDM"],
  "A", "Certified means that a reviewer authorized by the organization confirmed that the item meets its quality standards. Promoted only says that the creators think the item is ready to share, so the copies could show it too. Master data marks the main source of certain business data, not a passed review.", case=True),
Q('alm','s', "A change was committed and synced in WB-Gold-Dev. How should it reach WB-Gold-Test?",
  ["Deploy Dev to Test in the deployment pipeline", "Deploy the Git branch to Test in the deployment pipeline", "Compare Dev with Test in the deployment pipeline", "Wait for the deployment pipeline to pick up the commit"],
  "A", "Per the requirement, Test/Prod are updated only via the deployment pipeline. A deployment copies the items of the Dev workspace to Test, and it is a separate step from the commit to Git.", case=True),

# ---- D1
Q('ws','s', "Spark jobs in a busy workspace are queued because interactive sessions reserve all cores. You want jobs admitted based on their minimum cores so more jobs run concurrently. Which Spark setting governs this?",
  ["'Reserve maximum cores for active Spark jobs' (turn it off for optimistic admission)","V-Order","High concurrency for pipelines","Starter pool node size"],
  "A", "By default Fabric uses optimistic admission (minimum cores). Reserving maximum cores reduces concurrency.", source="https://learn.microsoft.com/en-us/fabric/data-engineering/job-admission-management"),
Q('ws','s', "A workspace must run Spark, pipelines and warehouses. What must the workspace be assigned to?",
  ["A Fabric capacity (F SKU, or trial/P SKU)","Power BI Pro licenses for every member","Fabric (Free) licenses for every member","Premium Per User licenses for every member"],
  "A", "Fabric items require the workspace to be on a Fabric-enabled capacity; per-user licenses (Free, Pro, PPU) don't provision one.", source="https://learn.microsoft.com/en-us/fabric/enterprise/licenses"),
Q('alm','s', "In Dev, a notebook and a data pipeline have changed. Test needs the notebook today, but the data pipeline isn't finished and must not reach Test. Both workspaces are stages of a deployment pipeline. What should you do?",
  ["Use selective deployment: select the notebook in the deployment pipeline and deploy","Deploy all","Disconnect Git","Recreate the Test workspace"],
  "A", "Deployment pipelines support selecting specific items to deploy. What is committed to Git makes no difference, and deployment rules only change settings of the items that are deployed."),
Q('alm','yn', "A workspace in West Europe is connected to an Azure DevOps repo whose organization is in East US. An engineer changed five items but wants to commit only two of them, and a colleague edited one of the same notebooks directly in the branch. For each statement, select Yes if true.",
  ["You can commit a subset of changed items rather than all changes.","When the workspace and its Azure DevOps repo are in different regions, a tenant admin must allow export to other geographic locations.","An item that's modified in both the workspace and Git creates a conflict that must be resolved."],
  "YYY", "Selective commits are allowed; an Azure DevOps repo in another region needs the tenant's cross-geo export setting (GitHub doesn't); concurrent edits produce conflicts.", source="https://learn.microsoft.com/en-us/fabric/cicd/git-integration/git-integration-process", rev=2),
Q('sec','s', "A partner may view and share a specific report with others, but must not get workspace access. Which item permission should you include when sharing?",
  ["Reshare","Build only","Write","Contributor role"],
  "A", "Reshare lets recipients share the item further."),
Q('sec','s', "A masked column uses random(1, 100). A support engineer needs to see real values. What should you do?",
  ["GRANT UNMASK TO [engineer]", "Add the engineer as a workspace Viewer", "GRANT SELECT ON the table TO [engineer]", "GRANT VIEW DEFINITION TO [engineer]"],
  "A", "UNMASK permission shows real data for masked columns. Read access, from SELECT or from the Viewer role, isn't enough: the query runs, but the values stay masked."),
Q('sec','s', "The view sales.vSummary reads the table sales.Orders, and both have the same owner. Analysts have no permissions yet. They must be able to query the view and must get an error if they query the table. What should you do?",
  ["GRANT SELECT on the view and do not grant (or DENY) SELECT on the table","GRANT SELECT on the table only","Mask the view","Use RLS on the view"],
  "A", "Object-level security via ownership chaining allows view access without base table permissions: when the view and the table have the same owner, only the permission on the view is checked."),
Q('orch','s', "A pipeline must log the unique run identifier to an audit table. Which expression should you use?",
  ["@pipeline().RunId","@pipeline().parameters.RunId","@activity('x').RunId","@utcNow()"],
  "A", "@pipeline().RunId returns the current run ID; other system variables include TriggerTime and Pipeline."),
Q('orch','s', "A pipeline must run at 06:00 on weekdays and at 09:00 on Saturdays and Sundays, in the same time zone. Its logic must stay in a single pipeline that nobody copies. What should you configure?",
  ["Two schedules on the pipeline, one for weekdays and one for weekends", "One weekly schedule on all seven days, with the times 06:00 and 09:00", "One interval-based schedule that runs every 24 hours from 06:00", "One daily schedule that takes its start time from a pipeline parameter"],
  "A", "A pipeline can have up to 20 schedules, each with its own frequency, days and time, so a weekday schedule at 06:00 and a weekend schedule at 09:00 cover both without copying the pipeline. All the times of one weekly schedule apply to all its days, and an interval schedule starts at the same time every day.",
  source="https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-runs", rev=2,
  why=["Each schedule has its own days and time, and one pipeline can have several.", "Every time applies to every chosen day, so it would start twice a day.", "One interval schedule starts at the same time every day.", "Parameters are passed to a run once it starts; they can't set when it starts."]),
Q('orch','s', "Which is the strongest reason to choose a pipeline rather than only notebooks for a workflow?",
  ["You need low-code orchestration with built-in connectors, retries, dependencies and monitoring across many activities","You need custom Python transformations","You need ML model training","You need to use pandas"],
  "A", "Pipelines excel at orchestrating and moving data with no code."),
Q('orch','s', "A Copy activity fails now and then because the network drops for a few seconds. When you run it again by hand, it works. Which setting lets the pipeline recover on its own?",
  ["Retry = 3 and Retry interval = 60 on the activity","A Fail activity","Timeout = 3 minutes","ForEach batch count = 3"],
  "A", "Activity policy settings include retry and retry interval. With these values the activity runs again up to three times, 60 seconds apart, before it counts as failed."),

# ---- D2
Q('batch','s', "Dynamics 365 data in Dataverse must be available in Fabric without building ETL. What should you use?",
  ["Link to Microsoft Fabric from Dataverse (Dataverse shortcuts)","Dataflow Gen2 full refresh","Open mirroring","Eventstream"],
  "A", "Dataverse can link to Fabric, exposing tables through shortcuts with no copy pipeline."),
Q('batch','s', "A partner company has its own Fabric tenant. Its analysts must query three tables of your Gold lakehouse from a lakehouse in their tenant. The data must stay in your OneLake with no copies, and they must see your changes right away. What should you use?",
  ["External data sharing, accepted as a shortcut in their lakehouse","Mirroring of your lakehouse into a mirrored database in their tenant","A Copy job that writes the three tables to their OneLake every hour","A OneLake shortcut that they create directly to your lakehouse"],
  "A", "External data sharing shares tables or files in place with users in another Fabric tenant. The recipient accepts the share into one of their lakehouses, where it becomes a read-only OneLake shortcut to your live data, so nothing is copied. A Copy job makes copies that lag behind, mirroring brings external databases into Fabric, and an ordinary OneLake shortcut reaches items in its own tenant only.",
  source="https://learn.microsoft.com/en-us/fabric/governance/external-data-sharing-overview", rev=2,
  why=["Shares in place across tenants; they get a read-only shortcut to live data.", "Mirroring replicates external databases into Fabric; it doesn't publish a lakehouse to another tenant.", "A Copy job makes copies that lag behind the source.", "OneLake shortcuts reach items in their own tenant; another tenant needs an external data share."]),
Q('batch','yn', "A Dataflow Gen2 reloads three years of orders into a lakehouse table every night, and the refresh now takes hours although only recent days change. The source query has an OrderDate column, and the team wants incremental refresh. For each statement, select Yes if true.",
  ["The query must have a Date/DateTime column to filter on.","Incremental refresh processes only buckets that changed, based on the settings.","Incremental refresh is only possible when the destination is a CSV file."],
  "YYN", "Dataflow Gen2 incremental refresh requires a date column and supported destinations like lakehouse/warehouse."),
Q('batch','s', "You need to load data into an eventhouse from Parquet files already in OneLake, once, with no code. What should you use?",
  ["The Get data wizard in the KQL database with OneLake as the source","An update policy","A materialized view","A deployment pipeline"],
  "A", "Eventhouse Get data supports one-time/continuous ingestion from OneLake and other sources."),
Q('load','s', "A stream carries inserts and updates of customers. A Structured Streaming job must keep one row per customer, with the latest values, in a Delta table. What should you use?",
  ["foreachBatch(func) where func runs a Delta MERGE", "outputMode('update') with the Delta table as sink", "option('mergeSchema', 'true') on the stream writer", "dropDuplicates(['customer_id']) before an append to the table"],
  "A", "foreachBatch lets you run arbitrary batch logic like MERGE for each micro-batch. A Delta table as a streaming sink only appends rows or replaces the whole table."),
Q('load','s', "Which Spark SQL statement performs an upsert from staging into a Delta table?",
  ["MERGE INTO dim t USING stg s ON t.id = s.id WHEN MATCHED THEN UPDATE SET * WHEN NOT MATCHED THEN INSERT *","INSERT OVERWRITE dim SELECT * FROM stg","UPSERT INTO dim SELECT * FROM stg","REPLACE INTO dim SELECT * FROM stg"],
  "A", "Delta supports MERGE INTO with UPDATE SET * / INSERT *."),
Q('load','s', "Every night, you load a currency table of about 50 rows from a file that the finance team edits by hand. They change, add and remove lines, and nothing in the file shows what changed. The table must match the file after each load. Which pattern should you use?",
  ["Full load (overwrite) each run", "Append, then remove duplicate rows", "MERGE with update and insert clauses", "SCD Type 2 with row hashes"],
  "A", "Replacing 50 rows costs next to nothing, and it covers changed, new and removed lines without having to detect them. A MERGE would also need a clause that deletes the rows that are not in the source."),
Q('xf','s', "You read CSV files with PySpark and must use the header row and an explicit schema for performance. Which code is correct?",
  ["spark.read.option('header', True).schema(my_schema).csv('Files/raw/*.csv')","spark.read.csv('Files/raw', inferSchema=True, header=False)","spark.read.json('Files/raw/*.csv')","spark.table('Files/raw')"],
  "A", "Explicit schemas avoid the extra pass of schema inference."),
Q('xf','s', "In T-SQL you must return 0 instead of an error when dividing by a zero Quantity. Which expression should you use?",
  ["ISNULL(Amount / NULLIF(Quantity, 0), 0)","Amount / Quantity","TRY(Amount / Quantity)","Amount / ISNULL(Quantity, 0)"],
  "A", "NULLIF turns 0 into NULL (avoiding the error); ISNULL replaces the NULL result with 0."),
Q('xf','s', "In KQL you need one row per distinct combination of DeviceId and Status, keeping any one Timestamp. Which is correct?",
  ["T | summarize take_any(Timestamp) by DeviceId, Status","T | distinct *","T | take 1","T | count by Timestamp"],
  "A", "take_any() picks an arbitrary value per group, a cheap dedup approach."),
Q('xf','s', "A Silver table has customer rows without an email. A later step needs a value in every row of that column, and analysts must still be able to count the customers who had none. What should you do in PySpark?",
  ["withColumn('email_missing', F.col('email').isNull()) then fillna({'email': 'unknown'})","dropna()","distinct()","filter(F.col('email').isNotNull()) only"],
  "A", "Flag first, then fill to keep rows and track data quality. The order matters, and only isNull() finds missing values: a comparison with None is never true."),
Q('stream','s', "You need to react whenever an item is created or deleted in a Fabric workspace by sending the event to an eventhouse. Which eventstream source should you use?",
  ["Fabric workspace item events","Azure Event Hubs","Sample data","Azure SQL CDC"],
  "A", "Eventstream supports Fabric system events such as workspace item events, OneLake events and job events."),
Q('stream','s', "In an eventstream you need, at every incoming event, the count of events in the preceding 5 minutes. Which window type is designed for this?",
  ["Sliding","Tumbling","Session","Snapshot"],
  "A", "Sliding windows are evaluated when events occur, covering the preceding window length."),
Q('stream','m2', "A company streams logs and telemetry at high volume and picks an engine for each planned job. Which two jobs are a better fit for Eventstream + Eventhouse (KQL) than for Spark structured streaming? Each correct answer is a complete solution.",
  ["Ad-hoc, sub-second queries over billions of recent log events", "No-code ingestion and routing of events with simple filters and aggregates", "Updating existing rows of a lakehouse table from every batch of new events", "Parsing a proprietary binary log format with an in-house Java library", "Keeping custom state per device, with timeouts set in Python code"],
  "AB", "KQL/eventstream are ideal for low-latency analytics and no-code routing; Spark fits your own code and libraries, custom state and MERGE logic."),
Q('stream','s', "An eventhouse table Clicks (UserId, Timestamp) holds web clicks. A user's session ends after 30 minutes without a click, and no session may last longer than 4 hours. You need each click tagged with the start time of its session. Which KQL should you use?",
  ["Clicks | sort by UserId asc, Timestamp asc | extend SessionStart = row_window_session(Timestamp, 4h, 30m, UserId != prev(UserId))","Clicks | summarize SessionStart = min(Timestamp) by UserId, bin(Timestamp, 30m)","Clicks | sort by UserId asc, Timestamp asc | extend SessionStart = row_window_session(Timestamp, 30m, 4h, UserId != prev(UserId, 1))","Clicks | extend SessionStart = bin(Timestamp, 4h) | summarize count() by UserId, SessionStart"],
  "A", "row_window_session() runs over rows sorted by user and time and returns the start of the session each row belongs to. Its second argument is the longest a session may last from its first row (4h), the third is the longest gap between neighbouring rows (30m), and the last one restarts the session when the user changes. Swapping the two timespans caps every session at 30 minutes, and bin() makes fixed buckets rather than sessions.",
  source="https://learn.microsoft.com/en-us/kusto/query/row-window-session-function?view=microsoft-fabric", rev=2,
  why=["Sorted rows, 4-hour maximum length, 30-minute maximum gap, restart per user.", "Fixed 30-minute buckets aren't sessions.", "The timespans are swapped, so sessions would be capped at 30 minutes.", "Fixed 4-hour buckets ignore the inactivity gap."]),

# ---- D3
Q('err','s', "A Lookup activity reads a control table and the pipeline silently processes only part of the list when the table grew to 8,000 rows. What is the cause?",
  ["Lookup returns at most 5,000 rows (and 4 MB); page the query or use a different approach","ForEach can't iterate more than 1,000 items","The pipeline timed out","The gateway is offline"],
  "A", "The Lookup activity is capped at 5,000 rows/4 MB of output."),
Q('err','s', "Two Spark jobs run MERGE on the same Delta table at the same time, and one fails with ConcurrentAppendException. What should you do?",
  ["Make the writes target disjoint partitions (explicit partition predicates) or serialize/retry the jobs","Disable Delta logging","Run VACUUM","Use CSV"],
  "A", "Delta's optimistic concurrency fails conflicting writes; separate partitions or retries resolve it. With partitions, the MERGE condition must name the partition, so that each job reads only its own files."),
Q('err','s', "A Spark job definition written in Python failed, and its run details show only a short error message. Where do you find the full Python stack trace?",
  ["The driver logs (stderr) in the Spark application details from the monitoring hub","Capacity Metrics app","Query insights","Deployment pipeline history"],
  "A", "Driver stdout/stderr logs contain the Python exceptions, since the driver runs the main program. The Livy and prelaunch logs cover the steps before it."),
Q('err','s', "An eventstream source shows status 'Inactive' and no data flows, even though the Event Hub receives data. What should you do first?",
  ["Check the source connection (credentials/consumer group) and activate/resume the source","Increase eventhouse retention","Recreate the workspace","Enable V-Order"],
  "A", "Inactive sources usually indicate connection/auth issues or a paused source. Throughput, retention and the destination's mapping only matter once the source delivers events."),
Q('err','s', "A KQL query fails with a low-memory/partial query failure while joining two large tables. What should you do?",
  ["Filter both sides first and put the smaller table on the left side of the join (or use hint.strategy=shuffle)","Increase the retention period","Disable the cache","Use contains instead of has"],
  "A", "KQL joins work best with the smaller table on the left and early filters; shuffle strategy helps high-cardinality keys."),
Q('err','s', "A Dataflow Gen2 that used to refresh in 5 minutes now takes 2 hours after a new custom column step was added early in the query. What is the most likely cause?",
  ["The step broke query folding, so all source data is pulled before filtering","The gateway was upgraded","Staging was enabled","The destination is a lakehouse"],
  "A", "A custom column often can't be translated to the source's language. The steps after it, such as filters, then run in the dataflow on all the rows instead of at the source."),
Q('mon','s', "You must be alerted when a KPI in a Power BI report visual (daily failed transactions) exceeds 100. What should you use?",
  ["An Activator alert on the visual", "A failure notification for the model's refresh", "An email subscription to the report", "An Activator rule on model refresh events"],
  "A", "Activator can create alerts directly from Power BI visuals: it checks the value against your condition. A subscription only sends the report on a schedule."),
Q('mon','s', "Many semantic models on a capacity refresh early each morning, and several now finish late or time out. As the capacity admin, you need to see for the whole capacity which scheduled refreshes start in each 30-minute slot of the week and which ones run over into the next slot. What should you use?",
  ["The Refresh summary page in the admin portal, Schedule view","The refresh history of each semantic model, opened one by one","The monitoring hub, filtered to semantic model refreshes","The compute page of the Fabric Capacity Metrics app"],
  "A", "The Refresh summary page in the admin portal has a Schedule view that splits the week into 30-minute slots. For capacities you administer, it shows the refresh time booked in each slot, including refreshes whose average duration spills into the next slot, and lists the refreshes behind each slot. Per-model history and the monitoring hub list runs, not booked time per slot, and the Capacity Metrics app shows capacity unit use, not refresh schedules.",
  source="https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-summaries", rev=2,
  why=["Schedule view shows booked refresh time per 30-minute slot across the capacity.", "Per-model history shows one model's runs, not overlaps across the capacity.", "The hub lists runs; it doesn't show booked time per slot.", "Metrics show capacity unit use, not refresh schedules."]),
Q('mon','s', "A notebook cell reads a lakehouse table into a DataFrame and splits it with `randomSplit([0.8, 0.2], seed=42)` to build training and test sets. When the cell runs, a Spark advisor warning appears in the cell output, and reruns with the same seed give different split counts, with some rows in both sets. What should you do?",
  ["Cache the DataFrame before calling randomSplit so each split reads the same data","Raise spark.sql.shuffle.partitions so that each of the splits gets more partitions","Move the split into its own session that runs in high concurrency mode for notebooks","Replace the fixed seed with a new random value on every run of the cell"],
  "A", "The Spark advisor shows real-time info, warnings and errors in the notebook cell output. Its randomSplit warning explains that each split re-reads and re-sorts the DataFrame, so a change in partitioning or order between reads can duplicate or drop rows even with the same seed; caching the DataFrame first (or repartitioning on columns) removes the problem. More shuffle partitions or another session don't make the re-reads consistent, and a changing seed makes the results less repeatable, not more.",
  source="https://learn.microsoft.com/en-us/fabric/data-engineering/spark-advisor-introduction", rev=2,
  why=["Caching makes every split sample the same data, as the advisor recommends.", "More partitions don't make each re-read return the same order.", "Session sharing doesn't change how randomSplit re-reads the data.", "A new seed each run makes results less repeatable, not consistent."]),
Q('opt','s', "A Copy activity moves 500 GB of files between two cloud stores. Both stores could deliver more than it uses. Which settings can make it faster?",
  ["Intelligent throughput optimization (ITO) and degree of copy parallelism","Retry interval","Activity timeout","Fault tolerance"],
  "A", "ITO (formerly DIUs) and parallel copies increase copy throughput. ITO, intelligent throughput optimization, is the compute the copy gets; parallelism is the number of threads that read and write."),
Q('opt','s', "A Spark DataFrame df is ready to be written, but its 2 GB are spread over 4,000 partitions. You want about 16 files, with as little data movement between executors as possible. What should you use for the write?",
  ["df.coalesce(16)", "option('maxRecordsPerFile', …)", "df.repartition(16)", "spark.sql.shuffle.partitions = 16"],
  "A", "coalesce reduces partitions without a full shuffle: it puts existing partitions together. repartition(16) gives the same number of files, but moves all the rows."),
Q('opt','s', "Spark doesn't broadcast a 50 MB dimension table, causing a shuffle join. What can you adjust?",
  ["Increase spark.sql.autoBroadcastJoinThreshold above 50 MB (or use a broadcast hint)","Lower shuffle partitions to 1","Disable AQE","Use collect()"],
  "A", "The default auto-broadcast threshold (10 MB) is too low; raise it or hint broadcast."),
Q('opt','s', "A KQL query computes the same expensive subquery twice in a join. What should you use to evaluate it once?",
  ["materialize()","take","project-away","render"],
  "A", "materialize() caches a subquery result for reuse within the query."),
Q('opt','s', "An eventhouse table Metrics serves a multitenant dashboard. TenantId is a string column with about 50,000 distinct values, and nearly every query filters TenantId == one tenant over the last day. Queries still scan most of the day's data. What should you do?",
  ["Set a partitioning policy with a hash partition key on TenantId", "Set a partitioning policy with a datetime key on the ingestion time", "Create a materialized view that keeps the latest row per TenantId", "Extend the table's caching policy so more data stays hot"],
  "A", "A hash partition key on a string column with at least 10,000 distinct values is the documented case for frequent equality filters, such as TenantId in a multitenant table: each tenant's rows end up in the same extents, so a query can skip the rest. Extents are already organized by ingestion time by default, a view with the latest row per tenant drops the rest of the day, and a longer hot cache doesn't reduce what each query scans.",
  source="https://learn.microsoft.com/en-us/kusto/management/partitioning-policy?view=microsoft-fabric", rev=2,
  why=["Groups each tenant's rows into the same extents, so filters skip the rest.", "Data is already organized by ingestion time by default.", "The dashboard shows a day of data, and the view has one row for each tenant.", "Hot cache speeds reads but doesn't cut what each query scans."]),
Q('opt','yn', "A team moving from SQL Server to a Fabric warehouse plans to create indexes and statistics by hand on every table, and to load data with thousands of single-row INSERT statements each hour. For each statement, select Yes if true.",
  ["The warehouse automatically creates statistics on columns used in queries.","You must manually create indexes for each table to get good performance.","Large set-based loads are more efficient than many small transactions."],
  "YNY", "Fabric warehouse auto-manages statistics and has no user-created indexes; bulk loads beat trickle inserts."),
Q('ws','m2', "All notebooks of a workspace should run with the same setup. You create an environment and make it the workspace default. Which two can you configure in the environment? Each correct answer is a complete solution.",
  ["Spark properties and compute settings", "Public and custom libraries", "Managed private endpoints for the sessions", "The default lakehouse of the notebooks", "High concurrency mode for notebooks"],
  "AB", "Environments hold runtime, Spark compute/properties and libraries, plus small resource files. The default lakehouse belongs to each notebook, and high concurrency and private endpoints to the workspace."),
Q('err','s', "COPY INTO a warehouse fails with a 403 error when it reads from an ADLS Gen2 account that is behind a firewall. The same user can read the files from the company network. What should you do?",
  ["Use trusted workspace access (workspace identity + resource instance rule) or a credential with network access","Add FIRSTROW = 2","Switch to NVARCHAR","Increase MAXERRORS"],
  "A", "The user has access, so the 403 comes from the storage firewall. Trusted workspace access lets the identity of a chosen workspace through that firewall, and COPY INTO can use it."),
Q('mon','s', "An Azure SQL database is mirrored to Fabric, and a report misses today's rows of one table. Where can you see that table's status and how many of its rows have arrived?",
  ["Its Monitor replication page", "The lineage view of the workspace", "The queryinsights views of the SQL endpoint", "The run history in the monitoring hub"],
  "A", "Mirroring exposes replication status and rows replicated per table, with the time of the last completed sync."),
]

# Interactive-format questions (ordering, dropdowns in code), each with its own source.
from formats import FOR_EXAM
QS += FOR_EXAM(5)

# Dropped to keep the exam at 50 questions after the format questions were added (overlapping topics).
DROP = [15, 22, 24]
