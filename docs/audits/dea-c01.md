# Question audit: DEA-C01 (dea-c01)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/dea-01-revisions.html). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report dea-c01` after editing `dea-c01.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 2 | 48 | 0 | 0 | 1.96 | 2.18 | 0 | 0 |
| 2 | 50 | 4 | 40 | 6 | 0 | 2.04 | 2.20 | 0 | 0 |
| 3 | 50 | 6 | 41 | 3 | 0 | 1.94 | 2.12 | 1 | 1 |
| 4 | 50 | 27 | 19 | 4 | 0 | 1.54 | 2.08 | 0 | 0 |
| 5 | 50 | 14 | 33 | 3 | 0 | 1.78 | 2.16 | 0 | 0 |
| 6 | 50 | 6 | 37 | 7 | 0 | 2.02 | 2.30 | 1 | 1 |
| 7 | 50 | 15 | 34 | 1 | 0 | 1.72 | 2.20 | 1 | 1 |
| 8 | 50 | 17 | 30 | 3 | 0 | 1.72 | 2.12 | 2 | 2 |
| All | 400 | 91 | 282 | 27 | 0 | 1.84 | 2.17 | 5 | 5 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Data ingestion and transformation | 136 | 1.88 | 2.62 | 7% |
| 2 Data store management | 104 | 1.87 | 2.79 | 8% |
| 3 Data operations and support | 88 | 1.65 | 1.91 | 3% |
| 4 Data security and governance | 72 | 1.96 | 2.01 | 8% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (0)

Repeats within or across exams (agent judgement, including paraphrases).


## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (0)

Pure recall of a name, default or limit with no decision to make.


## Low-context stems (5)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #7 (e3q29) | Which describes schema-on-read in an S3 data lake? | No scenario: asks what schema-on-read means. Acceptable recall: it defines the core data lake model the outline expects candidates to know. |
| E6 #13 (e6q28) | An Athena Iceberg table needs schema changes. For each statement, select Yes if it is true | No scenario: three statements about Iceberg schema changes in Athena. Statements 2 and 3 checked against the Athena evolving-schema page: rename and int to bigint are supported. |
| E7 #20 (e7q23) | Before Lake Formation can manage permissions on data in an S3 location, what must you do? | No scenario: asks the prerequisite step before Lake Formation manages an S3 location. Acceptable recall: a required first step in a permissions setup. |
| E8 #3 (e8q20) | Which two statements about HNSW indexes in pgvector on Aurora PostgreSQL are correct? Each | No scenario: statements about HNSW indexes in pgvector. Acceptable recall: vector index types are a named skill in the outline. |
| E8 #7 (e8q1) | You are sizing a Kinesis data stream in provisioned mode. For each statement about one sha | No scenario: three statements about one shard's limits. Acceptable recall: these limits decide the shard count. |

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (0)

The wording or the options give the answer away.


## Other notes (29)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).

