# Question audit: DA Assoc (dbx-da)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://www.databricks.com/learn/certification/data-analyst-associate). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 360 questions in 8 exams. Regenerate with `python3 tools/audit.py report dbx-da` after editing `dbx-da.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 45 | 13 | 30 | 2 | 0 | 1.76 | 1.96 | 6 | 8 |
| 2 | 45 | 16 | 24 | 5 | 0 | 1.76 | 1.93 | 6 | 8 |
| 3 | 45 | 22 | 23 | 0 | 0 | 1.51 | 1.84 | 11 | 14 |
| 4 | 45 | 22 | 22 | 1 | 0 | 1.53 | 1.80 | 12 | 19 |
| 5 | 45 | 24 | 20 | 1 | 0 | 1.49 | 1.76 | 12 | 23 |
| 6 | 45 | 29 | 16 | 0 | 0 | 1.36 | 1.64 | 17 | 30 |
| 7 | 45 | 27 | 17 | 1 | 0 | 1.42 | 1.58 | 20 | 31 |
| 8 | 45 | 33 | 11 | 1 | 0 | 1.29 | 1.53 | 23 | 33 |
| All | 360 | 186 | 163 | 11 | 0 | 1.51 | 1.76 | 107 | 166 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Databricks Data Intelligence Platform | 40 | 1.43 | 1.50 | 0% |
| 2 Managing data | 32 | 1.50 | 1.53 | 3% |
| 3 Importing data | 16 | 1.69 | 1.75 | 0% |
| 4 Executing queries with Databricks SQL and SQL warehouses | 72 | 1.56 | 2.25 | 6% |
| 5 Analyzing queries | 56 | 1.62 | 2.29 | 5% |
| 6 Dashboards and visualizations | 56 | 1.52 | 2.34 | 5% |
| 7 Genie Agents (Genie spaces) | 40 | 1.45 | 2.17 | 0% |
| 8 Data modeling with Databricks SQL | 16 | 1.06 | 1.94 | 0% |
| 9 Securing data | 32 | 1.56 | 1.81 | 0% |

## Suspected wrong answers (1)

Check each against its source before anything else.

| Question | Stem | Note |
| --- | --- | --- |
| E4 #18 (e4q26) | A KPI shows average order value as 0 for many stores, but orders exist. The SQL is total_c | Key D (integer division) is wrong for Databricks SQL: docs.databricks.com/aws/en/sql/language-manual/functions/slashsign says / returns DOUBLE for integer operands (3 / 2 returns 1.5), and truncation needs the div operator. INT / INT does not give 0 for most stores. Also, the domain tag should be 4, not 5. |

## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (53)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #18 (e2q45) | For each statement about Unity Catalog privileges, select Yes if it is true. | Statements 1 and 2 (SELECT on a schema inherits to later tables; USE CATALOG and USE SCHEMA are required) repeat E1 #10 (e1q43); statement 3 is new. |
| E3 #28 (e3q25) | Why does predictive optimization not run on main.raw.vendor_files? | Same fact as E1 #12 (e1q25): predictive optimization maintains only managed tables and excludes external ones. |
| E3 #40 (e3q27) | After a MERGE into main.crm.accounts, an analyst checks DESCRIBE HISTORY. For each stateme | Statements about DESCRIBE HISTORY with no situation to decide. Statements 1 and 2 (user and operation metrics are recorded) repeat E1 #8 (e1q27). |
| E4 #10 (e4q31) | For each statement about AI/BI dashboard widgets, select Yes if it is true. | Statements about dashboard widgets with no situation. Statements 1 and 2 (text and image widgets exist) repeat the key of E1 #30 (e1q29). |
| E4 #11 (e4q18) | A streaming table st_orders refreshes hourly from STREAM read_files. What does each refres | Same fact as E2 #4 (e2q11): a streaming table over STREAM read_files processes only new data on each refresh. |
| E4 #13 (e4q6) | In the workspace UI, how does a steward mark a table as certified? | Same decision as E1 #16 (e1q6): how a steward marks a table certified (here through the UI, there through the system tag). |
| E4 #22 (e4q8) | Contact phone numbers may be in mobile, home or work columns. You want the first one that  | Same fact as E1 #42 (e1q8): coalesce returns the first non-NULL argument. |
| E5 #1 (e5q26) | A sales count doubled after someone changed a query from UNION to UNION ALL between two ov | Same fact as E1 #39 (e1q16): UNION removes duplicates and UNION ALL keeps them. |
| E5 #11 (e5q4) | Revenue per customer is calculated differently in three dashboards. What gives every tool  | Same decision as E1 #29 (e1q4): one metric view as the single governed definition reused by dashboards, Genie and SQL. |
| E5 #12 (e5q8) | Order dates arrive as strings; some are 'unknown'. You want a DATE column where bad values | Same decision as E1 #43 (e1q7): try_cast returns NULL for malformed strings where cast fails. |
| E5 #14 (e5q5) | An analyst creates a view with a SELECT on two tables. Where are the view's results stored | Same fact as E3 #45 (e3q4): a standard view stores only its query and computes on read. |
| E5 #19 (e5q24) | A performance insight says EXCESSIVE_QUEUE_TIME. What is the recommended action? | Same decision as E1 #23 (e1q14): queuing is fixed by raising the maximum cluster count (here named by the EXCESSIVE_QUEUE_TIME insight). |
| E5 #20 (e5q9) | A silver table must keep the newest record per order_id from a table with updates. Which c | Same decision as E2 #44 (e2q9): QUALIFY filters on a window function to keep the newest row per key. |
| E5 #30 (e5q10) | A team needs data from a production SQL Server database every hour, incrementally, with ch | Same decision as E1 #24 (e1q11): Lakeflow Connect managed connectors for incremental ingestion with no code (database source here, SaaS there). |
| E5 #39 (e5q42) | Which object sits between a catalog and a table in Unity Catalog? | No scenario; same fact as E1 #9 (e1q42): the catalog.schema.object namespace, here which level sits between catalog and table. |
| E5 #44 (e5q1) | A retailer wants its Databricks App to read and write customer carts with millisecond late | Same decision as E1 #3 (e1q1): Lakebase as the managed Postgres store for app transactions. |
| E6 #4 (e6q20) | An analyst joins a federated MySQL table with a Delta table. Which two statements are true | Same decision as E1 #33 (e1q19): a federated table is joined with a Delta table in one query. |
| E6 #6 (e6q6) | Which SQL marks table prod.gold.customers as certified? | Same decision as E1 #16 (e1q6) and E4 #13 (e4q6): how to mark a table certified, here through SQL. |
| E6 #8 (e6q44) | A folder of alerts is shared with CAN RUN. What do users get on alerts inside it? | Same fact as E2 #35 (e2q42): workspace objects inherit their folder's permissions. |
| E6 #9 (e6q32) | Embedding a dashboard for external users: which credential does the host application use? | Same fact as E2 #7 (e2q32): external-user embedding authenticates with a service principal. |
| E6 #11 (e6q16) | Two tables of web and app sign-ups have the same columns. You need one list without duplic | Same decision as E1 #39 (e1q16): UNION deduplicates and UNION ALL keeps duplicates. |
| E6 #16 (e6q15) | A report needs each product's total quantity, only for sales in 2026. Where does the year  | Same decision as E3 #41 (e3q16): row conditions go in WHERE and aggregate conditions in HAVING. |
| E6 #21 (e6q14) | An analyst asks Genie Code in the SQL editor to 'show revenue by month for 2026'. Why does | Same fact as E4 #19 (e4q14): Genie Code uses Unity Catalog metadata for context. |
| E6 #22 (e6q1) | Which engine is built into every SQL warehouse to run queries with vectorized native code? | No scenario; same fact as E1 #7 (e1q21): Photon is the vectorized native engine of SQL warehouses. |
| E6 #24 (e6q9) | For each statement about cleaning data with SQL, select Yes if it is true. | Statements with no situation. Statements 1 and 2 (coalesce takes the first non-NULL; try_cast returns NULL) repeat E1 #42 (e1q8) and E1 #43 (e1q7). |
| E6 #36 (e6q45) | Why should a dashboard dataset avoid SELECT * on a table with PII columns? | Same fact as E2 #32 (e2q31): viewers can reach every column in a dataset, so select only what they should see. |
| E6 #38 (e6q8) | Rows with a NULL customer_id cannot be matched and must be removed from silver.orders perm | Same decision as E2 #19 (e2q8): permanently remove rows with DELETE and a predicate (here IS NULL). |
| E6 #45 (e6q40) | Which statement about the snowflake schema is true? | No scenario; same fact as E4 #45 (e4q40): a snowflake schema needs more joins than a star schema. |
| E7 #3 (e7q17) | Which join keeps every order, even orders whose product is missing from products? | Same decision as E1 #37 (e1q15): a LEFT JOIN keeps every row of the left table. |
| E7 #6 (e7q11) | Which approach brings data into Databricks without copying it, from a provider on another  | Same decision as E2 #15 (e2q10): OpenSharing gives read-only access to external data without copying it. |
| E7 #11 (e7q5) | A metric view is defined over orders joined to customers. A user groups by customer segmen | Same decision as E1 #29 (e1q4): a metric view stays correct at any grouping. |
| E7 #17 (e7q18) | An analyst wants to see which rows were added to main.crm.leads since version 30. Which qu | Same decision as E2 #37 (e2q27): EXCEPT between the current table and an older version lists added rows. |
| E7 #19 (e7q23) | A query profile shows high peak memory and bytes spilled on a join. What is a reasonable f | Same decision as E2 #33 (e2q12): bytes spilled to disk are fixed by a larger warehouse size. |
| E7 #20 (e7q15) | A query must return orders with the top 3 amounts per customer. Which approach fits? | Same technique as E2 #44 (e2q9): a window function filtered with QUALIFY keeps the top rows per key. |
| E7 #23 (e7q42) | Which object can hold files such as PDFs and images, governed by Unity Catalog? | No scenario; same decision as E3 #43 (e3q10): a Unity Catalog volume stores governed files. |
| E7 #26 (e7q14) | For each statement about SQL warehouses, select Yes if it is true. | Statements with no situation; each repeats an earlier fact: Photon on all types (E1 #7, e1q21), serverless starts in seconds (E1 #32, e1q12), serverless-only IWM (E3 #6, e3q12). |
| E7 #31 (e7q45) | A schema's owner leaves. Who can transfer ownership of tables in that schema? | Same scenario and answer as E1 #22 (e1q44): ownership of a table leaves with its owner, so transfer it. |
| E7 #40 (e7q35) | Which statement about Genie Agent permissions is true? | No scenario; same fact as E6 #40 (e6q36): Genie users need data access but no warehouse permission. |
| E7 #45 (e7q2) | Which statement about Unity Catalog and Delta Lake is correct? | No scenario; same fact as E2 #23 (e2q1): Unity Catalog governs, Delta Lake is the table format. |
| E8 #8 (e8q37) | Which Genie Agent component should hold a parameterized query for 'sales for <store> in <m | Same decision as E2 #5 (e2q35): a parameterized example SQL query is the verified, reusable logic for a recurring question. |
| E8 #11 (e8q40) | Which star schema property makes dashboard queries simple? | No scenario; same fact as E4 #45 (e4q40): denormalized star dimensions mean fewer joins. |
| E8 #16 (e8q44) | Which practice keeps PII safe in tags and comments? | No scenario; same practice as E3 #18 (e3q45): keep PII out of shared data and tags. B, C and D are practices common sense rejects. |
| E8 #20 (e8q4) | Which statement about an external table is true? | No scenario; same fact as E2 #11 (e2q4): dropping an external table leaves its files, while a managed table's files are deleted. |
| E8 #25 (e8q45) | For each statement about Unity Catalog, select Yes if it is true. | Statements with no situation; each repeats an earlier fact: dynamic views redact (E2 #13, e2q43), is_account_group_member is recommended (E4 #7, e4q42), MANAGE delegates grants (E3 #17, e3q43). |
| E8 #28 (e8q31) | Which visualization is built for one number such as 'Open tickets: 42'? | Same decision as E1 #6 (e1q28): a counter shows one KPI number. |
| E8 #31 (e8q7) | Which statement about external lineage is true? | No scenario; same fact as E2 #9 (e2q6): external lineage adds outside systems to the lineage graph. |
| E8 #32 (e8q3) | Which Lakebase feature lets an app read a Unity Catalog gold table at low latency? | Same decision as E1 #3 (e1q1): Lakebase synced tables serve Unity Catalog tables to apps. |
| E8 #33 (e8q26) | A dashboard's totals dropped after a teammate's DELETE. Which operation metrics help confi | Same scenario and answer as E1 #8 (e1q27): the history operation metrics show how many rows a DELETE removed. |
| E8 #34 (e8q16) | Which aggregate returns an estimated distinct count with a tunable error? | No scenario; same fact as E1 #15 (e1q17): approx_count_distinct gives an estimate with a tunable relativeSD. |
| E8 #39 (e8q39) | Primary and foreign keys are declared on the agent's tables. What does Genie do with them? | Same fact as E2 #38 (e2q37): primary and foreign keys and join relationships tell Genie how tables connect. |
| E8 #40 (e8q43) | Which statement about sharing an AI/BI dashboard with individual data permissions is true? | No scenario; same fact as E3 #7 (e3q32): individual data permissions apply each viewer's own access. |
| E8 #41 (e8q9) | A silver table has rows with negative ages. Which two approaches clean them? Each correct  | C (sort), D (SHOW GRANTS) and E (DESCRIBE HISTORY) do not change data. Same decisions as E3 #29 (e3q9) and E2 #19 (e2q8): UPDATE to NULL and DELETE to clean bad rows. |
| E8 #44 (e8q42) | Which address points to a volume named landing in schema raw of catalog ops? | No scenario; same fact as E1 #9 (e1q42): the catalog.schema.object namespace, here for a volume. |

