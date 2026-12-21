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
  "A", "Mirrored Azure Databricks catalog surfaces Unity Catalog tables in Fabric via shortcuts, without copying data.", case=True),
Q('sec','s', "How should you meet the classification requirement for WB-Risk?",
  ["Apply the Confidential sensitivity label to the items (or use a default label) and rely on downstream inheritance","Endorse items as Certified","Put WB-Risk in its own domain only","Use DDM on all columns"],
  "A", "Sensitivity labels classify items and are inherited by downstream content such as reports.", case=True),
Q('sec','yn', "You implement RLS on the Gold lakehouse SQL analytics endpoint. For each statement, select Yes if true.",
  ["RLS defined in the SQL analytics endpoint is enforced for T-SQL queries against the endpoint.","A user granted 'Read all Apache Spark data' (ReadAll) can bypass the SQL RLS by reading the Delta files with Spark.","Branch analysts should be workspace Contributors."],
  "YYN", "SQL-level security only governs the SQL endpoint; OneLake/Spark access bypasses it. Give analysts minimal access (e.g., share with ReadData or Viewer), not Contributor.", case=True),
Q('sec','s', "How should you meet the trusted lakehouse requirement?",
  ["Endorse the Gold lakehouse as Certified (by an authorized reviewer)","Add a description to the lakehouse","Pin it in the workspace","Apply DDM"],
  "A", "Certification signals official, trusted content.", case=True),
Q('alm','s', "A change was committed and synced in WB-Gold-Dev. How should it reach WB-Gold-Test?",
  ["Deploy Dev to Test in the deployment pipeline","Connect WB-Gold-Test to the same branch and commit","Copy items manually","Run a notebook that clones items"],
  "A", "Per the requirement, Test/Prod are updated only via the deployment pipeline.", case=True),

# ---- D1
Q('ws','s', "Spark jobs in a busy workspace are queued because interactive sessions reserve all cores. You want jobs admitted based on their minimum cores so more jobs run concurrently. Which Spark setting governs this?",
  ["'Reserve maximum cores for active Spark jobs' (turn it off for optimistic admission)","V-Order","High concurrency for pipelines","Starter pool node size"],
  "A", "By default Fabric uses optimistic admission (minimum cores). Reserving maximum cores reduces concurrency.", source="https://learn.microsoft.com/en-us/fabric/data-engineering/job-admission-management"),
Q('ws','s', "A workspace must run Spark, pipelines and warehouses. What must the workspace be assigned to?",
  ["A Fabric capacity (F SKU, or trial/P SKU)","Power BI Pro licenses for every member","Fabric (Free) licenses for every member","Premium Per User licenses for every member"],
  "A", "Fabric items require the workspace to be on a Fabric-enabled capacity; per-user licenses (Free, Pro, PPU) don't provision one.", source="https://learn.microsoft.com/en-us/fabric/enterprise/licenses"),
Q('alm','s', "You need to deploy only one changed notebook from Dev to Test, leaving other items untouched. What should you do?",
  ["Use selective deployment: select the notebook in the deployment pipeline and deploy","Deploy all","Disconnect Git","Recreate the Test workspace"],
  "A", "Deployment pipelines support selecting specific items to deploy."),
Q('alm','yn', "For each statement about Git integration, select Yes if true.",
  ["You can commit a subset of changed items rather than all changes.","When the workspace and its Azure DevOps repo are in different regions, a tenant admin must allow export to other geographic locations.","An item that's modified in both the workspace and Git creates a conflict that must be resolved."],
  "YYY", "Selective commits are allowed; an Azure DevOps repo in another region needs the tenant's cross-geo export setting (GitHub doesn't); concurrent edits produce conflicts.", source="https://learn.microsoft.com/en-us/fabric/cicd/git-integration/git-integration-process", rev=2),
Q('sec','s', "A partner may view and share a specific report with others, but must not get workspace access. Which item permission should you include when sharing?",
  ["Reshare","Build only","Write","Contributor role"],
  "A", "Reshare lets recipients share the item further."),
Q('sec','s', "A masked column uses random(1, 100). A support engineer needs to see real values. What should you do?",
  ["GRANT UNMASK TO [engineer]","Drop the column","Add them to RLS","DENY SELECT"],
  "A", "UNMASK permission shows real data for masked columns."),
Q('sec','s', "Analysts must query view sales.vSummary but not the underlying table sales.Orders directly. What should you do?",
  ["GRANT SELECT on the view and do not grant (or DENY) SELECT on the table","GRANT SELECT on the table only","Mask the view","Use RLS on the view"],
  "A", "Object-level security via ownership chaining allows view access without base table permissions."),
