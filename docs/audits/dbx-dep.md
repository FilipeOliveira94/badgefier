# Question audit: DE Pro (dbx-dep)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 480 questions in 8 exams. Regenerate with `python3 tools/audit.py report dbx-dep` after editing `dbx-dep.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 60 | 7 | 50 | 3 | 0 | 1.93 | 2.05 | 5 | 7 |
| 2 | 60 | 12 | 45 | 3 | 0 | 1.85 | 2.03 | 5 | 6 |
| 3 | 60 | 28 | 32 | 0 | 0 | 1.53 | 1.95 | 5 | 16 |
| 4 | 60 | 26 | 34 | 0 | 0 | 1.57 | 1.93 | 4 | 13 |
| 5 | 60 | 36 | 24 | 0 | 0 | 1.40 | 1.97 | 4 | 17 |
| 6 | 60 | 44 | 16 | 0 | 0 | 1.27 | 1.93 | 5 | 19 |
| 7 | 60 | 44 | 16 | 0 | 0 | 1.27 | 1.85 | 9 | 27 |
| 8 | 60 | 43 | 17 | 0 | 0 | 1.28 | 1.77 | 14 | 32 |
| All | 480 | 240 | 234 | 6 | 0 | 1.51 | 1.94 | 51 | 137 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Developing code for data processing using Python and SQL | 112 | 1.66 | 2.64 | 3% |
| 2 Data ingestion and acquisition | 56 | 1.50 | 2.38 | 0% |
| 3 Data manipulation | 56 | 1.61 | 2.59 | 2% |
| 4 Monitoring and alerting | 48 | 1.42 | 1.90 | 0% |
| 5 Cost and performance optimization | 72 | 1.51 | 2.26 | 0% |
| 6 Ensuring data security and compliance | 40 | 1.50 | 1.90 | 5% |
| 7 Data governance | 24 | 1.25 | 1.42 | 0% |
| 8 Debugging and deploying | 48 | 1.33 | 1.65 | 0% |
| 9 Data modeling | 24 | 1.46 | 1.92 | 0% |

## Suspected wrong answers (1)

Check each against its source before anything else.

| Question | Stem | Note |
| --- | --- | --- |
| E4 #15 (e4q39) | Creating a managed Iceberg table fails in a workspace. Which requirement is most likely mi | Key B says predictive optimization must be enabled. docs.databricks.com/aws/en/iceberg/ states that creating managed Iceberg tables needs Unity Catalog, DBR 16.4 LTS or above, serverless compute and a region that supports predictive optimization, and that predictive optimization does not need to be enabled. |

## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (53)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #34 (e2q39) | Which two operations does predictive optimization run automatically on Unity Catalog manag | Same fact as E1 #43 (e1q39): predictive optimization runs OPTIMIZE, VACUUM and ANALYZE but not ZORDER. |
| E3 #1 (e3q29) | How can you get DBU usage per day for one Lakeflow pipeline? | Same decision as E1 #23 (e1q29): read DBUs per job or pipeline from system.billing.usage through usage_metadata. |
| E3 #9 (e3q50) | Which grant does Databricks recommend so everyone can discover what data exists? | Same decision as E2 #33 (e2q44): grant BROWSE for discovery without data access. |
| E3 #21 (e3q59) | A gold aggregate over silver must stay correct when silver rows are updated, and refresh c | Same decision as E1 #26 (e1q6): a materialized view stays correct when upstream rows are updated. |
| E3 #22 (e3q60) | Which two statements about Unity Catalog metric views are true? Each correct answer is a c | Statements A and D repeat E1 #8 (e1q58): MEASURE() is required and SELECT * is not supported. |
| E3 #25 (e3q49) | You search the workspace for the tag key `domain:sales`. A table without its own tag shows | Same fact as E1 #14 (e1q49): a tag set on a catalog or schema is inherited by the tables below it. |
| E3 #44 (e3q48) | You deleted a user's rows and ran VACUUM with default retention the same day. Can the old  | Same fact as E3 #26 (e3q39): after VACUUM with default retention, deleted data stays readable by time travel for 7 days. |
| E4 #8 (e4q34) | An auditor needs job run results from nine months ago. Which two sources can still provide | Same fact as E3 #45 (e3q52): UI and API run history lasts 60 days; older results need system tables or exports. |
| E4 #10 (e4q15) | A database connector's ingestion pipeline runs once a day, but compute costs appear around | Same fact as E1 #59 (e1q18): the ingestion gateway runs continuously on classic compute. |
| E4 #20 (e4q60) | Click events are append-only; a gold table reports daily clicks per campaign with late dat | Same decision as E3 #21 (e3q59) and E1 #26 (e1q6): a materialized view keeps an aggregate correct with late or updated data, a streaming table takes append-only input. |
| E4 #60 (e4q54) | A serverless notebook broke after installing a package that patches core notebook behaviou | Same decision as E1 #13 (e1q1): remove the offending package and reset the serverless environment. |
| E5 #2 (e5q5) | Orders arrive on three regional Kafka topics with the same schema, and you want one stream | Same fact as E2 #57 (e2q7): several append flows can write into one streaming table. |
| E5 #4 (e5q40) | Which two statements about the disk cache are true? Each correct answer is a complete solu | Statements D and E repeat E1 #21 (e1q40) and E2 #10 (e2q41), and A and C repeat E4 #9 (e4q42): disk cache is on by default on SSD workers, detects changed files itself, and CACHE SELECT is ignored on warehouses. |
| E5 #18 (e5q29) | Someone granted SELECT on a payroll table to a wide group last week. How do you find who d | Same decision as E1 #7 (e1q30): system.access.audit shows who performed an action. |
| E5 #30 (e5q39) | Which two choices reduce manual maintenance for a new table? Each correct answer is a comp | Repeats E1 #51 (e1q35) for CLUSTER BY AUTO and E3 #7 (e3q38) for managed tables getting automatic maintenance. |
| E5 #44 (e5q7) | A source table receives updates and deletes, and the derived table is read by many dashboa | Same decision as E3 #21 (e3q59) and E1 #26 (e1q6): a materialized view stays correct when its source has updates and deletes. |
| E5 #46 (e5q27) | You need the number of rows removed by expect_or_drop rules per update. Where is it? | Same fact as E1 #49 (e1q31): expectation metrics are read from flow_progress events in the pipeline event log. |
| E6 #5 (e6q29) | Serverless jobs carry a usage policy tag `team=growth`. How do you report their cost by te | Same fact as E4 #37 (e4q14): serverless usage-policy tags appear in system.billing.usage for cost attribution. |
| E6 #8 (e6q28) | Which two expectation actions record pass/fail metrics for the update? Each correct answer | Same fact as E2 #47 (e2q27): warn and drop record expectation metrics, fail stops the update without them. |
| E6 #15 (e6q49) | A catalog has tag pii=true, and an ABAC policy matches has_tag('pii') on tables. A table i | Same fact as E1 #14 (e1q49): tags set on a catalog are inherited by the tables below it. |
| E6 #17 (e6q9) | A join of two streams uses spark.sql.streaming.multipleWatermarkPolicy = max. What is the  | Same topic as E3 #8 (e3q9): the multiple watermark policy; max follows the faster stream while the default min follows the slower one. |
| E6 #34 (e6q56) | In a development target, one job must never run concurrently even though dev mode allows i | Same fact as E1 #42 (e1q56): a resource-level max_concurrent_runs setting overrides the development preset. |
| E6 #36 (e6q54) | A single-task job failed because of a wrong parameter. What is the quickest correct rerun? | Same fact as E2 #45 (e2q53): single-task jobs cannot be repaired, so use Run now. |
| E6 #46 (e6q50) | A user with MODIFY on a table wants to correct its description. What can they do? | Same rule as E5 #16 (e5q51): comments can be saved by the owner or, for tables, by users with MODIFY. |
| E6 #48 (e6q8) | For each statement about materialized views in Lakeflow pipelines, select Yes if it is tru | Statements 1 and 3 repeat E1 #56 (e1q8) and E5 #44 (e5q7): incremental refresh needs serverless and materialized views suit shared consumers. |
| E6 #52 (e6q33) | Platform owners want a notification when daily DBU spend exceeds a budget. What is a simpl | Same decision as E1 #58 (e1q32): a SQL alert on a scheduled query notifies when a threshold is crossed. |
| E6 #59 (e6q58) | A daily revenue table is a materialized view grouped by region. Users now need it by produ | Same fact as E1 #25 (e1q59): a metric view groups by any dimension at query time while a materialized view has a fixed grain. |
| E7 #1 (e7q37) | Which operations do deletion vectors speed up? | Same fact as E1 #5 (e1q37): deletion vectors avoid rewriting whole files for row-level changes (MERGE, UPDATE, DELETE). |
| E7 #9 (e7q6) | History must be loaded once from a snapshot table before ongoing changes. Which option run | Same fact as E2 #57 (e2q7): a once flow runs a one-time backfill into a streaming table. |
| E7 #10 (e7q31) | How many rows did each flow upsert and delete in the last update? | Same fact as E1 #49 (e1q31): per-flow row metrics are read from flow_progress events in the pipeline event log. |
| E7 #21 (e7q27) | Gold tables must not refresh if a validation check fails, but silver should still load. Wh | Same pattern as E5 #37 (e5q26): a validation view with expectations checks a condition before downstream datasets publish. |
| E7 #37 (e7q7) | A team wants to run its pipeline code on open-source Apache Spark Declarative Pipelines. W | Same fact as E3 #32 (e3q8): AUTO CDC is Databricks-only and not part of open-source Spark Declarative Pipelines. |
| E7 #42 (e7q3) | A UDF registered with spark.udf.register in an exploratory notebook isn't found when a sch | Same lesson as E1 #46 (e1q3): a session-scoped UDF is not persisted, a Unity Catalog function is. |
| E7 #45 (e7q8) | Which two workloads are good fits for streaming tables? Each correct answer is a complete  | Keys A and D repeat E1 #56 (e1q8): streaming tables suit append-only ingestion and low-latency incremental transforms while materialized views handle updates. |
| E7 #53 (e7q30) | Finance wants cost per job run, not per day. What should you join? | Same decision as E1 #23 (e1q29): join system.lakeflow run tables with system.billing.usage to price a job. |
| E7 #55 (e7q48) | After DELETE on a table with deletion vectors, which two steps are needed so the user's ro | Same sequence as E1 #38 (e1q46): DELETE, REORG ... APPLY (PURGE), then VACUUM removes rows physically. |
| E7 #58 (e7q41) | Row-level changes from a Delta table must be replicated to an external operational store.  | Same decision as E1 #18 (e1q42): read the change data feed for row-level changes. |
| E8 #1 (e8q44) | A GDPR job only deletes rows and must not insert or update. Which privilege is the narrowe | Same decision as E4 #32 (e4q44): the fine-grained INSERT, UPDATE and DELETE privileges are narrower than MODIFY. |
| E8 #13 (e8q18) | A source can only be read as a full table over JDBC each night. Which flow builds history  | Same decision as E2 #46 (e2q5): AUTO CDC FROM SNAPSHOT builds history from a source that only offers full snapshots. |
| E8 #14 (e8q43) | How does Spark cache() differ from the disk cache? | Same contrast as E5 #4 (e5q40): Spark cache is manual and in memory while the disk cache is automatic, on SSD and detects file changes. |
| E8 #17 (e8q34) | Which two show the status of each task in past job runs? Each correct answer is a complete | Same sources as E1 #3 (e1q34) and E3 #34 (e3q54): jobs get-run and system.lakeflow.job_task_run_timeline report task and run outcomes. |
| E8 #19 (e8q36) | A 2 TB table is partitioned by event_hour and has hundreds of thousands of tiny files. Wha | Same decision as E1 #54 (e1q36): over-partitioned table with tiny files should move to liquid clustering. |
| E8 #20 (e8q37) | With Photon, what lets DELETE, UPDATE and MERGE avoid rewriting files? | Same fact as E1 #5 (e1q37): deletion vectors let DELETE, UPDATE and MERGE avoid rewriting files. |
| E8 #21 (e8q40) | Which workload benefits most from the disk cache? | Same fact as E1 #21 (e1q40): the disk cache benefits repeated reads of the same data. |
| E8 #22 (e8q57) | A production deploy fails the branch check, and you must ship an urgent fix from a hotfix  | Same fact as E1 #48 (e1q55): production mode checks the Git branch and --force overrides the check. |
| E8 #23 (e8q47) | PII must be masked in a streaming silver table as rows arrive. Where should the masking ha | Same decision as E4 #29 (e4q47): use one governed Unity Catalog function so batch and streaming masking agree. A (BI tool), C (Kafka producer) and D (nightly rewrite) are weak. |
| E8 #26 (e8q52) | Which tasks failed most often last quarter, and with which result state? What should you q | Same decision as E3 #34 (e3q54): query system.lakeflow.job_task_run_timeline for task-level history. |
| E8 #31 (e8q5) | Raw IoT events arrive continuously and must be available with low latency at low cost. Whi | Same decision as E4 #60 (e4q60): a streaming table lands continuously arriving append-only data. |
| E8 #32 (e8q41) | A query profile shows a full table scan on a large table for a query with a selective filt | Same question as E1 #2 (e1q41): a selective filter that still scans most files points to clustering the table on the filter column. |
| E8 #41 (e8q26) | How is the quarantine pattern typically built in Lakeflow pipelines? | Same decision as E1 #9 (e1q26): flag rows and route invalid ones to a quarantine table. |
| E8 #48 (e8q28) | Data owners want an email when failed expectation counts exceed 1,000 in a day. What shoul | Same decision as E1 #58 (e1q32): a SQL alert on a metric query notifies when a threshold is crossed. |
| E8 #49 (e8q39) | Which table property controls how long VACUUM keeps removed files by default? | Same fact as E3 #26 (e3q39): delta.deletedFileRetentionDuration, 7 days by default, sets what VACUUM keeps. |
| E8 #58 (e8q55) | A team wants dev deployments to block concurrent deploys again. Which setting? | Same fact as E4 #17 (e4q55): development mode disables the deployment lock and bundle.deployment.lock.enabled re-enables it. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (18)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #27 (e3q2) | Unit tests for a function that deletes rows are running against the production silver tabl | Common sense says tests should not run on production data, and A, B and D are not serious options. |
| E4 #2 (e4q57) | How should a GitHub Actions workflow authenticate to deploy bundles? | A (team lead's personal token), B (token in databricks.yml) and C (admin password) are practices nobody would choose; the service principal follows from common sense. |
| E5 #48 (e5q49) | A tag with a wrench icon appears on a column. What is it? | The wrench icon of a system tag is a screen detail that drives no decision. |
| E5 #60 (e5q50) | A steward wants to store the owner's personal phone number in a tag value. What does the d | Common sense says not to store personal data in tag values; B repeats the stem and A, C and D are implausible. |
| E6 #25 (e6q13) | An If/else task should take the 'large' branch when a task value row_count is at least 1,0 | "At least 1,000,000" maps to >= by plain logic and the other operators are the opposite or equality. |
| E6 #57 (e6q59) | An auditor must see what a customer's address was on any past date. Which SCD type should  | The need for history on any past date maps to SCD type 2 without product knowledge; A (overwrite) and D (query bronze) are weak. |
| E6 #58 (e6q57) | What is the current name of the feature formerly called Repos? | Asks only for a renamed product's current name; the name drives no decision. |
| E7 #7 (e7q50) | In which language are AI-generated comments written by default? | Default language of AI-generated comments is a detail that drives no decision. No scenario. |
| E7 #8 (e7q40) | Which part of a query profile ranks recommendations by projected impact on task duration? | Asks which part of the query profile ranks recommendations; a screen location that drives no decision. |
| E7 #18 (e7q21) | Where should the password used by a Lakehouse Federation connection be kept? | A (catalog comment), B (readable table) and D (notebooks) expose the password; common sense picks the secrets option. |
| E7 #39 (e7q18) | A new stream must read a Kafka topic's existing messages, not just new ones. What should y | startingOffsets earliest is a foundational Kafka option that an associate-level candidate knows. |
| E7 #52 (e7q43) | How much local SSD space does the disk cache use at most by default? | The share of SSD the disk cache may use is a limit that drives no decision. No scenario. |
| E7 #56 (e7q33) | Operators want a message when a long nightly job begins. Which notification event? | The start event is the plain answer to "message when a job begins"; the other options name end or overrun events. |
| E7 #60 (e7q2) | pytest finds no tests in a repo folder that contains functions.py and checks.py. What is w | pytest file naming is general Python knowledge, not specific to Databricks. |
| E8 #16 (e8q31) | How long does system.lakeflow.pipelines keep data? | A retention period for one system table drives no decision. No scenario. |
| E8 #24 (e8q38) | What is the minimum runtime for liquid clustering on Delta tables? | A minimum runtime version for liquid clustering drives no decision. No scenario. |
| E8 #30 (e8q33) | Which alert state means the condition was met? | Asks the name of the alert state for a met condition; the answer follows from common sense and the name drives no decision. |
| E8 #59 (e8q56) | Where do code reviews for changes made in a Git folder happen? | Code review happening in the Git provider's pull requests is common sense; A, B and D are not review venues. |

