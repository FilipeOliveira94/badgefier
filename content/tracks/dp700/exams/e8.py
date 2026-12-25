from common import Q

# Every question cites the specific public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"

TITLE = "Practice Exam 8"
CASE_NAME = "Alpine Ski House"
CASE = """
**Overview.** Alpine Ski House sells lift passes and rentals online. Its Fabric workspace ASH-Data runs on an F64 capacity and follows a medallion design with Bronze, Silver and Gold lakehouses.

**Existing environment.**
- The web shop's own application emits clickstream events as JSON over HTTPS. It cannot use Event Hubs SDKs other than through a connection string it is given.
- Orders are stored in an Azure Cosmos DB for NoSQL account.
- A nightly pipeline runs three notebooks, Bronze → Silver → Gold. About once a week a notebook fails with a transient network error and succeeds when rerun by hand.
- Power BI reports read the Gold tables in Direct Lake mode.

**Requirements.**
- Clickstream events must be available for analysis within seconds.
- Marketing needs a live count of distinct sessions per minute.
- Orders must be available in OneLake in near real time with no pipeline to maintain.
- Data scientists must be able to read Gold tables with Spark but must not change any item in ASH-Data.
- Transient notebook failures must be recovered automatically.
- Gold tables must be laid out for the fastest Direct Lake reads.
"""

ESCUSTOM = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/add-source-custom-app"
DCOUNT = "https://learn.microsoft.com/en-us/kusto/query/dcount-aggregation-function?view=microsoft-fabric"
COSMOS = "https://learn.microsoft.com/en-us/fabric/mirroring/azure-cosmos-db"
SHARE = "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sharing"
ACTS = "https://learn.microsoft.com/en-us/fabric/data-factory/activity-overview"
VORDER = "https://learn.microsoft.com/en-us/fabric/data-engineering/delta-optimization-and-v-order"
STARTER = "https://learn.microsoft.com/en-us/fabric/data-engineering/spark-compute"
ENV = "https://learn.microsoft.com/en-us/fabric/data-engineering/create-and-use-environment"
MPE = "https://learn.microsoft.com/en-us/fabric/security/security-managed-private-endpoints-overview"
SJD = "https://learn.microsoft.com/en-us/fabric/data-engineering/spark-job-definition"
DPAPI = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/pipeline-automation-fabric"
DPASSIGN = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/assign-pipeline"
GITFLOW = "https://learn.microsoft.com/en-us/fabric/cicd/manage-deployment"
VARLIB = "https://learn.microsoft.com/en-us/fabric/cicd/variable-library/variable-library-overview"
AUDIT = "https://learn.microsoft.com/en-us/fabric/admin/track-user-activities"
OLSEC = "https://learn.microsoft.com/en-us/fabric/onelake/onelake-security"
ROLES = "https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces"
DDM = "https://learn.microsoft.com/en-us/fabric/data-warehouse/dynamic-data-masking"
SWITCH = "https://learn.microsoft.com/en-us/fabric/data-factory/switch-activity"
SCRIPT = "https://learn.microsoft.com/en-us/fabric/data-factory/script-activity"
GETMETA = "https://learn.microsoft.com/en-us/fabric/data-factory/get-metadata-activity"
STAR = "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema"
DELTAB = "https://docs.delta.io/latest/delta-batch.html"
DFG2 = "https://learn.microsoft.com/en-us/fabric/data-factory/dataflows-gen2-overview"
SHORTCUT = "https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts"
REST = "https://learn.microsoft.com/en-us/fabric/data-factory/connector-rest-copy-activity"
DYN = "https://learn.microsoft.com/en-us/kusto/query/scalar-data-types/dynamic?view=microsoft-fabric"
TODATE = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.to_date.html"
OVER = "https://learn.microsoft.com/en-us/sql/t-sql/queries/select-over-clause-transact-sql"
MERGE = "https://docs.delta.io/latest/delta-update.html"
SS = "https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html"
MAPPING = "https://learn.microsoft.com/en-us/kusto/management/mappings?view=microsoft-fabric"
ESPROC = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/process-events-using-event-processor-editor"
WSMON = "https://learn.microsoft.com/en-us/fabric/fundamentals/workspace-monitoring-overview"
PIPERUN = "https://learn.microsoft.com/en-us/fabric/data-factory/monitor-pipeline-runs"
SPARKMON = "https://learn.microsoft.com/en-us/fabric/data-engineering/spark-detail-monitoring"
CAPNOTE = "https://learn.microsoft.com/en-us/fabric/admin/service-admin-premium-capacity-notifications"
SHOWQ = "https://learn.microsoft.com/en-us/kusto/management/show-queries-command?view=microsoft-fabric"
CONN = "https://learn.microsoft.com/en-us/fabric/data-factory/data-source-management"
NBACT = "https://learn.microsoft.com/en-us/fabric/data-factory/notebook-activity"
TUNE = "https://spark.apache.org/docs/latest/sql-performance-tuning.html"
LIMITS = "https://learn.microsoft.com/en-us/kusto/concepts/query-limits?view=microsoft-fabric"
VACUUM = "https://docs.delta.io/latest/delta-utility.html"
PART = "https://docs.delta.io/latest/best-practices.html"
KQLBP = "https://learn.microsoft.com/en-us/kusto/query/best-practices?view=microsoft-fabric"
TYPES = "https://learn.microsoft.com/en-us/fabric/data-warehouse/data-types"
NEE = "https://learn.microsoft.com/en-us/fabric/data-engineering/native-execution-engine-overview"
OLCLS = "https://learn.microsoft.com/en-us/fabric/onelake/security/table-column-row-security"
NBRUN = "https://learn.microsoft.com/en-us/fabric/data-engineering/notebookutils/notebookutils-notebook-run"
RPROF = "https://learn.microsoft.com/en-us/fabric/data-engineering/configure-resource-profile-configurations"
AIRFLOW = "https://learn.microsoft.com/en-us/fabric/data-factory/apache-airflow-jobs-workspace-settings"
SQLPROJ = "https://learn.microsoft.com/en-us/sql/tools/sql-database-projects/sql-database-projects"
HCPIPE = "https://learn.microsoft.com/en-us/fabric/data-engineering/configure-high-concurrency-session-notebooks-in-pipelines"
DFPARAM = "https://learn.microsoft.com/en-us/fabric/data-factory/dataflow-parameters"
TXN = "https://learn.microsoft.com/en-us/fabric/data-warehouse/transactions"
PARSE = "https://learn.microsoft.com/en-us/kusto/query/parse-operator?view=microsoft-fabric"
COALESCE = "https://learn.microsoft.com/en-us/sql/t-sql/language-elements/coalesce-transact-sql"
PIVOT = "https://spark.apache.org/docs/latest/sql-ref-syntax-qry-select-pivot.html"
SSDEDUP = "https://spark.apache.org/docs/latest/streaming/apis-on-dataframes-and-datasets.html"
ESMON = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/monitor"
MVMON = "https://learn.microsoft.com/en-us/kusto/management/materialized-views/materialized-views-monitoring?view=microsoft-fabric"
RUNSERIES = "https://learn.microsoft.com/en-us/fabric/data-engineering/apache-spark-monitor-run-series"
ADLSSC = "https://learn.microsoft.com/en-us/fabric/onelake/create-adls-shortcut"
UPDPOL = "https://learn.microsoft.com/en-us/kusto/management/update-policy?view=microsoft-fabric"
SHUFFLE = "https://learn.microsoft.com/en-us/kusto/query/shuffle-query?view=microsoft-fabric"
CLUSTER = "https://learn.microsoft.com/en-us/fabric/data-warehouse/data-clustering"
PANDASUDF = "https://spark.apache.org/docs/latest/api/python/tutorial/sql/arrow_pandas.html"

