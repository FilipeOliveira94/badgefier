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
Q('ingest', 's', "Most records written to a 20-shard Kinesis data stream carry the same partition key. One shard rejects writes with ProvisionedThroughputExceededException while the others stay almost idle. What solves this?",
  ["A higher-cardinality partition key", "On-demand capacity mode for the stream", "Twice as many shards in the stream", "Enhanced fan-out for the consumers"],
  "A", "Records with the same key go to one shard, so a hot key overloads that shard no matter how many shards exist or which capacity mode the stream uses. A key with many different values spreads the records.", source=KDSSIZE,
  why=["Spreads the load over shards.", "It adapts to uneven load, but not when a single key exceeds a shard's limits.", "One key value still maps to one shard, whatever the shard count.", "Gives consumers more read throughput; the rejected calls are writes."]),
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
Q('xform', 's', "A team runs Spark and Hive jobs on Amazon EMR and wants to keep the EMR runtimes. It no longer wants to create, size or patch any cluster. Which option fits?",
  ["Amazon EMR Serverless", "AWS Batch jobs on AWS Fargate", "AWS Glue ETL jobs", "Amazon EMR on EKS"],
  "A", "EMR Serverless runs Spark and Hive jobs on EMR runtimes and handles the capacity itself. EMR on EKS keeps the EMR runtimes too, but needs an EKS cluster that you look after.", source=EMRS,
  why=["EMR runtimes, no cluster to manage.", "No servers to manage, but Batch runs containers and has no EMR runtime.", "No cluster either, but Glue uses its own Spark runtime and doesn't run Hive jobs.", "Uses EMR runtimes, but the team keeps the EKS cluster underneath."]),
Q('xform', 's', "Uploaded CSV files of up to 2 GB are validated and converted as they arrive. Some files take 40 minutes to process. Why is an on-demand AWS Lambda function a poor fit for these files?",
  ["Invocations are capped at 30 minutes", "Synchronous payloads are capped at 6 MB", "Concurrency defaults to 1,000 per Region", "Memory is capped at 10,240 MB a function"],
  "A", "The maximum timeout of an on-demand function is 1,800 seconds (30 minutes; it was 15 before November 2026), so a 40-minute file can't finish. The other limits are real but don't block this job: the function reads the file from S3 rather than receiving it in the payload, and a 2 GB file fits in the memory limit.", source=LAMBDALIM,
  why=["A 40-minute run can't finish within the 1,800-second timeout.", "The S3 event carries only the object's key; the function reads the file from S3.", "Limits how many files run at once, not how long one may run.", "A 2 GB file fits in memory; the runtime is the problem."], rev=2),
Q('xform', 's', "An Athena table reads 2 TB of CSV files in S3. Analysts want the same rows in a new Parquet table, partitioned by month, and they want to get there with a single SQL statement. What should they use?",
  ["CREATE TABLE AS SELECT (CTAS)", "UNLOAD in Parquet format", "CREATE EXTERNAL TABLE", "INSERT INTO a Parquet table"],
  "A", "CTAS creates the table and writes the query results in the chosen format and partitions, all in one statement. UNLOAD writes the same files without a table, and INSERT INTO adds rows to a table that already exists.", source=CTAS,
  why=["Converts and partitions in one statement.", "Writes partitioned Parquet files but creates no table.", "Defines a table over files that exist; it converts nothing.", "The Parquet table must exist first, which takes another statement."]),
Q('orch', 's', "A Step Functions task calls a partner API that throttles requests for a few seconds at busy times. The workflow should get past these errors by itself, waiting longer before each new attempt. What should you add?",
  ["A Retry field with BackoffRate on that state", "A redrive of the failed execution", "A Catch field that points back to that state", "A longer TimeoutSeconds value on that state"],
  "A", "A retrier waits IntervalSeconds, then multiplies the wait by BackoffRate for each new attempt, up to MaxAttempts. Catch moves the workflow to another state after an error, and a redrive restarts an execution that has already failed.", source=SFNERR,
  why=["Built-in backoff retries.", "Someone has to start it, after the whole run has failed.", "Would call the API again at once; Catch has no delay setting.", "Limits how long the task may run; it repeats nothing."]),
Q('orch', 's', "A manifest in S3 lists 2 million objects. A Step Functions workflow must process every object on its own, up to 1,000 at the same time. Which state should it use?",
  ["Distributed Map", "Parallel with many branches", "Task with .sync", "Map in Inline mode"],
  "A", "Distributed Map reads items such as an S3 manifest and runs each one in a child workflow, up to 10,000 at a time. Inline Map stops at 40 concurrent iterations.", source=SFNMAP,
  why=["Massive parallel iteration.", "Runs the branches written in the definition, not one per object.", "Starts one job and waits for it; it doesn't go through a list.", "Runs at most 40 iterations at once, all in the parent's history."]),
