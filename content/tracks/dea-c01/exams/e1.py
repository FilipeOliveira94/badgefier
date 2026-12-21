from common import Q

# Every question cites the specific public AWS page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"

TITLE = "Practice Exam 1"
CASE_NAME = ""
CASE = ""

D = "https://docs.aws.amazon.com/"
KDS = D + "streams/latest/dev/key-concepts.html"
KDSSIZE = D + "streams/latest/dev/how-do-i-size-a-stream.html"
EFO = D + "streams/latest/dev/enhanced-consumers.html"
FH = D + "firehose/latest/dev/what-is-this-service.html"
FHCONV = D + "firehose/latest/dev/record-format-conversion.html"
FHPART = D + "firehose/latest/dev/dynamic-partitioning.html"
DMSCDC = D + "dms/latest/userguide/CHAP_Task.CDC.html"
APPFLOW = D + "appflow/latest/userguide/what-is-appflow.html"
DATASYNC = D + "datasync/latest/userguide/what-is-datasync.html"
MSK = D + "msk/latest/developerguide/what-is-msk.html"
BOOKMARK = D + "glue/latest/dg/monitor-continuations.html"
GLUESCALE = D + "glue/latest/dg/auto-scaling.html"
EMRS = D + "emr/latest/EMR-Serverless-UserGuide/emr-serverless.html"
LAMBDALIM = D + "lambda/latest/dg/gettingstarted-limits.html"
CTAS = D + "athena/latest/ug/ctas.html"
SFNERR = D + "step-functions/latest/dg/concepts-error-handling.html"
SFNMAP = D + "step-functions/latest/dg/state-map-distributed.html"
MWAA = D + "mwaa/latest/userguide/what-is-mwaa.html"
EBS3 = D + "AmazonS3/latest/userguide/EventBridge.html"
CLASSES = D + "AmazonS3/latest/userguide/storage-class-intro.html"
LIFE = D + "AmazonS3/latest/userguide/object-lifecycle-mgmt.html"
INTEL = D + "AmazonS3/latest/userguide/intelligent-tiering.html"
TTL = D + "amazondynamodb/latest/developerguide/TTL.html"
DDBKEY = D + "amazondynamodb/latest/developerguide/bp-partition-key-design.html"
DIST = D + "redshift/latest/dg/c_choosing_dist_sort.html"
SORT = D + "redshift/latest/dg/t_Sorting_data.html"
RSLOAD = D + "redshift/latest/dg/c_loading-data-best-practices.html"
SPECTRUM = D + "redshift/latest/dg/c-using-spectrum.html"
RSMV = D + "redshift/latest/dg/materialized-view-overview.html"
SHARE = D + "redshift/latest/dg/datashare-overview.html"
CRAWLER = D + "glue/latest/dg/add-crawler.html"
PROJ = D + "athena/latest/ug/partition-projection.html"
MSCK = D + "athena/latest/ug/msck-repair-table.html"
ATHPERF = D + "athena/latest/ug/performance-tuning.html"
WG = D + "athena/latest/ug/workgroups-manage-queries-control-costs.html"
SPICE = D + "quicksight/latest/user/spice.html"
FED = D + "athena/latest/ug/connect-to-a-data-source.html"
INSIGHTS = D + "AmazonCloudWatch/latest/logs/AnalyzingLogData.html"
GLUEEB = D + "glue/latest/dg/automating-awsglue-with-cloudwatch-events.html"
CTDATA = D + "awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html"
GDQ = D + "glue/latest/dg/glue-data-quality.html"
BREW = D + "databrew/latest/dg/what-is.html"
ROTATE = D + "secretsmanager/latest/userguide/rotating-secrets.html"
ROLES = D + "IAM/latest/UserGuide/id_roles.html"
EVAL = D + "IAM/latest/UserGuide/reference_policies_evaluation-logic.html"
LFFILTER = D + "lake-formation/latest/dg/data-filtering.html"
LFTAG = D + "lake-formation/latest/dg/tag-based-access-control.html"
SSEKMS = D + "AmazonS3/latest/userguide/UsingKMSEncryption.html"
S3SEC = D + "AmazonS3/latest/userguide/security-best-practices.html"
MACIE = D + "macie/latest/user/what-is-macie.html"
ZEROETL = D + "redshift/latest/mgmt/zero-etl-using.html"
PII = D + "glue/latest/dg/detect-PII.html"
S3EVENT = D + "AmazonS3/latest/userguide/EventNotifications.html"
CONCSCALE = D + "redshift/latest/dg/concurrency-scaling.html"
RSSTREAM = D + "redshift/latest/dg/materialized-view-streaming-ingestion.html"