QS = [
# ---------------- case study
Q('stream', 's', "How should you ingest the clickstream events?",
  ["An eventstream with a custom endpoint source", "A Copy job that polls the web server logs hourly", "A OneLake shortcut to the web server's log disk", "A Dataflow Gen2 that calls the app's API every hour"],
  "A", "A custom endpoint source gives the app an Event Hubs-compatible connection string, and events arrive in seconds.", case=True, source=ESCUSTOM,
  why=["Apps send directly; seconds of latency.", "Hourly polling misses the latency requirement.", "Shortcuts don't point at a web server's disk.", "Hourly refresh is batch."]),
Q('xf', 's', "Which KQL query gives marketing the distinct sessions per minute?",
  ["Clicks | summarize dcount(SessionId) by bin(Timestamp, 1m)", "Clicks | summarize count() by SessionId, bin(Timestamp, 1m)", "Clicks | summarize dcount(bin(Timestamp, 1m)) by SessionId", "Clicks | summarize dcount(SessionId) by Timestamp"],
  "A", "dcount gives distinct session counts; bin groups them into 1-minute buckets. What you count goes inside the aggregation, and what you want a row for goes after by.", case=True, source=DCOUNT,
  why=["Distinct sessions per minute.", "Gives a row for each session and minute with its clicks, not the number of sessions.", "The two are swapped: it counts the active minutes of each session.", "Groups by exact timestamp, not per minute."]),
Q('batch', 's', "How should you bring the orders into OneLake?",
  ["Mirror the Azure Cosmos DB account", "Copy the container nightly with a pipeline", "Create a shortcut to the Cosmos DB account", "Stream the change feed with a custom notebook"],
  "A", "Mirroring Azure Cosmos DB replicates it into OneLake in near real time without pipelines.", case=True, source=COSMOS,
  why=["Managed, continuous, no pipeline.", "Nightly isn't near real time, and it's a pipeline.", "Shortcuts don't target Cosmos DB.", "A custom notebook is code to maintain."]),
Q('sec', 's', "The Gold Customers table has an Email column that the data scientists must not read, even from Spark. Every other Gold table must stay readable to them. How should you give the data scientists access?",
  ["Item Read plus a OneLake security role whose Customers rule omits Email", "Read all Apache Spark on Gold plus a dynamic data mask on Customers.Email", "The Contributor role plus a OneLake security role that omits Customers.Email", "Read all Apache Spark on Gold plus GRANT SELECT on the other Customers columns"],
  "A", "OneLake security roles grant data to users who have only Read on the item, and a role's column rule is enforced by every Fabric engine: Spark returns only the allowed columns. Read all Apache Spark gives the whole lakehouse through the DefaultReader role, and masking or SQL GRANTs protect only the SQL analytics endpoint. Contributors can change items and aren't limited by OneLake security roles.", case=True, source=OLCLS, rev=2,
  why=["Read grants no data by itself; the role grants the tables, and its column rule hides Email in Spark too.", "Masking applies to SQL results only; Spark reads the files unmasked.", "Contributors can change items and aren't restricted by OneLake security roles.", "SQL GRANTs apply to the SQL endpoint only; Read all still exposes Email to Spark."]),
Q('orch', 's', "The team plans to replace the nightly pipeline with one orchestrator notebook that calls notebookutils.notebook.runMultiple with a DAG of the Bronze, Silver and Gold notebooks. How should the DAG meet the transient failure requirement?",
  ["Set retry and retryIntervalInSeconds on each activity", "Raise timeoutPerCellInSeconds on each of the three activities", "Set concurrency to 1 so the notebooks run one at a time", "Set dependencies so that each notebook waits for the one before it"],
  "A", "Each activity in a runMultiple DAG can set retry (number of attempts) and retryIntervalInSeconds, which rerun a notebook that failed for a transient reason such as a network timeout. Timeouts only limit how long a run may take, and dependencies and concurrency only decide when each notebook starts.", case=True, source=NBRUN, rev=2,
  why=["A failed notebook reruns after a wait, so transient errors clear on their own.", "Longer cell timeouts don't rerun a notebook that failed.", "Order comes from dependencies; concurrency doesn't retry anything.", "The next notebook doesn't run after a failure, but the failed one isn't run again."]),
Q('opt', 's', "The notebook that writes the Gold tables runs in a workspace created this year with the default Spark resource profile. Which setting should the notebook's session use?",
  ["spark.fabric.resourceProfile = readHeavyForPBI", "spark.fabric.resourceProfile = writeHeavy", "spark.fabric.resourceProfile = readHeavyForSpark", "spark.sql.parquet.vorder.default = false"],
  "A", "New workspaces default to the writeHeavy profile, which leaves V-Order off. readHeavyForPBI turns on V-Order and optimize write, so the Gold Delta tables are laid out for Direct Lake reads. readHeavyForSpark enables optimize write but not V-Order.", case=True, source=RPROF, rev=2,
  why=["V-Order and optimize write on, tuned for Power BI reads.", "The default for new workspaces: V-Order off, tuned for ingestion.", "Optimize write without V-Order; tuned for Spark readers, not Direct Lake.", "Turns V-Order off, the opposite of what Direct Lake needs."]),

# ---------------- domain 1
Q('ws', 's', "During development, an Apache Airflow job ran on the workspace's default Airflow runtime, which shuts down after 20 minutes without activity. In production its DAGs run on schedules around the clock and must not wait for the runtime to resume. What should you configure?",
  ["A custom Airflow pool in the workspace settings", "The starter pool with the Large compute node size", "A custom Spark pool with autoscale enabled", "More extra nodes on the starter pool"],
  "A", "Apache Airflow runtime settings offer the starter pool, which is deprovisioned after 20 minutes of inactivity and suits development, and custom pools, which stay on until you pause them and suit production. Node size, extra nodes and autoscale are custom pool settings.", source=AIRFLOW, rev=2,
  why=["Custom pools stay on until paused, so scheduled DAGs don't wait for a resume.", "The starter pool already uses Large nodes and still shuts down when idle.", "Spark pools run notebooks and jobs, not the Airflow runtime.", "The starter pool has a fixed size; extra nodes are a custom pool setting."]),
Q('ws', 's', "You added a library to an environment and saved it. Notebooks attached to the environment can't import the library, not even in new sessions. What did you most likely forget?",
  ["To publish the environment", "To upload it to the resources folder", "To make it the workspace default", "To commit the environment to Git"],
  "A", "Environment changes take effect after you publish them. Saving only keeps them as a draft, and new sessions still get the last published version.", source=ENV,
  why=["Unpublished changes aren't used.", "That folder holds small files for notebooks; nothing in it gets installed.", "The default is for notebooks with no environment of their own; these are attached to it.", "Git keeps a version of the environment; sessions don't read from it."]),
Q('ws', 's', "Spark notebooks must read an Azure SQL Database that only allows private network access. What should you create?",
  ["A managed private endpoint in the workspace", "A OneLake shortcut to the database", "A public IP allow rule for all Fabric regions", "A starter pool in the database's region"],
  "A", "Managed private endpoints let Fabric Spark reach sources behind firewalls through private links.", source=MPE,
  why=["Private connectivity for Spark.", "Shortcuts don't target SQL databases.", "Opening public access breaks the requirement.", "Pool location doesn't create private connectivity."]),
Q('ws', 's', "A Python script with a main entry point must run on a schedule as a batch Spark job, not as a notebook. Which item should you create?",
  ["A Spark job definition", "A Dataflow Gen2 with a schedule", "An environment with the script attached", "A KQL queryset with a schedule"],
  "A", "Spark job definitions run main files (.py, .jar) as batch Spark applications.", source=SJD,
  why=["Batch Spark from a main file.", "Dataflows run Power Query.", "Environments configure, they don't run.", "KQL querysets run KQL."]),
Q('alm', 's', "Your release process in Azure DevOps must trigger a Fabric deployment from Test to Prod automatically. What should you use?",
  ["The Fabric deployment pipelines REST APIs", "Git integration Update on the Prod workspace", "A Fabric pipeline with a Copy activity", "A Dataflow Gen2 refresh"],
  "A", "Deployment pipelines can be automated through REST APIs from tools such as Azure DevOps.", source=DPAPI,
  why=["API-driven deployments.", "Update syncs Git to a workspace; it isn't a stage deployment.", "Copy moves data, not items.", "Refreshing a dataflow doesn't deploy."]),
Q('alm', 's', "You try to assign a workspace to the Prod stage of a new deployment pipeline, but it isn't allowed. What is the most likely reason?",
  ["It belongs to another deployment pipeline", "The workspace contains notebooks and lakehouses", "The workspace is connected to a Git branch", "The workspace has more than 100 items"],
  "A", "A workspace can be assigned to only one deployment pipeline.", source=DPASSIGN,
  why=["One workspace, one pipeline.", "Notebooks are supported items.", "Git-connected workspaces can be in pipelines.", "Item count isn't the limit here."]),
Q('alm', 'order', "A team uses Git for development and a deployment pipeline for release. Put the steps of shipping a change in order.",
  ["Branch out to a feature workspace", "Make the change and commit it to the feature branch", "Open a pull request and merge it into main", "Update the Dev workspace from main", "Deploy from Dev to Test with the deployment pipeline"],
  None, "Develop in isolation, merge through a PR, sync Dev from main, then promote with the pipeline.", source=GITFLOW),
Q('alm', 'yn', "A team keeps the schema of its Fabric SQL database in an SDK-style SQL database project in VS Code. An Azure DevOps pipeline builds the project and publishes the .dacpac after every merge. For each statement, select Yes if it is true.",
  ["The build fails when a view references a column that no table in the project defines.", "Publishing the .dacpac to the existing database applies only the differences, such as an ALTER TABLE for a new column.", "To change a column's data type, you add a new ALTER TABLE script next to the original CREATE TABLE file."],
  "YYN", "Building a SQL project validates object references and syntax for the target platform, so a broken view fails the build before anything is deployed. Publishing compares the .dacpac with the target database and generates only the needed changes. Projects are declarative: each object is defined once, and you edit that one file to change it.", source=SQLPROJ, rev=2,
  why=["Yes: the build validates references between objects.", "Yes: publish computes the difference and alters what changed.", "No: you edit the table's single CREATE definition; publish works out the ALTER."]),
Q('sec', 's', "Compliance needs a record of which users exported data from Fabric reports last month. Where should you look?",
  ["The Purview audit log", "The workspace monitoring logs", "The OneLake diagnostics events", "The usage metrics of the reports"],
  "A", "Fabric user activities are recorded in the audit log, searchable in Microsoft Purview. An export from a report is one of the activities that it records, with the user and the time.", source=AUDIT,
  why=["User activity audit trail.", "They hold queries and operations of items, such as an eventhouse, not user exports.", "They record access to data in OneLake, not what a user does in a report.", "They count who opened a report and how often, not exports."]),
Q('sec', 's', "Regional analysts have the Viewer role and read a lakehouse Sales table both from Spark notebooks and through its SQL analytics endpoint. Each analyst must see only their region's rows in both engines, with the rules kept in one place. What should you do?",
  ["Define OneLake security roles with row rules on Sales", "Create a security policy with a filter predicate on the endpoint", "Partition Sales by region and share the lakehouse with ReadAll", "Define a role with row filters in a semantic model on Sales"],
  "A", "Row rules in OneLake security roles are evaluated by OneLake itself, so Spark returns only the allowed rows, and the SQL analytics endpoint applies the same rules when it runs in user identity mode. A T-SQL security policy on the endpoint or a role in a semantic model doesn't reach Spark, which reads the Delta files directly.", source=OLCLS, rev=2,
  why=["Enforced in OneLake, so Spark and the endpoint filter the same rows.", "Applies to T-SQL only; Spark reads the Delta files unfiltered.", "ReadAll opens all the files, whatever folder a region's rows are in.", "The role filters queries on the model; Spark and T-SQL don't go through it."]),
Q('sec', 's', "A project has ended, and its lead, who has the Member role, must delete the project's workspace herself. Which workspace role must she be given?",
  ["Admin", "Member", "Contributor", "Viewer"],
  "A", "Only Admins can update or delete the workspace and manage all access.", source=ROLES,
  why=["Full control including deletion.", "Members manage content and sharing, not deletion.", "Contributors edit content only.", "Viewers only view."]),
Q('sec', 's', "Support agents may confirm that a customer's BirthDate (date) and Phone (varchar(20)) are on file, but must not see the values. You mask both columns with default(). What does an agent see?",
  ["1900-01-01 for BirthDate and XXXX for Phone", "XXXX for BirthDate and XXXX for Phone", "NULL for BirthDate and NULL for Phone", "0001-01-01 for BirthDate and XXXX for Phone"],
  "A", "default() masks by data type: strings show XXXX, numbers show 0, and date and time types show 1900-01-01. The column keeps its type, so queries and reports that expect a date still work.", source=DDM, rev=2,
  why=["Dates mask to 1900-01-01 and strings to XXXX.", "A date column can't return a string mask.", "Masking returns a masked value, not NULL.", "The date mask is 1900-01-01, not the minimum date."]),
Q('orch', 's', "A pipeline runs eight short Notebook activities in sequence. They use the same default lakehouse and environment, and most of each activity's time is spent starting a Spark session. What should you do?",
  ["Enable high concurrency for pipelines and give the activities a session tag", "Raise each Notebook activity's timeout so that start-up time is covered", "Wrap the eight Notebook activities in a ForEach and set its batch count to 8", "Turn on high concurrency for notebooks (interactive sessions) in workspace settings"],
  "A", "High concurrency for pipelines (workspace Spark settings) packs notebook runs from pipelines into an existing session when they run as the same user with the same default lakehouse, compute settings and libraries; a session tag groups the activities that should share. One session hosts up to five tagged notebooks, so eight activities start two sessions instead of eight.", source=HCPIPE, rev=2,
  why=["Activities reuse a shared session instead of starting their own.", "A longer timeout doesn't shorten start-up.", "Parallel runs still start their own sessions, and the order is lost.", "That setting covers interactive notebooks, not pipeline runs."]),
Q('orch', 's', "A Dataflow Gen2 with CI/CD support filters orders by a Region query parameter. A pipeline must run it once per region, passing a different value each time. What must you do in the dataflow?",
  ["Enable public parameter mode, then set Region in the Dataflow activity", "Turn on incremental refresh and use Region as its filter column", "Add a parameter cell to the dataflow, as you would in a notebook", "Read the pipeline's region variable from Power Query with an M function"],
  "A", "With public parameter mode enabled, a dataflow run can override its parameters, and the pipeline's Dataflow activity lists them so each run can pass its own value. Incremental refresh isn't compatible with public parameters, parameter cells belong to notebooks, and Power Query can't read pipeline variables.", source=DFPARAM, rev=2,
  why=["Public parameters let each run override Region from the activity.", "Incremental refresh detects changed data and can't be combined with public parameters.", "Parameter cells are a notebook feature.", "Power Query can't read pipeline variables; values arrive as parameters."]),
Q('orch', 'dd', "A Get Metadata activity named GetFiles lists a folder. Complete the ForEach items and the Copy source file name.\n```\nForEach items:     @activity('GetFiles').output.{{1}}\nCopy file name:    @{{2}}().name\n```",
  [["childItems", "value", "firstRow", "files"], ["item", "pipeline", "activity", "variables"]],
  "AA", "Get Metadata returns childItems; inside ForEach, item() is the current element.", source=GETMETA),

# ---------------- domain 2
Q('load', 's', "In a Fabric warehouse, an orders fact table has an order date and a ship date. Both must be analysed by calendar attributes. What should you do?",
  ["Use one Date dimension related to both columns as role-playing dimensions", "Use a Date dimension for order dates, a degenerate one for ship dates", "Make the ship date an outrigger of the order date's Date dimension", "Use one junk dimension with a row per pair of order and ship dates"],
  "A", "One physical date dimension can play several roles (order date, ship date): the fact table has a key to it for each role. An outrigger is reached through another dimension, and a junk dimension is meant for a few low-cardinality attributes such as flags and statuses.", rev=2,
  source="https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-dimension-tables",
  why=["One dimension, several roles.", "A degenerate dimension is only a column in the fact table, so the ship date would have no calendar attributes.", "Orders placed on the same day ship on different days, so the ship date can't hang off the order date's row.", "Junk dimensions suit a few low-cardinality flags; the pairs of dates are far too many."]),
Q('load', 's', "Planners must be able to look up how many units of any product were in stock on any past day, with a simple filter on the date. Some products don't move for weeks. Which table should you design?",
  ["A periodic snapshot fact table", "A transaction fact table of stock movements", "An accumulating snapshot fact table", "A fact table with the total movements per day"],
  "A", "Periodic snapshots record a measure's state at regular intervals, like daily stock levels, so there is a row for each product and day even when nothing moved. An accumulating snapshot follows one process through its milestones instead.", source=STAR,
  why=["State per period.", "The stock on a day has to be added up from all the movements before it.", "Accumulating snapshots track a process's milestones.", "It shows what changed on a day, not the stock, and has no row for a day without movements."]),
Q('load', 's', "A customer's name was misspelled in the source and is now corrected. Reports must show the right name for all sales, including past ones, and nobody needs the old spelling. How should the dimension handle the change?",
  ["Overwrite the attribute (Type 1)", "Add a new row with new validity dates (Type 2)", "Add a PreviousName column (Type 3)", "Move the name to a mini-dimension (Type 4)"],
  "A", "Type 1 overwrites attributes when history doesn't matter, such as corrections. All sales point to the same row, so past ones show the right name too.", source=STAR,
  why=["Just fix the value.", "Past sales would stay linked to the row with the misspelled name.", "It stores the old spelling, which nobody needs.", "Each sale keeps the mini-dimension key it was loaded with, so past sales still show the old spelling."]),
Q('load', 'm2', "A dimension in a lakehouse is fully reloaded each night. Readers must never see a half-loaded table. Which two approaches are atomic? Each correct answer is a complete solution.",
  ["df.write.mode('overwrite').saveAsTable('dim_customer')", "CREATE OR REPLACE TABLE dim_customer AS SELECT …", "DELETE FROM dim_customer, then df.write.mode('append')", "DROP TABLE and CREATE TABLE AS SELECT in the same notebook cell", "TRUNCATE TABLE and INSERT INTO in the same %%sql cell"],
  "AB", "A single Delta write (overwrite or CREATE OR REPLACE) commits atomically; multi-step approaches expose an empty or partial table. Running two statements in one cell doesn't join them into one transaction.", source=DELTAB,
  why=["One commit replaces the data.", "One commit replaces table and data.", "Two commits: readers see an empty table between them.", "Still two steps: between them, the table doesn't exist.", "Each statement is its own commit, so readers can see an empty table."]),
Q('batch', 's', "Analysts who write only T-SQL will load the Orders and OrderLines tables every night. Both tables must change together or not at all, so reports never show an order without its lines. Where should they load the data?",
  ["A Fabric warehouse", "A lakehouse, through its SQL analytics endpoint", "A lakehouse, with Spark notebooks", "An eventhouse KQL database"],
  "A", "A warehouse supports T-SQL DML and explicit transactions that span tables (BEGIN TRAN … COMMIT), so both tables commit or roll back together. A lakehouse's SQL analytics endpoint is read-only, and loading the lakehouse with Spark needs PySpark or Spark SQL, where each Delta commit covers one table.", source=TXN, rev=2,
  why=["T-SQL loads with transactions across both tables.", "The endpoint is read-only; it can't load data.", "Needs Spark code, and each Delta commit covers one table.", "KQL ingestion, not T-SQL transactions across tables."]),
Q('batch', 's', "A Silver lakehouse in another workspace holds the tables you need. Your Gold lakehouse must list them as tables of its own, always with their current rows, and store no copy of the data. What should you create?",
  ["An internal OneLake shortcut to the Silver tables", "Shallow clones of the Silver tables", "Views with three-part names to the Silver tables", "A share of the Silver lakehouse with ReadAll"],
  "A", "OneLake shortcuts can reference tables in other lakehouses across workspaces with no data movement. The tables show up in the Gold lakehouse, and each query reads the current Silver data.", source=SHORTCUT,
  why=["No copy, always current.", "A clone holds the table as it was when you made it; new rows don't follow.", "Cross-database queries only reach items in the same workspace.", "It gives people access to Silver; nothing appears in the Gold lakehouse."]),
Q('batch', 's', "A Copy activity reads a REST API that returns 100 records per page with a next-page link in the response. What should you configure?",
  ["Pagination rules on the REST source", "A higher degree of copy parallelism", "Staging on the sink", "A Lookup activity before the copy"],
  "A", "The REST connector's pagination rules follow next-page links until all pages are read.", source=REST,
  why=["Follows the next-page link.", "Parallelism doesn't follow links.", "Staging affects the sink.", "Lookup reads one result set."]),
Q('xf', 's', "An eventhouse table AppLogs has one string column, Line, with values such as `user=alice action=login ms=120`. A report needs the columns User, Action and Ms (as long). Which query should you use?",
  ["AppLogs | parse Line with \"user=\" User \" action=\" Action \" ms=\" Ms:long", "AppLogs | parse Line with User \" \" Action \" \" Ms:long", "AppLogs | extend p = split(Line, \" \") | project User = p[0], Action = p[1], Ms = tolong(p[2])", "AppLogs | extend p = parse_json(Line) | project User = p.user, Action = p.action, Ms = tolong(p.ms)"],
  "A", "parse matches the constant text in the string and extracts the values between the constants into new columns, casting each one to the type you give. The constants must include the names, such as \"user=\", or they end up in the values. parse_json needs a JSON string.", source=PARSE, rev=2,
  why=["Extracts each value between the constants and casts Ms to long.", "It splits at the spaces, so User is 'user=alice', and Ms can't be cast.", "The parts still hold the names: User is 'user=alice', and Ms can't be cast.", "Line isn't JSON, so p has no properties and the columns are empty."]),
Q('xf', 's', "A string column order_dt holds values like '10/12/2026' (day/month/year). How should you convert it to a date in PySpark?",
  ["F.to_date('order_dt', 'dd/MM/yyyy')", "F.to_date('order_dt')", "F.col('order_dt').cast('int')", "F.date_format('order_dt', 'yyyy-MM-dd')"],
  "A", "to_date with an explicit pattern parses non-ISO date strings correctly.", source=TODATE,
  why=["Explicit pattern, correct parsing.", "Default parsing expects yyyy-MM-dd and returns NULL here.", "Casting to int fails on this format.", "date_format formats dates; it doesn't parse this string."]),
Q('xf', 'dd', "You build a denormalized Gold table in a warehouse. Every sale must be kept, and sales whose product isn't in DimProduct yet must show the category 'Unknown'. Complete the T-SQL.\n```sql\nCREATE TABLE gold.SalesWide AS\nSELECT s.SaleId, s.SaleDate, s.Amount,\n  {{1}}(p.Category, 'Unknown') AS Category\nFROM silver.Sales AS s\n{{2}} JOIN silver.DimProduct AS p ON p.ProductKey = s.ProductKey;\n```",
  [["COALESCE", "NULLIF", "NVL", "IIF"], ["LEFT", "INNER", "RIGHT", "FULL"]],
  "AA", "A LEFT JOIN keeps every sale even when no product matches, leaving the product columns NULL, and COALESCE replaces the NULL category with 'Unknown'. An INNER JOIN would drop the unmatched sales, and RIGHT and FULL joins add products that have no sales. NULLIF does the opposite and returns NULL when two values are equal, IIF takes three arguments, and NVL isn't a T-SQL function.", source=COALESCE, rev=2),
Q('xf', 's', "A Spark SQL report needs one row per product with a column for each quarter's total sales (Q1 to Q4). The table silver.sales has only the columns product, quarter and amount. Which query should you use?",
  ["SELECT * FROM silver.sales PIVOT (SUM(amount) FOR quarter IN ('Q1','Q2','Q3','Q4'))", "SELECT product, quarter, SUM(amount) AS total FROM silver.sales GROUP BY product, quarter", "SELECT product, SUM(amount) FROM silver.sales GROUP BY ROLLUP(product, quarter)", "SELECT product, explode(array(quarter, amount)) FROM silver.sales"],
  "A", "PIVOT aggregates amount for each listed quarter value and turns those values into columns, grouping by the remaining column, product. GROUP BY keeps quarters in rows, ROLLUP only adds subtotal rows, and explode creates more rows.", source=PIVOT, rev=2,
  why=["One row per product, one column per quarter.", "One row per product and quarter, not one per product.", "ROLLUP adds subtotal rows; quarters stay in rows.", "explode makes more rows, not quarter columns."]),
Q('stream', 's', "Devices sometimes resend an event a few minutes later with the same event_id but a new event_time, set when it's sent. A structured streaming job must drop these duplicates without keeping state for every event_id forever. What should you use?",
  [".withWatermark('event_time', '15 minutes').dropDuplicatesWithinWatermark(['event_id'])", ".dropDuplicates(['event_id']) with no watermark defined", ".withWatermark('event_time', '15 minutes').dropDuplicates(['event_id', 'event_time'])", ".outputMode('complete') together with .dropDuplicates(['event_id'])"],
  "A", "dropDuplicatesWithinWatermark deduplicates on event_id alone for duplicates that arrive within the watermark delay, and the watermark lets Spark drop old state. dropDuplicates without a watermark keeps every event_id in state forever, and including event_time in the key fails here because the resend has a different event_time.", source=SSDEDUP, rev=2,
  why=["Dedups on event_id alone and frees state once the watermark passes.", "Drops duplicates, but keeps state for every event_id forever.", "The resend has a new event_time, so the pair never matches.", "Complete mode needs an aggregation and doesn't bound the state."]),
Q('stream', 's', "JSON events ingested into an eventhouse table land with wrong column assignments. What should you define?",
  ["A JSON ingestion mapping", "A row order policy on the table", "An ingestion batching policy", "A streaming ingestion policy"],
  "A", "Ingestion mappings tell the eventhouse which JSON path goes to which column. The policies set when data is ingested and how it is stored.", source=MAPPING,
  why=["Maps fields to columns.", "It sets how rows are sorted inside an extent, not which column gets a value.", "It sets how much data is collected before it is ingested.", "It makes data available faster; the fields go to the same columns."]),
Q('stream', 's', "Each event carries an array of line items. Before the eventhouse destination, you need one event per line item. Which eventstream operator should you use?",
  ["Expand", "Aggregate", "Union", "Manage fields"],
  "A", "Expand creates a new row for each element of an array field. Manage fields can add, remove or rename fields, but never returns more events than it gets.", source=ESPROC,
  why=["One row per array element.", "It calculates a sum, average, minimum or maximum over a period of time.", "Merges streams.", "It changes the fields of an event, but one event in is still one event out."]),

# ---------------- domain 3
Q('mon', 's', "A live sessions dashboard sometimes lags by several minutes. You need to check whether an eventstream's eventhouse destination, which uses event processing before ingestion, keeps up with the incoming events. What should you look at?",
  ["The destination node's Data insights: backlog and watermark delay", "Output of .show ingestion failures in the eventhouse database", "The source node's Data insights: incoming messages and bytes", "The destination node's Runtime logs: warnings and errors"],
  "A", "Selecting a destination node shows its Data insights metrics, including backlogged input events and watermark delay, which reveal whether the destination is falling behind the incoming stream. Ingestion failures and runtime logs list errors, not lag.", source=ESMON, rev=2,
  why=["Backlog and watermark delay show whether the destination keeps up.", "Lists failed ingestions, not how far behind the stream is.", "They show what comes in, not how far behind the destination is.", "They list problems by severity; a slow destination can have none."]),
Q('mon', 's', "A dashboard reads materialized_view('SessionsPerMinute') for speed, and its numbers now trail the source table by over an hour. You need to see whether the view is disabled, failing or just behind. Which command should you run first?",
  [".show materialized-view SessionsPerMinute", ".show table SessionsPerMinute policy caching", ".show materialized-view SessionsPerMinute details", ".show materialized-view SessionsPerMinute failures"],
  "A", ".show materialized-view returns the view's state, including IsEnabled, IsHealthy and MaterializedTo, so you can tell a disabled or stuck view from one that is only behind; .show materialized-view failures then gives the errors. materialized_view() reads only the materialized part, which is why the dashboard lags while a query of the view by name stays current.", source=MVMON, rev=2,
  why=["Shows IsEnabled, IsHealthy and MaterializedTo.", "Shows the caching policy, not materialization progress.", "Shows the size and extents of the materialized part, not its health.", "Lists failures only, so it says nothing about a view that is disabled or behind."]),
Q('mon', 's', "A nightly Silver notebook run by a pipeline usually takes 20 minutes, but on some recent nights it took up to an hour. You want to compare recent runs' durations and read and write volumes, and see which runs were flagged as unusual. What should you open?",
  ["Monitor run series for the notebook", "The Spark UI stages page of last night's run", "The Capacity Metrics app's timepoint page", "The pipeline's list of past runs in the Monitoring hub"],
  "A", "Run series groups the recurring runs of a notebook or Spark job definition and charts each run's duration with read and write bytes, and it flags anomalous runs with their expected duration and likely causes. The Spark UI covers one run, and the pipeline's run list has no data volumes or anomaly detection.", source=RUNSERIES, rev=2,
  why=["Duration with read and write bytes per run, and anomaly flags.", "One run's stages; no comparison across runs.", "Capacity use over time, not notebook run trends.", "Lists runs and statuses; no data volumes or anomaly detection."]),
Q('mon', 's', "Capacity admins want an email when the capacity exceeds 80% of its available units. What should they configure?",
  ["Capacity notifications in the capacity settings", "A subscription to the Capacity Metrics report", "Job failure alerts in the Monitoring hub", "Surge protection with an 80% threshold"],
  "A", "Capacity settings let admins set notification thresholds on usage. Surge protection also works with thresholds, but it limits background jobs instead of telling someone.", source=CAPNOTE,
  why=["Built-in usage notifications.", "It sends the report at set times, whatever the usage is.", "They report jobs that failed, not how full the capacity is.", "It rejects background jobs at the threshold; it isn't a way to send emails."]),
Q('mon', 's', "You need to see recent KQL queries on an eventhouse database with their duration and resource use. Which command should you run?",
  [".show queries", ".show tables", ".show ingestion mappings", ".show extents"],
  "A", ".show queries lists completed and running queries with timings and resources.", source=SHOWQ,
  why=["Query history with metrics.", "Lists tables.", "Lists mappings.", "Lists data shards."]),
Q('err', 's', "Twelve pipelines read from the same SQL database with a user name and password. The password was changed yesterday, and since then all of them fail at login. What should you do?",
  ["Update the stored connection's credentials", "Enter the new password in each Copy activity", "Put the new password in a variable library", "Rerun the pipelines from the failed activity"],
  "A", "Connections store credentials centrally; update them there after rotation. All the pipelines that use the connection then work again without being edited.", source=CONN,
  why=["Fix the stored credential.", "The activity only points to a connection; the password isn't stored in it.", "Connections don't read their credentials from a variable library.", "The reruns use the same stored password and fail again."]),
Q('err', 's', "A Notebook activity is cancelled after exactly 12 hours although the notebook is still working. What should you change?",
  ["The Notebook activity's timeout", "The activity's retry count and interval", "The concurrency of the pipeline", "The workspace's Spark session timeout"],
  "A", "Activities have a timeout, 12 hours by default; when it elapses the run is cancelled. You can raise it to up to seven days.", source=NBACT,
  why=["Raise the timeout.", "A retry starts the notebook again from the top; it doesn't give it more time.", "It limits how many runs go on at once, not how long one may take.", "It ends interactive sessions that are idle, not a notebook that is working."]),
Q('err', 's', "A new lakehouse shortcut to an ADLS Gen2 container uses a connection with a service principal. Spark reads through the shortcut fail with 403 authorization errors, although the storage firewall already allows the workspace. What should you do?",
  ["Give the service principal Storage Blob Data Reader on the account", "Give each reading user Storage Blob Data Reader on the storage account", "Give the service principal the Contributor role on the account", "Recreate the shortcut in the Files section instead of Tables"],
  "A", "ADLS shortcuts use delegated authorization: every read goes through the connection's credential, which needs a data role such as Storage Blob Data Reader (or the Delegator role plus ACLs). The readers' own storage roles aren't used, and Contributor manages the account without granting access to blob data.", source=ADLSSC, rev=2,
  why=["The connection's identity authorizes every read and needs a data role.", "Delegated model: the users' own storage roles aren't checked.", "Contributor manages the account but grants no blob data access.", "The location in the lakehouse doesn't change how reads are authorized."]),
Q('err', 's', "After you add an update policy that parses RawLogs into Logs, new batches stop appearing in RawLogs as well. .show ingestion failures shows that the policy's query output doesn't match the schema of Logs. What should you do?",
  ["Fix the function so its output matches the Logs schema", "Set IsTransactional to false so RawLogs accepts new batches", "Extend the caching policy on RawLogs to keep new batches hot", "Disable the streaming ingestion policy on RawLogs and Logs"],
  "A", "When a transactional update policy fails, the ingestion fails for the source table too, which is why RawLogs stopped receiving data. Correcting the function's output (column names, types and order) lets both tables ingest every batch. Making the policy non-transactional would load RawLogs but silently drop those batches from Logs.", source=UPDPOL, rev=2,
  why=["The policy then succeeds, so both tables get every batch.", "RawLogs would load, but Logs would silently miss those batches.", "Caching affects query speed, not ingestion failures.", "Streaming ingestion only matters for policies that use join; it isn't the cause."]),
Q('err', 's', "A long-running query fails with FileNotFoundException on a Delta table after another job ran VACUUM with a short retention. What should you do?",
  ["Keep VACUUM retention above the longest read", "Run OPTIMIZE before every long query", "Disable the transaction log", "Partition the table by date"],
  "A", "VACUUM can delete files that long-running readers still need; keep the retention above their duration.", source=VACUUM,
  why=["Readers keep their files.", "OPTIMIZE adds files; it doesn't protect readers.", "The log can't be disabled.", "Partitioning doesn't prevent deletions."]),
Q('opt', 's', "A KQL query runs summarize dcount(SessionId) by UserId over a month of clickstream events. UserId has tens of millions of distinct values, and the query hits memory limits. What should you change?",
  ["Add hint.strategy=shuffle to the summarize", "Set the accuracy argument of dcount to 4", "Extend the table's hot cache period to two months", "Wrap the summarize in materialize()"],
  "A", "The shuffle strategy partitions the data by the summarize key across the eventhouse's nodes, so each node aggregates only its share of the groups. It suits high-cardinality keys that make the regular query hit limits. materialize() helps when a query uses the same result more than once.", source=SHUFFLE, rev=2,
  why=["Spreads the groups across nodes by key, so each node holds a part.", "A higher accuracy needs more memory for each group, not less.", "Caching speeds reads; it doesn't shrink the aggregation.", "It keeps a result in memory for reuse; the summarize itself runs the same way."]),
Q('opt', 's', "A KQL query joins Clicks and Orders, both very large, on SessionId. Its last line is a where that keeps the last hour of both. The query is slow. How should you rewrite it?",
  ["Filter on time before the join", "Add hint.strategy=broadcast to the join", "Swap the left and right tables", "Wrap the join in materialize()"],
  "A", "Filtering early, especially on time, reduces the data the join processes. Hints and the order of the tables only change how the join runs, not how many rows go into it.", source=KQLBP,
  why=["Less data into the join.", "Broadcast needs a small left side; both tables are very large.", "It helps when one side is small, and here the join still reads all the data.", "The full join still has to run before its result can be kept."]),
Q('opt', 's', "Dashboards query a 3-billion-row warehouse fact table with selective WHERE filters on CustomerId (millions of values) and on SaleDate ranges. Most of the table's files are scanned for each query. What should you do?",
  ["CTAS a copy WITH (CLUSTER BY (CustomerId, SaleDate))", "ALTER TABLE to add CLUSTER BY (CustomerId, SaleDate)", "CTAS a copy WITH (CLUSTER BY (Region)), a low-cardinality column", "Add a nonclustered index on CustomerId and SaleDate"],
  "A", "Data clustering stores rows with similar values together, so filters on the clustering columns skip files; it works best on large tables and mid-to-high-cardinality columns used in WHERE filters. Clustering is defined when the table is created, so an existing table is re-created with CTAS; it can't be added with ALTER TABLE.", source=CLUSTER, rev=2,
  why=["Co-locates similar values so selective filters skip files.", "Clustering can't be added to an existing table.", "Low-cardinality columns give little file skipping.", "Fabric warehouses don't support nonclustered indexes."]),
Q('opt', 's', "A notebook applies a row-at-a-time Python UDF that scores 500 million rows with NumPy math that has no built-in Spark equivalent. Most of the job's time is spent in the UDF. What should you do?",
  ["Rewrite it as a pandas UDF that works on Series batches", "Turn on autotune for the session, so Spark adapts to the UDF", "Register it with spark.udf.register and call it from Spark SQL", "Cache the DataFrame before calling the UDF"],
  "A", "A pandas UDF receives Arrow-transferred batches as pandas Series, so the NumPy math runs vectorized over thousands of rows per call instead of once per row. Calling the old UDF from SQL, or caching its input, leaves the cost per row as it is.", source=PANDASUDF, rev=2,
  why=["Arrow batches and vectorized NumPy per batch.", "Autotune sets options such as shuffle partitions; it doesn't change how a UDF runs.", "The same function still gets one row at a time.", "Caching avoids recomputing input, not the per-row Python cost."]),
Q('opt', 'yn', "Your team's nightly Spark SQL jobs are CPU-bound, and you're considering enabling the native execution engine in their environment. For each statement, select Yes if it is true.",
  ["It speeds up Spark SQL and DataFrame queries without code changes.", "You must rewrite notebooks in C++ to use it.", "Operators it doesn't support fall back to the standard Spark engine."],
  "YNY", "It's enabled per environment or session and runs supported operators natively, falling back otherwise.", source=NEE,
  why=["Yes: no code changes.", "No: it uses Spark APIs.", "Yes: automatic fallback."]),
]