Q('orch','s', "A pipeline must log the unique run identifier to an audit table. Which expression should you use?",
  ["@pipeline().RunId","@pipeline().parameters.RunId","@activity('x').RunId","@utcNow()"],
  "A", "@pipeline().RunId returns the current run ID; other system variables include TriggerTime and Pipeline."),
Q('orch','s', "A pipeline must run when a file is created in a lakehouse Files folder, without polling. What should you configure?",
  ["An event-based trigger on OneLake file events (via Activator/Real-Time hub) that runs the pipeline","A schedule every minute","A tumbling window","A Wait in an Until loop"],
  "A", "OneLake events can trigger pipelines when files are created."),
Q('orch','s', "Which is the strongest reason to choose a pipeline rather than only notebooks for a workflow?",
  ["You need low-code orchestration with built-in connectors, retries, dependencies and monitoring across many activities","You need custom Python transformations","You need ML model training","You need to use pandas"],
  "A", "Pipelines excel at orchestrating and moving data with no code."),
Q('orch','s', "A Copy activity sometimes fails due to transient network issues. You want it to try again automatically up to 3 times, 60 seconds apart. What should you configure?",
  ["Retry = 3 and Retry interval = 60 on the activity","A Fail activity","Timeout = 3 minutes","ForEach batch count = 3"],
  "A", "Activity policy settings include retry and retry interval."),

# ---- D2
Q('batch','s', "Dynamics 365 data in Dataverse must be available in Fabric without building ETL. What should you use?",
  ["Link to Microsoft Fabric from Dataverse (Dataverse shortcuts)","Dataflow Gen2 full refresh","Open mirroring","Eventstream"],
  "A", "Dataverse can link to Fabric, exposing tables through shortcuts with no copy pipeline."),
Q('batch','s', "You need to replicate inserts, updates and deletes from a CDC-enabled Azure SQL table into a lakehouse on a schedule with a no-code tool. What should you use?",
  ["Copy job with CDC (change data capture) mode","Dataflow Gen2 with append and incremental refresh","A shortcut","A deployment pipeline"],
  "A", "Copy job supports CDC-based replication, including deletes."),
Q('batch','yn', "You configure incremental refresh on a Dataflow Gen2. For each statement, select Yes if true.",
  ["The query must have a Date/DateTime column to filter on.","Incremental refresh processes only buckets that changed, based on the settings.","Incremental refresh is only possible when the destination is a CSV file."],
  "YYN", "Dataflow Gen2 incremental refresh requires a date column and supported destinations like lakehouse/warehouse."),
Q('batch','s', "You need to load data into an eventhouse from Parquet files already in OneLake, once, with no code. What should you use?",
  ["The Get data wizard in the KQL database with OneLake as the source","An update policy","A materialized view","A deployment pipeline"],
  "A", "Eventhouse Get data supports one-time/continuous ingestion from OneLake and other sources."),
Q('load','s', "A streaming source sends inserts and updates. You must upsert each micro-batch into a Delta table. What should you use?",
  ["foreachBatch(func) where func runs a Delta MERGE","writeStream.outputMode('append') to the Delta table","trigger(once=True) only","df.write.mode('overwrite') in a loop"],
  "A", "foreachBatch lets you run arbitrary batch logic like MERGE for each micro-batch."),
Q('load','s', "Which Spark SQL statement performs an upsert from staging into a Delta table?",
  ["MERGE INTO dim t USING stg s ON t.id = s.id WHEN MATCHED THEN UPDATE SET * WHEN NOT MATCHED THEN INSERT *","INSERT OVERWRITE dim SELECT * FROM stg","UPSERT INTO dim SELECT * FROM stg","REPLACE INTO dim SELECT * FROM stg"],
  "A", "Delta supports MERGE INTO with UPDATE SET * / INSERT *."),
Q('load','s', "A 50-row currency dimension is reloaded nightly from a source that has no modified-date column and no change tracking. Only current values are needed. Which pattern should you use?",
  ["Full load (overwrite) each run","Watermark-based incremental","CDC with Copy job","SCD Type 2 with hashing"],
  "A", "With no modified-date column a watermark can't find changes, and with no change tracking CDC isn't available; a tiny table that only needs current values is simplest to overwrite in full."),
Q('xf','s', "You read CSV files with PySpark and must use the header row and an explicit schema for performance. Which code is correct?",
  ["spark.read.option('header', True).schema(my_schema).csv('Files/raw/*.csv')","spark.read.csv('Files/raw', inferSchema=True, header=False)","spark.read.json('Files/raw/*.csv')","spark.table('Files/raw')"],
  "A", "Explicit schemas avoid the extra pass of schema inference."),