| Question | Stem | Note |
| --- | --- | --- |
| E5 #1 (e5q36) | A Redshift dashboard shows the 95th-percentile order latency over billions of rows and ref | Rewritten (rev 2): fast p95 over billions of rows with about 0.5% error allowed. PERCENTILE_DISC would be right if an exact value were needed. |
| E5 #5 (e5q2) | A Firehose stream is being set up with a provisioned Redshift cluster as its destination,  | Scenario added (the console asks for an S3 bucket). Distractors: backup plus INSERT, Spectrum external tables, snapshots. |
| E5 #10 (e5q24) | A team works only in Athena and needs a new table in the Glue Data Catalog that supports U | Scenario added (row-level changes need Iceberg). B (CREATE EXTERNAL TABLE with table_type ICEBERG) would be right if EXTERNAL were allowed; Athena rejects it. |
| E5 #12 (e5q44) | A Glue job reads objects under s3://data/raw/sales/ and writes nothing to that bucket. Whi | Distractors are near-misses: a wider prefix (raw/*), an extra PutObject, and a bucket-style ARN without /* that matches one object. Least privilege needs the ARN rule, not just elimination. |
| E5 #22 (e5q38) | The on-call engineer must get an email within minutes when a CloudWatch alarm on Glue job  | Distractors are an OpsItem (records, no email) and two targets that are not alarm actions (SQS, a log group). The candidate must know what alarm actions can do. |
| E5 #23 (e5q9) | Customer records from two systems contain near-duplicates with typos. You need to find mat | Distractors all remove exact duplicates (Glue Drop Duplicates, DataBrew) or normalise case (GROUP BY lower(name)); only FindMatches handles typos. |
| E5 #33 (e5q21) | Application logs go to an OpenSearch Service domain. Engineers search the last 7 days all  | Rewritten (rev 2): older read-only log indexes in OpenSearch move to UltraWarm. A snapshot plus delete would fit if the logs needn't stay searchable. |
| E5 #35 (e5q30) | A DynamoDB Orders table is keyed on OrderId and holds 50 million orders, of which only a f | Rewritten (rev 2, m2): a sparse GSI. Setting isOpen on every order would be right if the index didn't need to stay small; an LSI keeps the OrderId partition key. |
| E5 #45 (e5q43) | A third-party monitoring vendor needs a role in your account. The vendor uses one AWS acco | Rewritten (rev 2): sts:ExternalId against the confused deputy when a vendor assumes roles for many customers. Trusting the vendor's account alone looks sufficient but isn't. |
| E5 #47 (e5q19) | A Glue job writes a new manifest object to S3, and a Lambda function that runs right after | Scenario added (a 60-second sleep before list and read). Distractors are the old eventual-consistency behaviours and a Versioning condition. |
| E5 #48 (e5q1) | A partner's REST API must be called every 15 minutes and each JSON response saved to S3. T | Distractors include an EventBridge API destination on a schedule (calls the API but stores no response) and Firehose with an HTTP endpoint (a destination, not a source). |
| E6 #3 (e6q47) | A contract says AWS must never receive the plaintext of patient records stored in S3, nor  | Distractors are SSE-C, SSE-KMS with a customer managed key and DSSE-KMS. SSE-C would fit if S3 could receive the key and plaintext. |
| E6 #5 (e6q34) | A Redshift report needs one row per product with a column per quarter (Q1–Q4) holding tota | Rationale fixed: UNION ALL stacks rows and can't give one column per quarter. |
| E6 #10 (e6q5) | A producer sends batches of 500 records to a Kinesis data stream with PutRecords. Each cal | Rewritten (rev 2): Kinesis PutRecords partial failures return HTTP 200; resend only failed entries. Resending the whole batch would be right if PutRecords were all-or-nothing. |
| E6 #30 (e6q30) | A team creates a Redshift table with no ENCODE clauses because the data's shape isn't know | Scenario added (a reviewer expects uncompressed columns). Distractors: ANALYZE COMPRESSION (reports only), encodings fixed at creation, sort-key columns only. |
| E6 #40 (e6q44) | Thirty Redshift analysts need the same read access to the sales schema, other database use | Distractors: a grant to PUBLIC, per-user grants and a shared login, each ruled out by a stem constraint (others must not read, monthly churn, traceability). |
| E6 #46 (e6q33) | Data scientists building models in SageMaker want to explore and transform training data w | DataBrew is a real visual prep tool; the stem's 'without leaving SageMaker' separates it from Data Wrangler. Feature Store and Ground Truth are SageMaker features with other jobs. |
| E6 #50 (e6q40) | A quick quality check on a 10 TB Athena table should look at about 1% of the rows, and eve | Stem now requires each row to have an equal, independent chance; D is TABLESAMPLE SYSTEM, which samples whole segments and would be right if speed mattered more than independence. |
| E7 #2 (e7q45) | A Redshift user must read sales.orders and no other table in the sales schema, including t | Distractors are real but broader grants: ALL TABLES IN SCHEMA and ALTER DEFAULT PRIVILEGES. The stem's 'including tables created later' rules both out. |
| E7 #3 (e7q42) | A data team runs ETL in AWS Glue, Spark on EMR on EC2, and Apache Kafka that it installed  | Rewritten (rev 2): a team's Glue, EMR and self-installed Kafka mapped to the shared responsibility model. Statement 3 (AWS patches the guest OS on their EC2) is consistent and false. |
| E7 #13 (e7q49) | Several terabytes of web server logs land in S3 every day. The audit team's existing PySpa | Scenario: existing PySpark code, custom Spark settings, Spot. Distractors: Athena SQL (rewrite), Logs Insights (log groups, not S3), one Lambda (15 minutes). |
| E7 #21 (e7q24) | A table defined once in the Glue Data Catalog is queried from Spark on EMR (configured to  | Distractors are plausible but wrong mechanisms: an EMR local metastore syncing to Athena, per-engine schema copies, Spectrum exporting schemas. |
| E8 #4 (e8q36) | A DynamoDB table has steady, predictable traffic all day, and cost matters most. Which cap | tagging: tagged analyze, domain 3, but it is a DynamoDB capacity-mode choice (domain 2, storage for cost requirements). |
| E8 #11 (e8q11) | Finance uses a Windows BI tool that can connect only through ODBC, and it must query Glue  | Distractors: the Athena JDBC driver, the Redshift ODBC driver and the AWS CLI. The stem's ODBC-only constraint and the Athena target separate them. |
| E8 #21 (e8q12) | A Step Functions Task state hands work to an activity worker on premises. Jobs can legitim | Rewritten (rev 2): Step Functions HeartbeatSeconds catches a crashed activity worker on 6-hour jobs. TimeoutSeconds 300 would be right if jobs were short. |
| E8 #23 (e8q22) | A producer team has added its Glue tables to its project's inventory in SageMaker Unified  | Scenario: assets are already in project inventory but not found. Adding the teams as project members would let them see the assets, but publishing is what makes them discoverable to all. |
| E8 #35 (e8q3) | A SaaS ETL vendor connects to your RDS database from three published IP addresses. Nothing | Distractors: outbound rules (wrong direction), 0.0.0.0/0 with SSL (encrypts but doesn't restrict) and IAM database authentication (logins, not network). |
| E8 #39 (e8q43) | A developer has an IAM user profile, dev, in the AWS CLI. Their CLI commands must now run  | Distractors: role_arn with no credential source, attaching the role's policies to the user, and an ARN as access key. Needs source_profile knowledge. |
| E8 #48 (e8q42) | Twenty analysts sign in as IAM users and need identical permissions; people join and leave | Distractors: a role with members (roles have none) and an SCP (grants nothing), next to per-user policies. |

## Near-duplicate check (3 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E1Q3 (e1q5) ~ E2Q33 (e2q6) | 0.03 | 0.60 |
| E2Q1 (e2q38) ~ E7Q27 (e7q38) | 0.00 | 0.60 |
| E4Q39 (e4q12) ~ E5Q18 (e5q14) | 0.05 | 0.60 |