Q('orch', 's', "The team has 200 Apache Airflow DAGs with custom operators. It wants AWS to run and patch the scheduler and workers, and it won't rewrite the DAGs. What should they use?",
  ["Amazon MWAA", "AWS Glue workflows", "Airflow on Amazon EKS", "AWS Step Functions"],
  "A", "Amazon Managed Workflows for Apache Airflow runs existing Airflow DAGs, with custom plugins and requirements, on infrastructure AWS operates. Airflow on EKS keeps the DAGs but leaves patching to the team; Glue workflows and Step Functions would mean rewriting every DAG.", source=MWAA,
  why=["Managed Airflow: the DAGs run as they are, and AWS operates the environment.", "Chains Glue jobs and crawlers; every DAG would be rewritten.", "Runs the DAGs, but the team patches Airflow and the cluster.", "A different workflow language; every DAG would be rewritten."]),
Q('orch', 's', "A Glue workflow must start as soon as a file arrives under a specific S3 prefix. What should you use?",
  ["An EventBridge rule on Object Created events", "A cron schedule that runs every minute", "A Glue crawler with a daily schedule", "CloudTrail Insights on the bucket's API calls"],
  "A", "S3 can send events to EventBridge, and rules can start Glue workflows or Step Functions.", source=EBS3,
  why=["Event-driven start.", "Polling wastes runs and adds delay.", "Daily is not 'as soon as'.", "Insights detects unusual API activity."]),
Q('prog', 's', "A team creates Glue jobs, Step Functions workflows and IAM roles by hand, first in a dev account and then in prod. The two accounts have drifted apart. From now on every change must be reviewed in a pull request and reach both accounts in the same form. What should the team adopt?",
  ["Infrastructure as code with AWS CloudFormation or AWS CDK", "AWS Config conformance packs deployed to both accounts", "Git integration in AWS Glue Studio for all the ETL jobs", "AWS RAM resource shares from the dev account to prod"],
  "A", "Templates live in source control, so a change goes through review, and the same template deploys the same resources to each account. Glue's Git integration covers only the Glue jobs, and Config rules only report differences.", source="https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html",
  why=["Templates are reviewed in source control and deploy the same resources everywhere.", "Evaluate resources against rules; they don't deploy the pipeline.", "Syncs Glue jobs with a repository, but not the workflows or the roles.", "RAM shares Glue catalogs, databases and tables, not these three resources."]),
Q('prog', 's', "In Redshift, analysts need one row per customer, with every column of that customer's most recent order. Which construct gives this most directly?",
  ["ROW_NUMBER() per customer, newest first, keep 1", "MAX(order_date) with GROUP BY customer_id", "DISTINCT ON (customer_id), newest first", "LAST_VALUE() over each customer's orders"],
  "A", "ROW_NUMBER() ranks each customer's orders by date, and keeping only number 1 leaves the latest full row. DISTINCT ON does this in PostgreSQL, but Redshift doesn't have it.", source="https://docs.aws.amazon.com/redshift/latest/dg/r_WF_ROW_NUMBER.html",
  why=["Latest full row per customer.", "Returns the latest date, without the order's other columns.", "PostgreSQL syntax; Redshift's SELECT list has no DISTINCT ON.", "A window function returns a value for every row, so every order stays."]),

# ---------------- domain 2: data store management (13)
Q('store', 's', "A gaming app needs single-digit-millisecond reads and writes of player profiles by player ID at any scale. Which store fits?",
  ["Amazon DynamoDB", "Amazon Redshift", "Amazon S3 with Athena", "Amazon RDS for MySQL with read replicas"],
  "A", "DynamoDB is a key-value store with consistent low latency at any scale.", source=DDBKEY,
  why=["Key-value at scale, low latency.", "Analytics warehouse, not point lookups.", "Athena queries take seconds.", "Relational scaling is harder at very large scale."]),
Q('store', 's', "Analysts run complex joins and aggregations over 50 TB with many concurrent BI users. Which service fits best?",
  ["Amazon Redshift", "Amazon DynamoDB", "Amazon OpenSearch Service", "Amazon Aurora PostgreSQL"],
  "A", "Redshift is a columnar, massively parallel data warehouse built for large analytical SQL and BI concurrency. Aurora is a row-store OLTP database, and OpenSearch aggregates search indexes but has no relational joins.", source=DIST,
  why=["Columnar, parallel warehouse for analytical SQL at this scale.", "Key-value access; no joins.", "Search and log aggregations; no relational joins.", "Row-store OLTP engine; 50 TB analytical scans and joins aren't its job."]),