Q('xf','s', "In T-SQL you must return 0 instead of an error when dividing by a zero Quantity. Which expression should you use?",
  ["ISNULL(Amount / NULLIF(Quantity, 0), 0)","Amount / Quantity","TRY(Amount / Quantity)","Amount / ISNULL(Quantity, 0)"],
  "A", "NULLIF turns 0 into NULL (avoiding the error); ISNULL replaces the NULL result with 0."),
Q('xf','s', "In KQL you need one row per distinct combination of DeviceId and Status, keeping any one Timestamp. Which is correct?",
  ["T | summarize take_any(Timestamp) by DeviceId, Status","T | distinct *","T | take 1","T | count by Timestamp"],
  "A", "take_any() picks an arbitrary value per group, a cheap dedup approach."),
Q('xf','s', "A Silver table has customer rows where email is missing. Downstream joins need a non-null value, and you must flag these rows. What should you do in PySpark?",
  ["withColumn('email_missing', F.col('email').isNull()) then fillna({'email': 'unknown'})","dropna()","distinct()","filter(F.col('email').isNotNull()) only"],
  "A", "Flag first, then fill to keep rows and track data quality."),
Q('stream','s', "You need to react whenever an item is created or deleted in a Fabric workspace by sending the event to an eventhouse. Which eventstream source should you use?",
  ["Fabric workspace item events","Azure Event Hubs","Sample data","Azure SQL CDC"],
  "A", "Eventstream supports Fabric system events such as workspace item events, OneLake events and job events."),
Q('stream','s', "In an eventstream you need, at every incoming event, the count of events in the preceding 5 minutes. Which window type is designed for this?",
  ["Sliding","Tumbling","Session","Snapshot"],
  "A", "Sliding windows are evaluated when events occur, covering the preceding window length."),
Q('stream','m2', "You choose a streaming engine. Which two scenarios best fit Eventstream + Eventhouse (KQL) rather than Spark structured streaming? Each correct answer is a complete solution.",
  ["Ad-hoc, sub-second queries over billions of recent log events","No-code ingestion and routing of events with simple filters and aggregates","Complex stateful processing with custom Python libraries","Training an ML model on streaming data","Writing results with MERGE into Delta tables with custom logic"],
  "AB", "KQL/eventstream are ideal for low-latency analytics and no-code routing; Spark fits custom code, ML and MERGE logic."),
Q('stream','s', "In KQL you need a count of events per 10-minute tumbling window. Which is correct?",
  ["T | summarize count() by bin(Timestamp, 10m)","T | summarize count() by Timestamp","T | top 10 by Timestamp","T | extend w = 10m"],
  "A", "bin() produces fixed, non-overlapping (tumbling) buckets."),

# ---- D3
Q('err','s', "A Lookup activity reads a control table and the pipeline silently processes only part of the list when the table grew to 8,000 rows. What is the cause?",
  ["Lookup returns at most 5,000 rows (and 4 MB); page the query or use a different approach","ForEach can't iterate more than 1,000 items","The pipeline timed out","The gateway is offline"],
  "A", "The Lookup activity is capped at 5,000 rows/4 MB of output."),
Q('err','s', "Two Spark jobs write to the same Delta table partition concurrently and one fails with ConcurrentAppendException. What should you do?",
  ["Make the writes target disjoint partitions (explicit partition predicates) or serialize/retry the jobs","Disable Delta logging","Run VACUUM","Use CSV"],
  "A", "Delta's optimistic concurrency fails conflicting writes; separate partitions or retries resolve it."),
Q('err','s', "A Spark application failed. You need the Python stack trace from the driver. Where should you look?",
  ["The driver logs (stderr) in the Spark application details from the monitoring hub","Capacity Metrics app","Query insights","Deployment pipeline history"],
  "A", "Driver stdout/stderr logs contain the Python exceptions."),
Q('err','s', "An eventstream source shows status 'Inactive' and no data flows, even though the Event Hub receives data. What should you do first?",
  ["Check the source connection (credentials/consumer group) and activate/resume the source","Increase eventhouse retention","Recreate the workspace","Enable V-Order"],
  "A", "Inactive sources usually indicate connection/auth issues or a paused source."),
Q('err','s', "A KQL query fails with a low-memory/partial query failure while joining two large tables. What should you do?",
  ["Filter both sides first and put the smaller table on the left side of the join (or use hint.strategy=shuffle)","Increase the retention period","Disable the cache","Use contains instead of has"],
  "A", "KQL joins work best with the smaller table on the left and early filters; shuffle strategy helps high-cardinality keys."),
