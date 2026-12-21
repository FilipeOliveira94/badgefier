# Question audit: DE Assoc (dbx-dea)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://www.databricks.com/learn/certification/data-engineer-associate). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 360 questions in 8 exams. Regenerate with `python3 tools/audit.py report dbx-dea` after editing `dbx-dea.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 45 | 10 | 34 | 1 | 0 | 1.80 | 1.96 | 8 | 10 |
| 2 | 45 | 16 | 29 | 0 | 0 | 1.64 | 1.84 | 9 | 15 |
| 3 | 45 | 29 | 16 | 0 | 0 | 1.36 | 1.73 | 16 | 24 |
| 4 | 45 | 23 | 22 | 0 | 0 | 1.49 | 1.84 | 9 | 17 |
| 5 | 45 | 27 | 18 | 0 | 0 | 1.40 | 1.76 | 12 | 27 |
| 6 | 45 | 33 | 12 | 0 | 0 | 1.27 | 1.62 | 19 | 40 |
| 7 | 45 | 33 | 12 | 0 | 0 | 1.27 | 1.71 | 16 | 35 |
| 8 | 45 | 37 | 8 | 0 | 0 | 1.18 | 1.62 | 19 | 40 |
| All | 360 | 208 | 151 | 1 | 0 | 1.43 | 1.76 | 108 | 208 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Databricks Intelligence Platform | 24 | 1.33 | 2.00 | 0% |
| 2 Data ingestion and loading | 72 | 1.60 | 2.42 | 1% |
| 3 Data transformation and modeling | 80 | 1.45 | 2.64 | 0% |
| 4 Working with Lakeflow Jobs | 56 | 1.48 | 2.82 | 0% |
| 5 Implementing CI/CD | 40 | 1.20 | 1.98 | 0% |
| 6 Troubleshooting, monitoring and optimization | 40 | 1.32 | 2.00 | 0% |
| 7 Governance and security | 48 | 1.38 | 2.48 | 0% |

## Suspected wrong answers (1)

Check each against its source before anything else.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #30 (e1q29) | Which two task types can a Lakeflow Jobs job run directly? Each correct answer is a comple | No scenario: asks which task types Jobs can run. D (Power BI dataset refresh) is also a Jobs task: docs.databricks.com/aws/en/jobs/powerbi describes a Power BI task whose Refresh type options include Data refresh, so AC is not the only valid pair. |

## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (95)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E3 #8 (e3q28) | Data arrives at a fixed time every night and reports are due at 7 a.m. Which trigger is mo | Same decision as E2 #8 (e2q23): predictable arrival time points to a scheduled trigger. A, B and C are not serious options. |
| E3 #12 (e3q18) | A materialized view summarises a large silver table. Which statement is true about its ref | No scenario: asks how a materialized view refreshes. Same fact as E1 #5 (e1q22) statement 3 (materialized views refresh incrementally when possible). |
| E3 #13 (e3q36) | A stage reads 2 TB but filters down to 1 GB, and most time is spent reading. Which change  | Same decision as E1 #14 (e1q37): cluster the table on the filter columns so data skipping reduces the data read. |
| E3 #17 (e3q43) | Inside a row filter function, which built-in lets you check whether the caller belongs to  | No scenario: asks for the group-check built-in in a row filter. Same fact as E1 #10 (e1q43), whose key is a row filter using is_account_group_member. |
| E3 #25 (e3q19) | Python pipeline code uses @dp.expect_or_drop('valid_amount', 'amount > 0'). What does it d | No scenario: asks what expect_or_drop does. Same fact as E1 #31 (e1q20): invalid rows are dropped and the count appears in pipeline metrics. |
| E3 #27 (e3q29) | Which two settings help a job tolerate transient failures? Each correct answer is part of  | Same decision as E1 #8 (e1q27): task retries and a retry interval tolerate transient failures. |
| E3 #29 (e3q9) | For each statement about Auto Loader schema evolution modes, select Yes if it is true. | No scenario: three statements about schema evolution modes. Statements 1 and 3 repeat E1 #16 (e1q6, rescue never fails) and E2 #36 (e2q5, none ignores new columns). |
| E3 #37 (e3q7) | Which statement about COPY INTO is correct? | No scenario: asks which statement about COPY INTO is correct. Same fact as E1 #42 (e1q8): COPY INTO skips files it has already loaded. |
| E3 #39 (e3q5) | Where does Auto Loader keep track of which files it has already processed? | No scenario: asks where Auto Loader tracks processed files. Same fact as E1 #29 (e1q4): Auto Loader records processed files in its checkpoint. |
| E3 #40 (e3q27) | A run fails at task 6 of 10 after an upstream fix. You want to resume from the failed task | Same decision as E1 #12 (e1q25): repair the run to rerun only failed tasks and their dependents. |
| E4 #2 (e4q9) | Which is the best fit for a one-time SQL load of 50 files into an existing table, re-runna | Same decision as E1 #42 (e1q8): COPY INTO is the simple SQL load that skips already-loaded files on re-run. |
| E4 #14 (e4q45) | Why choose an ABAC policy over adding the same column mask to 300 tables one by one? | Same decision as E1 #22 (e1q44): one tag-based ABAC policy replaces per-table masks and also covers new tables. |
| E4 #37 (e4q29) | For each statement about job triggers, select Yes if it is true. | No scenario: three statements about job triggers. Statements repeat E1 #13 (e1q23, file arrival) and E2 #30 (e2q24, table update), with the same schedule-versus-unpredictable-arrival reasoning. |
| E4 #38 (e4q21) | Which statement about a standard view on Databricks is true? | No scenario: asks how a standard view behaves. Same fact as E2 #40 (e2q19): a view stores only the query and reads current data each time. |
| E5 #5 (e5q21) | Which source is the right input for a streaming table in a pipeline? | No scenario: asks what input suits a streaming table. Same fact as E1 #33 (e1q19): streaming tables ingest append-only sources. |
| E5 #9 (e5q39) | A Spark job's driver runs out of memory while executors are idle. What is a common cause? | Same fix as E1 #1 (e1q39): avoid collecting large data to the driver. |
| E5 #10 (e5q32) | Which statement about Git folders and pull requests is true? | No scenario: asks which statement about Git folders and pull requests is true. Same fact as E1 #4 (e1q33): pull requests are created and reviewed in the Git provider. |
| E5 #15 (e5q37) | A job that used to succeed now fails with 'Library installation failed' after a new packag | Same fix as E2 #26 (e2q39): pin a compatible library version. B, C and D are not serious options. |
| E5 #22 (e5q45) | Which statement compares per-table filters and ABAC policies correctly? | No scenario: compares per-table filters with ABAC. Same fact as E1 #22 (e1q44) and E4 #14 (e4q45): one tag-based policy applies across tables while a filter binds to one table. |
| E5 #27 (e5q18) | Analysts query a gold aggregate many times a day; the underlying silver data changes hourl | Same decision as E1 #45 (e1q18): a materialized view serves a gold aggregate that stays current. |
| E5 #28 (e5q33) | A bundle variable has a default of 'dev_cat' and the prod target sets 'prod_cat'. What val | Same fact as E1 #44 (e1q32): a target overrides a bundle variable's default. |
| E5 #35 (e5q27) | Which trigger lets a job run as soon as a dependent table changes, without polling code? | Same decision as E2 #30 (e2q24): a table update trigger runs a job when source tables change. The key repeats the stem's wording (dependent table changes). |
| E5 #37 (e5q34) | Which identity should an automated deployment pipeline use to call the Databricks CLI? | Same decision as E1 #2 (e1q34): automation authenticates as a service principal with OAuth. A, C and D are not serious options. |
| E5 #42 (e5q20) | A table in a pipeline has three expectations: two warn and one drop. A row breaks one warn | Same fact as E1 #5 (e1q22) statement 2: a warn expectation keeps the row and counts the violation. |
| E6 #2 (e6q21) | Where do you see how many rows each expectation dropped in the last update? | Same question as E2 #14 (e2q20): the pipeline event log holds expectation results and dropped-row counts. |
| E6 #4 (e6q20) | Which object type should hold a gold aggregate that a BI tool reads hundreds of times per  | Same decision as E1 #45 (e1q18): a materialized view serves a gold aggregate that is read often. |
| E6 #5 (e6q19) | A pipeline reads a CDC feed with a sequence column for ordering changes. Which feature use | Same decision as E2 #42 (e2q18): AUTO CDC applies a CDC feed inside a pipeline. |
| E6 #6 (e6q6) | Which statement about Auto Loader's _rescued_data column is true? | No scenario: asks what _rescued_data holds. Same fact as E1 #16 (e1q6): unexpected data is stored in _rescued_data. |
| E6 #9 (e6q32) | Which CLI command shows whether configuration errors exist in the bundle? | No scenario: asks which command checks the bundle. Same question as E1 #36 (e1q31): databricks bundle validate. |
| E6 #12 (e6q26) | A downstream team needs a run to start when an upstream job completes successfully. Which  | Same decision as E4 #18 (e4q26): a Run job task starts another job and waits for it. |
| E6 #14 (e6q30) | What happens in a bundle's development mode deployment? | No scenario: asks what development mode does. Same fact as E2 #7 (e2q32): per-user prefixes and paused schedules. |
| E6 #15 (e6q34) | Which two can define per-environment values in a bundle? Each correct answer is a complete | No scenario in the stem: asks which two define per-environment values. Same facts as E1 #44 (e1q32) and E2 #39 (e2q30): variables with per-target values and target overrides. |
| E6 #17 (e6q23) | A job processes files whose arrival can vary by hours each day. Which trigger keeps latenc | Same decision as E1 #13 (e1q23): a file arrival trigger suits files that land at irregular times. |
| E6 #19 (e6q22) | Which two describe good silver-layer practice? Each correct answer is part of the solution | No scenario in the stem: asks which two practices belong to silver. Same facts as E5 #26 (e5q22) statement 2: cleaning, typing and deduplication happen in silver. |
| E6 #24 (e6q9) | For each statement about COPY INTO, select Yes if it is true. | No scenario: three statements about COPY INTO. Statement 1 repeats E1 #42 (e1q8) and statement 3 repeats the Auto Loader versus COPY INTO decision in E2 #44 (e2q9). |
| E6 #25 (e6q4) | You must load new Avro files hourly with SQL only, and ingest about 500 files per day. Whi | Same decision as E1 #42 (e1q8): COPY INTO is the simple SQL load for a few hundred files a day. |
| E6 #27 (e6q29) | For each statement about Run if conditions, select Yes if it is true. | No scenario: three statements about Run if. They repeat E1 #21 (e1q24, All done) and E3 #34 (e3q26, All succeeded is the default). |
| E6 #29 (e6q38) | A cluster starts but the job fails at import time with a module version error between two  | Same cause as E2 #26 (e2q39): a library version conflict. The key restates the stem's module version error. |
| E6 #30 (e6q11) | Semi-structured logs vary a lot between sources and you want to defer schema decisions. Wh | Same decision as E2 #4 (e2q11): VARIANT stores semi-structured data without a fixed schema. |
| E6 #32 (e6q24) | A job should branch: if a parameter env equals 'prod', run the publish task; otherwise run | Same decision as E1 #6 (e1q28): an If/else condition task branches the job. |
| E6 #33 (e6q18) | Silver data quality rules must block a pipeline update entirely if any order has a negativ | Same fact as E1 #7 (e1q21): ON VIOLATION FAIL UPDATE stops the update when an invalid record arrives. |
| E6 #36 (e6q45) | Which two are limitations of tables with row filters or column masks? Each correct answer  | No scenario: asks for two limitations of filtered or masked tables. Same fact as E4 #36 (e4q44): time travel is not supported on tables with row filters or column masks. |
| E6 #37 (e6q41) | Which Unity Catalog object stores non-tabular files such as images or PDFs? | No scenario: asks which object stores files. Same fact as E3 #6 (e3q12): volumes hold non-tabular files in Unity Catalog. |
| E6 #40 (e6q36) | Which action reduces skew when one join key is extremely frequent? | Same decision as E2 #31 (e2q36): salt the hot key to spread a skewed join. A, B and C are not serious options. |
| E6 #41 (e6q37) | Predictive optimization applies to which tables? | No scenario: asks which tables predictive optimization covers. Same fact as E1 #40 (e1q38): Unity Catalog managed tables. |
| E6 #42 (e6q33) | A team keeps one databricks.yml for dev, staging and prod. What lets them use a different  | Same decision as E2 #39 (e2q30): per-environment settings go in a target override. |
| E6 #44 (e6q17) | Which statement about broadcast joins is true? | No scenario: asks which statement about broadcast joins is true. Same fact as E1 #23 (e1q14): broadcasting copies the small side to executors and avoids shuffling the large table. |
| E7 #4 (e7q38) | A job is slow because a lookup table of 5 MB is joined by sort-merge. Which hint helps? | Same decision as E1 #23 (e1q14): broadcast the small lookup table to avoid shuffling the large side. |
| E7 #5 (e7q26) | A team wants an email only when the job fails, not on every success. What should they set? | Same decision as E4 #40 (e4q27): configure a failure notification. The key repeats the stem's wording (only when the job fails). |
| E7 #6 (e7q11) | Which statement about ingesting data with managed connectors in Lakeflow Connect is true? | No scenario: asks what managed connectors do. Same fact as E1 #19 (e1q10): Databricks manages incremental reads for SaaS and database sources. A, C and D are implausible. |
| E7 #7 (e7q27) | A notebook task needs a value computed by an If/else branch upstream. How is it passed? | Same decision as E2 #12 (e2q26): task values pass a computed value between tasks. |
| E7 #9 (e7q12) | Nested JSON has an array orders inside each customer. You need one row per customer-order  | Same decision as E1 #15 (e1q17): explode an array column to get one row per element. |
| E7 #16 (e7q36) | A table used to be partitioned by date and ZORDERed. You want liquid clustering instead. W | Same fact as E3 #21 (e3q37): liquid clustering replaces partitioning and ZORDER. |
| E7 #17 (e7q18) | You need gold metrics to stay correct when late-arriving silver records update past days.  | Same decision as E1 #45 (e1q18): a materialized view over silver keeps a gold aggregate current. |
| E7 #18 (e7q24) | A job must run a notebook once per region in a list that changes weekly. What keeps the jo | Same decision as E1 #11 (e1q26): a For each task runs a task once per list item. |
| E7 #19 (e7q23) | Which scheduling option runs a job every day at 02:30 in a chosen time zone? | Same decision as E2 #8 (e2q23): a scheduled trigger with a time zone runs a job at a fixed time. |
| E7 #21 (e7q37) | Which statement about predictive optimization is true? | No scenario: asks what predictive optimization does. Same fact as E1 #40 (e1q38): automatic OPTIMIZE and VACUUM with no scheduled jobs. |
| E7 #24 (e7q40) | A new schema is created in a catalog where a group already has SELECT at catalog level. Ca | Same decision as E2 #25 (e2q41): a privilege granted on a catalog is inherited by new objects under it. |
| E7 #27 (e7q25) | What does the Repair run option NOT rerun? | No scenario: asks what Repair run does not rerun. Same fact as E1 #12 (e1q25): repair reruns failed and skipped tasks and their dependents only. |
| E7 #30 (e7q21) | Which describes a streaming table correctly? | No scenario: asks what a streaming table is. Same fact as E1 #33 (e1q19): streaming tables ingest incrementally. |
| E7 #31 (e7q45) | For each statement about column masks, select Yes if it is true. | No scenario: three statements about column masks. They repeat E1 #27 (e1q45: one mask per column, not on views) and E2 #13 (e2q43: mask value by user). |
| E7 #32 (e7q44) | Which privilege model fits 'mask every column tagged pii in the finance catalog for everyo | Same decision as E1 #22 (e1q44): one ABAC column mask policy covers every tagged column. |
| E7 #35 (e7q20) | A rule should flag but keep rows with missing country, and you need the count of such rows | Same decision as E1 #5 (e1q22) statement 2 and E2 #14 (e2q20): a warn expectation keeps the rows and the event log gives the violation counts. |
| E7 #36 (e7q34) | A CI pipeline should fail fast if someone breaks the bundle YAML. Which step catches this  | Same decision as E1 #36 (e1q31): databricks bundle validate catches configuration errors. B, C and D are not serious options. |
| E7 #40 (e7q35) | Which metric in a stage page most directly shows that executors ran out of memory during a | Same fact as E1 #41 (e1q36): large Spill (Disk) values mean partitions too large for executor memory. |
| E7 #42 (e7q22) | For each statement about gold layer objects, select Yes if it is true. | No scenario: three statements about gold objects. They repeat E2 #40 (e2q19, a view reads current data) and E1 #45 (e1q18, a materialized view precomputes results). |
| E7 #44 (e7q39) | A cluster start fails because the workspace hit its cloud vCPU quota. What fixes it? | Same cause as E2 #24 (e2q38): a cluster cannot start because of cloud capacity or quota. The key repeats the stem's wording (quota). |
| E8 #2 (e8q24) | Which statement about a continuous trigger is true? | No scenario: asks what a continuous trigger does. Same fact as E2 #3 (e2q25): a continuous trigger starts a new run when the previous one ends or fails. |
| E8 #3 (e8q18) | A gold KPI should be refreshed only as part of the nightly pipeline run. Which object type | Same decision as E1 #45 (e1q18): a materialized view serves a gold aggregate refreshed with the pipeline. |
| E8 #4 (e8q6) | You run COPY INTO twice in a row on the same folder with no new files. What happens on the | Same fact as E1 #42 (e1q8): COPY INTO skips files it already loaded, so a re-run loads nothing. |
| E8 #6 (e8q33) | Where should code review comments on a data pipeline change be made? | Same fact as E1 #4 (e1q33): reviews happen on pull requests in the Git provider. B, C and D are not review places. |
| E8 #8 (e8q37) | Which statement about VACUUM is true? | No scenario: asks what VACUUM does. Same fact as E3 #32 (e3q38): VACUUM deletes unreferenced files past retention. |
| E8 #10 (e8q34) | Which two belong in a CI/CD flow for Databricks? Each correct answer is part of the soluti | No scenario in the stem: asks which two belong in CI/CD. Same practices as E4 #20 (e4q34); A, C and E (edit in the UI, shared token, skip tests) are not serious options. |
| E8 #11 (e8q40) | Which privilege is required on a schema to see and use the objects inside it? | No scenario: asks which schema privilege is required. Same fact as E1 #35 (e1q40): USE SCHEMA is needed to use objects in the schema. |
| E8 #15 (e8q38) | Which of these is a typical sign of driver memory pressure? | Same cause as E1 #1 (e1q39): collecting data overloads the driver. |
| E8 #17 (e8q29) | For each statement about For each tasks, select Yes if it is true. | No scenario: three statements about For each tasks. They repeat E1 #11 (e1q26): a nested task runs once per item with a concurrency limit. |
| E8 #19 (e8q12) | Unstructured documents must be governed and later processed by a parsing job. Where should | Same decision as E3 #6 (e3q12): a Unity Catalog volume stores and governs non-tabular files. |
| E8 #20 (e8q4) | Which statement about Auto Loader and exactly-once processing is true? | No scenario: asks how Auto Loader gives exactly-once processing. Same fact as E1 #29 (e1q4): the checkpoint records processed files. |
| E8 #22 (e8q13) | Which statement about UNION and UNION ALL in Spark SQL is true? | No scenario: asks how UNION and UNION ALL differ. Same fact as E2 #27 (e2q14): UNION removes duplicates and UNION ALL keeps them. |
| E8 #23 (e8q27) | Which trigger reduces wasted runs when upstream tables update at random times? | Same decision as E2 #30 (e2q24): a table update trigger starts a run when source tables change. |
| E8 #24 (e8q35) | Which is the first place to look when a Spark job is slow? | No scenario: asks where to look first for a slow job. Same fact as E3 #5 (e3q35): the longest stage in the Spark UI. A, B and C are not performance views. |
| E8 #25 (e8q45) | Which two are valid ways to restrict column values by group in Unity Catalog? Each correct | No scenario in the stem: asks which two restrict column values by group. Same facts as E1 #22 (e1q44) and E2 #13 (e2q43): column masks and ABAC mask policies. B, C and E are not value controls. |
| E8 #26 (e8q10) | Credentials for a JDBC source must not appear in notebooks or job settings. What's the rig | Same decision as E1 #24 (e1q11): read JDBC credentials from a secret scope with dbutils.secrets. |
| E8 #28 (e8q31) | A developer wants their personal dev deployment not to affect teammates. Which bundle feat | Same fact as E2 #7 (e2q32): development mode gives per-user prefixes so deployments do not collide. |
| E8 #29 (e8q36) | A stage shows most tasks finishing in 5 seconds and three tasks taking 10 minutes. AQE is  | Same decision as E2 #31 (e2q36): salt the hot key to spread a skewed stage. |
| E8 #30 (e8q30) | Which command creates resources in the target workspace from the bundle configuration? | No scenario: asks which command deploys a bundle. Same fact as E2 #32 (e2q31): databricks bundle deploy. |
| E8 #31 (e8q7) | Which source is the best match for Lakeflow Connect rather than Auto Loader? | Same decision as E1 #19 (e1q10): a Lakeflow Connect managed connector suits SaaS sources. |
| E8 #35 (e8q21) | When should you choose a view instead of a materialized view for gold? | Same decision as E2 #40 (e2q19): a view fits cheap logic that must always be current. |
| E8 #37 (e8q25) | A job must not start a second run while one is active, and extra triggers should wait. Wha | Same decision as E4 #41 (e4q25): max concurrent runs of 1 with queueing holds extra runs. |
| E8 #38 (e8q28) | A job has a 2-hour timeout and the task hangs. What happens at 2 hours? | Same decision as E4 #44 (e4q24): a task or job timeout stops a hung run. |
| E8 #39 (e8q39) | A team chose up to four columns for liquid clustering. Which columns are best? | Same decision as E1 #14 (e1q37): cluster on the columns used in filters. C and D (never queried columns, free text) are not serious options. |
| E8 #40 (e8q43) | Which compute access mode supports row filters and column masks for many users at once? | Same decision as E2 #28 (e2q3): Standard access mode supports shared use with Unity Catalog enforcement. A, B and C are not serious options. |
| E8 #42 (e8q19) | Which SQL clause adds a data quality rule to a dataset in a pipeline? | No scenario: asks which SQL clause declares an expectation. Same syntax as E4 #27 (e4q22): CONSTRAINT name EXPECT (condition). |
| E8 #43 (e8q23) | A job's tasks: A → B → C. B fails and C is skipped. After fixing B, which tasks does Repai | Same decision as E1 #12 (e1q25): repair reruns the failed task and its skipped dependents. |
| E8 #44 (e8q42) | A managed table was dropped yesterday. What can recover it? | Same fact as E1 #17 (e1q41): UNDROP can restore a dropped managed table within the retention window. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (35)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #2 (e1q34) | A CI pipeline deploys bundles to production. How should it authenticate to the workspace? | Foundational practice (automation uses a service principal); A, B and C are practices nobody would choose, and D is the only non-human identity. |
| E1 #4 (e1q33) | In a Git folder, you finished a change on a feature branch. How should it reach main? | Foundational Git flow (push, then pull request). B and C are not serious options, and D's own why line says it skips review. |
| E2 #5 (e2q35) | A daily job usually takes 12 minutes but has taken 45 minutes for three days. Where do you | B, C and D (restart every cluster, rewrite in Scala, add retries) are not serious options, and common sense picks looking at the run history first. |
| E2 #16 (e2q33) | A Git folder shows a merge conflict after pulling main into your branch. What should you d | Foundational Git practice (resolve the conflict and commit); A, B and C (force push, disable Git, delete and clone) are not serious options. |
| E2 #26 (e2q39) | After installing a library, jobs fail with errors from a dependency version clash with the | Common sense (pin a compatible version); A, B and D (install every version, disable Unity Catalog, larger node) are not serious options. |
| E2 #43 (e2q2) | Which Unity Catalog name format refers to a table? | No scenario: asks the Unity Catalog name format. Foundational fact that a candidate who has opened a catalog explorer knows. |
| E3 #3 (e3q17) | After changing spark.sql.shuffle.partitions, how do you know whether the job improved? | Common sense (re-run and compare); B, C and D (cluster name, number of cells, Git save) cannot measure a job. |
| E3 #4 (e3q33) | Which step belongs in CI on every pull request for a bundle project? | Common sense (validate and test in CI); A, C and D are not serious CI steps. |
| E3 #8 (e3q28) | Data arrives at a fixed time every night and reports are due at 7 a.m. Which trigger is mo | Same decision as E2 #8 (e2q23): predictable arrival time points to a scheduled trigger. A, B and C are not serious options. |
| E3 #22 (e3q30) | Which file is the root configuration of a Declarative Automation Bundle? | No scenario: asks the file name of the bundle root configuration. A name that drives no decision. |
| E3 #26 (e3q39) | An executor dies with out-of-memory while one partition holds most of the data. What is th | The stem names the cause (one partition holds most data); A, C and D (too few notebooks, missing comments, expired token) are not plausible causes. |
| E3 #31 (e3q13) | Amount arrives as a string such as '12.50'. Silver needs a numeric column. What should you | Basic type conversion; B, C and D (split, to_date, keep string) do not give a numeric column. |
| E4 #21 (e4q43) | A column mask function receives which input at minimum? | No scenario: asks what a mask function receives. Common sense (the column value); A, B and C (cluster ID, password, table name) are not plausible inputs. |
| E4 #43 (e4q37) | Which signal in run history suggests a job is degrading over time? | No scenario: asks which signal shows degradation. Common sense (rising run durations); B, C and D are not signs of degradation. |
| E5 #6 (e5q29) | Which two are valid ways to start a Lakeflow Jobs run? Each correct answer is a complete s | No scenario: asks how a job run starts. A, B and C (editing a notebook, changing tags, renaming) obviously do not start a run. |
| E5 #7 (e5q14) | What is the difference between count(*) and count(email)? | No scenario: count(*) versus count(column). Basic SQL a candidate one level below knows. |
| E5 #25 (e5q40) | Permissions should be easy to manage as people join and leave. To whom should you grant pr | Common practice (grant to groups); C and D (notebook paths, cluster IDs) are not grantees. |
| E5 #26 (e5q22) | For each statement about medallion layers, select Yes if it is true. | No scenario: three statements about medallion layers. Statement 3 (gold should hold raw JSON) contradicts the layer's definition, and the other two are foundational. |
| E5 #31 (e5q25) | During a migration you want the nightly schedule to stop temporarily without deleting it.  | Common sense (pause the schedule); A, B and C are destructive or meaningless. |
| E5 #37 (e5q34) | Which identity should an automated deployment pipeline use to call the Databricks CLI? | Same decision as E1 #2 (e1q34): automation authenticates as a service principal with OAuth. A, C and D are not serious options. |
| E5 #45 (e5q17) | A pipeline filters to one country after joining two huge tables. How should you rewrite it | Common sense (filter before the join); A, B and D are not serious options. |
| E6 #11 (e6q16) | Which aggregate returns the average order value per region? | Basic aggregation; A, B and D (orderBy, count, sum) do not return an average per region. |
| E6 #16 (e6q15) | A cross join between a 1-million-row table and a 1-million-row table is accidentally creat | Arithmetic on a cross join (1 million times 1 million); common sense answers it. |
| E6 #20 (e6q12) | A Lakeflow Connect pipeline ingests from Workday. Where does the data land? | No scenario: asks where Lakeflow Connect data lands. Common sense (tables); A, C and D (output cells, local disk, Git) are not data stores. |
| E6 #26 (e6q2) | In the lakehouse, what does the medallion architecture describe? | No scenario: asks what medallion architecture describes. Foundational; A, B and C are not plausible. |
| E6 #31 (e6q28) | A retry policy has 3 retries. The task fails four times in a row. What is the final task s | Common sense: after the last retry fails, the task is Failed; A, B and C are not plausible final states. |
| E6 #34 (e6q3) | Which compute is built specifically to serve Databricks SQL queries and dashboards? | No scenario: asks which compute serves SQL queries. Foundational; A, C and D (job cluster, driver node, pool) do not serve dashboards. |
| E6 #39 (e6q31) | Two developers edit the same notebook on different branches. How are their changes combine | Common sense (merge in Git); B, C and D are not how Git folders combine branches. |
| E7 #20 (e7q15) | Which PySpark call adds a derived column total = qty * price? | Basic column derivation; B, C and D (rename, select, drop) do not add a derived column. |
| E8 #1 (e8q32) | Databricks Asset Bundles were renamed. What is the current name, and do existing configura | No scenario: asks the current name of Databricks Asset Bundles. The name drives no decision. The key matches the current name (Declarative Automation Bundles). |
| E8 #6 (e8q33) | Where should code review comments on a data pipeline change be made? | Same fact as E1 #4 (e1q33): reviews happen on pull requests in the Git provider. B, C and D are not review places. |
| E8 #24 (e8q35) | Which is the first place to look when a Spark job is slow? | No scenario: asks where to look first for a slow job. Same fact as E3 #5 (e3q35): the longest stage in the Spark UI. A, B and C are not performance views. |
| E8 #34 (e8q16) | A transformation should drop columns no longer needed after a join. Which call? | Basic column removal; A, C and D (rename, na.drop, select star) do not drop named columns. |
| E8 #36 (e8q14) | A left join from orders to customers returns NULL customer names for some orders. What doe | Basic left join behaviour; A, B and D (empty table, syntax, silent drop) fall for anyone who knows SQL. |
| E8 #39 (e8q39) | A team chose up to four columns for liquid clustering. Which columns are best? | Same decision as E1 #14 (e1q37): cluster on the columns used in filters. C and D (never queried columns, free text) are not serious options. |