## Off-outline questions (3)

Not tied to a skill in the official outline.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #36 (e3q1) | Developers of a booking app want a test copy of their Lakebase database to try a schema ch | Lakebase branching is a developer feature for application databases; no skill line for the analyst outline (platform fundamentals) covers it. |
| E6 #2 (e6q21) | A query uses the RDD API through a notebook. How does Photon handle it? | Asks how Photon handles the RDD API in a notebook; the outline says the exam tests SQL, not Python or Spark programming, and no skill line covers RDD behavior. |
| E6 #34 (e6q3) | Which statement about Lakebase compute is true? | Lakebase compute autoscaling is an operations detail of an application database; the analyst outline's platform fundamentals line does not cover it. |

## Trivial questions (23)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #9 (e1q42) | What is the full name of table orders in schema sales of catalog prod? | No scenario: asks for the catalog.schema.table order. Foundational fact; reversed orders are not serious options. |
| E3 #18 (e3q45) | Which practice best protects PII when analysts share curated data? | No scenario; A (grant all privileges), B (copy raw tables) and D (put PII in tags) are practices common sense rejects, and the key is the only protective option. |
| E3 #22 (e3q30) | How many pages can a single AI/BI dashboard have? | No scenario: the page limit of an AI/BI dashboard; a limit that drives no design decision, and 'Unlimited' and 'Exactly 1' are not serious options. |
| E4 #2 (e4q9) | A raw extract has exact duplicate rows. The silver table should keep one copy of each. Whi | Basic SQL (SELECT DISTINCT removes exact duplicates); A (UNION ALL doubles), C (sort) and D (count) are not serious options. |
| E4 #21 (e4q43) | Who holds every privilege on a Unity Catalog table and can grant them to others? | No scenario: who holds all privileges on a table; the answer follows from the word 'owner' and the distractors are not principals that anyone would choose. |
| E4 #24 (e4q13) | A new workspace already has a small warehouse nobody created. What is it? | Asks only for the name of the auto-created warehouse; A, B and D are not warehouses, so the stem's 'small warehouse' points at C. |
| E5 #33 (e5q6) | Which icon do analysts see next to a deprecated table in the workspace? | No scenario: which icon marks a deprecated table; a screen detail that drives no decision. |
| E5 #39 (e5q42) | Which object sits between a catalog and a table in Unity Catalog? | No scenario; same fact as E1 #9 (e1q42): the catalog.schema.object namespace, here which level sits between catalog and table. |
| E5 #45 (e5q17) | Which two expressions return summary statistics of the amount column in Databricks SQL? Ea | No scenario: which expressions are summary statistics; A, C and D are row-level functions (and coalesce or nullif with one argument are not meaningful), so avg and stddev stand out. |
| E6 #3 (e6q35) | How many benchmark questions can one Genie Agent hold? | No scenario: how many benchmark questions an agent holds; a limit that drives no decision at this level, and 'Unlimited' and 'Up to 10' are not serious options. |
| E6 #18 (e6q7) | How many tags can one Unity Catalog object have? | No scenario: the maximum tags per object; a limit that drives no decision. |
| E6 #19 (e6q22) | From a query's details in Query History, how do you reach the detailed operator graph? | Asks only where to click to open the profile; A (DESCRIBE HISTORY), B (PDF) and C (Catalog Explorer) fall without product knowledge. |
| E7 #30 (e7q21) | Which benefit of Photon matters most for large joins? | No scenario: the main Photon benefit for joins; B is the only option about performance, and A, C and D are unrelated. |
| E7 #34 (e7q8) | Product names in silver have leading and trailing spaces that break joins. Which function  | Basic SQL string cleaning (trim); B (count), C (upper) and D (coalesce) do not remove spaces. |
| E7 #37 (e7q43) | Which practice is recommended when granting access in Unity Catalog? | No scenario; A, B and D (column-level grants, ALL PRIVILEGES, shared admin accounts) are bad practices common sense rejects. |
| E8 #4 (e8q6) | In Catalog Explorer, a tag shows a wrench icon. What kind of tag is it? | No scenario: which tag type shows a wrench icon; a screen detail that drives no decision. |
| E8 #13 (e8q22) | From a performance insight, which button hands the problem to Genie Code for a rewrite? | No scenario: which button hands an insight to Genie Code; a screen detail that drives no decision. |
| E8 #16 (e8q44) | Which practice keeps PII safe in tags and comments? | No scenario; same practice as E3 #18 (e3q45): keep PII out of shared data and tags. B, C and D are practices common sense rejects. |
| E8 #24 (e8q35) | How many instructions can a Genie Agent hold, counting each example query and SQL function | No scenario: the instruction limit of a Genie Agent; a limit that drives no decision at this level. |
| E8 #26 (e8q10) | How many Excel files can be uploaded at once on the Create or modify a table page? | No scenario: how many Excel files the upload page accepts; a limit that drives no decision. |
| E8 #30 (e8q30) | Which legacy syntax do named parameter markers like :region replace in the SQL editor? | No scenario: which syntax named parameter markers replace; naming a legacy syntax drives no decision. |
| E8 #44 (e8q42) | Which address points to a volume named landing in schema raw of catalog ops? | No scenario; same fact as E1 #9 (e1q42): the catalog.schema.object namespace, here for a volume. |
| E8 #45 (e8q8) | A table stores country as 'br', 'BR' and 'Br'. Grouping splits them into three groups. Wha | Basic SQL (upper to normalize case); A (try_cast), C (count) and D (nullif) do not change case. |