Q('err','s', "A Dataflow Gen2 that used to refresh in 5 minutes now takes 2 hours after a new custom column step was added early in the query. What is the most likely cause?",
  ["The step broke query folding, so all source data is pulled before filtering","The gateway was upgraded","Staging was enabled","The destination is a lakehouse"],
  "A", "Non-foldable steps before filters prevent pushing work to the source."),
Q('mon','s', "You must be alerted when a KPI in a Power BI report visual (daily failed transactions) exceeds 100. What should you use?",
  ["An Activator alert on the visual","Capacity Metrics app with an email alert","A Fail activity","Git integration"],
  "A", "Activator can create alerts directly from Power BI visuals."),
Q('mon','s', "You want to find which notebooks consumed the most capacity units in the past 14 days. What should you use?",
  ["Microsoft Fabric Capacity Metrics app","Notebook cell outputs","OneLake catalog","Spark UI for a single run"],
  "A", "Capacity Metrics shows CU consumption per item over the last 14 days."),
Q('mon','s', "In the monitoring hub you need to see only failed runs of pipelines in the last 24 hours. What should you do?",
  ["Filter by item type = Pipeline, status = Failed and time range","Open each pipeline's JSON","Query Git history","Use the Capacity Metrics app"],
  "A", "The monitoring hub supports filtering by type, status, time and more."),
Q('opt','s', "A pipeline Copy activity between cloud stores is slow; the throughput is limited. Which setting can you increase?",
  ["Intelligent throughput optimization (ITO) and degree of copy parallelism","Retry interval","Activity timeout","Fault tolerance"],
  "A", "ITO (formerly DIUs) and parallel copies increase copy throughput."),
Q('opt','s', "A Spark job writes a 2 GB result into 4,000 files. You want roughly 16 files without a full shuffle. What should you use before writing?",
  ["df.coalesce(16)","df.repartition(4000)","df.cache()","df.distinct()"],
  "A", "coalesce reduces partitions without a full shuffle."),
Q('opt','s', "Spark doesn't broadcast a 50 MB dimension table, causing a shuffle join. What can you adjust?",
  ["Increase spark.sql.autoBroadcastJoinThreshold above 50 MB (or use a broadcast hint)","Lower shuffle partitions to 1","Disable AQE","Use collect()"],
  "A", "The default auto-broadcast threshold (10 MB) is too low; raise it or hint broadcast."),
Q('opt','s', "A KQL query computes the same expensive subquery twice in a join. What should you use to evaluate it once?",
  ["materialize()","take","project-away","render"],
  "A", "materialize() caches a subquery result for reuse within the query."),
Q('opt','s', "A lakehouse table is filtered mainly on country (20 values) and order_date. Which layout is most appropriate?",
  ["Partition by a low-cardinality column (e.g., year/month of order_date or country) and use OPTIMIZE/Z-ORDER for other filters","Partition by order_id","Partition by customer_id and order_id","No layout changes and VACUUM daily"],
  "A", "Partition on low-cardinality columns and use Z-order for additional selective columns."),
Q('opt','yn', "For each statement about warehouse performance, select Yes if true.",
  ["The warehouse automatically creates statistics on columns used in queries.","You must manually create indexes for each table to get good performance.","Large set-based loads are more efficient than many small transactions."],
  "YNY", "Fabric warehouse auto-manages statistics and has no user-created indexes; bulk loads beat trickle inserts."),
Q('ws','m2', "Which two can be configured in a Fabric environment item? Each correct answer is a complete solution.",
  ["Spark properties and compute settings","Public and custom libraries","Workspace role assignments","Domain membership","Sensitivity labels for the workspace"],
  "AB", "Environments hold runtime, Spark compute/properties and libraries."),
Q('err','s', "COPY INTO a warehouse fails with a 403 error reading from a firewall-protected ADLS Gen2 account. What should you do?",
  ["Use trusted workspace access (workspace identity + resource instance rule) or a credential with network access","Add FIRSTROW = 2","Switch to NVARCHAR","Increase MAXERRORS"],
  "A", "403 indicates authorization/network blocking; configure trusted access or appropriate credentials."),
Q('mon','s', "You need to check whether an Azure SQL mirrored database is replicating and how many rows were replicated per table. Where should you look?",
  ["Its Monitor replication page","Spark history server","Query insights in another warehouse","Deployment pipeline compare"],
  "A", "Mirroring exposes replication status and rows replicated per table."),
]

# Interactive-format questions (ordering, dropdowns in code), each with its own source.
from formats import FOR_EXAM
QS += FOR_EXAM(5)

# Dropped to keep the exam at 50 questions after the format questions were added (overlapping topics).
DROP = [15, 22, 24]