Q('store', 's', "Analysts in Amazon Redshift need new orders from an Aurora MySQL database within seconds. The orders must be stored in Redshift, so that heavy joins don't load Aurora, and the team wants the least to set up and maintain. What should you use?",
  ["An Aurora zero-ETL integration", "An AWS DMS full load plus CDC task", "A Redshift federated query to Aurora", "Redshift streaming ingestion from Aurora"],
  "A", "A zero-ETL integration replicates Aurora data into Redshift in near real time, and AWS runs the replication. Federated queries leave the data in Aurora, and DMS gives you a replication task to look after.", source=ZEROETL,
  why=["Near real time, no pipeline.", "Adds a replication instance and task to maintain, so it isn't the least work.", "Reads the rows live from Aurora and stores nothing in Redshift.", "Reads Kinesis or Kafka streams, not an Aurora database."]),
Q('store', 's', "Redshift users need to query years of historical data stored in S3 alongside warehouse tables without loading it. What should you use?",
  ["Redshift Spectrum external tables", "COPY the history into Redshift tables first", "DynamoDB global tables for the history", "S3 Select from each client application"],
  "A", "Spectrum queries data in S3 through external tables defined in the Data Catalog.", source=SPECTRUM,
  why=["Query S3 from Redshift.", "Loading is what must be avoided.", "Unrelated to S3 history.", "Client-side filtering, not joins with warehouse tables."]),
Q('catalog', 's', "A job adds one folder to S3 each day, always named dt=YYYY-MM-DD. Athena returns the new day only after someone runs a crawler. New days must be queryable as soon as they land, with nothing to run or schedule afterwards. What should you do?",
  ["Configure partition projection on the table", "Switch the crawler to S3 event mode", "Add a Glue partition index on the dt column", "Declare dt in the table's PARTITIONED BY clause"],
  "A", "With partition projection, Athena works out partition values and locations from the table properties, so a predictable path like dt=YYYY-MM-DD needs no entry in the catalog. The other options still leave a step to run each day.", source=PROJ,
  why=["No metadata updates needed.", "Lists only what changed, but the crawler still has to run.", "Finds registered partitions faster; it registers none.", "Names the partition column; each new day must still be registered."]),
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
Q('lifecycle', 's', "Session records in a DynamoDB table are useless 24 hours after they are created. They should be removed automatically without using write capacity, and it doesn't matter if some of them stay a few days longer. What should you use?",
  ["DynamoDB Time to Live on an expiry attribute", "DynamoDB Streams with its 24-hour retention", "The DynamoDB Standard-IA table class", "BatchWriteItem deletes from a scheduled Lambda"],
  "A", "TTL deletes items after the time stored in the chosen attribute, typically within a few days, without consuming write throughput. Batch deletes do the same work but use write capacity.", source=TTL,
  why=["Automatic, free deletes.", "The 24 hours apply to the stream's change records, not to the table's items.", "Lowers the storage price; it removes nothing.", "Each delete consumes write capacity."]),
Q('model', 's', "Two large Redshift tables are frequently joined on customer_id. How should you distribute them?",
  ["KEY on customer_id for both", "ALL distribution for both tables", "EVEN distribution for both tables", "KEY distribution on different columns"],
  "A", "Distributing both tables on the join key co-locates matching rows and avoids redistribution at join time.", source=DIST,
  why=["Co-located joins.", "ALL is for small tables; copying large tables to every node is costly.", "EVEN causes redistribution for joins.", "Different keys don't co-locate."]),
Q('model', 's', "Most Redshift queries filter a fact table on a date range. What should you define?",
  ["A sort key on the date column", "A distribution key on the date column", "ALL distribution", "An IDENTITY column"],
  "A", "Sort keys let zone maps skip blocks outside the range.", source=SORT,
  why=["Range filters skip blocks.", "Date distribution can cause skew and doesn't help range scans.", "Copies the table to all nodes.", "Generates values; no filtering benefit."]),
Q('model', 'm2', "Analysts use Athena on three years of clickstream data stored as JSON in S3. Most queries filter on one event date and read 4 of 60 columns. Which two changes make the queries faster and cheaper? Each correct answer is part of the solution.",
  ["Store data in a columnar format such as Parquet", "Partition data by columns used in WHERE clauses", "Query through a view that selects only the 4 columns", "Assign the workgroup to a capacity reservation", "Add a Glue partition index on the event date"],
  "AB", "Athena bills and spends time on the bytes it scans. Partitioning on the event date lets it skip every other day, and a columnar format such as Parquet lets it read only the 4 columns. A view over JSON still reads whole records, and neither an index nor reserved capacity makes the queries read less.", source=ATHPERF,
  why=["Athena reads only the columns a query uses.", "A filter on the partition column skips the other dates.", "Over JSON, Athena still reads whole records; a view only hides columns.", "Gives the queries dedicated compute; they still read every byte.", "Speeds up finding partitions; it doesn't cut the data that is read."]),