## Low-context stems (108)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #5 (e1q22) | For each statement about Lakeflow Spark Declarative Pipelines, select Yes if it is true. | No scenario: three statements about pipeline behaviour. |
| E1 #7 (e1q21) | An expectation uses ON VIOLATION FAIL UPDATE and a bad record arrives. What happens? | No scenario: asks what FAIL UPDATE does; acceptable recall because the behaviour decides which expectation action to use. |
| E1 #20 (e1q9) | Which two statements about Auto Loader are true? Each correct answer is a complete solutio | No scenario: asks which two statements about Auto Loader are true. |
| E1 #27 (e1q45) | Which statement about row filters and column masks is true? | No scenario: asks which statement about row filters and column masks is true; acceptable recall because the limitations decide where they can be used. |
| E1 #30 (e1q29) | Which two task types can a Lakeflow Jobs job run directly? Each correct answer is a comple | No scenario: asks which task types Jobs can run. D (Power BI dataset refresh) is also a Jobs task: docs.databricks.com/aws/en/jobs/powerbi describes a Power BI task whose Refresh type options include Data refresh, so AC is not the only valid pair. |
| E1 #34 (e1q3) | Which component records every change to a Delta table and makes ACID transactions and time | No scenario: asks which component records Delta changes; acceptable recall because the transaction log explains ACID and time travel. |
| E1 #36 (e1q31) | Which command checks bundle configuration for errors before anything is deployed? | No scenario: asks which command validates a bundle; acceptable recall because the command sequence is part of the workflow. |
| E1 #43 (e1q7) | With cloudFiles.schemaEvolutionMode = addNewColumns, a new column appears in a file. What  | No scenario: asks what addNewColumns does; acceptable recall because the behaviour decides which schema mode to use. |
| E2 #1 (e2q17) | A notebook joins on two keys with df1.join(df2, ['country', 'id']). What is the effect com | No scenario: asks the effect of joining on a list of column names; acceptable recall because it decides how duplicate key columns are avoided. |
| E2 #10 (e2q44) | What do ABAC policies use to decide which columns or rows to protect? | No scenario: asks what ABAC policies match on; acceptable recall because tags are the mechanism behind ABAC. |
| E2 #17 (e2q29) | For each statement about Lakeflow Jobs, select Yes if it is true. | No scenario: three statements about Jobs behaviour. |
| E2 #18 (e2q45) | Which two can restrict which rows a group sees in Unity Catalog? Each correct answer is a  | No scenario: asks which two objects restrict rows. B and D (job and Git folder permissions) are not row controls, and both correct options repeat the word row. |
| E2 #27 (e2q14) | Which SQL statement combines two result sets and keeps duplicate rows? | No scenario: asks which SQL set operator keeps duplicates; acceptable recall because UNION and UNION ALL differ in a way that changes results. |
| E2 #29 (e2q22) | Which two statements about streaming tables are true? Each correct answer is a complete so | No scenario: asks which statements about streaming tables are true; acceptable recall because the properties decide when to use them. |
| E2 #32 (e2q31) | Which command deploys a bundle to the staging target? | No scenario: asks which command deploys a bundle to a target; acceptable recall because the command is part of the deployment workflow. |
| E2 #43 (e2q2) | Which Unity Catalog name format refers to a table? | No scenario: asks the Unity Catalog name format. Foundational fact that a candidate who has opened a catalog explorer knows. |
| E2 #44 (e2q9) | Which two cases favour Auto Loader over COPY INTO? Each correct answer is a complete solut | No scenario in the stem: asks which two cases favour Auto Loader over COPY INTO. |
| E3 #9 (e3q44) | Before row filters existed, which object was commonly used to show different rows per grou | No scenario: asks which object showed per-group rows before row filters; acceptable recall because dynamic views are still the alternative to row filters. |
| E3 #10 (e3q41) | Which command lists the privileges granted on a table? | No scenario: asks which command lists privileges; acceptable recall because it is the standard way to audit grants. |
| E3 #11 (e3q24) | A job has a file arrival trigger. What kind of location must it monitor? | No scenario: asks what location a file arrival trigger monitors; acceptable recall because the location type decides where the trigger can be used. |
| E3 #12 (e3q18) | A materialized view summarises a large silver table. Which statement is true about its ref | No scenario: asks how a materialized view refreshes. Same fact as E1 #5 (e1q22) statement 3 (materialized views refresh incrementally when possible). |
| E3 #16 (e3q2) | Where are the data files of a Unity Catalog managed table stored? | No scenario: asks where managed table files live; acceptable recall because storage location underlies managed versus external tables. |
| E3 #17 (e3q43) | Inside a row filter function, which built-in lets you check whether the caller belongs to  | No scenario: asks for the group-check built-in in a row filter. Same fact as E1 #10 (e1q43), whose key is a row filter using is_account_group_member. |
| E3 #18 (e3q45) | For each statement about ABAC policies, select Yes if it is true. | No scenario: three statements about ABAC policies. |
| E3 #21 (e3q37) | Which is true about liquid clustering? | No scenario: asks which statement about liquid clustering is true; acceptable recall because the compatibility rules decide how to lay out a table. |
| E3 #22 (e3q30) | Which file is the root configuration of a Declarative Automation Bundle? | No scenario: asks the file name of the bundle root configuration. A name that drives no decision. |
| E3 #24 (e3q40) | Who can grant privileges on a table by default? | No scenario: asks who can grant privileges by default; acceptable recall because ownership drives access administration. |
| E3 #25 (e3q19) | Python pipeline code uses @dp.expect_or_drop('valid_amount', 'amount > 0'). What does it d | No scenario: asks what expect_or_drop does. Same fact as E1 #31 (e1q20): invalid rows are dropped and the count appears in pipeline metrics. |
| E3 #29 (e3q9) | For each statement about Auto Loader schema evolution modes, select Yes if it is true. | No scenario: three statements about schema evolution modes. Statements 1 and 3 repeat E1 #16 (e1q6, rescue never fails) and E2 #36 (e2q5, none ignores new columns). |
| E3 #34 (e3q26) | Which Run if setting is the default for a task? | No scenario: asks the default Run if value; acceptable recall because the default decides how failures propagate. |
| E3 #37 (e3q7) | Which statement about COPY INTO is correct? | No scenario: asks which statement about COPY INTO is correct. Same fact as E1 #42 (e1q8): COPY INTO skips files it has already loaded. |
| E3 #38 (e3q22) | Which two items are typical gold-layer objects? Each correct answer is a complete solution | No scenario: asks which two items are gold objects. A, C and D (init script, checkpoint folder, bronze raw table) are not gold objects by name alone. |
| E3 #39 (e3q5) | Where does Auto Loader keep track of which files it has already processed? | No scenario: asks where Auto Loader tracks processed files. Same fact as E1 #29 (e1q4): Auto Loader records processed files in its checkpoint. |
| E4 #12 (e4q30) | Under which top-level key in databricks.yml do you define the jobs and pipelines the bundl | No scenario: asks which top-level key holds jobs and pipelines; acceptable recall because bundle files are written by hand. |
| E4 #20 (e4q34) | Which two are good practices for promoting a bundle to production? Each correct answer is  | No scenario in the stem: asks which two are good practices. A, B and C (skip validation, deploy from a laptop, edit in the UI) are not serious options. |
| E4 #21 (e4q43) | A column mask function receives which input at minimum? | No scenario: asks what a mask function receives. Common sense (the column value); A, B and C (cluster ID, password, table name) are not plausible inputs. |
| E4 #31 (e4q3) | Which two workloads are a good fit for serverless compute? Each correct answer is a comple | No scenario in the stem: asks which two workloads suit serverless compute. |
| E4 #34 (e4q39) | For automatic liquid clustering, where Databricks picks the keys, what must be enabled? | No scenario: asks what automatic liquid clustering requires; acceptable recall because it is a prerequisite for the feature. |
| E4 #36 (e4q44) | A table has a row filter. A user queries it with time travel (VERSION AS OF). What happens | No scenario: asks what happens when time travel meets a row filter; acceptable recall because the limitation decides whether the pattern can be used. |
| E4 #37 (e4q29) | For each statement about job triggers, select Yes if it is true. | No scenario: three statements about job triggers. Statements repeat E1 #13 (e1q23, file arrival) and E2 #30 (e2q24, table update), with the same schedule-versus-unpredictable-arrival reasoning. |
| E4 #38 (e4q21) | Which statement about a standard view on Databricks is true? | No scenario: asks how a standard view behaves. Same fact as E2 #40 (e2q19): a view stores only the query and reads current data each time. |
| E4 #43 (e4q37) | Which signal in run history suggests a job is degrading over time? | No scenario: asks which signal shows degradation. Common sense (rising run durations); B, C and D are not signs of degradation. |
| E5 #4 (e5q38) | Which statement about OPTIMIZE on a liquid clustered table is true? | No scenario: asks how OPTIMIZE behaves on a liquid clustered table; acceptable recall because it explains maintenance cost. |
| E5 #5 (e5q21) | Which source is the right input for a streaming table in a pipeline? | No scenario: asks what input suits a streaming table. Same fact as E1 #33 (e1q19): streaming tables ingest append-only sources. |
| E5 #6 (e5q29) | Which two are valid ways to start a Lakeflow Jobs run? Each correct answer is a complete s | No scenario: asks how a job run starts. A, B and C (editing a notebook, changing tags, renaming) obviously do not start a run. |
| E5 #7 (e5q14) | What is the difference between count(*) and count(email)? | No scenario: count(*) versus count(column). Basic SQL a candidate one level below knows. |
| E5 #8 (e5q3) | Which statement about Unity Catalog is true? | No scenario: asks which statement about Unity Catalog is true. A, B and C are implausible, and D is the longest and most specific. |
| E5 #10 (e5q32) | Which statement about Git folders and pull requests is true? | No scenario: asks which statement about Git folders and pull requests is true. Same fact as E1 #4 (e1q33): pull requests are created and reviewed in the Git provider. |
| E5 #20 (e5q9) | Which two settings belong to Auto Loader (cloudFiles) rather than COPY INTO? Each correct  | No scenario in the stem: asks which two settings belong to Auto Loader. |
| E5 #22 (e5q45) | Which statement compares per-table filters and ABAC policies correctly? | No scenario: compares per-table filters with ABAC. Same fact as E1 #22 (e1q44) and E4 #14 (e4q45): one tag-based policy applies across tables while a filter binds to one table. |
| E5 #26 (e5q22) | For each statement about medallion layers, select Yes if it is true. | No scenario: three statements about medallion layers. Statement 3 (gold should hold raw JSON) contradicts the layer's definition, and the other two are foundational. |
| E5 #36 (e5q44) | Who should be allowed to assign governed tags used by ABAC policies? | No scenario: asks who may assign governed tags. A, B and D are lax options nobody would pick, and C is the longest. |
| E5 #39 (e5q42) | Which statement about external tables is true? | No scenario: asks what dropping an external table does; acceptable recall because it decides what DROP does to the data. |
| E5 #44 (e5q1) | Which engine speeds up SQL and DataFrame workloads on Databricks without code changes? | No scenario: asks which engine speeds up workloads. Option D names Delta Sharing; docs.databricks.com/aws/en/delta-sharing/ now uses OpenSharing, so recheck the name. |
| E6 #6 (e6q6) | Which statement about Auto Loader's _rescued_data column is true? | No scenario: asks what _rescued_data holds. Same fact as E1 #16 (e1q6): unexpected data is stored in _rescued_data. |
| E6 #7 (e6q42) | Why are managed tables usually preferred? | No scenario: asks why managed tables are preferred. B, C and D are implausible, and A is the longest and most specific option. |
| E6 #8 (e6q44) | A row filter function returns FALSE for a row. What happens to that row in query results? | No scenario: asks what a row filter returning FALSE does; acceptable recall because it defines how row filters work. |
| E6 #9 (e6q32) | Which CLI command shows whether configuration errors exist in the bundle? | No scenario: asks which command checks the bundle. Same question as E1 #36 (e1q31): databricks bundle validate. |
| E6 #10 (e6q39) | Which command compacts files and applies clustering on a liquid clustered table? | No scenario: asks which command compacts and clusters; acceptable recall because OPTIMIZE is the maintenance command for clustered tables. |
| E6 #14 (e6q30) | What happens in a bundle's development mode deployment? | No scenario: asks what development mode does. Same fact as E2 #7 (e2q32): per-user prefixes and paused schedules. |
| E6 #15 (e6q34) | Which two can define per-environment values in a bundle? Each correct answer is a complete | No scenario in the stem: asks which two define per-environment values. Same facts as E1 #44 (e1q32) and E2 #39 (e2q30): variables with per-target values and target overrides. |
| E6 #19 (e6q22) | Which two describe good silver-layer practice? Each correct answer is part of the solution | No scenario in the stem: asks which two practices belong to silver. Same facts as E5 #26 (e5q22) statement 2: cleaning, typing and deduplication happen in silver. |
| E6 #20 (e6q12) | A Lakeflow Connect pipeline ingests from Workday. Where does the data land? | No scenario: asks where Lakeflow Connect data lands. Common sense (tables); A, C and D (output cells, local disk, Git) are not data stores. |
| E6 #24 (e6q9) | For each statement about COPY INTO, select Yes if it is true. | No scenario: three statements about COPY INTO. Statement 1 repeats E1 #42 (e1q8) and statement 3 repeats the Auto Loader versus COPY INTO decision in E2 #44 (e2q9). |
| E6 #26 (e6q2) | In the lakehouse, what does the medallion architecture describe? | No scenario: asks what medallion architecture describes. Foundational; A, B and C are not plausible. |
| E6 #27 (e6q29) | For each statement about Run if conditions, select Yes if it is true. | No scenario: three statements about Run if. They repeat E1 #21 (e1q24, All done) and E3 #34 (e3q26, All succeeded is the default). |
| E6 #34 (e6q3) | Which compute is built specifically to serve Databricks SQL queries and dashboards? | No scenario: asks which compute serves SQL queries. Foundational; A, C and D (job cluster, driver node, pool) do not serve dashboards. |
| E6 #36 (e6q45) | Which two are limitations of tables with row filters or column masks? Each correct answer  | No scenario: asks for two limitations of filtered or masked tables. Same fact as E4 #36 (e4q44): time travel is not supported on tables with row filters or column masks. |
| E6 #37 (e6q41) | Which Unity Catalog object stores non-tabular files such as images or PDFs? | No scenario: asks which object stores files. Same fact as E3 #6 (e3q12): volumes hold non-tabular files in Unity Catalog. |
| E6 #38 (e6q8) | Auto Loader supports reading which of these formats directly? | No scenario: asks which formats Auto Loader reads. A, B and D use absolute words (only) and C lists formats. |
| E6 #41 (e6q37) | Predictive optimization applies to which tables? | No scenario: asks which tables predictive optimization covers. Same fact as E1 #40 (e1q38): Unity Catalog managed tables. |
| E6 #43 (e6q43) | Which command binds a row filter function to a table? | No scenario: asks which command binds a row filter; acceptable recall because the syntax is how filters are attached. |
| E6 #44 (e6q17) | Which statement about broadcast joins is true? | No scenario: asks which statement about broadcast joins is true. Same fact as E1 #23 (e1q14): broadcasting copies the small side to executors and avoids shuffling the large table. |
| E7 #2 (e7q29) | Which two task types can a job run? Each correct answer is a complete solution. | No scenario in the stem: asks which two task types a job can run. A, D and E (Excel macro, Fabric pipeline, Photoshop action) are not serious options. |
| E7 #6 (e7q11) | Which statement about ingesting data with managed connectors in Lakeflow Connect is true? | No scenario: asks what managed connectors do. Same fact as E1 #19 (e1q10): Databricks manages incremental reads for SaaS and database sources. A, C and D are implausible. |
| E7 #15 (e7q19) | Which Python decorator defines a materialized view in a Lakeflow pipeline? | No scenario: asks which decorator defines a materialized view; acceptable recall because it is how the object is declared in Python. |
| E7 #21 (e7q37) | Which statement about predictive optimization is true? | No scenario: asks what predictive optimization does. Same fact as E1 #40 (e1q38): automatic OPTIMIZE and VACUUM with no scheduled jobs. |
| E7 #25 (e7q4) | Which Auto Loader setting tells it where to store the inferred schema across restarts? | No scenario: asks which Auto Loader setting stores the inferred schema; acceptable recall because the setting is required for schema inference. |
| E7 #27 (e7q25) | What does the Repair run option NOT rerun? | No scenario: asks what Repair run does not rerun. Same fact as E1 #12 (e1q25): repair reruns failed and skipped tasks and their dependents only. |
| E7 #28 (e7q9) | Which two are ways to load data into Unity Catalog tables from files in cloud storage? Eac | No scenario in the stem: asks which two load files into tables. C, D and E (OPTIMIZE, DESCRIBE HISTORY, SHOW GRANTS) do not load data. |
| E7 #29 (e7q3) | Which feature lets you see a Delta table's past operations, such as WRITE, MERGE and OPTIM | No scenario: asks which feature shows past operations. B, C and D (SHOW GRANTS, DESCRIBE FUNCTION, SHOW VOLUMES) show other things. |
| E7 #30 (e7q21) | Which describes a streaming table correctly? | No scenario: asks what a streaming table is. Same fact as E1 #33 (e1q19): streaming tables ingest incrementally. |
| E7 #31 (e7q45) | For each statement about column masks, select Yes if it is true. | No scenario: three statements about column masks. They repeat E1 #27 (e1q45: one mask per column, not on views) and E2 #13 (e2q43: mask value by user). |
| E7 #33 (e7q32) | Which statement about Git folders is true? | No scenario: asks what Git folders do; acceptable recall because it defines the development flow. |
| E7 #39 (e7q30) | What does a target with default: true mean in databricks.yml? | No scenario: asks what default: true means in a target; acceptable recall because it decides which target a bare command uses. |
| E7 #41 (e7q33) | A bundle variable is referenced in a job definition. What syntax is used? | No scenario: asks the variable reference syntax; acceptable recall because bundles are written by hand. |
| E7 #42 (e7q22) | For each statement about gold layer objects, select Yes if it is true. | No scenario: three statements about gold objects. They repeat E2 #40 (e2q19, a view reads current data) and E1 #45 (e1q18, a materialized view precomputes results). |
| E7 #43 (e7q41) | Which statement about table ownership is true? | No scenario: asks which statement about ownership is true. A, C and D use absolutes (can't, never, permanently) that contradict the platform. |
| E7 #45 (e7q2) | Which statement about the Databricks control plane and compute plane is true? | No scenario: asks what runs in the compute plane; acceptable recall because it underpins the platform architecture. |
| E8 #1 (e8q32) | Databricks Asset Bundles were renamed. What is the current name, and do existing configura | No scenario: asks the current name of Databricks Asset Bundles. The name drives no decision. The key matches the current name (Declarative Automation Bundles). |
| E8 #2 (e8q24) | Which statement about a continuous trigger is true? | No scenario: asks what a continuous trigger does. Same fact as E2 #3 (e2q25): a continuous trigger starts a new run when the previous one ends or fails. |
| E8 #7 (e8q11) | Which function converts a JSON string column into VARIANT? | No scenario: asks which function returns VARIANT; acceptable recall because it is how JSON is converted. |
| E8 #8 (e8q37) | Which statement about VACUUM is true? | No scenario: asks what VACUUM does. Same fact as E3 #32 (e3q38): VACUUM deletes unreferenced files past retention. |
| E8 #9 (e8q20) | An SCD type 2 dimension is built with AUTO CDC. What does it keep? | No scenario: asks what an SCD type 2 dimension keeps; acceptable recall because it is the defining property of type 2. |
| E8 #10 (e8q34) | Which two belong in a CI/CD flow for Databricks? Each correct answer is part of the soluti | No scenario in the stem: asks which two belong in CI/CD. Same practices as E4 #20 (e4q34); A, C and E (edit in the UI, shared token, skip tests) are not serious options. |
| E8 #11 (e8q40) | Which privilege is required on a schema to see and use the objects inside it? | No scenario: asks which schema privilege is required. Same fact as E1 #35 (e1q40): USE SCHEMA is needed to use objects in the schema. |
| E8 #13 (e8q22) | Which two actions can an expectation take on invalid rows? Each correct answer is a comple | No scenario in the stem: asks which two actions an expectation can take. A, D and E (rename, encrypt, move to bronze) are not expectation actions. |
| E8 #14 (e8q2) | Which feature of Delta Lake rejects writes whose columns don't match the table schema? | No scenario: asks which feature rejects mismatched writes. The key repeats the word schema from the stem. |
| E8 #17 (e8q29) | For each statement about For each tasks, select Yes if it is true. | No scenario: three statements about For each tasks. They repeat E1 #11 (e1q26): a nested task runs once per item with a concurrency limit. |
| E8 #18 (e8q41) | An external location in Unity Catalog combines which two things? | No scenario: asks what an external location combines. A, C and D are not storage objects, and the key names storage and credential. |
| E8 #20 (e8q4) | Which statement about Auto Loader and exactly-once processing is true? | No scenario: asks how Auto Loader gives exactly-once processing. Same fact as E1 #29 (e1q4): the checkpoint records processed files. |
| E8 #22 (e8q13) | Which statement about UNION and UNION ALL in Spark SQL is true? | No scenario: asks how UNION and UNION ALL differ. Same fact as E2 #27 (e2q14): UNION removes duplicates and UNION ALL keeps them. |
| E8 #24 (e8q35) | Which is the first place to look when a Spark job is slow? | No scenario: asks where to look first for a slow job. Same fact as E3 #5 (e3q35): the longest stage in the Spark UI. A, B and C are not performance views. |
| E8 #25 (e8q45) | Which two are valid ways to restrict column values by group in Unity Catalog? Each correct | No scenario in the stem: asks which two restrict column values by group. Same facts as E1 #22 (e1q44) and E2 #13 (e2q43): column masks and ABAC mask policies. B, C and E are not value controls. |
| E8 #30 (e8q30) | Which command creates resources in the target workspace from the bundle configuration? | No scenario: asks which command deploys a bundle. Same fact as E2 #32 (e2q31): databricks bundle deploy. |
| E8 #32 (e8q3) | Which cost model applies to serverless SQL warehouses? | No scenario: asks how serverless warehouses are billed. B, C and D (monthly fee per user, per table, free with Photon) are implausible. |
| E8 #41 (e8q9) | Which two describe Auto Loader schema inference? Each correct answer is part of the soluti | No scenario in the stem: asks which two describe Auto Loader schema inference. B, C and D (never nested JSON, same file name, only Delta) are implausible. |
| E8 #42 (e8q19) | Which SQL clause adds a data quality rule to a dataset in a pipeline? | No scenario: asks which SQL clause declares an expectation. Same syntax as E4 #27 (e4q22): CONSTRAINT name EXPECT (condition). |