## Low-context stems (107)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #7 (e1q21) | Why do most queries on a SQL warehouse run faster than the same SQL on a non-Photon cluste | No scenario: asks why Photon speeds up queries; acceptable recall because engine behaviour informs warehouse choice. |
| E1 #9 (e1q42) | What is the full name of table orders in schema sales of catalog prod? | No scenario: asks for the catalog.schema.table order. Foundational fact; reversed orders are not serious options. |
| E1 #12 (e1q25) | Which statement about predictive optimization is true? | No scenario: which statement about predictive optimization is true; acceptable recall because it decides which tables need manual maintenance. |
| E1 #17 (e1q41) | In a data vault, which table type stores the descriptive attributes of a customer and thei | No scenario: which data vault table holds descriptive attributes; acceptable recall because the outline asks candidates to describe modeling patterns. |
| E1 #36 (e1q31) | For each statement about dashboard filters, select Yes if it is true. | Statements about dashboard filters with no situation. |
| E1 #38 (e1q35) | Which compute can a Genie Agent use for its generated SQL? | No scenario: which compute a Genie Agent can use; acceptable recall because it decides the warehouse setup. |
| E2 #1 (e2q17) | For each statement about set operators in Databricks SQL, select Yes if it is true. | Statements about set operators with no situation. |
| E2 #14 (e2q20) | Which two statements correctly compare object types in Databricks SQL? Each correct answer | Compares object types with no situation. |
| E2 #18 (e2q45) | For each statement about Unity Catalog privileges, select Yes if it is true. | Statements 1 and 2 (SELECT on a schema inherits to later tables; USE CATALOG and USE SCHEMA are required) repeat E1 #10 (e1q43); statement 3 is new. |
| E2 #23 (e2q1) | Which statement best describes Delta Lake's role for an analyst using Databricks SQL? | No scenario: describes Delta Lake's role; acceptable recall because the outline asks candidates to describe the platform. |
| E2 #25 (e2q41) | In the medallion architecture, where do analysts usually find aggregated, business-ready t | No scenario: which medallion layer holds aggregated tables; acceptable recall because the outline asks candidates to describe modeling patterns. |
| E2 #26 (e2q39) | Which statement about queries generated by a Genie Agent is true? | No scenario: which statement about Genie-generated queries is true; acceptable recall because it sets expectations for what Genie can do. |
| E3 #5 (e3q35) | How many tables, views or metric views can one Genie Agent include? | No scenario: asks the number of tables a Genie Agent can include; acceptable recall because the limit shapes how an agent is scoped. |
| E3 #6 (e3q12) | Which feature is available on serverless SQL warehouses but not on pro warehouses? | No scenario: which feature only serverless warehouses have; acceptable recall because it informs the warehouse-type choice. |
| E3 #10 (e3q41) | According to Databricks, which models are common in the silver layer? | No scenario: which models are common in the silver layer; acceptable recall because the outline asks candidates to describe modeling patterns. |
| E3 #18 (e3q45) | Which practice best protects PII when analysts share curated data? | No scenario; A (grant all privileges), B (copy raw tables) and D (put PII in tags) are practices common sense rejects, and the key is the only protective option. |
| E3 #19 (e3q3) | Which platform component centrally governs access, auditing and lineage for tables, views, | No scenario: which component governs access, auditing and lineage; acceptable recall because describing Unity Catalog is an outline line. |
| E3 #22 (e3q30) | How many pages can a single AI/BI dashboard have? | No scenario: the page limit of an AI/BI dashboard; a limit that drives no design decision, and 'Unlimited' and 'Exactly 1' are not serious options. |
| E3 #24 (e3q40) | In a data vault, which table holds the unique business keys such as customer_number? | No scenario: which data vault table holds business keys; acceptable recall because the outline asks candidates to describe modeling patterns. |
| E3 #32 (e3q38) | How are benchmark answers rated when you run benchmarks on a Genie Agent? | No scenario: how benchmark answers are rated; acceptable recall because it explains how Genie accuracy is measured. |
| E3 #38 (e3q22) | Where is Photon enabled by default? | No scenario: where Photon is on by default; acceptable recall because it explains why SQL warehouses need no engine tuning. |
| E3 #39 (e3q5) | Which two items can be marked as certified with the system.certification_status tag? Each  | No scenario: which object types can be certified; the list drives no decision. |
| E3 #40 (e3q27) | After a MERGE into main.crm.accounts, an analyst checks DESCRIBE HISTORY. For each stateme | Statements about DESCRIBE HISTORY with no situation to decide. Statements 1 and 2 (user and operation metrics are recorded) repeat E1 #8 (e1q27). |
| E4 #4 (e4q41) | Declaring PRIMARY KEY and FOREIGN KEY constraints on gold tables mainly helps by: | No scenario: what PRIMARY KEY and FOREIGN KEY constraints are for in Unity Catalog; acceptable recall because it explains why modelers declare them. |
| E4 #7 (e4q42) | In a dynamic view, which function should check membership in an account-level group? | No scenario: which function checks account-group membership in a dynamic view; a side detail of function names. |
| E4 #10 (e4q31) | For each statement about AI/BI dashboard widgets, select Yes if it is true. | Statements about dashboard widgets with no situation. Statements 1 and 2 (text and image widgets exist) repeat the key of E1 #30 (e1q29). |
| E4 #19 (e4q14) | Which two items does Genie Code use to generate better SQL from a natural-language request | No scenario: what Genie Code uses for better SQL; B (PDF subscriptions), D (browser cache) and E (auto stop) are not serious options. |
| E4 #21 (e4q43) | Who holds every privilege on a Unity Catalog table and can grant them to others? | No scenario: who holds all privileges on a table; the answer follows from the word 'owner' and the distractors are not principals that anyone would choose. |
| E4 #25 (e4q38) | Which permission does an author need on a Genie Agent to generate its iframe embed code? | No scenario: which permission generates the Genie embed code; acceptable recall because permission levels decide who can share. |
| E4 #32 (e4q2) | Which component builds streaming tables and materialized views declaratively in batch or s | No scenario: which component builds streaming tables and materialized views; acceptable recall because the outline asks candidates to describe the platform. |
| E4 #34 (e4q39) | What appears on a Genie Agent's landing page to help users start? | No scenario: what appears on a Genie landing page; a side detail of the interface. |
| E4 #41 (e4q25) | How many clustering keys can a liquid clustered table have? | No scenario: the number of liquid clustering keys; acceptable recall because the limit bounds the choice of keys. |
| E4 #42 (e4q20) | Which shorthand reads version 15 of table main.hr.staff? | No scenario: which shorthand reads a table version; a syntax detail. |
| E4 #43 (e4q37) | For a Genie Agent, how do CAN VIEW and CAN RUN differ? | No scenario: how CAN VIEW and CAN RUN differ on a Genie Agent; acceptable recall because permission levels decide who can use or edit an agent. |
| E4 #45 (e4q40) | Why do BI tools usually prefer a star schema over a snowflake schema? | No scenario: why BI tools prefer a star schema; acceptable recall because the outline asks candidates to describe modeling patterns. |
| E5 #2 (e5q41) | Which layer do Databricks docs say analysts should generally avoid querying directly? | No scenario: which medallion layer analysts avoid; acceptable recall because the outline asks candidates to describe modeling patterns. |
| E5 #7 (e5q14) | On a pro warehouse, about how many concurrent queries does Databricks suggest per cluster  | No scenario: queries per cluster guidance for min and max clusters; acceptable recall because the rule of thumb sets the cluster range. |
| E5 #9 (e5q39) | What does the knowledge store of a Genie Agent change in Unity Catalog? | No scenario: what the knowledge store changes in Unity Catalog; acceptable recall because it sets expectations for what tuning a Genie Agent affects. |
| E5 #10 (e5q32) | Who can add other users as subscribers to a dashboard schedule? | No scenario: who can add subscribers to a schedule; acceptable recall because roles decide who manages schedules. |
| E5 #13 (e5q2) | Which statement about data a consumer gets from a Databricks Marketplace listing is true? | No scenario: what a Marketplace consumer gets; acceptable recall because the outline asks candidates to describe Marketplace. |
| E5 #16 (e5q36) | A Genie author hides a column with internal codes. What does this change? | No scenario: what hiding a Genie column changes; acceptable recall because it clarifies that hiding is not a security control. |
| E5 #26 (e5q22) | Which statement about the SQL editor UI cache is true? | No scenario: which statement about the SQL editor UI cache is true; acceptable recall because cache scope explains why results repeat or not. |
| E5 #33 (e5q6) | Which icon do analysts see next to a deprecated table in the workspace? | No scenario: which icon marks a deprecated table; a screen detail that drives no decision. |
| E5 #36 (e5q44) | Which statement about a row filter on a table is true? | No scenario: which statement about a row filter is true; acceptable recall because it defines how row filters are built. |
| E5 #39 (e5q42) | Which object sits between a catalog and a table in Unity Catalog? | No scenario; same fact as E1 #9 (e1q42): the catalog.schema.object namespace, here which level sits between catalog and table. |
| E5 #40 (e5q31) | Which two can be used directly as an AI/BI dashboard dataset? Each correct answer is a com | No scenario: what can be a dashboard dataset; B (Lakebase branch), D (query profile) and E (Slack channel) are not serious options. |
| E5 #45 (e5q17) | Which two expressions return summary statistics of the amount column in Databricks SQL? Ea | No scenario: which expressions are summary statistics; A, C and D are row-level functions (and coalesce or nullif with one argument are not meaningful), so avg and stddev stand out. |
| E6 #1 (e6q25) | Which command reclusters existing data after changing liquid clustering keys? | No scenario: which command reclusters existing data after a key change; acceptable recall because it completes the key-change procedure. |
| E6 #3 (e6q35) | How many benchmark questions can one Genie Agent hold? | No scenario: how many benchmark questions an agent holds; a limit that drives no decision at this level, and 'Unlimited' and 'Up to 10' are not serious options. |
| E6 #5 (e6q19) | Which statement about materialized views in Databricks SQL is true? | No scenario: which statement about materialized views is true; acceptable recall because the outline asks candidates to describe materialized views. |
| E6 #7 (e6q42) | Which privilege lets a user insert, update and delete rows in a table? | No scenario: which privilege allows inserting, updating and deleting rows; acceptable recall because privilege names decide grants. |
| E6 #15 (e6q34) | For each statement about Databricks SQL alerts, select Yes if it is true. | Statements about alerts with no situation. |
| E6 #17 (e6q23) | What happens to the local result cache of a SQL warehouse when the warehouse stops? | No scenario: what happens to the local result cache when a warehouse stops; acceptable recall because it explains cold-start slowness. |
| E6 #18 (e6q7) | How many tags can one Unity Catalog object have? | No scenario: the maximum tags per object; a limit that drives no decision. |
| E6 #20 (e6q12) | Where does serverless SQL warehouse compute run? | No scenario: where serverless warehouse compute runs; acceptable recall because it separates serverless from pro and classic. |
| E6 #22 (e6q1) | Which engine is built into every SQL warehouse to run queries with vectorized native code? | No scenario; same fact as E1 #7 (e1q21): Photon is the vectorized native engine of SQL warehouses. |
| E6 #24 (e6q9) | For each statement about cleaning data with SQL, select Yes if it is true. | Statements with no situation. Statements 1 and 2 (coalesce takes the first non-NULL; try_cast returns NULL) repeat E1 #42 (e1q8) and E1 #43 (e1q7). |
| E6 #25 (e6q4) | Which objects does Catalog Explorer show for a schema? | No scenario; A, B and D ('only ...') are too narrow to be serious, so C is the only inclusive option. |
| E6 #27 (e6q29) | Which limit applies to most chart types on an AI/BI dashboard canvas? | No scenario: the row limit for most charts; acceptable recall because it explains why large results look truncated. |
| E6 #34 (e6q3) | Which statement about Lakebase compute is true? | Lakebase compute autoscaling is an operations detail of an application database; the analyst outline's platform fundamentals line does not cover it. |
| E6 #39 (e6q31) | Where are a viewer's filter selections kept so a filtered dashboard can be bookmarked? | No scenario; A (PDF), C (Unity Catalog) and D (dataset SQL) are not places where a viewer's selections could live. |
| E6 #43 (e6q43) | Only a metastore admin can transfer ownership of a view to any principal. Why? | No scenario; B ('views have no owner'), C and D are not serious reasons, so the security rationale stands out. |
| E6 #44 (e6q17) | A FULL OUTER JOIN between budget and actuals on cost_center returns which rows? | No scenario: which rows a FULL OUTER JOIN returns; acceptable recall because the outline asks candidates to know join types. |
| E6 #45 (e6q40) | Which statement about the snowflake schema is true? | No scenario; same fact as E4 #45 (e4q40): a snowflake schema needs more joins than a star schema. |
| E7 #4 (e7q38) | When should an author update a benchmark's ground truth with Genie's generated SQL? | No scenario: when to update a benchmark's ground truth; acceptable recall because it guards the integrity of Genie accuracy tests. |
| E7 #7 (e7q27) | Which statement about automatic liquid clustering is true? | No scenario: which statement about automatic liquid clustering is true; acceptable recall because the prerequisite decides whether it can be used. |
| E7 #8 (e7q31) | A dashboard parameter :min_amount is numeric. Which two statements are true? Each correct  | No scenario; B (string only), C (ignored by the query) and E (notebooks only) are not serious options. |
| E7 #9 (e7q12) | Which warehouse type is described as entry-level performance and suits light interactive e | No scenario: which warehouse type is entry-level; acceptable recall because it informs the warehouse-type choice. |
| E7 #10 (e7q16) | What does EXCEPT ALL do differently from EXCEPT? | No scenario: how EXCEPT ALL differs from EXCEPT; acceptable recall because set-operator semantics decide results. |
| E7 #12 (e7q10) | Which statement about the Create or modify a table upload page is true? | No scenario: which statement about the upload page is true; a side detail of the screen. |
| E7 #13 (e7q6) | Which privilege does a user need, at minimum, on the parent catalog to view a table's line | No scenario: the privilege needed on the catalog to view lineage; a side detail of lineage access. |
| E7 #15 (e7q19) | Which refresh command reprocesses all source data for a streaming table? | No scenario: which command reprocesses all data of a streaming table; acceptable recall because it decides how to rebuild one. |
| E7 #21 (e7q37) | Business users can upload a local CSV in a Genie conversation. What can they do with it? | No scenario: what a user can do with a CSV uploaded in Genie; acceptable recall because it sets expectations for file upload. |
| E7 #23 (e7q42) | Which object can hold files such as PDFs and images, governed by Unity Catalog? | No scenario; same decision as E3 #43 (e3q10): a Unity Catalog volume stores governed files. |
| E7 #24 (e7q40) | In a star schema, where do measures such as quantity and amount live? | No scenario: where measures live in a star schema; acceptable recall because the outline asks candidates to describe modeling patterns. |
| E7 #25 (e7q4) | Which statement about certified tables in Unity Catalog is true? | No scenario: which statement about certified tables is true; the fact repeats earlier certification questions but frames a different decision. |
| E7 #26 (e7q14) | For each statement about SQL warehouses, select Yes if it is true. | Statements with no situation; each repeats an earlier fact: Photon on all types (E1 #7, e1q21), serverless starts in seconds (E1 #32, e1q12), serverless-only IWM (E3 #6, e3q12). |
| E7 #27 (e7q25) | Which two operations does predictive optimization run automatically? Each correct answer i | No scenario; B (DROP TABLE), C (GRANT) and E (RESTORE) are not maintenance operations anyone would pick. |
| E7 #30 (e7q21) | Which benefit of Photon matters most for large joins? | No scenario: the main Photon benefit for joins; B is the only option about performance, and A, C and D are unrelated. |
| E7 #35 (e7q20) | Which statement correctly contrasts a dynamic view with a materialized view? | No scenario: contrasts a dynamic view with a materialized view. |
| E7 #37 (e7q43) | Which practice is recommended when granting access in Unity Catalog? | No scenario; A, B and D (column-level grants, ALL PRIVILEGES, shared admin accounts) are bad practices common sense rejects. |
| E7 #40 (e7q35) | Which statement about Genie Agent permissions is true? | No scenario; same fact as E6 #40 (e6q36): Genie users need data access but no warehouse permission. |
| E7 #43 (e7q41) | How does a data vault silver layer usually feed the gold layer? | No scenario: how a data vault silver layer feeds gold; a side detail of one modeling pattern. |
| E7 #45 (e7q2) | Which statement about Unity Catalog and Delta Lake is correct? | No scenario; same fact as E2 #23 (e2q1): Unity Catalog governs, Delta Lake is the table format. |
| E8 #2 (e8q24) | How long does the serverless remote result cache keep an entry if the table doesn't change | No scenario: how long the remote result cache keeps an entry; acceptable recall because retention explains when repeats are fast. |
| E8 #3 (e8q18) | Which statement about RESTORE TABLE is true? | No scenario: which statement about RESTORE TABLE is true; acceptable recall because the file prerequisite decides whether a rollback is possible. |
| E8 #4 (e8q6) | In Catalog Explorer, a tag shows a wrench icon. What kind of tag is it? | No scenario: which tag type shows a wrench icon; a screen detail that drives no decision. |
| E8 #6 (e8q33) | Which two can be dashboard subscribers? Each correct answer is a complete solution. | No scenario; A (SQL function), C (Lakebase table) and E (volume) are not recipients of a schedule. |
| E8 #9 (e8q20) | Which privileges can refresh a materialized view if you're not its owner? | No scenario: which privileges let a non-owner refresh a materialized view; acceptable recall because it decides what to grant. |
| E8 #11 (e8q40) | Which star schema property makes dashboard queries simple? | No scenario; same fact as E4 #45 (e4q40): denormalized star dimensions mean fewer joins. |
| E8 #12 (e8q17) | For each statement about joins in Databricks SQL, select Yes if it is true. | Statements about joins with no situation. |
| E8 #13 (e8q22) | From a performance insight, which button hands the problem to Genie Code for a rewrite? | No scenario: which button hands an insight to Genie Code; a screen detail that drives no decision. |
| E8 #15 (e8q38) | Who can permanently delete any conversation in a Genie Agent? | No scenario: who can delete any conversation in an agent; acceptable recall because roles decide who can manage Genie. |
| E8 #16 (e8q44) | Which practice keeps PII safe in tags and comments? | No scenario; same practice as E3 #18 (e3q45): keep PII out of shared data and tags. B, C and D are practices common sense rejects. |
| E8 #18 (e8q41) | Where does data modeling usually begin in the medallion architecture? | No scenario: where modeling begins in the medallion architecture; acceptable recall because the outline asks candidates to describe modeling patterns. |
| E8 #20 (e8q4) | Which statement about an external table is true? | No scenario; same fact as E2 #11 (e2q4): dropping an external table leaves its files, while a managed table's files are deleted. |
| E8 #21 (e8q5) | Which syntax creates a metric view from YAML? | No scenario: the syntax for creating a metric view from YAML; a syntax detail. |
| E8 #24 (e8q35) | How many instructions can a Genie Agent hold, counting each example query and SQL function | No scenario: the instruction limit of a Genie Agent; a limit that drives no decision at this level. |
| E8 #25 (e8q45) | For each statement about Unity Catalog, select Yes if it is true. | Statements with no situation; each repeats an earlier fact: dynamic views redact (E2 #13, e2q43), is_account_group_member is recommended (E4 #7, e4q42), MANAGE delegates grants (E3 #17, e3q43). |
| E8 #26 (e8q10) | How many Excel files can be uploaded at once on the Create or modify a table page? | No scenario: how many Excel files the upload page accepts; a limit that drives no decision. |
| E8 #30 (e8q30) | Which legacy syntax do named parameter markers like :region replace in the SQL editor? | No scenario: which syntax named parameter markers replace; naming a legacy syntax drives no decision. |
| E8 #31 (e8q7) | Which statement about external lineage is true? | No scenario; same fact as E2 #9 (e2q6): external lineage adds outside systems to the lineage graph. |
| E8 #34 (e8q16) | Which aggregate returns an estimated distinct count with a tunable error? | No scenario; same fact as E1 #15 (e1q17): approx_count_distinct gives an estimate with a tunable relativeSD. |
| E8 #35 (e8q21) | Which kind of work does Photon NOT accelerate? | No scenario: which work Photon does not accelerate; acceptable recall because it explains where Photon gives no gain. |
| E8 #37 (e8q25) | Which statement about predictive optimization billing is true? | No scenario: how predictive optimization is billed; acceptable recall because it explains where its cost appears. |
| E8 #40 (e8q43) | Which statement about sharing an AI/BI dashboard with individual data permissions is true? | No scenario; same fact as E3 #7 (e3q32): individual data permissions apply each viewer's own access. |
| E8 #44 (e8q42) | Which address points to a volume named landing in schema raw of catalog ops? | No scenario; same fact as E1 #9 (e1q42): the catalog.schema.object namespace, here for a volume. |

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (36)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #25 (e1q2) | Which component lets business users ask questions such as 'What were sales by region last  | B, C and D (time travel, job scheduling, file ingestion) are other product areas that fall without Genie knowledge, and the stem describes the answer ('ask questions in plain language'). |
| E1 #30 (e1q29) | A dashboard should show a page for sales and a page for returns, plus a text box explainin | C is a throwaway ('images only through an external BI tool') and D is the longest option and repeats the stem's 'pages', 'text' and 'image'. |
| E2 #19 (e2q8) | A silver table has test orders with order_id starting with 'TEST'. They must be removed pe | A (set order_id NULL), B (a SELECT) and C (truncate everything) fall to common sense once the stem says 'removed permanently from the table'. |
| E2 #22 (e2q28) | A dashboard should show how many leads drop off between visit, sign-up, trial and purchase | A (heatmap), B (line) and D (scatter) are generic chart types that fall to chart knowledge once the stem says drop-off between ordered stages; the stem also defines a funnel. |
| E3 #8 (e3q28) | A dashboard should show daily active users over the past 90 days. Which visualization is c | A (pie), B (funnel) and C (counter) fall to general chart knowledge once the stem asks for a daily trend over 90 days. |
| E3 #18 (e3q45) | Which practice best protects PII when analysts share curated data? | No scenario; A (grant all privileges), B (copy raw tables) and D (put PII in tags) are practices common sense rejects, and the key is the only protective option. |
| E4 #1 (e4q28) | Which chart best shows how delivery times are distributed across ranges such as 0-1, 1-2 a | B (line), C (counter) and D (pie) fall to general chart knowledge once the stem asks for a distribution across ranges. |
| E4 #2 (e4q9) | A raw extract has exact duplicate rows. The silver table should keep one copy of each. Whi | Basic SQL (SELECT DISTINCT removes exact duplicates); A (UNION ALL doubles), C (sort) and D (count) are not serious options. |
| E4 #19 (e4q14) | Which two items does Genie Code use to generate better SQL from a natural-language request | No scenario: what Genie Code uses for better SQL; B (PDF subscriptions), D (browser cache) and E (auto stop) are not serious options. |
| E4 #24 (e4q13) | A new workspace already has a small warehouse nobody created. What is it? | Asks only for the name of the auto-created warehouse; A, B and D are not warehouses, so the stem's 'small warehouse' points at C. |
| E5 #6 (e5q29) | Viewers want one page-level filter to affect only the charts on page 2. What scope should  | The stem asks for a 'page-level filter' and key A is 'Page-level'; the other scopes are described in the stem as not matching. |
| E5 #24 (e5q13) | A notebook cell fails with a confusing environment error. Which Genie Code feature analyse | The stem says 'analyses complex errors' and key D's why line repeats it; C (Notify on OK) and A (Query History) are other product areas. |
| E5 #32 (e5q30) | A parameter must list only a fixed set of five regions, with no query. What can the author | A (Genie instruction) and C (Lakeflow job) are not parameter features, and the key echoes the stem's 'fixed set' as 'static value list'. |
| E5 #40 (e5q31) | Which two can be used directly as an AI/BI dashboard dataset? Each correct answer is a com | No scenario: what can be a dashboard dataset; B (Lakebase branch), D (query profile) and E (Slack channel) are not serious options. |
| E5 #45 (e5q17) | Which two expressions return summary statistics of the amount column in Databricks SQL? Ea | No scenario: which expressions are summary statistics; A, C and D are row-level functions (and coalesce or nullif with one argument are not meaningful), so avg and stddev stand out. |
| E6 #19 (e6q22) | From a query's details in Query History, how do you reach the detailed operator graph? | Asks only where to click to open the profile; A (DESCRIBE HISTORY), B (PDF) and C (Catalog Explorer) fall without product knowledge. |
| E6 #25 (e6q4) | Which objects does Catalog Explorer show for a schema? | No scenario; A, B and D ('only ...') are too narrow to be serious, so C is the only inclusive option. |
| E6 #31 (e6q28) | Which chart shows the share of tickets by priority when there are only four priorities? | A (scatter), C (histogram) and D (line) fall to general chart knowledge once the stem asks for a share of four categories. |
| E6 #32 (e6q24) | A performance insight COVERAGE_FILTER_KEYS_CLUSTERING appears. What does it suggest? | Key A repeats the insight name's 'clustering keys' and the other options (remove all filters, UNION ALL, disable Photon) are not serious. |
| E6 #39 (e6q31) | Where are a viewer's filter selections kept so a filtered dashboard can be bookmarked? | No scenario; A (PDF), C (Unity Catalog) and D (dataset SQL) are not places where a viewer's selections could live. |
| E6 #43 (e6q43) | Only a metastore admin can transfer ownership of a view to any principal. Why? | No scenario; B ('views have no owner'), C and D are not serious reasons, so the security rationale stands out. |
| E7 #8 (e7q31) | A dashboard parameter :min_amount is numeric. Which two statements are true? Each correct  | No scenario; B (string only), C (ignored by the query) and E (notebooks only) are not serious options. |
| E7 #14 (e7q7) | A team wants analysts to land on curated assets grouped by business area, such as Finance  | The key repeats the stem's 'business area' as 'Domains', and A, B and C (clustering keys, Query History filters, dashboard pages) are other product areas. |
| E7 #22 (e7q28) | Which chart shows how customers flow from acquisition channel to first product bought? | The stem says 'flow' and the key is the flow chart; A (histogram), C (box) and D (counter) are generic chart types that do not show flows. |
| E7 #27 (e7q25) | Which two operations does predictive optimization run automatically? Each correct answer i | No scenario; B (DROP TABLE), C (GRANT) and E (RESTORE) are not maintenance operations anyone would pick. |
| E7 #30 (e7q21) | Which benefit of Photon matters most for large joins? | No scenario: the main Photon benefit for joins; B is the only option about performance, and A, C and D are unrelated. |
| E7 #34 (e7q8) | Product names in silver have leading and trailing spaces that break joins. Which function  | Basic SQL string cleaning (trim); B (count), C (upper) and D (coalesce) do not remove spaces. |
| E7 #37 (e7q43) | Which practice is recommended when granting access in Unity Catalog? | No scenario; A, B and D (column-level grants, ALL PRIVILEGES, shared admin accounts) are bad practices common sense rejects. |
| E7 #38 (e7q1) | A logistics team needs a 30-day demand forecast per warehouse from a daily sales table, in | Key D matches the stem's 'forecast' word; A, B and C are text functions that cannot forecast a series. |
| E8 #1 (e8q32) | A viewer wants all pages of a dashboard as one file for a meeting. What can they do? | A (copy the SQL), C (clone the warehouse) and D (export the agent) are not ways to get a document of a dashboard. |
| E8 #6 (e8q33) | Which two can be dashboard subscribers? Each correct answer is a complete solution. | No scenario; A (SQL function), C (Lakebase table) and E (volume) are not recipients of a schedule. |
| E8 #16 (e8q44) | Which practice keeps PII safe in tags and comments? | No scenario; same practice as E3 #18 (e3q45): keep PII out of shared data and tags. B, C and D are practices common sense rejects. |
| E8 #36 (e8q14) | A Power BI report connects to Databricks over ODBC. What runs its SQL? | A (schedule), B (Genie Agent) and C (Lakebase branch) do not run BI-tool SQL, so D is the only compute option. |
| E8 #38 (e8q28) | Which chart compares the spread and outliers of order values across regions? | A (pie), C (funnel) and D (counter) fall to general chart knowledge once the stem asks for spread and outliers. |
| E8 #41 (e8q9) | A silver table has rows with negative ages. Which two approaches clean them? Each correct  | C (sort), D (SHOW GRANTS) and E (DESCRIBE HISTORY) do not change data. Same decisions as E3 #29 (e3q9) and E2 #19 (e2q8): UPDATE to NULL and DELETE to clean bad rows. |
| E8 #45 (e8q8) | A table stores country as 'br', 'BR' and 'Br'. Grouping splits them into three groups. Wha | Basic SQL (upper to normalize case); A (try_cast), C (count) and D (nullif) do not change case. |