## Low-context stems (51)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #8 (e1q58) | A metric view defines measure `revenue`. Which query is valid? | No scenario: asks which MEASURE() query is valid; acceptable recall because the syntax decides every metric-view query. |
| E1 #14 (e1q49) | A tag `domain = finance` is set on a catalog. Where does it apply? | No scenario: asks where a catalog tag applies; acceptable recall because the outline says to demonstrate understanding of inheritance. |
| E1 #43 (e1q39) | Which maintenance does predictive optimization not perform? | No scenario: asks which task predictive optimization does not run; acceptable recall because the list of automatic tasks drives layout decisions. |
| E1 #56 (e1q8) | Which two statements about materialized views in Lakeflow pipelines are true? Each correct | No scenario: asks which two statements about materialized views are true. |
| E1 #59 (e1q18) | For each statement about Lakeflow Connect database connectors, select Yes if it is true. | No scenario: Yes/No statements on gateway and pipeline compute; acceptable recall because compute placement drives connector setup. |
| E2 #2 (e2q34) | Which two statements about Databricks system tables are true? Each correct answer is a com | No scenario: asks which statements about the topic are true; acceptable recall because the facts drive design choices. |
| E2 #9 (e2q56) | Which CI step order fits a Git-based workflow with bundles? | A (deploy to prod before tests), C (manual prod deploy) and D (bundle destroy on PR) fall without product knowledge. No scenario: asks which CI step order fits. |
| E2 #24 (e2q8) | For each statement about streaming tables in Lakeflow pipelines, select Yes if it is true. | No scenario: Yes/No statements on streaming tables. |
| E2 #28 (e2q15) | Which MySQL setting is required before Lakeflow Connect can capture changes? | No scenario: asks which MySQL setting CDC needs; acceptable recall because source setup is a prerequisite of the connector. |
| E2 #34 (e2q39) | Which two operations does predictive optimization run automatically on Unity Catalog manag | Same fact as E1 #43 (e1q39): predictive optimization runs OPTIMIZE, VACUUM and ANALYZE but not ZORDER. |
| E3 #22 (e3q60) | Which two statements about Unity Catalog metric views are true? Each correct answer is a c | Statements A and D repeat E1 #8 (e1q58): MEASURE() is required and SELECT * is not supported. |
| E3 #29 (e3q40) | Which statement describes automatic change data feed? | No scenario: asks which statement describes automatic change data feed. |
| E3 #32 (e3q8) | Which two statements about AUTO CDC are true? Each correct answer is a complete solution. | No scenario: which two statements about AUTO CDC are true. |
| E3 #49 (e3q34) | For each statement about Lakeflow Jobs notifications, select Yes if it is true. | No scenario: Yes/No statements on job notification limits and prerequisites. |
| E3 #55 (e3q16) | How long does Lakeflow Connect keep extracted data in the staging volume of a database con | No scenario: asks how long the staging volume keeps data; acceptable recall because retention bounds how long a stopped gateway can recover. |
| E4 #30 (e4q38) | Which two situations are good fits for liquid clustering? Each correct answer is a complet | No scenario: asks which two situations fit liquid clustering. |
| E4 #33 (e4q49) | For each statement about Unity Catalog tags, select Yes if it is true. | No scenario: Yes/No statements on tag key case, the 50-tag limit and column inheritance. |
| E4 #55 (e4q37) | How is predictive optimization billed? | No scenario: asks how predictive optimization is billed; acceptable recall because the SKU decides cost attribution. |
| E4 #59 (e4q40) | In a query profile, what do the filter icons next to scan metrics show? | No scenario: asks what the filter icons in the query profile show. |
| E5 #4 (e5q40) | Which two statements about the disk cache are true? Each correct answer is a complete solu | Statements D and E repeat E1 #21 (e1q40) and E2 #10 (e2q41), and A and C repeat E4 #9 (e4q42): disk cache is on by default on SSD workers, detects changed files itself, and CACHE SELECT is ignored on warehouses. |
| E5 #28 (e5q14) | Which task type can run on serverless compute for jobs? | No scenario: asks which task type can run on serverless compute for jobs. |
| E5 #38 (e5q36) | Which statement about deletion vectors on Iceberg v3 tables is true? | No scenario: asks which statement about deletion vectors on Iceberg v3 tables is true. |
| E5 #50 (e5q34) | For each statement about the Lakeflow pipeline event log, select Yes if it is true. | No scenario: Yes/No statements on event log access, lineage events and deletion. |
| E6 #8 (e6q28) | Which two expectation actions record pass/fail metrics for the update? Each correct answer | Same fact as E2 #47 (e2q27): warn and drop record expectation metrics, fail stops the update without them. |
| E6 #24 (e6q19) | Which two pipeline outputs can be added to an OpenSharing share? Each correct answer is a  | A (secret scope), B (compute policy) and E (temporary views) are not data assets, so the streaming table and materialized view pair stands out. |
| E6 #37 (e6q16) | How does the Lakeflow Connect Oracle connector read changes? | No scenario: asks how the Oracle connector reads changes. |
| E6 #48 (e6q8) | For each statement about materialized views in Lakeflow pipelines, select Yes if it is tru | Statements 1 and 3 repeat E1 #56 (e1q8) and E5 #44 (e5q7): incremental refresh needs serverless and materialized views suit shared consumers. |
| E6 #58 (e6q57) | What is the current name of the feature formerly called Repos? | Asks only for a renamed product's current name; the name drives no decision. |
| E7 #1 (e7q37) | Which operations do deletion vectors speed up? | Same fact as E1 #5 (e1q37): deletion vectors avoid rewriting whole files for row-level changes (MERGE, UPDATE, DELETE). |
| E7 #7 (e7q50) | In which language are AI-generated comments written by default? | Default language of AI-generated comments is a detail that drives no decision. No scenario. |
| E7 #8 (e7q40) | Which part of a query profile ranks recommendations by projected impact on task duration? | Asks which part of the query profile ranks recommendations; a screen location that drives no decision. |
| E7 #30 (e7q49) | Which tag key is invalid in Unity Catalog? | No scenario: asks which tag key is invalid. |
| E7 #41 (e7q58) | Where are a metric view's measures and dimensions defined? | A (table comments), B (pipeline Python file) and D (dashboard) are not where metric views are defined. |
| E7 #45 (e7q8) | Which two workloads are good fits for streaming tables? Each correct answer is a complete  | Keys A and D repeat E1 #56 (e1q8): streaming tables suit append-only ingestion and low-latency incremental transforms while materialized views handle updates. |
| E7 #46 (e7q20) | What must every clean room collaborator's workspace have? | No scenario: asks what every clean room collaborator's workspace must have. |
| E7 #49 (e7q34) | For each statement about system tables, select Yes if it is true. | No scenario: Yes/No statements on system table scope, retention and streaming. |
| E7 #52 (e7q43) | How much local SSD space does the disk cache use at most by default? | The share of SSD the disk cache may use is a limit that drives no decision. No scenario. |
| E8 #2 (e8q6) | In SQL, how must the source of an AUTO CDC flow be referenced? | No scenario: asks how the source of an AUTO CDC flow is referenced in SQL. |
| E8 #3 (e8q51) | USE SCHEMA is granted on the catalog sales. What effect does it have? | No scenario: asks what USE SCHEMA granted on a catalog does. |
| E8 #11 (e8q2) | In a bundle created from the Python template, where do job definitions usually live? | No scenario: asks where job definitions live in a bundle created from the Python template; acceptable recall because it fixes the project structure. |
| E8 #14 (e8q43) | How does Spark cache() differ from the disk cache? | Same contrast as E5 #4 (e5q40): Spark cache is manual and in memory while the disk cache is automatic, on SSD and detects file changes. |
| E8 #16 (e8q31) | How long does system.lakeflow.pipelines keep data? | A retention period for one system table drives no decision. No scenario. |
| E8 #18 (e8q60) | Can managed Iceberg tables use liquid clustering? | No scenario: asks whether managed Iceberg tables can use liquid clustering. |
| E8 #21 (e8q40) | Which workload benefits most from the disk cache? | Same fact as E1 #21 (e1q40): the disk cache benefits repeated reads of the same data. |
| E8 #24 (e8q38) | What is the minimum runtime for liquid clustering on Delta tables? | A minimum runtime version for liquid clustering drives no decision. No scenario. |
| E8 #27 (e8q12) | Which serverless job tasks can use the High memory setting? | No scenario: asks which serverless task types can use the High memory setting; acceptable recall because the outline names high-memory notebook tasks. |
| E8 #30 (e8q33) | Which alert state means the condition was met? | Asks the name of the alert state for a met condition; the answer follows from common sense and the name drives no decision. |
| E8 #41 (e8q26) | How is the quarantine pattern typically built in Lakeflow pipelines? | Same decision as E1 #9 (e1q26): flag rows and route invalid ones to a quarantine table. |
| E8 #43 (e8q21) | In a clean room, what can a collaborator see of another collaborator's shared tables? | No scenario: asks what a clean room collaborator sees of another collaborator's tables. |
| E8 #44 (e8q58) | Which two can consume Unity Catalog metric views? Each correct answer is a complete soluti | No scenario: asks which two consumers can use metric views. |
| E8 #60 (e8q8) | For each statement about AUTO CDC SCD type 2 targets, select Yes if it is true. | No scenario: Yes/No statements on SCD type 2 targets. |

