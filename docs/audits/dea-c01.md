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
| 5 | 50 | 22 | 28 | 0 | 0 | 1.56 | 2.02 | 4 | 11 |
| 6 | 50 | 11 | 35 | 4 | 0 | 1.86 | 2.28 | 2 | 7 |
| 7 | 50 | 18 | 32 | 0 | 0 | 1.64 | 2.14 | 2 | 5 |
| 8 | 50 | 23 | 26 | 1 | 0 | 1.56 | 2.10 | 2 | 8 |
| All | 400 | 113 | 269 | 18 | 0 | 1.76 | 2.14 | 11 | 32 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Data ingestion and transformation | 136 | 1.82 | 2.61 | 6% |
| 2 Data store management | 104 | 1.78 | 2.79 | 5% |
| 3 Data operations and support | 88 | 1.60 | 1.91 | 1% |
| 4 Data security and governance | 72 | 1.82 | 2.01 | 6% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (1)

More than one option is defensible, or the stem leaves out a deciding fact.

| Question | Stem | Note |
| --- | --- | --- |
| E6 #50 (e6q40) | A quick quality check on a 10 TB Athena table should read a random ~1% of rows. Which clau | D (WHERE rand() > 0.99) also returns a random 1% and its why line says it works. The stem gives no criterion that separates it from the key. |

## Duplicates (6)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E5 #1 (e5q36) | You need the top 3 products by revenue in each category in one Redshift query. What should | Same decision as E1 #19 (e1q17): a ranking window function partitioned by group, keeping the top rows per group. |
| E5 #33 (e5q21) | Reports run complex aggregations across years of sales data with many joins. The source is | Same decision as E1 #36 (e1q19): complex joins and aggregations over large history belong in Redshift, with the other stores as throwaways. |
| E5 #35 (e5q30) | Which two practices help Athena read less data from a large S3 table? Each correct answer  | No scenario: asks for two Athena practices that read less data. Same decision and answer as E1 #27 (e1q30): partition on a filtered column and use a compressed columnar format. |
| E5 #45 (e5q43) | The Redshift admin password must be stored and rotated automatically. What should you enab | Same decision as E1 #39 (e1q42): keep a database password in Secrets Manager with automatic rotation instead of in scripts or plain locations. |
| E6 #10 (e6q5) | A batch loader writing to a DynamoDB table in provisioned mode gets ProvisionedThroughputE | Same decision as E1 #35 (e1q12): retry a throttled call with exponential backoff, here on DynamoDB and there on Step Functions. |
| E8 #21 (e8q12) | A Step Functions workflow must run a containerized job on ECS and continue only when the t | Same decision as E2 #36 (e2q12): a Step Functions task uses the .sync integration to wait for the launched job or task to finish. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (0)

Pure recall of a name, default or limit with no decision to make.


## Low-context stems (11)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #7 (e3q29) | Which describes schema-on-read in an S3 data lake? | No scenario: asks what schema-on-read means. Acceptable recall: it defines the core data lake model the outline expects candidates to know. |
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

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (16)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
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