## Other notes (4)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #10 (e2q44) | An analyst needs to see that tables exist in a catalog and read their metadata, but not qu | tagging: source cited is the data-lineage page, but the question is about the BROWSE privilege. |
| E2 #12 (e2q26) | A report joins orders to returns with LEFT JOIN, then adds WHERE r.reason = 'damaged'. Ord | tagging: domain is 4 (joins), not 5. |
| E3 #23 (e3q8) | A query WHERE region = NULL returns no rows even though many regions are missing. What is  | tagging: the cited source is the coalesce page, but the question is about IS NULL versus = NULL. |
| E5 #38 (e5q15) | A table lists employees and their manager_id. You need every combination of shift and stor | rationale: the stem's first sentence (employees and manager_id) is unrelated to the shift and store grid it asks about. |

## Near-duplicate check (21 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E2Q10 (e2q44) ~ E6Q7 (e6q42) | 0.00 | 1.00 |
| E1Q6 (e1q28) ~ E4Q1 (e4q28) | 0.00 | 0.60 |
| E1Q6 (e1q28) ~ E7Q22 (e7q28) | 0.00 | 0.60 |
| E1Q17 (e1q41) ~ E3Q24 (e3q40) | 0.17 | 0.60 |
| E1Q17 (e1q41) ~ E5Q25 (e5q40) | 0.07 | 0.60 |
| E1Q32 (e1q12) ~ E5Q17 (e5q12) | 0.00 | 0.60 |
| E1Q32 (e1q12) ~ E7Q9 (e7q12) | 0.00 | 0.60 |
| E1Q35 (e1q40) ~ E2Q21 (e2q40) | 0.05 | 0.60 |
| E2Q10 (e2q44) ~ E6Q41 (e6q37) | 0.00 | 0.60 |
| E2Q25 (e2q41) ~ E5Q2 (e5q41) | 0.00 | 0.60 |
| E2Q31 (e2q36) ~ E4Q25 (e4q38) | 0.00 | 0.60 |
| E3Q5 (e3q35) ~ E6Q18 (e6q7) | 0.00 | 0.60 |
| E3Q8 (e3q28) ~ E4Q1 (e4q28) | 0.00 | 0.60 |
| E3Q8 (e3q28) ~ E8Q38 (e8q28) | 0.00 | 0.60 |
| E3Q24 (e3q40) ~ E5Q25 (e5q40) | 0.07 | 0.60 |
| E4Q1 (e4q28) ~ E6Q31 (e6q28) | 0.00 | 0.60 |
| E4Q25 (e4q38) ~ E4Q36 (e4q44) | 0.00 | 0.60 |
| E5Q3 (e5q43) ~ E8Q19 (e8q12) | 0.00 | 0.60 |
| E5Q17 (e5q12) ~ E7Q9 (e7q12) | 0.04 | 0.60 |
| E6Q3 (e6q35) ~ E6Q18 (e6q7) | 0.00 | 0.60 |
| E6Q7 (e6q42) ~ E6Q41 (e6q37) | 0.00 | 0.60 |
