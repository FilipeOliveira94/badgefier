# Question audit: PDE (gcp-pde)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://cloud.google.com/learn/certification/data-engineer). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report gcp-pde` after editing `gcp-pde.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 5 | 41 | 4 | 0 | 1.98 | 2.20 | 3 | 5 |
| 2 | 50 | 4 | 42 | 4 | 0 | 2.00 | 2.20 | 2 | 5 |
| 3 | 50 | 11 | 38 | 1 | 0 | 1.80 | 2.06 | 2 | 14 |
| 4 | 50 | 13 | 35 | 2 | 0 | 1.78 | 2.04 | 2 | 16 |
| 5 | 50 | 27 | 21 | 2 | 0 | 1.50 | 2.10 | 3 | 28 |
| 6 | 50 | 25 | 23 | 2 | 0 | 1.54 | 1.98 | 4 | 21 |
| 7 | 50 | 36 | 14 | 0 | 0 | 1.28 | 1.86 | 13 | 36 |
| 8 | 50 | 37 | 12 | 1 | 0 | 1.28 | 1.72 | 17 | 41 |
| All | 400 | 158 | 226 | 16 | 0 | 1.65 | 2.02 | 46 | 166 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Designing data processing systems | 88 | 1.81 | 2.77 | 7% |
| 2 Ingesting and processing the data | 100 | 1.61 | 2.37 | 7% |
| 3 Storing the data | 80 | 1.66 | 2.41 | 4% |
| 4 Preparing and using data for analysis | 60 | 1.52 | 1.78 | 0% |
| 5 Maintaining and automating data workloads | 72 | 1.58 | 1.76 | 0% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (78)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #39 (e2q5) | A finance pipeline writes balances that must never be partially updated: either all rows o | Same decision as E1 #22 (e1q26): relational ACID transactions across regions point to Spanner. |
| E3 #9 (e3q49) | A table was dropped 10 days ago and the time travel window is 7 days. What is the remainin | Same fact as E2 #35 (e2q31) statements 2 and 3: fail-safe follows time travel and is reached through Customer Care. |
| E3 #23 (e3q41) | For each statement about BigQuery sharing, select Yes if it is true. | No scenario: statements about BigQuery sharing. Statements 1 and 2 repeat E1 #2 (e1q40): read-only linked dataset, no copy. |
| E3 #44 (e3q27) | A game backend stores player profiles (key lookups) for 50 million players at very high re | Same decision as E1 #32 (e1q25): high-throughput, low-latency key lookups point to Bigtable over BigQuery, Cloud SQL and Cloud Storage. |
| E3 #47 (e3q31) | A star schema has a large fact table and a 20-row status dimension that rarely changes. An | Same principle as E1 #40 (e1q31): denormalize in BigQuery to remove a join. |
| E4 #12 (e4q28) | A partitioned table must keep only 400 days of data, and the team wants older partitions r | Same decision and answer as E1 #27 (e1q30): a partition expiration removes old data automatically. |
| E4 #14 (e4q5) | A daily batch load sometimes runs twice after a scheduler retry and doubles the day's rows | Same decision as E1 #4 (e1q45): make a retried write idempotent so a rerun does not duplicate rows. |
| E4 #23 (e4q22) | A team must choose between Managed Airflow and Workflows for a daily ELT with 30 dependent | Same decision as E1 #11 (e1q22): scheduled batch DAGs with backfills and retries point to Managed Airflow. |
| E4 #24 (e4q15) | A Dataflow batch job joins two 3 TB datasets on customer ID. Neither fits in memory. Which | Same decision as E2 #29 (e2q14): choose a side input or CoGroupByKey by dataset size; E2's explanation already states CoGroupByKey is for large-to-large joins. |
| E4 #27 (e4q14) | Analysts want to clean messy CSV data interactively (split columns, fix formats) and turn  | A, B and C are unrelated to visual preparation, and D echoes the stem. Same decision as E1 #43 (e1q16): a visual Data Fusion tool for non-coders. |
| E4 #43 (e4q11) | A SQL Server database must replicate ongoing changes into BigQuery for analytics while the | Same decision and answer as E2 #34 (e2q10): Datastream for ongoing database CDC into BigQuery. |
| E4 #50 (e4q40) | Your company publishes a dataset to external partners via BigQuery sharing. You want partn | Same decision and answer as E1 #2 (e1q40): egress controls on a BigQuery sharing listing block copies and exports. |
| E5 #2 (e5q37) | A masked column shows hashed values to most users. Which users see real values? | Same fact as E1 #17 (e1q37): Fine-Grained Readers see real values and Masked Readers see masked values. |
| E5 #3 (e5q35) | BI users query a 10 TB table through a dashboard that always shows totals by region and da | B, C and D (CSV export, removing partitioning, BigQuery Admin) fall without product knowledge. Same decision as E1 #42 (e1q35): precompute an aggregate for dashboards. |
| E5 #4 (e5q5) | A batch pipeline loads 3,000 files a day. If one file is malformed, the whole job fails an | Same decision as E1 #21 (e1q6): send malformed records to a dead-letter output so good data keeps flowing. |
| E5 #6 (e5q33) | Users query a BigLake table over Cloud Storage. Do they need IAM access on the bucket? | Same fact as E1 #14 (e1q34): BigLake connection delegates access, so users need no bucket permissions. |
| E5 #8 (e5q47) | Which source shows failed and still-running BigQuery jobs, which Cloud Monitoring query me | Same decision and answer as E1 #12 (e1q47): INFORMATION_SCHEMA.JOBS shows failed and running jobs. |
| E5 #11 (e5q40) | An internal team needs a filtered subset of HR data without access to the HR dataset. What | Same decision and answer as E1 #15 (e1q41): an authorized view gives a subset without source access. |
| E5 #13 (e5q10) | A PostgreSQL database moves to AlloyDB with near-zero downtime. Which service should you u | Same decision as E1 #33 (e1q10): Database Migration Service with continuous replication for a low-downtime database move. |
| E5 #15 (e5q8) | A Spark team on another cloud and a BigQuery team must share the same tables without copie | Same decision as E1 #46 (e1q8): open-format Iceberg tables shared by BigQuery and other engines. |
| E5 #17 (e5q23) | Your Dataflow pipeline code lives in Git. Which practice gives repeatable deployments to t | Same decision as E2 #26 (e2q23): build a template once in CI and deploy it per environment. A, B and D are unrepeatable practices. |
| E5 #19 (e5q39) | Search users type natural questions, and keyword matches miss relevant documents with diff | Same decision as E1 #38 (e1q39): embeddings and vector search for semantic retrieval. B, C and D fall on their face; "different wording" points to semantic search. |
| E5 #21 (e5q26) | A bucket must survive the loss of one region and have predictable, fast replication for ob | Same decision and answer as E2 #49 (e2q50): dual-region with turbo replication for a 15-minute RPO. |
| E5 #23 (e5q9) | A company has 2 PB in a data center with a 1 Gbps link shared with production. They need t | Same decision as E1 #26 (e1q9): data too large for the link goes on Transfer Appliance. |
| E5 #26 (e5q45) | Which two practices make Managed Airflow DAGs repeatable? Each correct answer is a complet | No scenario: asks which practices make DAGs repeatable. B repeats E1 #4 (e1q45) and E retries E4 #48 (e4q46). |
| E5 #33 (e5q21) | For each statement about Pub/Sub exactly-once delivery, select Yes if it is true. | No scenario: statements on exactly-once delivery. Statements 1 and 2 repeat E1 #36 (e1q19): pull only, one region. |
| E5 #38 (e5q27) | A trading app needs relational queries, strong consistency and the ability to scale writes | Same decision as E3 #11 (e3q28) option C: a relational database that must scale writes beyond one machine points to Spanner. |
| E5 #48 (e5q1) | Contractors need to query one table in a dataset that holds 40 other sensitive tables. Wha | Same decision as E1 #7 (e1q1): grant the narrowest BigQuery read role that works. |
| E5 #50 (e5q50) | A Cloud SQL instance must fail over automatically if its zone goes down. What should you e | Same decision and answer as E2 #40 (e2q27): Cloud SQL high availability with a standby in another zone. |
| E6 #8 (e6q23) | A CI/CD pipeline deploys Managed Airflow DAGs. What is the simplest deployment step? | Same fact as E1 #34 (e1q46): DAG files go to the environment bucket's dags/ folder. B, C and D are not realistic deployments. |
| E6 #14 (e6q32) | A data mesh team wants consumers to find curated assets with owners, SLAs and usage notes, | Same capability as E2 #12 (e2q33): Knowledge Catalog data products for domain-owned assets in a data mesh. |
| E6 #15 (e6q11) | For each statement about Datastream, select Yes if it is true. | No scenario: statements about Datastream. Statements 1 to 3 repeat facts behind E2 #34 (e2q10): serverless CDC with backfill into BigQuery. |
| E6 #16 (e6q6) | A Dataform pipeline must fail before publishing if yesterday's partition has fewer than 1, | Same decision as E1 #3 (e1q5): a Dataform assertion gates publishing on data quality. A, C and D are unrelated. |
| E6 #17 (e6q46) | An Airflow task submits a long BigQuery job and holds a worker slot while waiting for it t | Same decision and answer as E2 #38 (e2q45): deferrable mode frees the worker slot while waiting. |
| E6 #22 (e6q12) | A new pipeline must read from an on-premises database over private connectivity. What is t | Same answer as E3 #8 (e3q12): private connectivity to on-premises sources uses Cloud VPN or Interconnect. A, B and C fall without product knowledge. |
| E6 #25 (e6q13) | Dataflow workers are blocked from reaching Cloud Storage after the team removed their exte | Same decision as E1 #35 (e1q12): workers without external IPs need Private Google Access on the subnet. |
| E6 #26 (e6q9) | A company must copy data from an on-premises NFS share to Cloud Storage every hour, and wa | Same decision as E4 #3 (e4q9): Storage Transfer Service with agents for on-premises file systems. |
| E6 #32 (e6q10) | During a heterogeneous database migration, the converted PostgreSQL code fails on a few st | Same fact as E2 #6 (e2q11): conversion workspaces handle schema and code conversion in heterogeneous Database Migration Service jobs. |
| E6 #41 (e6q45) | A DAG needs to rerun a failed day's tasks after a fix, without rerunning other days. What  | Same decision as E2 #9 (e2q46): rerun specific Airflow intervals after a fix. A, B and C are not rerun tools. |
| E6 #42 (e6q8) | A Hive-based lake uses a Hive metastore, and the company wants Spark on ephemeral clusters | Same decision and answer as E3 #37 (e3q15): Dataproc Metastore as a shared Hive metastore for ephemeral clusters. |
| E6 #45 (e6q37) | A RAG pipeline returns irrelevant passages because chunks are entire 200-page manuals. Wha | Same fact as E2 #3 (e2q39) option A: RAG data is split into chunks before embedding. |
| E6 #46 (e6q33) | Lake data is mostly Parquet in Cloud Storage, and analysts need SQL plus Spark access to t | Same decision as E1 #46 (e1q8): Iceberg managed tables for open-format tables with BigQuery DML. |
| E7 #1 (e7q40) | A team shares data with a partner via BigQuery sharing. Who pays for storing the shared da | No scenario: asks who pays for shared data storage. Pairs with E2 #27 (e2q40), whose explanation already states publishers pay storage. |
| E7 #2 (e7q45) | An Airflow DAG mixes 15 steps into one huge Python task. What does the guidance say? | Same fact as E1 #4 (e1q45): each task should be an idempotent, retryable unit. A to C are discouraged or unhelpful. |
| E7 #3 (e7q42) | A mission-critical nightly workload must always get capacity, while other teams' ad hoc wo | Same decision and answer as E1 #39 (e1q42): baseline slots in a dedicated reservation guarantee capacity for a critical workload. |
| E7 #8 (e7q11) | You will migrate a Hadoop data lake to Google Cloud. Which two choices keep the move simpl | Both picks repeat earlier questions: B is E1 #29 (e1q14), E is E1 #41 (e1q15). A, C and D are poor moves by common sense. |
| E7 #9 (e7q16) | You must run a PySpark job once a day that takes 20 minutes and nobody wants to tune clust | Same decision as E2 #17 (e2q15): serverless Spark when nobody wants to manage clusters. |
| E7 #10 (e7q7) | Which statement about Dataflow streaming exactly-once is correct? | No scenario: asks which exactly-once statement is correct. Repeats E4 #29 (e4q7), the yes/no set on the same facts. |
| E7 #11 (e7q50) | A Pub/Sub consumer deployment is risky. How can you roll back message state if it misbehav | Same decision as E4 #17 (e4q18): snapshot a subscription, then seek back to it. |
| E7 #12 (e7q17) | A pipeline must enrich events with a slowly changing 50 MB reference table and also call a | Option A repeats E2 #29 (e2q14), a side input for a small lookup, and D repeats E1 #19 (e1q17), GroupIntoBatches for API calls. |
| E7 #14 (e7q48) | Which two log types are always written and can't be disabled? Each correct answer is a com | No scenario: asks which logs are always on. Same fact as E6 #28 (e6q2): Admin Activity logs cannot be disabled. |
| E7 #19 (e7q27) | A compliance rule says records must not be modified or deleted for 5 years, and nobody, in | Same decision as E1 #9 (e1q28): a locked retention policy cannot be shortened or removed. |
| E7 #24 (e7q21) | Writing to BigQuery from a Storage Write API default stream, what delivery semantics apply | No scenario: asks the default stream's semantics. Same fact as E2 #7 (e2q29) option A: the default stream is at-least-once. |
| E7 #28 (e7q28) | Which two workloads fit AlloyDB well? Each correct answer is a complete solution. | Option B repeats E2 #31 (e2q24): AlloyDB for PostgreSQL with heavy reporting on live data. |
| E7 #30 (e7q14) | A team needs a pipeline that reads Kafka topics, transforms with SQL-like logic and writes | A, B and D are prep, scheduled-load and file tools. Same decision as E3 #22 (e3q14): Dataflow for unified batch and streaming Beam code. |
| E7 #32 (e7q18) | Users' activity is grouped by visits, and each user's visits are separate. Which window ty | Same decision and answer as E1 #49 (e1q18): session windows group a key's events by inactivity. The stem's "per key by inactivity" restates A. |
| E7 #33 (e7q5) | A pipeline writes to a custom external sink from a Dataflow DoFn, and retries cause duplic | Same fix as E1 #4 (e1q45): make writes idempotent so retries do not duplicate. |
| E7 #34 (e7q3) | BigQuery CMEK keys for a US multi-region dataset should live where? | Same fact as E1 #37 (e1q3): a multi-region dataset needs a key ring in the matching multi-region location. |
| E7 #37 (e7q8) | A company wants analysts to query Azure Blob data and join it with BigQuery tables, writin | Same decision as E2 #21 (e2q8): BigQuery Omni queries data in another cloud without copying it. |
| E7 #42 (e7q1) | An organization wants every new project to block creating resources in regions outside the | Same decision as E1 #31 (e1q2): an organization policy on resource locations, here with a folder override. |
| E7 #43 (e7q43) | A Dataflow batch job with FlexRS is queued. What can delay it? | Same fact as E3 #29 (e3q43): FlexRS jobs can start up to 6 hours later. |
| E8 #1 (e8q6) | A batch pipeline must be restartable after failure halfway through 20 steps. What design p | Same principle as E1 #4 (e1q45): idempotent writes make reruns safe. A, B and D (one transaction, local disks, delete inputs) fall by common sense. |
| E8 #2 (e8q24) | Sequential order IDs used as Bigtable row keys create hotspots. What does the guidance sug | Same decision as E2 #2 (e2q26): do not start Bigtable row keys with a sequential value; spread writes. |
| E8 #5 (e8q31) | Which two choices make a BigQuery warehouse model faster for analytics? Each correct answe | No scenario. A, C and E (STRING numbers, over-normalizing, daily shards) are plainly slower. B and D repeat E1 #40 (e1q31) and E1 #16 (e1q29). |
| E8 #8 (e8q35) | Many users run the same costly query; results rarely change. Which guidance helps cost? | Same fact as E4 #7 (e4q35): materialize a reused result once instead of recomputing it. |
| E8 #10 (e8q37) | A BigQuery ML model needs features scaled and bucketed in training and prediction. What av | Same decision and answer as E2 #41 (e2q37): the TRANSFORM clause keeps training and prediction preprocessing aligned. |
| E8 #11 (e8q11) | Hive SQL scripts must be converted to GoogleSQL as part of a Hadoop migration to BigQuery. | Same tool as E1 #30 (e1q11): BigQuery Migration Service translates SQL dialects, here Hive instead of Teradata. |
| E8 #12 (e8q17) | A dead-letter topic is set, but failed messages never arrive there. Delivery attempts reac | Same fix as E2 #4 (e2q20) option A: the Pub/Sub service agent needs Publisher on the dead-letter topic. |
| E8 #13 (e8q7) | A team must clean product names (trim, fix case, map synonyms) in BigQuery and wants AI su | Same decision and answer as E2 #48 (e2q7): BigQuery data preparation with Gemini suggestions. |
| E8 #16 (e8q44) | A team pays for a 100-node Spark cluster running 24/7 but jobs run only 3 hours a day. Wha | Same decision as E1 #1 (e1q43): job-scoped clusters avoid paying for idle hours. The other options each say "still idle". |
| E8 #22 (e8q4) | An analyst group must query only aggregated sales by region, never individual transactions | Option A repeats E1 #15 (e1q41) and E5 #11 (e5q40): an authorized view exposes a subset without source access. |
| E8 #23 (e8q22) | Your DAG triggers a Dataflow job, a Spark job and a BigQuery query. Which operators should | Same fact as E4 #9 (e4q45): prefer Google Cloud operators; DockerOperator and SubDAGs are discouraged. |
| E8 #24 (e8q5) | A Pub/Sub to BigQuery path is at-least-once. Reports must not double count. Where is dedup | Same decision as E1 #47 (e1q7): deduplicate downstream on a business key. A and C make duplicates worse and D applies to buckets. |
| E8 #27 (e8q38) | A RAG system must keep track of where each retrieved passage came from to cite it. What sh | Same fact as E2 #3 (e2q39) option A: keep source metadata with each chunk. A, B and D (full PDF bytes, vectors only, metrics) fall away. |
| E8 #31 (e8q29) | A table is clustered by user_id. Queries filter on event_type only. What happens? | Same decision as E4 #41 (e4q29): clustering order matters, so filters starting at the first column benefit most. |
| E8 #35 (e8q3) | A data residency rule says personal data of EU customers must be stored in the EU. Which c | Same decision as E1 #31 (e1q2): enforce locations with an organization policy on resource locations. |
| E8 #40 (e8q14) | A Spark job on Managed Spark is the right choice when which is true? | No scenario: asks when Managed Spark is the right choice. Same decision as E1 #29 (e1q14): reuse existing Spark code. |
| E8 #45 (e8q9) | A 200 TB on-premises dataset must move, and the network link is fast enough to finish in 3 | Same decision and answer as E7 #25 (e7q9): a large transfer over a good link uses Storage Transfer Service, not a Transfer Appliance. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (20)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #3 (e3q13) | A pipeline reads from a Cloud Storage bucket in us-central1 and writes to a BigQuery datas | A, B and C fall without product knowledge (any region, global, a far region); running next to the data is common sense. |
| E3 #33 (e3q11) | You plan a migration of 200 Hive and Spark pipelines to Google Cloud. Which two steps belo | A, B and E (delete the old cluster first, rewrite before testing, switch everyone at once) are bad practice by common sense; no platform knowledge needed. |
| E4 #48 (e4q46) | Transient API errors make some DAG tasks fail once and succeed on rerun. What is the right | A to C (disable the DAG, merge tasks, lower parallelism) make no sense for transient errors; retries is the common-sense answer. |
| E4 #49 (e4q24) | An analytics team runs large SQL aggregations over 80 TB of sales history. Which storage f | Large SQL aggregations map to a warehouse at once; Memorystore and Cloud SQL are not serious options. |
| E5 #37 (e5q7) | Analysts generate SQL with Gemini to clean a table and want to put it in a nightly job. Wh | A, B and C (skip checks, no testing, no review) are bad practice by common sense; no platform knowledge needed. |
| E7 #5 (e7q6) | Two systems disagree on order counts. You want a repeatable check comparing row counts and | A, B and D (once by hand, only on a complaint, an unmonitored project) are poor practice by common sense; a pipeline step is the obvious answer. |
| E7 #15 (e7q10) | You migrate a MySQL database to Cloud SQL for MySQL. Which migration type is this in Datab | Same engine on both sides is called homogeneous; the stem gives the answer away, and it drives no design decision. |
| E7 #21 (e7q24) | Dataform repositories should use a Git provider for review and history. Which is supported | No scenario: asks which Git provider Dataform supports. A, B and D are not Git providers, so only GitHub fits. |
| E7 #41 (e7q46) | Which component of a Managed Airflow environment stores the Airflow metadata? | No scenario: asks which Airflow component stores metadata. Common sense answers it: a database stores metadata. |
| E7 #48 (e7q41) | A data clean room has how many shared resources at most? | No scenario: asks a clean room's resource limit. A limit that drives no decision. |
| E8 #15 (e8q41) | An authorized dataset can include up to how many authorized resources in a dataset's acces | No scenario: asks the size limit of a dataset access list. A limit that drives no decision. |
| E8 #17 (e8q46) | Which Airflow version does Managed Airflow Gen 3 support? | No scenario: asks which Airflow versions Gen 3 supports. A version fact that drives no decision. |
| E8 #18 (e8q33) | Since April 2026, what is Dataplex Universal Catalog called? | No scenario: asks the new name of a product. A name that drives no decision. |
| E8 #20 (e8q45) | Where do Managed Airflow tasks run? | No scenario: asks where Airflow tasks run. Workers run tasks by definition; common sense answers it. |
| E8 #21 (e8q12) | A pipeline will process data from 15 sources into one warehouse. In planning, what should  | B, C and D (dashboard layouts, executor memory, machine images) are premature details by common sense; "sources, sinks, transforms" is the obvious start. |
| E8 #28 (e8q50) | A managed DR failover can happen how often at most? | No scenario: asks how often a managed DR failover can run. A limit that drives no decision. |
| E8 #29 (e8q10) | During a database migration with continuous replication, when should you cut over? | A, C and D (before the load, right after creating the job, never) are wrong by common sense; cutting over once in sync is the point of continuous migration. |
| E8 #37 (e8q16) | A visual pipeline tool and a code-first tool are being compared. Which two statements abou | No scenario: asks which statements about Cloud Data Fusion are true. Product trivia (CDAP, plugin Hub) that drives no decision. |
| E8 #44 (e8q47) | Cloud Monitoring BigQuery query metrics can be delayed by up to how long? | No scenario: asks how long query metrics can be delayed. A limit that drives no decision. |
| E8 #50 (e8q8) | Which design choice keeps a pipeline easiest to move to another cloud later? | No scenario. A, B and D (monolith, proprietary formats, hard-coded IDs) are poor practice by common sense; open formats are the obvious answer. |

