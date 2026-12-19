# Question audit: DEA-C01 (dea-c01)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/dea-01-revisions.html). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report dea-c01` after editing `dea-c01.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 8 | 42 | 0 | 0 | 1.84 | 2.12 | 1 | 6 |
| 2 | 50 | 21 | 28 | 1 | 0 | 1.60 | 2.12 | 0 | 18 |
| 3 | 50 | 22 | 28 | 0 | 0 | 1.56 | 2.04 | 2 | 18 |
| 4 | 50 | 38 | 12 | 0 | 0 | 1.24 | 2.06 | 0 | 12 |
| 5 | 50 | 22 | 28 | 0 | 0 | 1.56 | 2.02 | 4 | 11 |
| 6 | 50 | 11 | 35 | 4 | 0 | 1.86 | 2.28 | 2 | 7 |
| 7 | 50 | 18 | 32 | 0 | 0 | 1.64 | 2.14 | 2 | 5 |
| 8 | 50 | 23 | 26 | 1 | 0 | 1.56 | 2.10 | 2 | 8 |
| All | 400 | 163 | 231 | 6 | 0 | 1.61 | 2.11 | 13 | 85 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Data ingestion and transformation | 136 | 1.71 | 2.62 | 4% |
| 2 Data store management | 104 | 1.59 | 2.79 | 0% |
| 3 Data operations and support | 88 | 1.51 | 1.91 | 1% |
| 4 Data security and governance | 72 | 1.57 | 2.01 | 0% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (1)

More than one option is defensible, or the stem leaves out a deciding fact.

| Question | Stem | Note |
| --- | --- | --- |
| E6 #50 (e6q40) | A quick quality check on a 10 TB Athena table should read a random ~1% of rows. Which clau | D (WHERE rand() > 0.99) also returns a random 1% and its why line says it works. The stem gives no criterion that separates it from the key. |