## Possibly stale facts (1)

Product names, defaults or limits that may have changed; recheck the source.

| Question | Stem | Note |
| --- | --- | --- |
| E5 #44 (e5q1) | Which engine speeds up SQL and DataFrame workloads on Databricks without code changes? | No scenario: asks which engine speeds up workloads. Option D names Delta Sharing; docs.databricks.com/aws/en/delta-sharing/ now uses OpenSharing, so recheck the name. |

## Giveaways (82)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #2 (e1q34) | A CI pipeline deploys bundles to production. How should it authenticate to the workspace? | Foundational practice (automation uses a service principal); A, B and C are practices nobody would choose, and D is the only non-human identity. |
| E1 #4 (e1q33) | In a Git folder, you finished a change on a feature branch. How should it reach main? | Foundational Git flow (push, then pull request). B and C are not serious options, and D's own why line says it skips review. |
| E2 #5 (e2q35) | A daily job usually takes 12 minutes but has taken 45 minutes for three days. Where do you | B, C and D (restart every cluster, rewrite in Scala, add retries) are not serious options, and common sense picks looking at the run history first. |
| E2 #16 (e2q33) | A Git folder shows a merge conflict after pulling main into your branch. What should you d | Foundational Git practice (resolve the conflict and commit); A, B and C (force push, disable Git, delete and clone) are not serious options. |
| E2 #18 (e2q45) | Which two can restrict which rows a group sees in Unity Catalog? Each correct answer is a  | No scenario: asks which two objects restrict rows. B and D (job and Git folder permissions) are not row controls, and both correct options repeat the word row. |
| E2 #24 (e2q38) | A cluster fails to start with an error about unavailable instances. What is the likely cau | The error text (unavailable instances) is repeated in D (no cloud capacity for that instance type); A, B and C (table clustering, notebook syntax, UC permissions) are unrelated. |
| E2 #26 (e2q39) | After installing a library, jobs fail with errors from a dependency version clash with the | Common sense (pin a compatible version); A, B and D (install every version, disable Unity Catalog, larger node) are not serious options. |
| E2 #39 (e2q30) | In databricks.yml, where do you put settings that apply only to production, such as a diff | D (bundle.name) and B and C are not places for per-environment settings, and the key (targets.prod) repeats the stem's word production. |
| E2 #45 (e2q7) | COPY INTO already loaded file a.csv. The file was corrected and must be loaded again. What | B and C (rename the table, delete _delta_log) are not serious options, and A repeats the call that already skipped the file. |
| E3 #3 (e3q17) | After changing spark.sql.shuffle.partitions, how do you know whether the job improved? | Common sense (re-run and compare); B, C and D (cluster name, number of cells, Git save) cannot measure a job. |
| E3 #4 (e3q33) | Which step belongs in CI on every pull request for a bundle project? | Common sense (validate and test in CI); A, C and D are not serious CI steps. |
| E3 #8 (e3q28) | Data arrives at a fixed time every night and reports are due at 7 a.m. Which trigger is mo | Same decision as E2 #8 (e2q23): predictable arrival time points to a scheduled trigger. A, B and C are not serious options. |
| E3 #26 (e3q39) | An executor dies with out-of-memory while one partition holds most of the data. What is th | The stem names the cause (one partition holds most data); A, C and D (too few notebooks, missing comments, expired token) are not plausible causes. |
| E3 #31 (e3q13) | Amount arrives as a string such as '12.50'. Silver needs a numeric column. What should you | Basic type conversion; B, C and D (split, to_date, keep string) do not give a numeric column. |
| E3 #38 (e3q22) | Which two items are typical gold-layer objects? Each correct answer is a complete solution | No scenario: asks which two items are gold objects. A, C and D (init script, checkpoint folder, bronze raw table) are not gold objects by name alone. |
| E4 #1 (e4q28) | A SQL alert should email finance when daily revenue drops below a threshold, as part of th | The key repeats the stem's words (SQL alert); D (notebook with print) is not a serious option. |
| E4 #7 (e4q42) | You must see which downstream tables are affected if you change a column in silver.orders. | B, C and D (volume file list, Spark config, bundle targets) cannot show downstream impact; lineage is the only option in the category. |
| E4 #20 (e4q34) | Which two are good practices for promoting a bundle to production? Each correct answer is  | No scenario in the stem: asks which two are good practices. A, B and C (skip validation, deploy from a laptop, edit in the UI) are not serious options. |
| E4 #21 (e4q43) | A column mask function receives which input at minimum? | No scenario: asks what a mask function receives. Common sense (the column value); A, B and C (cluster ID, password, table name) are not plausible inputs. |
| E4 #23 (e4q35) | A shuffle produced 2,000 tiny partitions for a small dataset. Which feature combines them  | The key repeats the stem's wording (combines tiny shuffle partitions at run time); A, C and D are not run-time features. |
| E4 #25 (e4q38) | Clusters with an init script fail to start after a script change. Where do you look first? | C is the longest and most specific option and repeats the stem's cluster and init script; A, B and D are unrelated to cluster startup. |
| E4 #30 (e4q33) | Where should each engineer develop to avoid stepping on each other's work in the workspace | The key repeats the stem's own work and branch wording; A, B and D (outside version control, shared main, production notebook) are not serious options. |
| E4 #41 (e4q25) | A run is triggered while the previous run is still going and max concurrent runs is 1. Wit | The key repeats the stem's queueing wording (queued); A, B and C are not plausible with queueing on. |
| E4 #43 (e4q37) | Which signal in run history suggests a job is degrading over time? | No scenario: asks which signal shows degradation. Common sense (rising run durations); B, C and D are not signs of degradation. |
| E5 #6 (e5q29) | Which two are valid ways to start a Lakeflow Jobs run? Each correct answer is a complete s | No scenario: asks how a job run starts. A, B and C (editing a notebook, changing tags, renaming) obviously do not start a run. |
| E5 #8 (e5q3) | Which statement about Unity Catalog is true? | No scenario: asks which statement about Unity Catalog is true. A, B and C are implausible, and D is the longest and most specific. |
| E5 #13 (e5q2) | Admins want to stop users from creating oversized classic clusters. What should they use? | Compute policies are the only option that restricts cluster size; B, C and D are unrelated to cluster limits. |
| E5 #15 (e5q37) | A job that used to succeed now fails with 'Library installation failed' after a new packag | Same fix as E2 #26 (e2q39): pin a compatible library version. B, C and D are not serious options. |
| E5 #17 (e5q12) | A managed connector doesn't exist for a source, but a third-party ingestion tool integrate | Partner Connect is the only option for finding partner tools; A, B and D (Spark UI, Git folders, system tables) are unrelated. |
| E5 #21 (e5q16) | An order code looks like 'BR-2026-00042'. You need the year part. Which function fits? | B, C and D (length, upper, trim) cannot extract a year; only the regular expression can. |
| E5 #23 (e5q35) | A query repeatedly reads the same Parquet data on the same cluster and is I/O bound. Which | B, C and D (Git folders, VACUUM, bundles) have nothing to do with repeated reads. |
| E5 #25 (e5q40) | Permissions should be easy to manage as people join and leave. To whom should you grant pr | Common practice (grant to groups); C and D (notebook paths, cluster IDs) are not grantees. |
| E5 #26 (e5q22) | For each statement about medallion layers, select Yes if it is true. | No scenario: three statements about medallion layers. Statement 3 (gold should hold raw JSON) contradicts the layer's definition, and the other two are foundational. |
| E5 #31 (e5q25) | During a migration you want the nightly schedule to stop temporarily without deleting it.  | Common sense (pause the schedule); A, B and C are destructive or meaningless. |
| E5 #35 (e5q27) | Which trigger lets a job run as soon as a dependent table changes, without polling code? | Same decision as E2 #30 (e2q24): a table update trigger runs a job when source tables change. The key repeats the stem's wording (dependent table changes). |
| E5 #36 (e5q44) | Who should be allowed to assign governed tags used by ABAC policies? | No scenario: asks who may assign governed tags. A, B and D are lax options nobody would pick, and C is the longest. |
| E5 #37 (e5q34) | Which identity should an automated deployment pipeline use to call the Databricks CLI? | Same decision as E1 #2 (e1q34): automation authenticates as a service principal with OAuth. A, C and D are not serious options. |
| E5 #41 (e5q28) | A task should run if at least one of its three upstream tasks succeeded. Which Run if? | The key repeats the stem's wording (at least one succeeded). |
| E5 #45 (e5q17) | A pipeline filters to one country after joining two huge tables. How should you rewrite it | Common sense (filter before the join); A, B and D are not serious options. |
| E6 #1 (e6q25) | Which task type runs a Lakeflow Spark Declarative Pipeline update as a step in a job? | The key repeats the stem's wording (pipeline); A, C and D are other task types. |
| E6 #7 (e6q42) | Why are managed tables usually preferred? | No scenario: asks why managed tables are preferred. B, C and D are implausible, and A is the longest and most specific option. |
| E6 #11 (e6q16) | Which aggregate returns the average order value per region? | Basic aggregation; A, B and D (orderBy, count, sum) do not return an average per region. |
| E6 #20 (e6q12) | A Lakeflow Connect pipeline ingests from Workday. Where does the data land? | No scenario: asks where Lakeflow Connect data lands. Common sense (tables); A, C and D (output cells, local disk, Git) are not data stores. |
| E6 #22 (e6q1) | A team is choosing between a classic all-purpose cluster and serverless notebooks for ad-h | A, B and D (pick the VM type, billed when idle, custom init scripts) contradict what serverless offers, so the key is the only benefit listed. |
| E6 #26 (e6q2) | In the lakehouse, what does the medallion architecture describe? | No scenario: asks what medallion architecture describes. Foundational; A, B and C are not plausible. |
| E6 #28 (e6q5) | An Auto Loader stream uses addNewColumnsWithTypeWidening. A column changes from INT to BIG | The key repeats the stem's wording (widening); the other options are not what type widening does. |
| E6 #29 (e6q38) | A cluster starts but the job fails at import time with a module version error between two  | Same cause as E2 #26 (e2q39): a library version conflict. The key restates the stem's module version error. |
| E6 #31 (e6q28) | A retry policy has 3 retries. The task fails four times in a row. What is the final task s | Common sense: after the last retry fails, the task is Failed; A, B and C are not plausible final states. |
| E6 #34 (e6q3) | Which compute is built specifically to serve Databricks SQL queries and dashboards? | No scenario: asks which compute serves SQL queries. Foundational; A, C and D (job cluster, driver node, pool) do not serve dashboards. |
| E6 #35 (e6q27) | Where do you check which tasks of last night's run failed and their error output? | The key (the run's task graph and output) repeats the stem's wording; A, B and C are unrelated to run output. |
| E6 #38 (e6q8) | Auto Loader supports reading which of these formats directly? | No scenario: asks which formats Auto Loader reads. A, B and D use absolute words (only) and C lists formats. |
| E6 #39 (e6q31) | Two developers edit the same notebook on different branches. How are their changes combine | Common sense (merge in Git); B, C and D are not how Git folders combine branches. |
| E6 #40 (e6q36) | Which action reduces skew when one join key is extremely frequent? | Same decision as E2 #31 (e2q36): salt the hot key to spread a skewed join. A, B and C are not serious options. |
| E6 #45 (e6q40) | You must revoke a group's ability to read a table. Which statement? | B, C and D (SET MANAGED, DROP TABLE, GRANT USE SCHEMA) do not revoke read access, and the key repeats the stem's wording. |
| E7 #2 (e7q29) | Which two task types can a job run? Each correct answer is a complete solution. | No scenario in the stem: asks which two task types a job can run. A, D and E (Excel macro, Fabric pipeline, Photoshop action) are not serious options. |
| E7 #3 (e7q17) | After a transformation, the team checks that row counts and nulls look right before publis | The key (summary and count checks) is the only option that checks data quality; B, C and D (explain, overwrite, cache) check nothing. |
| E7 #5 (e7q26) | A team wants an email only when the job fails, not on every success. What should they set? | Same decision as E4 #40 (e4q27): configure a failure notification. The key repeats the stem's wording (only when the job fails). |
| E7 #6 (e7q11) | Which statement about ingesting data with managed connectors in Lakeflow Connect is true? | No scenario: asks what managed connectors do. Same fact as E1 #19 (e1q10): Databricks manages incremental reads for SaaS and database sources. A, C and D are implausible. |
| E7 #8 (e7q31) | A notebook should run the code from the main branch in production. Where should the produc | B, C and D (personal Git folder, exported .dbc, revision history) are not serious sources for production code. |
| E7 #14 (e7q7) | COPY INTO loads CSV files that have a header row. Which option is needed so the header isn | The key repeats the stem's wording (header); A, B and C are unrelated options. |
| E7 #20 (e7q15) | Which PySpark call adds a derived column total = qty * price? | Basic column derivation; B, C and D (rename, select, drop) do not add a derived column. |
| E7 #28 (e7q9) | Which two are ways to load data into Unity Catalog tables from files in cloud storage? Eac | No scenario in the stem: asks which two load files into tables. C, D and E (OPTIMIZE, DESCRIBE HISTORY, SHOW GRANTS) do not load data. |
| E7 #29 (e7q3) | Which feature lets you see a Delta table's past operations, such as WRITE, MERGE and OPTIM | No scenario: asks which feature shows past operations. B, C and D (SHOW GRANTS, DESCRIBE FUNCTION, SHOW VOLUMES) show other things. |
| E7 #36 (e7q34) | A CI pipeline should fail fast if someone breaks the bundle YAML. Which step catches this  | Same decision as E1 #36 (e1q31): databricks bundle validate catches configuration errors. B, C and D are not serious options. |
| E7 #38 (e7q1) | A cluster's worker count should grow during heavy stages and shrink when idle. What should | The key repeats the stem's wording (grow and shrink); A, B and C do not scale. |
| E7 #43 (e7q41) | Which statement about table ownership is true? | No scenario: asks which statement about ownership is true. A, C and D use absolutes (can't, never, permanently) that contradict the platform. |
| E7 #44 (e7q39) | A cluster start fails because the workspace hit its cloud vCPU quota. What fixes it? | Same cause as E2 #24 (e2q38): a cluster cannot start because of cloud capacity or quota. The key repeats the stem's wording (quota). |
| E8 #5 (e8q1) | A data engineer explores data interactively in notebooks for a few hours a day. Which comp | The key repeats the stem's wording (notebooks) and is the longest; A, C and D are not interactive compute. |
| E8 #6 (e8q33) | Where should code review comments on a data pipeline change be made? | Same fact as E1 #4 (e1q33): reviews happen on pull requests in the Git provider. B, C and D are not review places. |
| E8 #10 (e8q34) | Which two belong in a CI/CD flow for Databricks? Each correct answer is part of the soluti | No scenario in the stem: asks which two belong in CI/CD. Same practices as E4 #20 (e4q34); A, C and E (edit in the UI, shared token, skip tests) are not serious options. |
| E8 #13 (e8q22) | Which two actions can an expectation take on invalid rows? Each correct answer is a comple | No scenario in the stem: asks which two actions an expectation can take. A, D and E (rename, encrypt, move to bronze) are not expectation actions. |
| E8 #14 (e8q2) | Which feature of Delta Lake rejects writes whose columns don't match the table schema? | No scenario: asks which feature rejects mismatched writes. The key repeats the word schema from the stem. |
| E8 #18 (e8q41) | An external location in Unity Catalog combines which two things? | No scenario: asks what an external location combines. A, C and D are not storage objects, and the key names storage and credential. |
| E8 #24 (e8q35) | Which is the first place to look when a Spark job is slow? | No scenario: asks where to look first for a slow job. Same fact as E3 #5 (e3q35): the longest stage in the Spark UI. A, B and C are not performance views. |
| E8 #25 (e8q45) | Which two are valid ways to restrict column values by group in Unity Catalog? Each correct | No scenario in the stem: asks which two restrict column values by group. Same facts as E1 #22 (e1q44) and E2 #13 (e2q43): column masks and ABAC mask policies. B, C and E are not value controls. |
| E8 #32 (e8q3) | Which cost model applies to serverless SQL warehouses? | No scenario: asks how serverless warehouses are billed. B, C and D (monthly fee per user, per table, free with Photon) are implausible. |
| E8 #33 (e8q26) | A SQL file in the repo must run as one task in a job, against a SQL warehouse. Which task  | The key repeats the stem's wording (SQL file on a SQL warehouse); B, C and D are other task types. |
| E8 #34 (e8q16) | A transformation should drop columns no longer needed after a join. Which call? | Basic column removal; A, C and D (rename, na.drop, select star) do not drop named columns. |
| E8 #36 (e8q14) | A left join from orders to customers returns NULL customer names for some orders. What doe | Basic left join behaviour; A, B and D (empty table, syntax, silent drop) fall for anyone who knows SQL. |
| E8 #39 (e8q39) | A team chose up to four columns for liquid clustering. Which columns are best? | Same decision as E1 #14 (e1q37): cluster on the columns used in filters. C and D (never queried columns, free text) are not serious options. |
| E8 #40 (e8q43) | Which compute access mode supports row filters and column masks for many users at once? | Same decision as E2 #28 (e2q3): Standard access mode supports shared use with Unity Catalog enforcement. A, B and C are not serious options. |
| E8 #41 (e8q9) | Which two describe Auto Loader schema inference? Each correct answer is part of the soluti | No scenario in the stem: asks which two describe Auto Loader schema inference. B, C and D (never nested JSON, same file name, only Delta) are implausible. |

## Other notes (0)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).


## Near-duplicate check (7 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E1Q16 (e1q6) ~ E7Q13 (e7q6) | 0.02 | 1.00 |
| E1Q21 (e1q24) ~ E3Q34 (e3q26) | 0.04 | 1.00 |
| E1Q21 (e1q24) ~ E2Q37 (e2q27) | 0.11 | 0.60 |
| E1Q21 (e1q24) ~ E5Q41 (e5q28) | 0.03 | 0.60 |
| E1Q33 (e1q19) ~ E2Q40 (e2q19) | 0.00 | 0.60 |
| E2Q37 (e2q27) ~ E3Q34 (e3q26) | 0.05 | 0.60 |
| E3Q34 (e3q26) ~ E5Q41 (e5q28) | 0.05 | 0.60 |