# ---------------- domain 3: operations and support (11)
Q('ops', 's', "A daily Glue job must run only after two other Glue jobs both succeed, with no extra services. What should you use?",
  ["A Glue workflow with a conditional trigger on both jobs", "Glue job run queuing turned on for the third job", "Two Glue conditional triggers, one for each upstream job", "A Glue schedule trigger set after both jobs usually end"],
  "A", "A conditional trigger can watch several jobs and fire only when all of them reach the chosen state. A separate trigger per job would start the third job after either one, and a schedule doesn't check results.", source="https://docs.aws.amazon.com/glue/latest/dg/workflows_overview.html",
  why=["Dependency-aware Glue chaining.", "Holds runs back when capacity is short; it ignores other jobs.", "Each fires when its own job succeeds, so neither waits for the other.", "Fires on time, even when a job failed or is still running."]),
Q('ops', 's', "Every uploaded image's metadata must be written to DynamoDB immediately after upload. What is the simplest design?",
  ["An S3 event notification to Lambda", "An S3 event notification to Kinesis", "An S3 event notification to DynamoDB", "An EventBridge pipe from S3 to DynamoDB"],
  "A", "S3 can invoke a Lambda function for each new object, and the function writes the item. S3 can't write to DynamoDB or Kinesis by itself, and EventBridge Pipes doesn't take a bucket as its source.", source=S3EVENT,
  why=["Immediate, per object.", "Kinesis isn't a notification destination, and nothing would write the item.", "S3 can notify SNS, SQS, Lambda and EventBridge, not DynamoDB.", "A pipe reads streams and queues; an S3 bucket can't be its source."]),
Q('ops', 's', "A Glue job should notify the on-call team whenever a run fails. What should you configure?",
  ["An EventBridge rule on FAILED job state to SNS", "A Glue job delay notification threshold with SNS", "A subscription from the job's error log to SNS", "A CloudWatch alarm on numFailedTasks to SNS"],
  "A", "Glue sends job state change events to EventBridge; a rule that matches FAILED can publish to an SNS topic. The delay notification covers slow runs, and the numFailedTasks metric counts Spark tasks, not runs.", source=GLUEEB,
  why=["Event-driven failure alert.", "Sends an event when a run takes too long, not when it fails.", "CloudWatch Logs can't deliver a subscription to SNS.", "Counts failed Spark tasks, not failed job runs."]),
Q('analyze', 's', "Teams share an Athena account. Finance wants each team's query costs separated and runaway queries capped. What should you use?",
  ["Athena workgroups with per-query data usage limits", "One IAM user per team with the same settings", "A larger Athena instance", "QuickSight SPICE"],
  "A", "Workgroups separate query history, costs and settings, and can enforce data-scanned limits.", source=WG,
  why=["Cost separation and limits.", "IAM users don't cap scans or separate costs.", "Athena is serverless; no instances.", "A BI cache, not cost control for Athena."]),
Q('analyze', 's', "Dozens of managers open the same AWS Quick Sight (formerly Amazon QuickSight) dashboards over Athena each morning. The dashboards load slowly, and every visit scans the data again. The data may be up to one hour old. What should you do?",
  ["Import the data into SPICE and refresh it hourly", "Convert the data behind the dashboards to Parquet", "Reserve Athena capacity for the dashboards' workgroup", "Point the dashboards at an Athena view of the data"],
  "A", "SPICE is Quick Sight's in-memory engine: dashboards read the imported copy, and only the hourly refresh queries Athena. A view or reserved capacity leaves one scan per visit.", source=SPICE,
  why=["Fast in-memory dashboards.", "Each scan reads less, but every visit still scans the data.", "Gives dedicated compute, but every visit still scans the data.", "The view's query runs at every visit and scans the same data."]),
Q('analyze', 's', "Analysts need to join S3 data with a table in an on-premises-connected RDS database in a single Athena query, without copying it. What should they use?",
  ["Athena federated query", "A Glue crawler on the RDS database", "S3 Select on each object", "DynamoDB Streams"],
  "A", "Federated query uses Lambda-based connectors to query external sources such as RDS from Athena.", source=FED,
  why=["Queries other stores in place.", "Crawling doesn't enable querying RDS data.", "Filters one S3 object.", "Unrelated to RDS."]),