## Duplicates (21)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #34 (e2q10) | Each small CSV uploaded to S3 must be converted to Parquet within seconds. Files are under | Same decision as E1 #48 (e1q32): an S3 upload event invokes Lambda to process each new object. A, B and C (weekly crawler, provisioned warehouse, nightly cluster) fall on the stem's seconds requirement. |
| E2 #42 (e2q30) | Which two choices suit a Redshift fact table that is joined to a large dimension on produc | Combines the two decisions of E1 #9 (e1q28), distribute both tables on the join key, and E1 #16 (e1q29), sort key on the date column filtered by range, with the same answers. |
| E3 #2 (e3q40) | Data must be checked against rules inside the Glue ETL job before writing to the curated z | Same decision as E1 #2 (e1q40): declarative Glue Data Quality rules evaluated inside the Glue job before loading. |
| E3 #9 (e3q49) | You want ongoing, automatic discovery of sensitive data across all S3 buckets in the accou | Same decision as E1 #20 (e1q49): Macie discovers sensitive data such as PII in S3 buckets. |
| E3 #23 (e3q41) | Analysts want column statistics, missing values and distributions for a new dataset, with  | Same decision as E1 #15 (e1q41): DataBrew for no-code profiling of a dataset. B, C and D are unrelated to data statistics. |
| E3 #27 (e3q30) | Which file choice gives the best scan performance and compression for Athena analytics? | No scenario: which file format scans best. Same fact as E1 #27 (e1q30): a compressed columnar format such as Parquet cuts the data Athena scans. |
| E3 #45 (e3q16) | A serverless pipeline of Lambda functions and Step Functions must be defined as code and d | Same decision as E1 #43 (e1q16): define pipeline infrastructure as code (CDK or CloudFormation family) instead of console setup. A, B and D are not deployment options. |
| E3 #46 (e3q42) | A Glue connection to a database must not store the password in the connection definition.  | Same decision as E1 #39 (e1q42): a Glue job or connection reads its database password from Secrets Manager. A, B and C are plaintext locations. |
| E4 #13 (e4q30) | Which two choices reduce Athena cost for queries that filter on event_date and read 5 of 8 | Same decision and answer as E1 #27 (e1q30): partition on the filter column and use a columnar format to cut Athena scans. A, D and E are anti-patterns (SELECT *, 1 KB files, JSON) that fall without product knowledge. |
| E4 #24 (e4q15) | A company with many existing Airflow DAGs wants a managed service, while a new team prefer | Same decision as E1 #29 (e1q14): MWAA for existing Airflow DAGs. Three distractors are not serious options (Airflow on a laptop, only S3 events, a full rewrite) and the key echoes the stem's 'existing' DAGs and 'new' team. |
| E4 #27 (e4q14) | A Glue job must run only after two crawlers both succeed, using only Glue features. What s | Same decision as E1 #40 (e1q31): a Glue conditional trigger that waits for two upstream Glue steps to succeed (crawlers here, jobs there). |
| E4 #34 (e4q13) | An S3 upload must start a Step Functions workflow. What should you use? | Same decision as E1 #41 (e1q15): an EventBridge rule on S3 Object Created events starts the workflow. |
| E4 #37 (e4q50) | Compliance asks which principals were granted Lake Formation permissions on a table and wh | Same decision as E4 #28 (e4q38): CloudTrail records who called an API and when, here for Lake Formation grants and there for Glue DeleteTable. |
| E4 #42 (e4q21) | A data lake table needs ACID MERGE, schema evolution and time travel, queried by Athena an | Same decision as E2 #32 (e2q28): Apache Iceberg for ACID, evolution and time travel on S3. A, B and C are plain file formats, so Iceberg is the only table format listed. |
| E4 #46 (e4q20) | A team wants warehouse SQL performance on curated data while keeping raw history cheaply i | Same decision as E1 #5 (e1q21): Redshift tables plus Spectrum to query S3 history alongside warehouse data. |
| E5 #1 (e5q36) | You need the top 3 products by revenue in each category in one Redshift query. What should | Same decision as E1 #19 (e1q17): a ranking window function partitioned by group, keeping the top rows per group. |
| E5 #33 (e5q21) | Reports run complex aggregations across years of sales data with many joins. The source is | Same decision as E1 #36 (e1q19): complex joins and aggregations over large history belong in Redshift, with the other stores as throwaways. |
| E5 #35 (e5q30) | Which two practices help Athena read less data from a large S3 table? Each correct answer  | No scenario: asks for two Athena practices that read less data. Same decision and answer as E1 #27 (e1q30): partition on a filtered column and use a compressed columnar format. |
| E5 #45 (e5q43) | The Redshift admin password must be stored and rotated automatically. What should you enab | Same decision as E1 #39 (e1q42): keep a database password in Secrets Manager with automatic rotation instead of in scripts or plain locations. |
| E6 #10 (e6q5) | A batch loader writing to a DynamoDB table in provisioned mode gets ProvisionedThroughputE | Same decision as E1 #35 (e1q12): retry a throttled call with exponential backoff, here on DynamoDB and there on Step Functions. |
| E8 #21 (e8q12) | A Step Functions workflow must run a containerized job on ECS and continue only when the t | Same decision as E2 #36 (e2q12): a Step Functions task uses the .sync integration to wait for the launched job or task to finish. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (1)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #1 (e1q43) | A Lambda function must write to a DynamoDB table. How should it get credentials? | Foundational fact (a function uses its execution role). The distractors (keys in code, root keys, an EC2 key pair) are practices nobody would pick. |