QS = [
# ---------------- domain 1: ingestion and transformation (17)
Q('ingest', 's', "Clickstream events must land in S3 as Parquet within a few minutes, with no consumer code to write or servers to manage. Which service should you use?",
  ["Amazon Data Firehose with record format conversion", "Kinesis Data Streams with a custom consumer on EC2", "AWS DMS with an S3 target", "AWS DataSync from the web servers"],
  "A", "Firehose buffers and delivers to S3 without consumer code and can convert JSON to Parquet using a Glue schema.", source=FHCONV,
  why=["Managed delivery plus Parquet conversion.", "You'd write and run the consumer yourself.", "DMS replicates databases, not clickstreams.", "DataSync moves files in bulk, not event streams."]),
Q('ingest', 's', "A Kinesis data stream returns ProvisionedThroughputExceededException for one partition key that carries most of the traffic. What should you do first?",
  ["A higher-cardinality partition key", "A longer stream retention period in hours", "A second consumer application on the stream", "Synchronous writes in the producer code"],
  "A", "Records with the same key go to one shard; a hot key overloads that shard no matter how many shards exist.", source=KDSSIZE,
  why=["Spreads the load over shards.", "Retention affects how long data is kept, not write capacity.", "Consumers don't change write throughput.", "Synchronous writes don't add shard capacity."]),
Q('ingest', 's', "Five independent applications read the same Kinesis data stream and are throttling each other on reads. What should you use?",
  ["Enhanced fan-out consumers", "A larger record size", "Firehose in front of the stream", "A shorter retention period"],
  "A", "Enhanced fan-out gives each registered consumer its own dedicated read throughput per shard.", source=EFO,
  why=["Dedicated throughput per consumer.", "Record size doesn't add read capacity.", "Firehose is a delivery service, not shared-read relief.", "Retention doesn't affect read throughput."]),
Q('ingest', 's', "An on-premises PostgreSQL database must be replicated to S3, including ongoing inserts, updates and deletes. Which service and mode should you use?",
  ["AWS DMS with full load plus CDC", "AWS DataSync with a daily task", "Amazon AppFlow with a schedule", "AWS Glue crawler on the database"],
  "A", "DMS full load + change data capture copies existing data, then streams changes from the transaction log.", source=DMSCDC,
  why=["Initial copy plus ongoing changes.", "DataSync copies files, not database changes.", "AppFlow targets SaaS applications.", "Crawlers catalog schemas; they don't copy data."]),
Q('ingest', 's', "Salesforce opportunity data must be loaded into S3 every hour with no code. Which service should you use?",
  ["Amazon AppFlow", "AWS DMS", "Amazon Kinesis Data Streams", "AWS Snowball Edge"],
  "A", "AppFlow transfers data from SaaS applications such as Salesforce to AWS services on a schedule or event.", source=APPFLOW,
  why=["SaaS-to-AWS flows without code.", "DMS replicates databases, not SaaS APIs.", "You'd have to write the producer.", "Snowball is for offline bulk transfers."]),
Q('ingest', 'm2', "Which two services can deliver streaming records into Amazon Redshift with minimal custom code? Each correct answer is a complete solution.",
  ["Redshift streaming ingestion from Kinesis Data Streams", "Amazon Data Firehose with a Redshift destination", "AWS DataSync", "AWS Glue crawler", "Amazon Macie"],
  "AB", "Redshift can ingest directly from Kinesis/MSK into a materialized view, and Firehose can deliver to Redshift (via S3 and COPY).", source=RSSTREAM,
  why=["Native streaming ingestion.", "Managed delivery to Redshift.", "File transfer service.", "Catalogs data; doesn't load it.", "Finds PII; doesn't load data."]),
Q('xform', 's', "A nightly Glue ETL job reads new JSON files from an S3 prefix but reprocesses all files every run. What should you enable?",
  ["Job bookmarks", "Auto scaling", "Flex execution", "A Glue crawler schedule"],
  "A", "Job bookmarks track processed data so each run reads only new files.", source=BOOKMARK,
  why=["Remembers what was processed.", "Changes worker count, not input selection.", "Flex lowers cost for non-urgent jobs.", "Crawlers update the catalog; they don't filter job input."]),
Q('xform', 's', "A Glue Spark job's workload varies greatly from day to day. You want it to use only as many workers as it needs. What should you enable?",
  ["Auto scaling for the Glue job", "Job bookmarks", "A larger number of fixed workers", "Glue DataBrew"],
  "A", "Glue auto scaling adds and removes workers based on the job's parallelism.", source=GLUESCALE,
  why=["Workers scale with demand.", "Bookmarks select input, not capacity.", "Fixed workers waste capacity on light days.", "DataBrew is a separate visual tool."]),
Q('xform', 's', "Data engineers want to run Spark jobs without managing clusters, using EMR features and runtimes. Which option fits?",
  ["Amazon EMR Serverless", "Amazon EMR on EC2 with a long-running cluster", "AWS Lambda", "Amazon Redshift Serverless"],
  "A", "EMR Serverless runs Spark and Hive jobs without provisioning or managing clusters.", source=EMRS,
  why=["EMR runtimes, no cluster to manage.", "You'd manage the cluster.", "Lambda isn't a Spark runtime.", "Redshift runs SQL, not Spark jobs."]),
Q('xform', 's', "Uploaded CSV files of up to 2 GB are validated and converted as they arrive. Some files take 40 minutes to process. Why is AWS Lambda a poor fit for these files?",
  ["Invocations are capped at 15 minutes", "Synchronous payloads are capped at 6 MB", "Concurrency defaults to 1,000 per Region", "Memory is capped at 10,240 MB a function"],
  "A", "Lambda's maximum timeout is 900 seconds (15 minutes), so a 40-minute file can't finish. The other limits are real but don't block this job: the function reads the file from S3 rather than receiving it in the payload, and a 2 GB file fits in the memory limit.", source=LAMBDALIM,
  why=["A 40-minute run can't finish within the 900-second timeout.", "The S3 event carries only the object's key; the function reads the file from S3.", "Limits how many files run at once, not how long one may run.", "A 2 GB file fits in memory; the runtime is the problem."]),
Q('xform', 's', "Analysts want to turn a large CSV table in Athena into partitioned Parquet with one SQL statement. What should they use?",
  ["CREATE TABLE AS SELECT (CTAS)", "MSCK REPAIR TABLE", "A Glue crawler on the CSV location", "INSERT INTO an existing CSV table"],
  "A", "Athena CTAS writes query results in a chosen format and partitioning to S3.", source=CTAS,
  why=["Converts and partitions in one statement.", "Only loads partition metadata.", "Crawlers don't convert data.", "Keeps the data as CSV."]),
Q('orch', 's', "A Step Functions workflow calls an API that sometimes returns a throttling error. The step should be retried with increasing delays. What should you add?",
  ["A Retry field with BackoffRate on that state", "A Catch field that ends the workflow", "A Wait state after the call", "A Choice state on the HTTP status"],
  "A", "Retry with IntervalSeconds, MaxAttempts and BackoffRate retries with exponential backoff.", source=SFNERR,
  why=["Built-in backoff retries.", "Catch handles failure; it doesn't retry.", "A fixed wait after the call doesn't retry it.", "Choice routes; it doesn't retry."]),
Q('orch', 's', "A workflow must process each of 2 million S3 objects listed in a manifest, in parallel, with Step Functions. Which state should you use?",
  ["Distributed Map", "Parallel with one branch per object", "Choice with a rule per prefix", "Pass with the manifest as input"],
  "A", "Distributed Map runs large-scale parallel iterations over items such as S3 objects.", source=SFNMAP,
  why=["Massive parallel iteration.", "Fixed branches, not per-item iteration.", "Branching only.", "Passes input through."]),
Q('orch', 's', "The team has 200 Apache Airflow DAGs with custom operators. It wants AWS to run and patch the scheduler and workers, and it won't rewrite the DAGs. What should they use?",
  ["Amazon MWAA", "AWS Glue workflows", "Airflow on Amazon EKS", "AWS Step Functions"],
  "A", "Amazon Managed Workflows for Apache Airflow runs existing Airflow DAGs, with custom plugins and requirements, on infrastructure AWS operates. Airflow on EKS keeps the DAGs but leaves patching to the team; Glue workflows and Step Functions would mean rewriting every DAG.", source=MWAA,
  why=["Managed Airflow: the DAGs run as they are, and AWS operates the environment.", "Chains Glue jobs and crawlers; every DAG would be rewritten.", "Runs the DAGs, but the team patches Airflow and the cluster.", "A different workflow language; every DAG would be rewritten."]),
Q('orch', 's', "A Glue workflow must start as soon as a file arrives under a specific S3 prefix. What should you use?",
  ["An EventBridge rule on Object Created events", "A cron schedule that runs every minute", "A Glue crawler with a daily schedule", "CloudTrail Insights on the bucket's API calls"],
  "A", "S3 can send events to EventBridge, and rules can start Glue workflows or Step Functions.", source=EBS3,
  why=["Event-driven start.", "Polling wastes runs and adds delay.", "Daily is not 'as soon as'.", "Insights detects unusual API activity."]),
Q('prog', 's', "Pipeline resources (Glue jobs, Step Functions, IAM roles) must be promoted from a dev account to a prod account, with every change reviewed in a pull request and no differences between accounts. What should you use?",
  ["Infrastructure as code with AWS CloudFormation or AWS CDK", "AWS Config rules that compare the resources in both accounts", "AWS Backup plans that copy the resources between accounts", "AWS Resource Explorer to find and replicate the dev resources"],
  "A", "IaC templates live in source control, so changes go through review, and the same template deploys the same resources to each account. Config evaluates resources, Backup protects data, and Resource Explorer only searches.", source="https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html",
  why=["Templates are reviewed in source control and deploy the same resources everywhere.", "Config evaluates resources against rules; it doesn't create them.", "Backup protects data such as volumes and tables, not pipeline definitions.", "Resource Explorer searches resources; it can't copy or deploy them."]),
Q('prog', 's', "A Redshift SQL query must return each customer's most recent order. Which construct is the most direct way?",
  ["ROW_NUMBER() per customer, newest first, keep 1", "GROUP BY customer_id with MAX(order_id) only", "SELECT DISTINCT customer_id FROM orders", "UNION ALL of all orders per customer"],
  "A", "A window function ranks orders per customer; filtering rn = 1 keeps the latest full row.", source="https://docs.aws.amazon.com/redshift/latest/dg/r_WF_ROW_NUMBER.html",
  why=["Latest full row per customer.", "MAX(order_id) isn't necessarily the latest and drops other columns.", "Returns only IDs.", "Combines sets; doesn't pick latest."]),

# ---------------- domain 2: data store management (13)
Q('store', 's', "A gaming app needs single-digit-millisecond reads and writes of player profiles by player ID at any scale. Which store fits?",
  ["Amazon DynamoDB", "Amazon Redshift", "Amazon S3 with Athena", "Amazon RDS for MySQL with read replicas"],
  "A", "DynamoDB is a key-value store with consistent low latency at any scale.", source=DDBKEY,
  why=["Key-value at scale, low latency.", "Analytics warehouse, not point lookups.", "Athena queries take seconds.", "Relational scaling is harder at very large scale."]),
Q('store', 's', "Analysts run complex joins and aggregations over 50 TB with many concurrent BI users. Which service fits best?",
  ["Amazon Redshift", "Amazon DynamoDB", "Amazon OpenSearch Service", "Amazon Aurora PostgreSQL"],
  "A", "Redshift is a columnar, massively parallel data warehouse built for large analytical SQL and BI concurrency. Aurora is a row-store OLTP database, and OpenSearch aggregates search indexes but has no relational joins.", source=DIST,
  why=["Columnar, parallel warehouse for analytical SQL at this scale.", "Key-value access; no joins.", "Search and log aggregations; no relational joins.", "Row-store OLTP engine; 50 TB analytical scans and joins aren't its job."]),
Q('store', 's', "Aurora MySQL transactional data must be available in Redshift for analytics within seconds, without building ETL pipelines. What should you use?",
  ["An Aurora zero-ETL integration", "A nightly AWS Glue job", "Athena federated query every hour", "DataSync copies of Aurora snapshots"],
  "A", "Zero-ETL integrations replicate Aurora data into Redshift in near real time with no pipeline code.", source=ZEROETL,
  why=["Near real time, no pipeline.", "Nightly isn't seconds and is a pipeline.", "Federated queries don't replicate.", "DataSync doesn't read database snapshots into Redshift."]),
Q('store', 's', "Redshift users need to query years of historical data stored in S3 alongside warehouse tables without loading it. What should you use?",
  ["Redshift Spectrum external tables", "COPY the history into Redshift tables first", "DynamoDB global tables for the history", "S3 Select from each client application"],
  "A", "Spectrum queries data in S3 through external tables defined in the Data Catalog.", source=SPECTRUM,
  why=["Query S3 from Redshift.", "Loading is what must be avoided.", "Unrelated to S3 history.", "Client-side filtering, not joins with warehouse tables."]),
Q('catalog', 's', "New daily partitions written to S3 don't appear in Athena query results until someone runs a crawler. The partition path is always dt=YYYY-MM-DD. What should you do?",
  ["Configure partition projection on the table", "Increase the crawler's worker count", "Convert the files to CSV", "Grant Athena more IAM permissions"],
  "A", "Partition projection computes partitions from configuration, so no catalog updates are needed for predictable paths.", source=PROJ,
  why=["No metadata updates needed.", "Crawlers don't have worker counts to fix this.", "Format isn't the issue.", "Permissions don't add partitions."]),
Q('catalog', 's', "You added partitions to S3 using Hive-style paths and need Athena to load them into the catalog once, right now. Which statement should you run?",
  ["MSCK REPAIR TABLE", "OPTIMIZE TABLE", "VACUUM", "SHOW PARTITIONS"],
  "A", "MSCK REPAIR TABLE scans the table location and adds Hive-style partitions to the catalog.", source=MSCK,
  why=["Adds discovered partitions.", "Compacts Iceberg tables.", "Removes old Iceberg files.", "Lists, doesn't add."]),
Q('catalog', 's', "A data lake team wants table schemas in the Glue Data Catalog to be created and updated automatically as new datasets land in S3. What should they use?",
  ["A scheduled Glue crawler", "Amazon Macie", "AWS Config rules", "S3 Inventory reports"],
  "A", "Crawlers infer schemas and create or update catalog tables.", source=CRAWLER,
  why=["Infers and updates schemas.", "Finds sensitive data.", "Checks configuration compliance.", "Lists objects; no schemas."]),
Q('lifecycle', 's', "Logs are read often for 30 days, rarely for a year, and must then be kept 7 years for compliance with retrieval within 12 hours. What is the most cost-effective setup?",
  ["Lifecycle: Standard → Standard-IA → Deep Archive → expire", "Keep every object in S3 Standard for 7 years", "Move objects to Glacier Instant Retrieval on day one", "Expire every object after 30 days"],
  "A", "Lifecycle transitions match access frequency; Deep Archive retrieves within 12 hours at the lowest cost.", source=LIFE,
  why=["Matches access pattern and retention.", "Most expensive option.", "Instant retrieval costs more than needed and frequent reads cost extra early on.", "Breaks the 7-year retention."]),
Q('lifecycle', 's', "Access patterns for a dataset are unknown and change over time. You want S3 to move objects between access tiers automatically. Which storage class should you use?",
  ["S3 Intelligent-Tiering", "S3 One Zone-IA", "S3 Glacier Flexible Retrieval", "S3 Express One Zone"],
  "A", "Intelligent-Tiering monitors access and moves objects between tiers automatically.", source=INTEL,
  why=["Automatic tiering.", "Single AZ, fixed infrequent tier.", "Archive tier, slow retrieval.", "High-performance single-AZ class."]),
Q('lifecycle', 's', "Session records in DynamoDB must be deleted automatically 24 hours after creation, at no extra write cost. What should you use?",
  ["DynamoDB Time to Live on an expiry attribute", "A Lambda function that scans and deletes hourly", "S3 lifecycle rules", "DynamoDB Streams"],
  "A", "TTL deletes items after the timestamp in the chosen attribute, without consuming write capacity.", source=TTL,
  why=["Automatic, free deletes.", "Scans and deletes cost capacity.", "S3 rules don't apply to DynamoDB.", "Streams capture changes; they don't delete."]),
Q('model', 's', "Two large Redshift tables are frequently joined on customer_id. How should you distribute them?",
  ["KEY on customer_id for both", "ALL distribution for both tables", "EVEN distribution for both tables", "KEY distribution on different columns"],
  "A", "Distributing both tables on the join key co-locates matching rows and avoids redistribution at join time.", source=DIST,
  why=["Co-located joins.", "ALL is for small tables; copying large tables to every node is costly.", "EVEN causes redistribution for joins.", "Different keys don't co-locate."]),
Q('model', 's', "Most Redshift queries filter a fact table on a date range. What should you define?",
  ["A sort key on the date column", "A distribution key on the date column", "ALL distribution", "An IDENTITY column"],
  "A", "Sort keys let zone maps skip blocks outside the range.", source=SORT,
  why=["Range filters skip blocks.", "Date distribution can cause skew and doesn't help range scans.", "Copies the table to all nodes.", "Generates values; no filtering benefit."]),
Q('model', 'm2', "Analysts use Athena on three years of clickstream data stored as JSON in S3. Most queries filter on one event date and read 4 of 60 columns. Which two changes make the queries faster and cheaper? Each correct answer is part of the solution.",
  ["Store data in a columnar format such as Parquet", "Partition data by columns used in WHERE clauses", "Query through a view that selects only the 4 columns", "Set a per-query data usage limit on the workgroup", "Turn on S3 Transfer Acceleration for the bucket"],
  "AB", "Athena bills and spends time on the bytes it scans. Partitioning on the event date lets it skip every other day, and a columnar format such as Parquet lets it read only the 4 columns. A view over JSON still reads whole records, and a workgroup limit cancels big queries instead of making them smaller.", source=ATHPERF,
  why=["Athena reads only the columns a query uses.", "A filter on the partition column skips the other dates.", "Over JSON, Athena still reads whole records; a view only hides columns.", "Cancels queries past the limit; doesn't reduce what they scan.", "Speeds long-distance uploads to S3, not Athena reads."]),

# ---------------- domain 3: operations and support (11)
Q('ops', 's', "A daily Glue job must run only after two other Glue jobs both succeed, with no extra services. What should you use?",
  ["A Glue workflow with a conditional trigger on both jobs", "Two EventBridge schedules five minutes apart", "A Lambda function that sleeps until both finish", "Amazon Macie"],
  "A", "Glue workflows chain crawlers and jobs with triggers that can wait for multiple jobs.", source="https://docs.aws.amazon.com/glue/latest/dg/workflows_overview.html",
  why=["Dependency-aware Glue chaining.", "Time offsets don't guarantee success order.", "Sleeping Lambdas are fragile and limited to 15 minutes.", "Unrelated security service."]),
Q('ops', 's', "Every uploaded image's metadata must be written to DynamoDB immediately after upload. What is the simplest design?",
  ["An S3 event notification to Lambda", "An hourly Glue job that lists the whole bucket", "A Redshift COPY command every hour", "An Athena query on a schedule"],
  "A", "S3 event notifications can invoke Lambda for each new object.", source=S3EVENT,
  why=["Immediate, per object.", "Hourly is not immediate.", "Redshift isn't the target.", "Athena doesn't write to DynamoDB."]),
Q('ops', 's', "A Glue job should notify the on-call team whenever a run fails. What should you configure?",
  ["An EventBridge rule on FAILED job state to SNS", "A CloudTrail trail with S3 data events for the job", "A Glue crawler over the job's CloudWatch log files", "A larger Glue worker type and more retries for the job"],
  "A", "Glue emits job state change events to EventBridge; a rule can route failures to SNS.", source=GLUEEB,
  why=["Event-driven failure alert.", "Audits API calls; doesn't alert on job state.", "Crawlers catalog data.", "Capacity doesn't notify anyone."]),
Q('analyze', 's', "Teams share an Athena account. Finance wants each team's query costs separated and runaway queries capped. What should you use?",
  ["Athena workgroups with per-query data usage limits", "One IAM user per team with the same settings", "A larger Athena instance", "QuickSight SPICE"],
  "A", "Workgroups separate query history, costs and settings, and can enforce data-scanned limits.", source=WG,
  why=["Cost separation and limits.", "IAM users don't cap scans or separate costs.", "Athena is serverless; no instances.", "A BI cache, not cost control for Athena."]),
Q('analyze', 's', "QuickSight dashboards over Athena are slow and each refresh scans a lot of data. Dashboards can be up to one hour stale. What should you do?",
  ["Import the data into SPICE and refresh it hourly", "Switch the dashboards to direct query every minute", "Move the data to Glacier", "Use larger fonts in the dashboard"],
  "A", "SPICE is QuickSight's in-memory engine; scheduled refreshes avoid scanning Athena on every view.", source=SPICE,
  why=["Fast in-memory dashboards.", "More scans, more cost.", "Glacier is for archives.", "Not a performance change."]),
Q('analyze', 's', "Analysts need to join S3 data with a table in an on-premises-connected RDS database in a single Athena query, without copying it. What should they use?",
  ["Athena federated query", "A Glue crawler on the RDS database", "S3 Select on each object", "DynamoDB Streams"],
  "A", "Federated query uses Lambda-based connectors to query external sources such as RDS from Athena.", source=FED,
  why=["Queries other stores in place.", "Crawling doesn't enable querying RDS data.", "Filters one S3 object.", "Unrelated to RDS."]),
Q('monitor', 's', "You need to search Glue job logs from the last week for a specific error message and count occurrences per day. What should you use?",
  ["CloudWatch Logs Insights", "AWS Config with a custom rule", "S3 Inventory", "IAM Access Analyzer findings"],
  "A", "Logs Insights runs queries over CloudWatch log groups, including filtering and aggregation.", source=INSIGHTS,
  why=["Query and aggregate logs.", "Tracks configuration.", "Lists objects.", "Analyzes access policies."]),
Q('monitor', 's', "Security asks who downloaded objects from a sensitive S3 bucket last month. What must be enabled to answer this?",
  ["CloudTrail data events for the bucket", "CloudTrail management events only", "S3 Transfer Acceleration", "S3 Inventory"],
  "A", "Object-level operations such as GetObject are data events, which must be enabled separately.", source=CTDATA,
  why=["Logs object-level reads.", "Management events don't include GetObject.", "Speeds uploads; no logging.", "Lists objects; not who read them."]),
Q('monitor', 's', "A Redshift cluster slows down at month-end when many BI users query at once. You need extra capacity only during the spikes. What should you enable?",
  ["Concurrency scaling", "A larger node type permanently", "Spectrum", "Data sharing"],
  "A", "Concurrency scaling adds transient capacity for bursts of concurrent queries.", source=CONCSCALE,
  why=["Extra capacity for bursts.", "Pays for peak all month.", "Queries S3; doesn't add concurrency.", "Shares data; doesn't add capacity for this cluster's queries."]),
Q('quality', 's', "A pipeline must stop loading a batch when more than 1% of customer_id values are null. Rules should be declared, not hand-coded. What should you use?",
  ["Glue Data Quality rules in the job", "Amazon Macie", "A CloudWatch dashboard of null counts", "S3 Object Lock"],
  "A", "Glue Data Quality evaluates DQDL rules such as completeness thresholds and can fail the job.", source=GDQ,
  why=["Declarative quality rules.", "Finds PII.", "Visualizes metrics; doesn't validate data.", "Prevents deletion."]),
Q('quality', 's', "Business analysts want to profile a dataset and build cleaning steps visually without writing code. What should they use?",
  ["AWS Glue DataBrew", "Amazon EMR", "AWS Step Functions", "Amazon Kinesis Data Streams"],
  "A", "DataBrew offers visual profiling and transformation recipes.", source=BREW,
  why=["Visual, no-code prep.", "Code-first Spark.", "Orchestration.", "Streaming ingestion."]),

# ---------------- domain 4: security and governance (9)
Q('authn', 's', "A Glue job connects to an RDS database. The password must not be stored in the job script and must rotate automatically. What should you use?",
  ["AWS Secrets Manager with rotation enabled", "Environment variables in the job", "A plaintext file in S3", "Hard-coded credentials in a shared library"],
  "A", "Secrets Manager stores credentials and rotates them with a rotation function; jobs read them at run time.", source=ROTATE,
  why=["Stored securely, rotated.", "Visible in configuration and not rotated.", "Plaintext.", "Hard-coded secrets leak."]),
Q('authn', 's', "A Lambda function must write to a DynamoDB table in the same account. Security forbids long-lived credentials anywhere, even in a secret store. How should the function get its AWS credentials?",
  ["An execution role with DynamoDB permissions", "IAM user access keys kept in Secrets Manager", "A resource-based policy on the function allowing PutItem", "A Cognito identity pool that vends temporary credentials"],
  "A", "Lambda assumes its execution role when it runs and gets temporary credentials for the role's permissions. A function's resource-based policy only controls who may invoke it, and Cognito identity pools give credentials to end users of an app, not to a function.", source=D + "lambda/latest/dg/lambda-intro-execution-role.html",
  why=["Temporary credentials for the role's permissions, issued on every run.", "Access keys are long-lived, which the rule forbids even inside a secret store.", "A function's resource-based policy says who may invoke it, not what it may call.", "Identity pools issue credentials to app users, not to a Lambda function."]),
Q('authz', 's', "Analysts query a Glue Catalog table through Athena but must not see the ssn column. Other columns are fine. What should you use?",
  ["Lake Formation column permissions", "An S3 bucket policy on the table's data", "A KMS key policy on the data key", "A CloudTrail trail for the account"],
  "A", "Lake Formation grants can include or exclude specific columns for catalog tables.", source=LFFILTER,
  why=["Hides the column for those principals.", "Bucket policies can't hide a column inside files.", "Controls decryption of whole objects.", "Audits; doesn't restrict."]),
Q('authz', 's', "Hundreds of tables are classified by sensitivity. You want to grant analysts access to all 'public' tables, including future ones, with one grant. What should you use?",
  ["Lake Formation LF-Tags", "A separate IAM policy for each table", "An S3 Access Point for each table", "Athena workgroups per sensitivity"],
  "A", "LF-TBAC grants on tags, so new tables with the tag are covered automatically.", source=LFTAG,
  why=["Grant by tag, scales to new tables.", "Doesn't scale.", "Network/path access, not catalog tags.", "Cost and settings, not permissions."]),
Q('authz', 's', "An IAM policy allows s3:GetObject on a bucket, and an SCP for the account explicitly denies s3:GetObject on that bucket. What is the result?",
  ["Access is denied", "Access is allowed", "Access is allowed only from the console", "It depends on which policy was attached last"],
  "A", "An explicit deny in any applicable policy overrides allows.", source=EVAL,
  why=["Explicit deny wins.", "The deny overrides the allow.", "Console access follows the same evaluation.", "Order of attachment doesn't matter."]),
Q('encrypt', 's', "Data in S3 must be encrypted at rest with keys the security team controls, with an audit trail of every key use. What should you use?",
  ["SSE-KMS with a customer managed key", "SSE-S3", "No encryption, with a private bucket", "Client-side compression"],
  "A", "SSE-KMS uses KMS keys you control via key policies, and key usage is logged in CloudTrail.", source=SSEKMS,
  why=["Customer control plus audit.", "AWS-managed keys; no customer control or per-use audit.", "Not encrypted.", "Compression isn't encryption."]),
Q('encrypt', 's', "All requests to a bucket must use TLS. What should you add?",
  ["Deny aws:SecureTransport = false", "S3 Transfer Acceleration", "Default SSE-S3 encryption", "S3 Versioning"],
  "A", "Denying non-TLS requests with the aws:SecureTransport condition enforces encryption in transit.", source=S3SEC,
  why=["Enforces HTTPS.", "Speeds transfers.", "At-rest encryption, not in transit.", "Keeps versions."]),
Q('audit', 's', "You must find which S3 buckets contain personal data such as passport numbers. What should you use?",
  ["Amazon Macie", "Amazon Inspector", "AWS Shield", "Amazon GuardDuty"],
  "A", "Macie uses managed data identifiers to discover sensitive data in S3.", source=MACIE,
  why=["Discovers PII in S3.", "Scans workloads for vulnerabilities.", "DDoS protection.", "Threat detection from activity logs."]),
Q('audit', 's', "A Glue job must mask email addresses before writing data to a shared analytics bucket. What is the most direct option?",
  ["Glue sensitive data detection with masking", "Amazon Macie", "S3 Object Lock", "A CloudTrail trail on the bucket"],
  "A", "Glue can detect PII in columns and redact or hash it during ETL.", source=PII,
  why=["Detect and mask in the pipeline.", "Finds PII; doesn't transform data in the pipeline.", "Prevents deletion.", "Audits API calls."]),
]