Q('monitor', 's', "You need to search Glue job logs from the last week for a specific error message and count occurrences per day. What should you use?",
  ["CloudWatch Logs Insights", "AWS Glue job run insights", "CloudWatch Logs metric filters", "CloudWatch Logs Live Tail"],
  "A", "Logs Insights runs queries over stored log events, including filtering and counting per day. A metric filter would count the same message, but only from the moment it is created.", source=INSIGHTS,
  why=["Query and aggregate logs.", "Points to why a run failed; it doesn't search or count messages.", "Count matches only in events that arrive after the filter is created.", "Shows new events as they arrive, not last week's."]),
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
  ["AWS Secrets Manager with rotation enabled", "A Glue connection password under a rotating KMS key", "A Glue security configuration with a KMS key", "AWS Systems Manager Parameter Store SecureString"],
  "A", "Secrets Manager stores the credentials and changes the password in both the secret and the database on a schedule; jobs read it at run time. Rotating a KMS key changes how a value is encrypted, not the value.", source=ROTATE,
  why=["Stored securely, rotated.", "KMS replaces the key material; the database password stays the same.", "Encrypts the job's output, logs and bookmarks; it holds no password.", "Encrypts the value but doesn't rotate it."]),
Q('authn', 's', "A Lambda function must write to a DynamoDB table in the same account. Security forbids long-lived credentials anywhere, even in a secret store. How should the function get its AWS credentials?",
  ["An execution role with DynamoDB permissions", "IAM user access keys kept in Secrets Manager", "A resource-based policy on the function allowing PutItem", "A Cognito identity pool that vends temporary credentials"],
  "A", "Lambda assumes its execution role when it runs and gets temporary credentials for the role's permissions. A function's resource-based policy only controls who may invoke it, and Cognito identity pools give credentials to end users of an app, not to a function.", source=D + "lambda/latest/dg/lambda-intro-execution-role.html",
  why=["Temporary credentials for the role's permissions, issued on every run.", "Access keys are long-lived, which the rule forbids even inside a secret store.", "A function's resource-based policy says who may invoke it, not what it may call.", "Identity pools issue credentials to app users, not to a Lambda function."]),
Q('authz', 's', "Analysts query a Glue Catalog table through Athena but must not see the ssn column. Other columns are fine. What should you use?",
  ["Lake Formation column permissions", "A Lake Formation row filter on the table", "An IAM policy that denies the column in Glue", "An Athena view that leaves the column out"],
  "A", "Lake Formation grants can include or exclude specific columns of a catalog table, and Athena enforces them. An Athena view only hides the column from people who don't look at the table behind it.", source=LFFILTER,
  why=["Hides the column for those principals.", "Hides rows; the column stays visible in the others.", "IAM controls for Glue stop at the table; they can't name a column.", "Views don't control access: users still need the table's S3 data."]),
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
Q('encrypt', 's', "Some applications still read a bucket over plain HTTP, with permissions from their own IAM roles. From now on every request must use TLS. Which statement should you add to the bucket policy?",
  ["Deny aws:SecureTransport = false", "Deny uploads without SSE-KMS", "Allow aws:SecureTransport = true", "Deny aws:SourceVpce other than yours"],
  "A", "An explicit deny for aws:SecureTransport = false blocks plain HTTP whatever other policies allow. An allow with the opposite condition only adds permission, so the roles could go on using HTTP.", source=S3SEC,
  why=["Enforces HTTPS.", "Enforces encryption at rest, not in transit.", "The roles' own permissions would still allow plain HTTP.", "Limits the network path; it doesn't look at the protocol."]),
Q('audit', 's', "You must find which S3 buckets contain personal data such as passport numbers. What should you use?",
  ["Amazon Macie", "Amazon Inspector", "AWS Shield", "Amazon GuardDuty"],
  "A", "Macie uses managed data identifiers to discover sensitive data in S3.", source=MACIE,
  why=["Discovers PII in S3.", "Scans workloads for vulnerabilities.", "DDoS protection.", "Threat detection from activity logs."]),
Q('audit', 's', "A Glue job must mask email addresses before writing data to a shared analytics bucket. What is the most direct option?",
  ["Glue sensitive data detection with masking", "Amazon Macie", "S3 Object Lock", "A CloudTrail trail on the bucket"],
  "A", "Glue can detect PII in columns and redact or hash it during ETL.", source=PII,
  why=["Detect and mask in the pipeline.", "Finds PII; doesn't transform data in the pipeline.", "Prevents deletion.", "Audits API calls."]),
]