## Low-context stems (13)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #27 (e1q30) | Which two practices make Athena queries over S3 faster and cheaper? Each correct answer is | No scenario: asks for two Athena performance practices. Options A, B and E are common-sense anti-patterns (SELECT *, 1 KB files, uncompressed CSV) that fall without product knowledge. |
| E3 #7 (e3q29) | Which describes schema-on-read in an S3 data lake? | No scenario: asks what schema-on-read means. Acceptable recall: it defines the core data lake model the outline expects candidates to know. |
| E3 #27 (e3q30) | Which file choice gives the best scan performance and compression for Athena analytics? | No scenario: which file format scans best. Same fact as E1 #27 (e1q30): a compressed columnar format such as Parquet cuts the data Athena scans. |
| E5 #5 (e5q2) | How does Amazon Data Firehose load data into a provisioned Redshift cluster? | No scenario: asks how Firehose loads a Redshift cluster (S3 staging plus COPY). A mechanism fact, not a decision. |
| E5 #10 (e5q24) | How do you create an Iceberg table in the Glue Data Catalog from Athena? | No scenario: asks for the Athena DDL property that creates an Iceberg table. Syntax recall of one table property. |
| E5 #35 (e5q30) | Which two practices help Athena read less data from a large S3 table? Each correct answer  | No scenario: asks for two Athena practices that read less data. Same decision and answer as E1 #27 (e1q30): partition on a filtered column and use a compressed columnar format. |
| E5 #47 (e5q19) | After a PUT of a new object, an application immediately lists and reads it. What consisten | No scenario: asks which consistency S3 provides after a PUT. A product property that drives no skill line. |
| E6 #13 (e6q28) | An Athena Iceberg table needs schema changes. For each statement, select Yes if it is true | No scenario: three statements about Iceberg schema changes in Athena. Statements 2 and 3 checked against the Athena evolving-schema page: rename and int to bigint are supported. |
| E6 #30 (e6q30) | A new Redshift table is created without column encodings. What does Redshift do with compr | No scenario: asks the default compression behaviour of a new Redshift table (ENCODE AUTO). A default that drives little design decision. |
| E7 #3 (e7q42) | Compare managed and unmanaged options. For each statement, select Yes if it is true. | No scenario: three statements comparing managed and unmanaged options. Statement 3 contradicts itself ('self-managed' but 'needs no broker upgrades by you'). |
| E7 #20 (e7q23) | Before Lake Formation can manage permissions on data in an S3 location, what must you do? | No scenario: asks the prerequisite step before Lake Formation manages an S3 location. Acceptable recall: a required first step in a permissions setup. |
| E8 #3 (e8q20) | Which two statements about HNSW indexes in pgvector on Aurora PostgreSQL are correct? Each | No scenario: statements about HNSW indexes in pgvector. Acceptable recall: vector index types are a named skill in the outline. |
| E8 #7 (e8q1) | You are sizing a Kinesis data stream in provisioned mode. For each statement about one sha | No scenario: three statements about one shard's limits. Acceptable recall: these limits decide the shard count. |

## Possibly stale facts (1)

Product names, defaults or limits that may have changed; recheck the source.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #42 (e3q22) | Business users need a portal to discover, request and share datasets across teams with gov | The exam guide names Amazon SageMaker Catalog for business catalogs, and E8 #23 (e8q22) already uses it. Recheck the product name. |