## Low-context stems (46)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #9 (e1q28) | For each statement about Cloud Storage retention, select Yes if it is true. | No scenario: statements about Cloud Storage retention locks. Acceptable recall: the lock rules decide compliance designs. |
| E1 #34 (e1q46) | Where do you deploy a new DAG file so a Managed Service for Apache Airflow environment pic | No scenario: asks where DAG files go. Side detail of DAG authoring; acceptable recall because it decides deployment. |
| E1 #36 (e1q19) | A subscriber needs exactly-once delivery from Pub/Sub. Which configuration supports it? | No scenario: asks which configuration supports exactly-once delivery. Acceptable recall: the limits decide subscription design. |
| E2 #27 (e2q40) | A partner subscribes to your BigQuery sharing listing and runs queries against the linked  | No scenario: asks who pays for subscriber queries on a shared dataset. A billing fact, not a decision. |
| E2 #35 (e2q31) | For each statement about BigQuery time travel and fail-safe, select Yes if it is true. | No scenario: statements about time travel and fail-safe windows. Side detail of corruption recovery. |
| E3 #23 (e3q41) | For each statement about BigQuery sharing, select Yes if it is true. | No scenario: statements about BigQuery sharing. Statements 1 and 2 repeat E1 #2 (e1q40): read-only linked dataset, no copy. |
| E3 #50 (e3q4) | For each statement about Organization Policy and IAM, select Yes if it is true. | No scenario: statements on how IAM and Organization Policy differ and inherit. Acceptable recall: the split decides where a control belongs. |
| E4 #22 (e4q17) | In a Dataflow pipeline, what decides when the results for a window are emitted by default? | No scenario: asks what triggers a window's output by default. Acceptable recall: the default trigger drives late-data and windowing design. |
| E4 #29 (e4q7) | For each statement about Dataflow exactly-once processing, select Yes if it is true. | No scenario: statements about Dataflow exactly-once processing. Acceptable recall: the limits decide where deduplication is still needed. |
| E5 #1 (e5q36) | Which BI Engine fact is true? | No scenario: asks which statement about BI Engine is true. Acceptable recall: its memory-based sizing drives capacity planning. |
| E5 #26 (e5q45) | Which two practices make Managed Airflow DAGs repeatable? Each correct answer is a complet | No scenario: asks which practices make DAGs repeatable. B repeats E1 #4 (e1q45) and E retries E4 #48 (e4q46). |
| E5 #33 (e5q21) | For each statement about Pub/Sub exactly-once delivery, select Yes if it is true. | No scenario: statements on exactly-once delivery. Statements 1 and 2 repeat E1 #36 (e1q19): pull only, one region. |
| E6 #15 (e6q11) | For each statement about Datastream, select Yes if it is true. | No scenario: statements about Datastream. Statements 1 to 3 repeat facts behind E2 #34 (e2q10): serverless CDC with backfill into BigQuery. |
| E6 #21 (e6q35) | Window functions can replace which costly query pattern, according to BigQuery guidance? | No scenario: asks which pattern window functions replace. Side detail of query tuning; acceptable recall. |
| E6 #35 (e6q24) | Which statement about Nearline storage is correct? | No scenario: asks which statement about Nearline is correct. Acceptable recall: minimum durations and retrieval fees drive class choice. |
| E6 #37 (e6q3) | Which two statements about CMEK on Google Cloud are true? Each correct answer is a complet | No scenario: asks which statements about CMEK are true. Acceptable recall: key control decides key-management design. |
| E7 #1 (e7q40) | A team shares data with a partner via BigQuery sharing. Who pays for storing the shared da | No scenario: asks who pays for shared data storage. Pairs with E2 #27 (e2q40), whose explanation already states publishers pay storage. |
| E7 #4 (e7q26) | Which Cloud Storage location gives the lowest storage price with redundancy across zones? | No scenario: asks which location has the lowest storage price. Side detail of storage planning; acceptable recall for cost comparison. |
| E7 #7 (e7q29) | How many columns can you cluster a BigQuery table by? | No scenario: asks the clustering column limit. Acceptable recall: the limit bounds clustering designs. |
| E7 #10 (e7q7) | Which statement about Dataflow streaming exactly-once is correct? | No scenario: asks which exactly-once statement is correct. Repeats E4 #29 (e4q7), the yes/no set on the same facts. |
| E7 #14 (e7q48) | Which two log types are always written and can't be disabled? Each correct answer is a com | No scenario: asks which logs are always on. Same fact as E6 #28 (e6q2): Admin Activity logs cannot be disabled. |
| E7 #21 (e7q24) | Dataform repositories should use a Git provider for review and history. Which is supported | No scenario: asks which Git provider Dataform supports. A, B and D are not Git providers, so only GitHub fits. |
| E7 #23 (e7q15) | A Data Fusion pipeline runs nightly. Where does it execute? | No scenario: asks where a Data Fusion pipeline executes. Side detail of the product. |
| E7 #24 (e7q21) | Writing to BigQuery from a Storage Write API default stream, what delivery semantics apply | No scenario: asks the default stream's semantics. Same fact as E2 #7 (e2q29) option A: the default stream is at-least-once. |
| E7 #27 (e7q38) | Which BigQuery function generates text embeddings for semantic search in SQL? | No scenario: asks which function generates embeddings. Function-name recall. |
| E7 #29 (e7q4) | For each statement about BigQuery column-level access, select Yes if it is true. | No scenario: statements about column-level access. Acceptable recall: the policy tag rules decide access design. |
| E7 #35 (e7q44) | Which billing model bills BigQuery on-demand queries? | No scenario: asks the billing basis of on-demand queries. Acceptable recall: it drives cost estimates. |
| E7 #41 (e7q46) | Which component of a Managed Airflow environment stores the Airflow metadata? | No scenario: asks which Airflow component stores metadata. Common sense answers it: a database stores metadata. |
| E7 #48 (e7q41) | A data clean room has how many shared resources at most? | No scenario: asks a clean room's resource limit. A limit that drives no decision. |
| E8 #3 (e8q20) | For each statement about Pub/Sub, select Yes if it is true. | No scenario: statements about Pub/Sub subscriptions and transforms. Acceptable recall: replay and retention behaviours decide designs. |
| E8 #4 (e8q36) | Which statement about dry runs on tables with row-level security is true? | No scenario: asks what a dry run reports on a table with row-level security. Obscure side detail (docs: dry runs report 0 bytes there). |
| E8 #5 (e8q31) | Which two choices make a BigQuery warehouse model faster for analytics? Each correct answe | No scenario. A, C and E (STRING numbers, over-normalizing, daily shards) are plainly slower. B and D repeat E1 #40 (e1q31) and E1 #16 (e1q29). |
| E8 #6 (e8q18) | Watermarks in Dataflow are determined by what? | No scenario: asks what determines watermarks. Acceptable recall: it drives late-data handling. |
| E8 #15 (e8q41) | An authorized dataset can include up to how many authorized resources in a dataset's acces | No scenario: asks the size limit of a dataset access list. A limit that drives no decision. |
| E8 #17 (e8q46) | Which Airflow version does Managed Airflow Gen 3 support? | No scenario: asks which Airflow versions Gen 3 supports. A version fact that drives no decision. |
| E8 #18 (e8q33) | Since April 2026, what is Dataplex Universal Catalog called? | No scenario: asks the new name of a product. A name that drives no decision. |
| E8 #19 (e8q40) | Clean room subscribers can't see what? | No scenario: asks what clean room subscribers cannot see. Side detail of sharing. |
| E8 #20 (e8q45) | Where do Managed Airflow tasks run? | No scenario: asks where Airflow tasks run. Workers run tasks by definition; common sense answers it. |
| E8 #26 (e8q30) | Deleted data counted in time travel and fail-safe storage is billed how under physical sto | No scenario: asks how time travel storage is billed under physical billing. Acceptable recall: it decides the billing-model choice. |
| E8 #28 (e8q50) | A managed DR failover can happen how often at most? | No scenario: asks how often a managed DR failover can run. A limit that drives no decision. |
| E8 #33 (e8q27) | Which statement about lifecycle rules is true? | No scenario: asks which statement about lifecycle rules is true. Acceptable recall: asynchronous actions affect retention planning. |
| E8 #37 (e8q16) | A visual pipeline tool and a code-first tool are being compared. Which two statements abou | No scenario: asks which statements about Cloud Data Fusion are true. Product trivia (CDAP, plugin Hub) that drives no decision. |
| E8 #40 (e8q14) | A Spark job on Managed Spark is the right choice when which is true? | No scenario: asks when Managed Spark is the right choice. Same decision as E1 #29 (e1q14): reuse existing Spark code. |
| E8 #43 (e8q39) | Which BigQuery function filters rows with a natural-language condition evaluated by a mode | No scenario: asks which function filters rows with a natural-language condition. Function-name recall. |
| E8 #44 (e8q47) | Cloud Monitoring BigQuery query metrics can be delayed by up to how long? | No scenario: asks how long query metrics can be delayed. A limit that drives no decision. |
| E8 #50 (e8q8) | Which design choice keeps a pipeline easiest to move to another cloud later? | No scenario. A, B and D (monolith, proprietary formats, hard-coded IDs) are poor practice by common sense; open formats are the obvious answer. |