## Possibly stale facts (1)

Product names, defaults or limits that may have changed; recheck the source.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #43 (e3q11) | A stateful stream was started with 200 shuffle partitions. The cluster is now four times l | docs.databricks.com/aws/en/structured-streaming/stateful-streaming says Databricks Runtime 18 LTS and above can change the partition count of stateful queries without losing state; key D (needs a new checkpoint) holds only for older runtimes, and the stem names none. |

## Giveaways (42)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #12 (e1q47) | Email addresses must be replaced so tables can still be joined on the value, but nobody ca | Base64, truncation to domain and a random UUID per row fall without product knowledge; only the hash option remains. |
| E1 #55 (e1q51) | Column descriptions are missing on many tables. You want to speed up writing them with AI- | A (saved for every column), B (any user with SELECT) and C (reliable PII detection) are implausible without product knowledge; D is the only cautious option. |
| E2 #9 (e2q56) | Which CI step order fits a Git-based workflow with bundles? | A (deploy to prod before tests), C (manual prod deploy) and D (bundle destroy on PR) fall without product knowledge. No scenario: asks which CI step order fits. |
| E2 #14 (e2q52) | A classic job cluster terminated unexpectedly mid-run. Where do you check first why it ter | A (list_prices), B (query history) and C (notebook revisions) are not termination diagnostics; only the compute event log is plausible. |
| E3 #5 (e3q47) | Free-text support notes contain names and phone numbers. You want them masked during proce | The key echoes the stem's masking need; B, C and D (classify, summarise, regexp_extract) fall without product knowledge. |
| E3 #19 (e3q46) | Analysts need age-related trends but must not see exact birth dates. Which technique fits? | B (hash loses trend), C (reversible) and A (drops rows) fall on general privacy reasoning; generalisation is the only option that keeps trends. |
| E3 #27 (e3q2) | Unit tests for a function that deletes rows are running against the production silver tabl | Common sense says tests should not run on production data, and A, B and D are not serious options. |
| E3 #50 (e3q1) | A team wants pytest to cover the logic currently written inline in production notebooks. W | A (compare by eye) and B (try/except) are not tests; the key is the standard answer to testability. |
| E3 #52 (e3q22) | Support emails must be turned into a table with columns order_id, product and issue type.  | B, C and D (sentiment, summary, translation) do not extract fields; only ai_extract fits. |
| E4 #2 (e4q57) | How should a GitHub Actions workflow authenticate to deploy bundles? | A (team lead's personal token), B (token in databricks.yml) and C (admin password) are practices nobody would choose; the service principal follows from common sense. |
| E4 #28 (e4q33) | An alert fired at 3 a.m. last Tuesday. Where can you see that evaluation afterwards? | B (job matrix), C (query profile) and D (list_prices) have nothing to do with alert history. |
| E4 #29 (e4q47) | PII must be masked the same way in a batch job and a streaming job. What helps keep them c | A (copy code), B (mask in BI tool) and C (batch only) are weak; the shared UC function is the only sound option. |
| E4 #31 (e4q19) | A partner's contract ended and they must immediately lose access to a share. What should y | A (drop tables), B (disable on whole metastore) and C (rotate storage credential) are not serious ways to revoke one partner. |
| E5 #10 (e5q57) | A team uses GitHub. Which workflow runs a pipeline update after a merge using bundles? | A (init script with git clone), B (copy notebooks) and C (scheduled pull into user folders) are not CI/CD, so GitHub Actions stands out. |
| E5 #17 (e5q2) | Where do integration tests for a bundle-deployed job fit best? | A (test in production), B (only after deployment) and C (laptop with no workspace) are weak; the isolated test target is the natural answer. |
| E5 #20 (e5q55) | After a development-mode bundle deploy, the pipeline shows development: true. Why? | Key C repeats the stem's "development mode"; A, B and D are unrelated. |
| E5 #26 (e5q3) | A Python UDF only lowercases and trims a string column. What is the best change for perfor | The stem says the UDF only lowercases and trims, so built-in lower() and trim() follow; B (larger cluster) and C (governance) do not address speed. |
| E5 #29 (e5q48) | A team proposes scrambling names instead of deleting users on request. What does the Datab | Key B repeats the stem's obfuscation risk; A (scrambling required), C (always enough) and D (delete only if asked twice) are not serious guidance. |
| E5 #52 (e5q56) | Where should production bundle files be deployed so non-admins can't change them? | A (editable Git folder), B (Shared with CAN EDIT) and C (home folder) are all editable, so the read-only location is the only fit. |
| E5 #60 (e5q50) | A steward wants to store the owner's personal phone number in a tag value. What does the d | Common sense says not to store personal data in tag values; B repeats the stem and A, C and D are implausible. |
| E6 #4 (e6q44) | A production job reads bronze and writes silver. Which grants follow least privilege for i | A (ALL PRIVILEGES), B (ownership) and C (workspace admin) are plainly over-broad, so least privilege points to D without product knowledge. |
| E6 #7 (e6q22) | Product reviews must be tagged as shipping, quality or price issues in a pipeline. Which A | B (grammar), C (similarity) and D (free prompt) do not assign one of three labels; the key repeats the stem's tagging need. |
| E6 #13 (e6q52) | In the Spark UI, tasks fail with 'executor lost' during a large shuffle. What is a likely  | A (paused schedule), C (expired token) and D (missing grant) cannot cause lost executors in a shuffle. |
| E6 #24 (e6q19) | Which two pipeline outputs can be added to an OpenSharing share? Each correct answer is a  | A (secret scope), B (compute policy) and E (temporary views) are not data assets, so the streaming table and materialized view pair stands out. |
| E6 #25 (e6q13) | An If/else task should take the 'large' branch when a task value row_count is at least 1,0 | "At least 1,000,000" maps to >= by plain logic and the other operators are the opposite or equality. |
| E6 #39 (e6q15) | The ingestion gateway can't reach an on-premises database. Which is a supported way to con | A (nightly backups), B (public SMB share) and D (proxy) are not connectivity options; VPN or Direct Connect is the only plausible one. |
| E6 #57 (e6q59) | An auditor must see what a customer's address was on any past date. Which SCD type should  | The need for history on any past date maps to SCD type 2 without product knowledge; A (overwrite) and D (query bronze) are weak. |
| E7 #17 (e7q25) | Events are stored as JSON strings and every query parses them. What does Databricks recomm | A (one table per key), C (more workers) and D (BINARY) are not serious options for repeated JSON parsing. |
| E7 #18 (e7q21) | Where should the password used by a Lakehouse Federation connection be kept? | A (catalog comment), B (readable table) and D (notebooks) expose the password; common sense picks the secrets option. |
| E7 #26 (e7q9) | Two streaming queries were accidentally started with the same checkpoint location. What do | Key D repeats the stem's shared checkpoint problem; A, B and C are not credible rules. |
| E7 #27 (e7q46) | A new feed contains phone numbers that analysts never need. Which technique is simplest? | The stem says analysts never need the column, so dropping it follows without product knowledge; hashing, tokenization and generalization all keep data. |
| E7 #33 (e7q47) | Raw PII must stay available to a small fraud team while everyone else uses masked data. Wh | A (PII with no grants), B (PII in comments) and D (copies per team) are bad designs; the layered design is the only sound one. |
| E7 #41 (e7q58) | Where are a metric view's measures and dimensions defined? | A (table comments), B (pipeline Python file) and D (dashboard) are not where metric views are defined. |
| E7 #44 (e7q32) | An alert must call an internal incident service. Which destination fits? | A (dashboard subscription), B (Git folder) and C (clean room) are not notification routes. |
| E7 #47 (e7q52) | You suspect a classic job cluster was CPU-bound during a slow run. Where can you see per-m | A (Git history), B (lineage tab) and D (SQL query history) cannot show CPU metrics. |
| E7 #56 (e7q33) | Operators want a message when a long nightly job begins. Which notification event? | The start event is the plain answer to "message when a job begins"; the other options name end or overrun events. |
| E8 #4 (e8q7) | A team wants managed retries, dependency handling, data quality metrics and lineage for a  | The stem lists the traits of Lakeflow pipelines (retries, dependencies, quality metrics, lineage); A, C and D are hand-built or fragile alternatives. |
| E8 #12 (e8q24) | A fraud model is served on a custom Model Serving endpoint. How can a pipeline score rows  | A (ai_classify), C (ai_gen) and D (row-by-row Python UDF) are not endpoint scoring; ai_query is the only function that names a custom endpoint. |
| E8 #23 (e8q47) | PII must be masked in a streaming silver table as rows arrive. Where should the masking ha | Same decision as E4 #29 (e4q47): use one governed Unity Catalog function so batch and streaming masking agree. A (BI tool), C (Kafka producer) and D (nightly rewrite) are weak. |
| E8 #51 (e8q59) | Which combination fits a lakehouse star schema built with Lakeflow pipelines? | A (metric views store nothing), B (temporary views) and D (one wide table) fail without product knowledge. |
| E8 #56 (e8q54) | A classic cluster fails during startup after an init script change. What should you check? | B (bundle targets), C (query profile) and D (list_prices) cannot explain a cluster start failure. |
| E8 #59 (e8q56) | Where do code reviews for changes made in a Git folder happen? | Code review happening in the Git provider's pull requests is common sense; A, B and D are not review venues. |

## Other notes (2)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #22 (e2q59) | A customer dimension only needs current values; history isn't required. Changes arrive as  | tagging: AUTO CDC stored as SCD type 1 sits under domain 1 in the outline (stored_as_scd_type), not domain 9. |
| E5 #9 (e5q24) | Scanned invoices in a volume must become structured text and tables in a pipeline. Which A | rationale: the why line of C ("Similarity score") does not describe ai_extract. |

## Near-duplicate check (1 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E2Q13 (e2q32) ~ E8Q30 (e8q33) | 0.00 | 0.60 |