## Giveaways (60)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #1 (e1q43) | A Lambda function must write to a DynamoDB table. How should it get credentials? | Foundational fact (a function uses its execution role). The distractors (keys in code, root keys, an EC2 key pair) are practices nobody would pick. |
| E1 #27 (e1q30) | Which two practices make Athena queries over S3 faster and cheaper? Each correct answer is | No scenario: asks for two Athena performance practices. Options A, B and E are common-sense anti-patterns (SELECT *, 1 KB files, uncompressed CSV) that fall without product knowledge. |
| E1 #29 (e1q14) | The team already has many Apache Airflow DAGs and wants AWS to manage the Airflow environm | B is the only option about Airflow and repeats the stem's Apache Airflow DAGs; the other options are different orchestration tools. |
| E1 #33 (e1q10) | Each uploaded CSV must be validated and converted within about 15 minutes. Some files take | A, C and D are false statements about Lambda that fall without product depth; only the 15-minute limit fits the stem's 40-minute files. |
| E1 #36 (e1q19) | Analysts run complex joins and aggregations over 50 TB with many concurrent BI users. Whic | B (archive), C (key-value) and D (cache) are not analytic stores; Redshift is the only warehouse among the options. |
| E1 #43 (e1q16) | Data pipeline infrastructure must be versioned, reviewed and deployed identically to dev a | B, C and D are manual or non-repeatable options that fall without product knowledge; the stem's versioned, reviewed, identical wording defines IaC. |
| E2 #3 (e2q39) | An alarm must fire when a Glue job's run time exceeds its usual duration. What should you  | A repeats the stem's alarm and metric idea; B, C and D (audit trail, PII scan, object listing) are unrelated services. |
| E2 #4 (e2q20) | A DynamoDB table has spiky, unpredictable traffic and the team wants to pay per request wi | The stem's 'pay per request without capacity planning' is the definition of on-demand mode, and D is the only option about on-demand; C is not a capacity mode. |
| E2 #5 (e2q42) | A BI tool must connect to Redshift with temporary credentials based on IAM instead of stor | A shared admin password and root keys (B, D) are practices nobody would pick, and a presigned URL (A) is an S3 feature; C repeats the stem's temporary IAM-based credentials. |
| E2 #9 (e2q46) | Analysts got AccessDenied in Athena on a Lake Formation-managed table, although their IAM  | B, C and D are labelled unrelated to access and fall without product knowledge; A names the Lake Formation grant the stem hints at. |
| E2 #13 (e2q47) | Security requires the KMS key that encrypts a data lake to rotate key material automatical | D repeats the stem's 'rotate automatically'; B and C (a new bucket yearly, versioning) fall without product knowledge. |
| E2 #14 (e2q41) | Bad records must not stop the pipeline, but must be kept for investigation. What should yo | A, B and D (fail the job, drop silently, overwrite with zeros) are anti-patterns; C is the only option that keeps good data flowing and the bad records. |
| E2 #17 (e2q15) | A Glue workflow must start at 02:30 in a specific time zone every weekday. What should you | A (lifecycle rules), B (an infinite-loop Lambda) and D (an audit trail) are not scheduling options; only C schedules. |
| E2 #20 (e2q48) | An existing Redshift cluster must be encrypted at rest with a KMS key. What should you do? | A repeats the stem's KMS encryption; B, C and D (VPC routing, manual column encryption, a private subnet) are not at-rest encryption. |
| E2 #22 (e2q21) | An order system needs relational transactions with foreign keys and many small writes per  | A, B and D are object storage, a warehouse and a query engine; only Aurora is a relational OLTP store, and the stem says relational transactions. |
| E2 #24 (e2q43) | A job in account A must read an S3 bucket in account B. What is the recommended approach? | A (email), C (long-lived keys) and D (a public bucket) are practices nobody would pick; B is the only secure option. |
| E2 #27 (e2q40) | You don't know which data quality rules to write for a new dataset. What can generate a st | A, B and C (storage metrics, PII findings, unusual API activity) cannot suggest data quality rules; D is the only data quality feature. |
| E2 #32 (e2q28) | Analysts need row-level UPDATE and DELETE plus time travel on S3 tables queried by Athena. | B, C and D are plain file formats with no row-level updates; Iceberg is the only table format among the options. |
| E2 #34 (e2q10) | Each small CSV uploaded to S3 must be converted to Parquet within seconds. Files are under | Same decision as E1 #48 (e1q32): an S3 upload event invokes Lambda to process each new object. A, B and C (weekly crawler, provisioned warehouse, nightly cluster) fall on the stem's seconds requirement. |
| E2 #35 (e2q31) | A Glue job sometimes fails due to a transient source timeout. It should try again automati | B repeats the stem's 'try again automatically' as 'number of retries'; A, C and D do not retry. |
| E2 #37 (e2q16) | Glue job scripts must be tested and deployed to dev, test and prod automatically on every  | A, B and C are manual or unversioned options that fall without product knowledge; D is the only automated pipeline. |
| E2 #44 (e2q13) | Three independent extraction steps should run at the same time, and the workflow continues | A (picks one branch), B (one item) and D (delays only) fall without product depth; C matches the stem's 'same time, continue when all finish'. |
| E2 #45 (e2q18) | Log data needs full-text search and near real-time dashboards over the last 30 days. Which | A, C and D (RDS, key-value store, deep archive) are not built for full-text search; B is the only search service. |
| E3 #12 (e3q33) | Five Glue jobs for different tables run at once and some fail with ConcurrentRunsExceededE | A, C and D are labelled unrelated and fall without product knowledge; B names the setting the exception refers to. |
| E3 #13 (e3q32) | A Redshift query must run every night at 01:00 without extra infrastructure. What should y | A (lifecycle rules), B (a laptop cron job) and C (TTL) are not scheduling options; D is the only built-in scheduler. |
| E3 #15 (e3q20) | Every change to a DynamoDB table must trigger processing within seconds. What should you u | A is S3-only, B is an audit log and D is a nightly scan that contradicts 'within seconds'; only C processes changes as they happen. |
| E3 #19 (e3q48) | All client connections to Redshift must use TLS. What should you set? | A is S3-only and C and D are capacity features; B is the only connection-security setting. |
| E3 #20 (e3q50) | Auditors require a log of every connection and user activity on Redshift. What should you  | B and C are labelled unrelated and D is backups; A repeats the stem's log of connections and user activity. |
| E3 #23 (e3q41) | Analysts want column statistics, missing values and distributions for a new dataset, with  | Same decision as E1 #15 (e1q41): DataBrew for no-code profiling of a dataset. B, C and D are unrelated to data statistics. |
| E3 #24 (e3q6) | Which two services can capture row-level changes from a database for downstream processing | A, B and C (file copy, PII scan, object listing) are not change capture, so the two picks are obvious from the stem. |
| E3 #26 (e3q39) | A Glue job failed and you want AWS to point to the likely root cause and failing line. Wha | A, B and D (PII discovery, S3 request logs, configuration tracking) do not analyse job failures; C is the only troubleshooting feature. |
| E3 #28 (e3q19) | Raw data from many sources must be kept cheaply in original formats for later processing b | B (item-level key-value), C (schema-bound warehouse) and D (instance-bound volumes) are not raw landing stores; A repeats the stem's cheap, any-format idea. |
| E3 #29 (e3q43) | Employees sign in with the corporate identity provider and must get temporary AWS access t | A (shared keys), B (root) and C (long-term keys) are practices nobody would pick; D repeats the stem's corporate identity provider and temporary access. |
| E3 #41 (e3q7) | Analysts with no Spark experience must build Glue ETL jobs visually. What should they use? | A, B and D are code-first options; C repeats the stem's 'visually'. |
| E3 #45 (e3q16) | A serverless pipeline of Lambda functions and Step Functions must be defined as code and d | Same decision as E1 #43 (e1q16): define pipeline infrastructure as code (CDK or CloudFormation family) instead of console setup. A, B and D are not deployment options. |
| E3 #46 (e3q42) | A Glue connection to a database must not store the password in the connection definition.  | Same decision as E1 #39 (e1q42): a Glue job or connection reads its database password from Secrets Manager. A, B and C are plaintext locations. |
| E4 #8 (e4q42) | A Redshift COPY reads from S3. How should Redshift authenticate to S3? | A (public bucket), C (root keys) and D (plaintext keys in SQL) are practices nobody would pick; B is the only secure option. |
| E4 #9 (e4q45) | No bucket in the account may ever be made public, regardless of bucket policies. What shou | A, B and C (acceleration, versioning, default encryption) have nothing to do with public access, and D's 'Block Public Access' name echoes the stem's 'public'. |
| E4 #13 (e4q30) | Which two choices reduce Athena cost for queries that filter on event_date and read 5 of 8 | Same decision and answer as E1 #27 (e1q30): partition on the filter column and use a columnar format to cut Athena scans. A, D and E are anti-patterns (SELECT *, 1 KB files, JSON) that fall without product knowledge. |
| E4 #22 (e4q17) | Which SQL returns each customer's order count only for 2026 orders? | C (LIMIT 2026 rows) and D (SELECT DISTINCT with a constant) are nonsense, and B is a well-known HAVING misuse; only A is a plausible query. |
| E4 #23 (e4q22) | The schema of a stable CSV dataset is known exactly. You want it in the catalog without ru | A (S3 Inventory) and C (Macie) cannot infer a schema, and D is dismissed by the stem's 'without running a crawler'; B is the only way left. |
| E4 #24 (e4q15) | A company with many existing Airflow DAGs wants a managed service, while a new team prefer | Same decision as E1 #29 (e1q14): MWAA for existing Airflow DAGs. Three distractors are not serious options (Airflow on a laptop, only S3 events, a full rewrite) and the key echoes the stem's 'existing' DAGs and 'new' team. |
| E4 #41 (e4q29) | A customer dimension in Redshift must keep the history of address changes for reporting. W | A (delete old customers), B (overwrite) and D (addresses only in facts) are the obvious wrong designs; the stem asks to keep history and C is the only design that does. |
| E4 #42 (e4q21) | A data lake table needs ACID MERGE, schema evolution and time travel, queried by Athena an | Same decision as E2 #32 (e2q28): Apache Iceberg for ACID, evolution and time travel on S3. A, B and C are plain file formats, so Iceberg is the only table format listed. |
| E5 #12 (e5q44) | A Glue job only reads s3://data/raw/sales/. Which policy follows least privilege? | B, C and D grant s3:*, AdministratorAccess or GetObject on every bucket; only A is scoped to the prefix, so least privilege is visible without product knowledge. |
| E5 #22 (e5q38) | The on-call engineer must get an email when a CloudWatch alarm on pipeline failures fires. | B, C and D (storage, key, crawler) cannot notify anyone; A repeats the stem's email through an SNS email subscription. |
| E5 #23 (e5q9) | Customer records from two systems contain near-duplicates with typos. You need to find mat | A, B and D cannot match typo variants, and D's own why line says it finds exact duplicates only; the stem's 'without exact keys' points at the fuzzy-match option. |
| E5 #48 (e5q1) | A REST API must be polled every 15 minutes and results written to S3, with no servers. Wha | A (a crawler cannot call an API), C (an EC2 server, against 'no servers') and D (a stream read feature) fall on the stem's wording. |
| E6 #3 (e6q47) | Records must be encrypted on the client before they are sent to S3, so AWS never sees plai | C repeats the stem's 'encrypted on the client'; A, B and D are all server-side or transit options. |
| E6 #40 (e6q44) | Thirty Redshift analysts need the same read access to the sales schema, and new analysts j | B (superuser) and C (a shared login) are practices nobody would pick, and A is the 'one by one' approach the stem's 'easiest' rules out. |
| E6 #46 (e6q33) | Data scientists want to prepare and explore training data with visual transforms and built | B repeats 'inside SageMaker'; A, C and D (file transfer, event routing, schema catalog) are unrelated to visual data preparation. |
| E7 #2 (e7q45) | A Redshift user must read sales.orders and nothing else. Which two grants are needed? Each | A, D and E (CREATE on the schema, CREATEUSER, ALL on the database) are obviously excessive for a read-only user, so B and C follow by elimination. |
| E7 #3 (e7q42) | Compare managed and unmanaged options. For each statement, select Yes if it is true. | No scenario: three statements comparing managed and unmanaged options. Statement 3 contradicts itself ('self-managed' but 'needs no broker upgrades by you'). |
| E7 #13 (e7q49) | Several terabytes of web server logs arrive daily and must be parsed and aggregated with S | A (Logs Insights on a laptop), B (one Lambda over terabytes) and D (Config rules) are not Spark log processing; only C fits the stem's Spark at TB scale. |
| E7 #21 (e7q24) | A Glue Catalog table must be usable from Spark on EMR, Athena and Redshift Spectrum withou | C restates the stem's premise (one table usable from several engines) as 'all read the same Data Catalog'; A, B and D are not real mechanisms. |
| E8 #11 (e8q11) | A Windows BI tool that speaks only ODBC must query tables in Athena. What should you insta | D repeats the stem's ODBC and Athena; A, B and C (a stream client, a Redshift driver, a local Glue image) are unrelated. |
| E8 #23 (e8q22) | A producer team's Glue tables should be discoverable by other teams in SageMaker Catalog,  | A (share the bucket), B (email DDL) and C (a public Glue database) are not catalog publishing; D repeats the stem's 'discoverable'. |
| E8 #35 (e8q3) | A SaaS ETL vendor connects to your RDS database from three published IP addresses. Nothing | A (a public subnet with no rules), C (the master password) and D (0.0.0.0/0) fall without product knowledge; only B restricts to the three addresses. |
| E8 #39 (e8q43) | A developer's AWS CLI commands must run with a data-engineering role instead of their own  | A (long-lived keys in scripts), B (root) and D (a KMS key in the profile) are not ways to assume a role; C names role_arn. |
| E8 #48 (e8q42) | Twenty analysts need identical IAM permissions, and staff change often. What is the simple | A (one shared user), C (full admin) and D (repeat per user) are what the stem's 'simplest' and 'staff change often' rule out; only the group fits. |

## Other notes (2)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).

| Question | Stem | Note |
| --- | --- | --- |
| E6 #5 (e6q34) | A Redshift report needs one row per product with a column per quarter (Q1–Q4) holding tota | rationale: A's why line says the UNION ALL is possible, but stacking four queries returns rows and cannot give one column per quarter. |
| E8 #4 (e8q36) | A DynamoDB table has steady, predictable traffic all day, and cost matters most. Which cap | tagging: tagged analyze, domain 3, but it is a DynamoDB capacity-mode choice (domain 2, storage for cost requirements). |

## Near-duplicate check (3 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E1Q3 (e1q5) ~ E2Q33 (e2q6) | 0.03 | 0.60 |
| E2Q1 (e2q38) ~ E7Q27 (e7q38) | 0.00 | 0.60 |
| E4Q39 (e4q12) ~ E5Q18 (e5q14) | 0.05 | 0.60 |