## Possibly stale facts (2)

Product names, defaults or limits that may have changed; recheck the source.

| Question | Stem | Note |
| --- | --- | --- |
| E2 #11 (e2q34) | A Data Studio dashboard over BigQuery feels slow, and the same small set of tables is quer | Stem says Data Studio, which is now Looker Studio. Stem says "in memory" and C is "BI Engine ... in-memory", which echoes it. |
| E6 #12 (e6q41) | Executives need a weekly sales report from BigQuery data, viewable in a browser without Bi | Stem and C name Data Studio, now Looker Studio (E2 #11 has the same issue); A, B and D fall without product knowledge. |

## Giveaways (71)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #43 (e1q16) | Business analysts with no coding skills must build and maintain pipelines that join files  | Stem says visual designer and no coding; B repeats "visual" and A, C, D need code or do not join files. |
| E1 #50 (e1q48) | A streaming Dataflow job's results are getting further behind real time. Which metric tell | A, B and C (restarts, disk size, vCPU count) are not lag measures; only D names freshness. |
| E2 #11 (e2q34) | A Data Studio dashboard over BigQuery feels slow, and the same small set of tables is quer | Stem says Data Studio, which is now Looker Studio. Stem says "in memory" and C is "BI Engine ... in-memory", which echoes it. |
| E2 #37 (e2q16) | Daily Parquet files land in Cloud Storage and must be loaded into a BigQuery table with th | A, D and E (Spanner change stream, Pub/Sub, Bigtable app profile) are from unrelated products, so only B and C remain. |
| E3 #3 (e3q13) | A pipeline reads from a Cloud Storage bucket in us-central1 and writes to a BigQuery datas | A, B and C fall without product knowledge (any region, global, a far region); running next to the data is common sense. |
| E3 #18 (e3q2) | Auditors ask who read rows from a sensitive BigQuery table last month. Which logs record t | D repeats "by default" from the stem's question and is the only option describing BigQuery reads. |
| E3 #19 (e3q48) | Users report that BigQuery queries are queued for a long time in one project at peak hours | A, B and D (Autoclass, Key Visualizer, Pub/Sub snapshots) belong to other products, so C and E stand out. |
| E3 #25 (e3q8) | A company plans to grow from 5 TB to 2 PB over three years with unpredictable query peaks, | B, C and D (fixed cluster, Cloud SQL, one VM) fail the "no capacity planning" need on their face; only A scales. |
| E3 #32 (e3q17) | A daily job upserts changed customer rows from a staging table into a BigQuery dimension t | A, B and C (materialized view, delete then insert, snapshot) are plainly not upserts; MERGE is the only upsert statement. |
| E3 #33 (e3q11) | You plan a migration of 200 Hive and Spark pipelines to Google Cloud. Which two steps belo | A, B and E (delete the old cluster first, rewrite before testing, switch everyone at once) are bad practice by common sense; no platform knowledge needed. |
| E3 #34 (e3q38) | You need to group customers into segments from purchase behaviour in BigQuery, with no lab | "No labels" points to unsupervised clustering; regression, logistic regression and ARIMA_PLUS fall on general ML knowledge alone. |
| E3 #40 (e3q1) | A nightly Dataflow pipeline reads one bucket and writes one BigQuery dataset. It currently | B and D (a key in the bucket, Owner role) are plainly unsafe, A breaks the job, and C echoes "only the roles it needs". |
| E3 #41 (e3q7) | A raw zone keeps every original file. Last week's transformation had a bug that produced w | The stem says the raw zone keeps every original file; B (reprocess the raw files) follows directly and the others lose or hand-patch data. |
| E4 #2 (e4q36) | Before running a costly query, an analyst wants to know how many bytes it will process. Wh | A, B and C (cache off, LIMIT, batch priority) do not estimate anything and fall without product knowledge; D echoes "how many bytes it will process". |
| E4 #26 (e4q31) | Application events stream into BigQuery from Java services. Which API is recommended for n | A, C and D are batch or scheduled paths; the stem says streaming, so only B stands out. |
| E4 #27 (e4q14) | Analysts want to clean messy CSV data interactively (split columns, fix formats) and turn  | A, B and C are unrelated to visual preparation, and D echoes the stem. Same decision as E1 #43 (e1q16): a visual Data Fusion tool for non-coders. |
| E4 #31 (e4q39) | An analyst wants a model that predicts whether a customer will churn (yes or no) using SQL | "Yes or no" points to a binary classifier; k-means, linear regression and ARIMA_PLUS fall on general ML knowledge alone. |
| E4 #34 (e4q13) | A Dataflow job must encrypt its state and temporary data with a key the company controls.  | A is the only option about encryption; B, C and D are network, disk size and delivery mode. |
| E4 #39 (e4q12) | Before building a pipeline, you list sources, sinks, transformations and orchestration. A  | The stem says daily file and morning reads; D echoes "daily batch" and A to C are overbuilt for 2 GB. |
| E4 #48 (e4q46) | Transient API errors make some DAG tasks fail once and succeed on rerun. What is the right | A to C (disable the DAG, merge tasks, lower parallelism) make no sense for transient errors; retries is the common-sense answer. |
| E4 #49 (e4q24) | An analytics team runs large SQL aggregations over 80 TB of sales history. Which storage f | Large SQL aggregations map to a warehouse at once; Memorystore and Cloud SQL are not serious options. |
| E5 #3 (e5q35) | BI users query a 10 TB table through a dashboard that always shows totals by region and da | B, C and D (CSV export, removing partitioning, BigQuery Admin) fall without product knowledge. Same decision as E1 #42 (e1q35): precompute an aggregate for dashboards. |
| E5 #14 (e5q4) | A team wants one Google group to manage table data in the 'marketing' dataset only. What s | B and C grant Owner or Admin on the organization or project, and D works per user per table; only A is a narrow group grant. |
| E5 #17 (e5q23) | Your Dataflow pipeline code lives in Git. Which practice gives repeatable deployments to t | Same decision as E2 #26 (e2q23): build a template once in CI and deploy it per environment. A, B and D are unrepeatable practices. |
| E5 #19 (e5q39) | Search users type natural questions, and keyword matches miss relevant documents with diff | Same decision as E1 #38 (e1q39): embeddings and vector search for semantic retrieval. B, C and D fall on their face; "different wording" points to semantic search. |
| E5 #22 (e5q38) | A BigQuery ML model is trained. How do you check its quality on held-out data in SQL? | Check quality on held-out data points to ML.EVALUATE; the other options are named for prediction, embeddings and search. |
| E5 #27 (e5q13) | A pipeline in project A must write to a BigQuery dataset in project B. How should you give | B, C and D (a user account, a public dataset, a copy) are poor practice by common sense; only A is a narrow cross-project grant. |
| E5 #29 (e5q22) | You want to start a Managed Airflow DAG whenever a file lands in a bucket rather than on a | Yes/no framing: A, B and C are implausible ways to trigger a DAG, so D follows. |
| E5 #32 (e5q12) | A data source sends events in bursts up to 50x normal volume. Downstream processing must n | A, B and D (direct writes, a database as a queue, a scheduler job per event) are not buffers; only Pub/Sub fits. |
| E5 #35 (e5q30) | An events table has a repeated RECORD of items. Analysts need one row per item. What shoul | A, B and D are not row-flattening tools; UNNEST is the one function that turns an array into rows. |
| E5 #37 (e5q7) | Analysts generate SQL with Gemini to clean a table and want to put it in a nightly job. Wh | A, B and C (skip checks, no testing, no review) are bad practice by common sense; no platform knowledge needed. |
| E5 #40 (e5q34) | A lake team wants quality results from many domains published on each table's entry so con | A, B and D (manual descriptions, a local CSV, weekly email) are not discoverable; publishing to the table entry is the only catalog-native option. |
| E5 #42 (e5q46) | A Dataform workflow must run right after a Managed Airflow task loads raw data. What is a  | A, B and C (lifecycle rule, same start hour, manual start) fall without product knowledge; D echoes "right after". |
| E5 #49 (e5q17) | Raw text reviews in BigQuery must be enriched with sentiment and a short summary during a  | A, C and D (retention lock, BI Engine, clustering) are unrelated to enrichment, leaving B and E. |
| E6 #5 (e6q34) | A Looker dashboard needs the same business definition of 'net revenue' everywhere. What he | A, B and D (STRING column, own SQL, copied formula) are plainly worse; C echoes "same business definition ... everywhere". |
| E6 #6 (e6q16) | Small CSV files from 40 partners differ slightly in column order and naming. You must stan | A, B and C (ML model, Pub/Sub keys, Bigtable) are unrelated to SQL column mapping; only D fits. |
| E6 #8 (e6q23) | A CI/CD pipeline deploys Managed Airflow DAGs. What is the simplest deployment step? | Same fact as E1 #34 (e1q46): DAG files go to the environment bucket's dags/ folder. B, C and D are not realistic deployments. |
| E6 #12 (e6q41) | Executives need a weekly sales report from BigQuery data, viewable in a browser without Bi | Stem and C name Data Studio, now Looker Studio (E2 #11 has the same issue); A, B and D fall without product knowledge. |
| E6 #16 (e6q6) | A Dataform pipeline must fail before publishing if yesterday's partition has fewer than 1, | Same decision as E1 #3 (e1q5): a Dataform assertion gates publishing on data quality. A, C and D are unrelated. |
| E6 #22 (e6q12) | A new pipeline must read from an on-premises database over private connectivity. What is t | Same answer as E3 #8 (e3q12): private connectivity to on-premises sources uses Cloud VPN or Interconnect. A, B and C fall without product knowledge. |
| E6 #24 (e6q1) | A security review finds pipeline service account keys stored in a Git repository. What is  | A, C and D keep keys in Git or share one key; B (attached service accounts, no keys) is the only safe practice. |
| E6 #41 (e6q45) | A DAG needs to rerun a failed day's tasks after a fix, without rerunning other days. What  | Same decision as E2 #9 (e2q46): rerun specific Airflow intervals after a fix. A, B and C are not rerun tools. |
| E6 #49 (e6q17) | A streaming pipeline must count events per 1-minute clock interval with no overlap. Which  | The stem says "no overlap" and C says "non-overlapping"; A, B and D describe overlap, gaps or counts. |
| E7 #2 (e7q45) | An Airflow DAG mixes 15 steps into one huge Python task. What does the guidance say? | Same fact as E1 #4 (e1q45): each task should be an idempotent, retryable unit. A to C are discouraged or unhelpful. |
| E7 #5 (e7q6) | Two systems disagree on order counts. You want a repeatable check comparing row counts and | A, B and D (once by hand, only on a complaint, an unmonitored project) are poor practice by common sense; a pipeline step is the obvious answer. |
| E7 #8 (e7q11) | You will migrate a Hadoop data lake to Google Cloud. Which two choices keep the move simpl | Both picks repeat earlier questions: B is E1 #29 (e1q14), E is E1 #41 (e1q15). A, C and D are poor moves by common sense. |
| E7 #17 (e7q13) | A pipeline design must deliver data to analysts within 1 hour of creation, and sources emi | A, C and D (monthly shipment, manual uploads, weekly reload) fail the one-hour target on their face. |
| E7 #18 (e7q37) | A masking rule should show only the year of a birth date to analysts. Which rule fits? | The stem asks for "year" and D is the "date year mask"; A to C are other mask types. |
| E7 #21 (e7q24) | Dataform repositories should use a Git provider for review and history. Which is supported | No scenario: asks which Git provider Dataform supports. A, B and D are not Git providers, so only GitHub fits. |
| E7 #26 (e7q47) | A team wants an email when a Dataflow job's data freshness exceeds 10 minutes. How? | A, B and D are manual checks or spend-only; only an alerting policy sends an email automatically. |
| E7 #30 (e7q14) | A team needs a pipeline that reads Kafka topics, transforms with SQL-like logic and writes | A, B and D are prep, scheduled-load and file tools. Same decision as E3 #22 (e3q14): Dataflow for unified batch and streaming Beam code. |
| E7 #32 (e7q18) | Users' activity is grouped by visits, and each user's visits are separate. Which window ty | Same decision and answer as E1 #49 (e1q18): session windows group a key's events by inactivity. The stem's "per key by inactivity" restates A. |
| E7 #36 (e7q32) | Analysts want Google Ads data in BigQuery daily without writing code. What should you use? | A, B and C (databases, messages, files) cannot read Google Ads; only the transfer service has that connector. |
| E7 #38 (e7q20) | A topic needs messages delivered as files in Cloud Storage for archive, without code. What | The stem asks for files in Cloud Storage without code, and A is the Cloud Storage subscription; B and D need code or servers. |
| E7 #39 (e7q36) | To find why a dashboard query is slow, which BigQuery feature shows stage-level time and d | A, B and D (billing export, access list, schema tab) cannot show stage timing; only the execution graph does. |
| E8 #1 (e8q6) | A batch pipeline must be restartable after failure halfway through 20 steps. What design p | Same principle as E1 #4 (e1q45): idempotent writes make reruns safe. A, B and D (one transaction, local disks, delete inputs) fall by common sense. |
| E8 #5 (e8q31) | Which two choices make a BigQuery warehouse model faster for analytics? Each correct answe | No scenario. A, C and E (STRING numbers, over-normalizing, daily shards) are plainly slower. B and D repeat E1 #40 (e1q31) and E1 #16 (e1q29). |
| E8 #14 (e8q2) | Developers need to test pipelines with realistic but non-sensitive data. Production holds  | B, C and D (production access, unchanged copies, no audit logs) expose personal data or reduce oversight; only A is a safe practice. |
| E8 #16 (e8q44) | A team pays for a 100-node Spark cluster running 24/7 but jobs run only 3 hours a day. Wha | Same decision as E1 #1 (e1q43): job-scoped clusters avoid paying for idle hours. The other options each say "still idle". |
| E8 #21 (e8q12) | A pipeline will process data from 15 sources into one warehouse. In planning, what should  | B, C and D (dashboard layouts, executor memory, machine images) are premature details by common sense; "sources, sinks, transforms" is the obvious start. |
| E8 #23 (e8q22) | Your DAG triggers a Dataflow job, a Spark job and a BigQuery query. Which operators should | Same fact as E4 #9 (e4q45): prefer Google Cloud operators; DockerOperator and SubDAGs are discouraged. |
| E8 #24 (e8q5) | A Pub/Sub to BigQuery path is at-least-once. Reports must not double count. Where is dedup | Same decision as E1 #47 (e1q7): deduplicate downstream on a business key. A and C make duplicates worse and D applies to buckets. |
| E8 #25 (e8q32) | Data profile results should appear on a table's Data profile tab in BigQuery. What must be | B, C and D (lineage, snapshot, row policy) do not publish profile results; only the scan's publish option does. |
| E8 #27 (e8q38) | A RAG system must keep track of where each retrieved passage came from to cite it. What sh | Same fact as E2 #3 (e2q39) option A: keep source metadata with each chunk. A, B and D (full PDF bytes, vectors only, metrics) fall away. |
| E8 #29 (e8q10) | During a database migration with continuous replication, when should you cut over? | A, C and D (before the load, right after creating the job, never) are wrong by common sense; cutting over once in sync is the point of continuous migration. |
| E8 #30 (e8q15) | A Dataflow pipeline processes 1 billion records with uneven keys, and one stage is slow. W | A, B and D (schema tab, bucket listing, VM startup logs) cannot show stage timing; only the execution details view does. |
| E8 #34 (e8q13) | Data in transit between Google Cloud services in a pipeline must be encrypted. What must y | B and C (CSV versus Avro, a VPN tunnel) do not encrypt anything; D says nothing is needed, which only default knowledge confirms. |
| E8 #42 (e8q28) | A table is partitioned by day and queried mostly by the last 7 days. Which practice reduce | B, C and D (join first, SELECT *, LIMIT) do not cut cost; filtering on the partition column is the obvious fix. |
| E8 #46 (e8q19) | A streaming pipeline writes events to Bigtable for serving and to BigQuery for analytics.  | Writing to two sinks from one pipeline is the only option that fits the stem; B, C and D describe batch ETL or reverse ETL. |
| E8 #49 (e8q48) | Which logging setting should you check if BigQuery Data Access logs are missing from a sin | A, B and C (slot size, clustering, storage class) do not affect log routing; only the sink settings do. |
| E8 #50 (e8q8) | Which design choice keeps a pipeline easiest to move to another cloud later? | No scenario. A, B and D (monolith, proprietary formats, hard-coded IDs) are poor practice by common sense; open formats are the obvious answer. |

## Other notes (0)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).


## Near-duplicate check (8 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E3Q31 (e3q25) ~ E8Q41 (e8q25) | 0.00 | 1.00 |
| E3Q34 (e3q38) ~ E4Q31 (e4q39) | 0.03 | 1.00 |
| E3Q31 (e3q25) ~ E5Q28 (e5q25) | 0.00 | 0.60 |
| E3Q44 (e3q27) ~ E4Q49 (e4q24) | 0.00 | 0.60 |
| E3Q44 (e3q27) ~ E6Q18 (e6q25) | 0.00 | 0.60 |
| E3Q45 (e3q16) ~ E4Q24 (e4q15) | 0.00 | 0.60 |
| E4Q49 (e4q24) ~ E6Q18 (e6q25) | 0.00 | 0.60 |
| E5Q28 (e5q25) ~ E8Q41 (e8q25) | 0.03 | 0.60 |
