from common import Q

# Every question cites the specific public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"

TITLE = "Practice Exam 6"
CASE_NAME = "Fabrikam Logistics"
CASE = """
**Overview.** Fabrikam Logistics runs 3,000 trucks. Its data platform uses one Fabric F64 capacity and three workspaces, FL-Dev, FL-Test and FL-Prod, linked by a deployment pipeline.

**Existing environment.**
- Each truck sends a GPS and engine reading every second to Azure Event Hubs.
- Shipments live in an on-premises SQL Server 2019 database. An on-premises data gateway is installed.
- A gold warehouse, WH_Gold, holds a Drivers table with a PhoneNumber column.
- Notebooks in each stage attach a lakehouse named LH_Silver; each stage has its own copy.

**Requirements.**
- The operations dashboard must show truck positions within seconds of the reading.
- Raw readings must be kept for 90 days; the last 7 days must be served from hot cache.
- Dispatchers must be notified when a truck's engine temperature exceeds 110 °C.
- Shipments must be loaded into the lakehouse once a night as a full snapshot.
- Analysts must be able to query Drivers, but must see phone numbers only in obfuscated form.
- When notebooks are deployed to FL-Test and FL-Prod, they must use that stage's LH_Silver without manual edits.
"""

ROLES = "https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces"
DDM = "https://learn.microsoft.com/en-us/fabric/data-warehouse/dynamic-data-masking"
CLS = "https://learn.microsoft.com/en-us/fabric/data-warehouse/column-level-security"
ENDORSE = "https://learn.microsoft.com/en-us/fabric/governance/endorsement-overview"
RULES = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/create-rules"
GIT = "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/intro-to-git-integration"
GITFLOW = "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/git-get-started"
DEPLOY = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/deploy-content"
VARLIB = "https://learn.microsoft.com/en-us/fabric/cicd/variable-library/variable-library-overview"
ENV = "https://learn.microsoft.com/en-us/fabric/data-engineering/create-and-use-environment"
HC = "https://learn.microsoft.com/en-us/fabric/data-engineering/configure-high-concurrency-session-notebooks"
DOMAINS = "https://learn.microsoft.com/en-us/fabric/governance/domains"
SHARE = "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sharing"
FOREACH = "https://learn.microsoft.com/en-us/fabric/data-factory/foreach-activity"
ACTS = "https://learn.microsoft.com/en-us/fabric/data-factory/activity-overview"
NBU = "https://learn.microsoft.com/en-us/fabric/data-engineering/notebook-utilities"
EXPR = "https://learn.microsoft.com/en-us/fabric/data-factory/expression-language"
STAR = "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema"
INCR = "https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse"
COPYINTO = "https://learn.microsoft.com/en-us/fabric/data-warehouse/ingest-data-copy"
MERGE = "https://docs.delta.io/latest/delta-update.html"
SHORTCUT = "https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts"
MIRROR = "https://learn.microsoft.com/en-us/fabric/mirroring/overview"
COPYACT = "https://learn.microsoft.com/en-us/fabric/data-factory/copy-data-activity"
STORE = "https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-data-store"
GW = "https://learn.microsoft.com/en-us/fabric/data-factory/how-to-access-on-premises-data"
PYNA = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.fillna.html"
EXPLODE = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.explode.html"
ROWNUM = "https://learn.microsoft.com/en-us/sql/t-sql/functions/row-number-transact-sql"
BIN = "https://learn.microsoft.com/en-us/kusto/query/bin-function?view=microsoft-fabric"
ES = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/overview"
ESROUTE = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/route-events-based-on-content"
SS = "https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html"
UPDPOL = "https://learn.microsoft.com/en-us/kusto/management/update-policy?view=microsoft-fabric"
RET = "https://learn.microsoft.com/en-us/kusto/management/retention-policy?view=microsoft-fabric"
ACTIVATOR = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/data-activator/activator-introduction"
HUB = "https://learn.microsoft.com/en-us/fabric/admin/monitoring-hub"
THROTTLE = "https://learn.microsoft.com/en-us/fabric/enterprise/throttling"
QI = "https://learn.microsoft.com/en-us/fabric/data-warehouse/query-insights"
LOOKUP = "https://learn.microsoft.com/en-us/fabric/data-factory/lookup-activity"
SPARKCOLLECT = "https://spark.apache.org/docs/latest/rdd-programming-guide.html"
CONC = "https://docs.delta.io/latest/concurrency-control.html"
VACUUM = "https://docs.delta.io/latest/delta-utility.html"
VORDER = "https://learn.microsoft.com/en-us/fabric/data-engineering/delta-optimization-and-v-order"
MAINT = "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-table-maintenance"
STATS = "https://learn.microsoft.com/en-us/fabric/data-warehouse/statistics"
PART = "https://docs.delta.io/latest/best-practices.html"
# sources of the questions rewritten for issue #34
QACCEL = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/query-acceleration-overview"
DETECT = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/data-activator/activator-detection-conditions"
CICDOPT = "https://learn.microsoft.com/en-us/fabric/cicd/manage-deployment"
AIRFLOWPKG = "https://learn.microsoft.com/en-us/fabric/data-factory/apache-airflow-jobs-install-private-package"
PYNB = "https://learn.microsoft.com/en-us/fabric/data-engineering/using-python-experience-on-notebook"
GITPROC = "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/git-integration-process"
WHPROJ = "https://learn.microsoft.com/en-us/fabric/data-warehouse/develop-warehouse-project"
PAIRING = "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/assign-pipeline"
AUDIT = "https://learn.microsoft.com/en-us/fabric/admin/track-user-activities"
DENY = "https://learn.microsoft.com/en-us/fabric/data-warehouse/sql-granular-permissions"
SHAREWH = "https://learn.microsoft.com/en-us/fabric/data-warehouse/share-warehouse-manage-permissions"
RUNS = "https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-runs"
COPYOUT = "https://learn.microsoft.com/en-us/azure/data-factory/copy-activity-monitoring"
COPYJOB = "https://learn.microsoft.com/en-us/fabric/data-factory/what-is-copy-job"
BINARY = "https://learn.microsoft.com/en-us/fabric/data-factory/format-binary"
PYCOALESCE = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.coalesce.html"
HAVING = "https://learn.microsoft.com/en-us/sql/t-sql/queries/select-having-transact-sql"
COUNTIF = "https://learn.microsoft.com/en-us/kusto/query/countif-aggregation-function?view=microsoft-fabric"
PYJOIN = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.join.html"
ESKQL = "https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-streams/add-destination-kql-database"
HUBPL = "https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs"
DMV = "https://learn.microsoft.com/en-us/fabric/data-warehouse/monitor-using-dmv"
NESTED = "https://learn.microsoft.com/en-us/azure/data-factory/control-flow-for-each-activity"
TSQLAREA = "https://learn.microsoft.com/en-us/fabric/data-warehouse/tsql-surface-area"
DELTAOPT = "https://docs.delta.io/latest/optimizations-oss.html"
KQLBP = "https://learn.microsoft.com/en-us/kusto/query/best-practices?view=microsoft-fabric"
RESCACHE = "https://learn.microsoft.com/en-us/kusto/query/query-results-cache?view=microsoft-fabric"

QS = [
# ---------------- case study
Q('stream', 's', "The data science team already writes the truck readings to a lakehouse Delta table every 15 minutes. Which design meets the operations dashboard requirement?",
  ["Ingest the stream into a native eventhouse table", "Save the stream with Event Hubs Capture and query the files", "Send the stream to a lakehouse table and query it by shortcut", "Query that table by an accelerated shortcut in the eventhouse"],
  "A", "A shortcut can only show readings after they land in files, so the dashboard would lag by a minute or more whatever the query engine does. Query acceleration caches and indexes shortcut data as it lands in OneLake, which speeds queries but cannot make the data land sooner. Ingesting the stream into a native eventhouse table makes each reading queryable within seconds.", case=True, source=QACCEL, rev=2,
  why=["Readings are queryable seconds after they are sent.", "Capture writes a file for each time window, and the shortest window is one minute.", "A lakehouse destination collects rows for at least a minute before it writes a file.", "Acceleration speeds up queries, but the data still arrives every 15 minutes."]),
Q('opt', 's', "Which policies should you set on the readings table in the eventhouse?",
  ["Retention policy 90 days and caching policy 7 days", "Retention policy 7 days and caching policy 90 days", "Retention policy 83 days and caching policy 7 days", "Retention policy 90 days on the database and 7 days on the table"],
  "A", "Retention controls how long data is kept (90 days); the caching policy controls how much of that recent data stays in hot cache (7 days). The 7 days are part of the 90, not on top of them, and a retention policy on a table takes precedence over the one on its database.", case=True, source=RET,
  why=["Keeps 90 days, serves the last 7 from hot cache.", "Swapped: data would be deleted after 7 days.", "The two don't add up: data would be deleted after 83 days.", "The table's policy wins over the database's, so data would be deleted after 7 days."]),
Q('mon', 's', "The dispatcher alert works, but a truck that stays above 110 °C triggers a message with every reading, once a second. Dispatchers want one message when a truck's engine temperature rises past 110 °C. Which condition should the Activator rule use on the temperature attribute?",
  ["Increases above 110", "Is greater than 110", "Changes, with no threshold value", "Decreases below 110"],
  "A", "Numeric state conditions such as Is greater than activate for every event where the condition is true, which is why a hot truck alerts every second. Numeric change conditions such as Increases above activate when the value crosses the threshold, so dispatchers get one message per truck as it goes past 110 °C.", case=True, source=DETECT, rev=2,
  why=["A numeric change condition fires when the value crosses the threshold, not on every reading.", "A state condition fires for each event where it holds, which causes the flood.", "Changes fires whenever the value changes, so on nearly every reading.", "It fires when the engine has cooled down, not when it gets too hot."]),
Q('batch', 's', "How should you load the shipments data?",
  ["A pipeline Copy activity that uses the on-premises data gateway, scheduled nightly", "A OneLake shortcut that points to the SQL Server database", "A notebook that connects to SQL Server over JDBC from Fabric Spark", "An eventstream with a SQL Server source writing to the lakehouse"],
  "A", "Pipelines reach on-premises sources through the on-premises data gateway; a nightly schedule gives the full snapshot.", case=True, source=GW,
  why=["Gateway-backed Copy activity reaches on-premises SQL Server on a schedule.", "Shortcuts target storage (OneLake, ADLS, S3, GCS…), not SQL Server databases.", "Fabric Spark cannot reach a private on-premises server without the gateway.", "A streaming source does not match a nightly full snapshot."]),
Q('sec', 's', "How should you meet the phone number requirement?",
  ["Add a dynamic data masking rule to Drivers.PhoneNumber", "Grant SELECT on every Drivers column except PhoneNumber", "Mask Drivers.PhoneNumber and make the analysts Contributors", "Protect WH_Gold with a sensitivity label and a protection policy"],
  "A", "Dynamic data masking returns obfuscated values to users without UNMASK, while still letting them query the column. Workspace Admins, Members and Contributors see the real values by default, so analysts need a lower role.", case=True, source=DDM,
  why=["Analysts can query the column but see a masked value.", "Column-level security blocks the column entirely; the requirement asks for obfuscated values.", "Contributors can unmask by default, so they would see the full numbers.", "They decide who can open the item; the values in a query don't change."]),
Q('alm', 's', "Fabrikam will add Git source control. Releases must keep moving through the existing deployment pipeline, with its rules still rebinding LH_Silver in each stage. Which workspaces should be connected to the Git repository?",
  ["Only FL-Dev; the pipeline deploys on to Test and Prod", "FL-Dev, FL-Test and FL-Prod, each on a branch per stage", "All three workspaces, connected to the same main branch", "Only FL-Prod, so that every production change is versioned"],
  "A", "When releases go through Fabric deployment pipelines, Git is connected only up to the development stage: FL-Dev syncs with its branch, and the pipeline deploys from FL-Dev to FL-Test and FL-Prod, where deployment rules and autobinding handle per-stage settings. A branch per stage is a different release model, in which Git rather than the pipeline feeds each stage.", case=True, source=CICDOPT, rev=2,
  why=["Git for development, the deployment pipeline for release.", "Per-stage branches replace the pipeline as the way content reaches each stage.", "One branch for every stage would put each dev change straight into Prod.", "Prod would be fed by both Git and the pipeline, and dev work wouldn't be versioned."]),

# ---------------- domain 1: implement and manage
Q('ws', 's', "An Apache Airflow job in Fabric syncs its DAGs from a GitHub repository. A new DAG imports a custom operator packaged as a private wheel in the repository's plugins folder, and the DAG fails to import. What should you do?",
  ["List the wheel's path under Airflow requirements in the job's settings", "Add the wheel as a custom library in the workspace's default environment", "Run %pip install for the wheel in a notebook attached to the lakehouse", "Copy the wheel into the dags folder next to the DAG file that imports it"],
  "A", "An Apache Airflow job installs extra packages from its Airflow requirements setting; a private wheel synced from Git is referenced by its path under /opt/airflow/git/<repo>/. Fabric environments and %pip installs configure Spark and notebook sessions, not the Airflow runtime.", source=AIRFLOWPKG, rev=2,
  why=["Airflow requirements install packages into the Airflow job's own runtime.", "Fabric environments configure Spark sessions, not Airflow workers.", "A notebook install affects only that notebook session.", "Private packages belong in plugins, and a file in dags isn't installed."]),
Q('ws', 's', "Analysts run notebooks that read 20–50 MB CSV files with pandas and DuckDB. Each run spends longer starting Spark than processing data, and the team wants the cheapest compute for this work. What should you do?",
  ["Switch the notebooks' language to Python to run without Spark", "Enable high concurrency mode so the notebooks share a session", "Create a custom Spark pool with more and larger nodes", "Attach every notebook to an environment with pandas preinstalled"],
  "A", "Python notebooks run pure Python on a single node (2 vCores and 16 GB by default) and suit small data that doesn't need distributed computing; pandas, DuckDB and Polars come preinstalled. Sharing a Spark session cuts start-up time but still pays for a Spark cluster the workload doesn't need.", source=PYNB, rev=2,
  why=["A small single-node Python runtime fits small files at the lowest cost.", "Sharing a session still pays for Spark that the work doesn't use.", "Bigger nodes cost more and don't help single-node work.", "pandas is already available; the cost is the Spark session itself."]),
Q('ws', 's', "The Finance domain exists. Every workspace that members of the Finance-Engineers security group create from now on must land in the Finance domain automatically, without anyone assigning it. What should you configure?",
  ["Finance as the default domain for that group", "Assign workspaces to Finance by workspace admin, once", "Finance-Engineers as domain contributors of Finance", "A Finance subdomain with Finance-Engineers as its admins"],
  "A", "A default domain names users or security groups; unassigned workspaces they administer, and every new workspace they create, are assigned to that domain. Assigning by workspace admin affects only the workspaces that exist at that moment.", source=DOMAINS, rev=2,
  why=["New workspaces created by group members are assigned automatically.", "Assigning by workspace admin affects existing workspaces only.", "Contributors may assign their workspaces, but each assignment is manual.", "Subdomains have no admins of their own, and this assigns nothing."]),
Q('alm', 's', "A colleague merged a change to a notebook into the branch that your workspace is connected to. Your workspace still has the old notebook, and you have no changes of your own. What should you do?",
  ["Select Update in the source control pane", "Select Commit in the source control pane", "Wait for the next automatic sync with the branch", "Select Undo in the source control pane"],
  "A", "Update pulls the branch's latest commits into the workspace; Commit goes the other way. Undo only takes a changed item back to the last version that the workspace synced.", source=GITFLOW,
  why=["Update syncs branch → workspace.", "Commit syncs workspace → branch.", "The workspace doesn't pull changes from Git by itself; someone has to update it.", "Undo drops your own uncommitted changes and gets nothing new from the branch."]),
Q('alm', 'yn', "Workspace Sales-Dev is connected to the dev branch. You edited notebook NB1 and haven't committed it. A colleague then committed a change to notebook NB2 in dev, and the source control pane shows one update. For each statement, select Yes if it is true.",
  ["You can commit NB1 before you update the workspace with NB2's change.", "Update applies every change on the branch; you can't pick which updated items to bring in.", "Switching the workspace to another branch keeps your uncommitted NB1 edits."],
  "NYN", "While the branch has updates the workspace hasn't taken, commits are disabled until you update. Update always syncs the whole branch to its latest commit, unlike commit and undo, which work on selected items. Switching branch overwrites every item in the workspace with the content of the new branch, so uncommitted edits are lost.", source=GITPROC, rev=2,
  why=["No: commits are disabled until the workspace takes the branch's updates.", "Yes: Update always brings the workspace to the branch's latest commit.", "No: switching branch replaces the workspace items with that branch's content."]),
Q('alm', 's', "WH_Sales already has 200 tables, views and procedures created by hand. The team works in VS Code with the SQL Database Projects extension and wants the existing schema as project files it can build and keep in Git, without retyping any DDL. What should you do first?",
  ["Run Create Project From Database against the warehouse", "Clone the tables into a new warehouse with AS CLONE OF", "Create an empty SDK-style project and publish it to WH_Sales", "Build the project and deploy its .dacpac to WH_Sales"],
  "A", "Create Project From Database connects to the warehouse and extracts every object into an SDK-style project, organized by schema and object type, which you can then build into a dacpac and commit. Publishing goes the other way: it changes the target warehouse to match the project.", source=WHPROJ, rev=2,
  why=["Extracts the existing objects into project files to build and commit.", "A clone is another table in a warehouse, not a project file, and it leaves out views.", "Publishing makes the warehouse match the project, not the reverse.", "Building needs the project files that the team doesn't have yet, and deploying changes the warehouse."]),
Q('alm', 's', "A deployment pipeline already links Dev and Test. Someone created a notebook named NB_Load directly in Test, and later a notebook with the same name was created in Dev. After you deploy Dev to Test, Test holds two notebooks named NB_Load. Why?",
  ["Items added after assignment aren't paired, so the deploy made a copy", "Notebooks are never paired, so every deploy adds another copy of them", "The Test notebook was in a folder, and folders block every pairing", "The deploy failed halfway and left a partial copy of the notebook"],
  "A", "Items are paired when a workspace is assigned to a stage or when a deploy creates the item in the next stage. An item added to a stage later isn't paired with a same-named item next to it, so deploying the Dev notebook is a clean deploy that creates a second copy in Test.", source=PAIRING, rev=2,
  why=["Same-named items created after assignment stay unpaired, so a deploy creates a copy.", "Paired notebooks are overwritten on deploy like other items.", "Folders only break ties between duplicates during assignment.", "A failed deploy doesn't leave a second, separate item behind."]),
Q('sec', 's', "A compliance analyst must search the Microsoft Purview audit log for Fabric activities such as item deletions and exports. She is Admin of every data workspace, but she can't open the audit search. What should she be given?",
  ["The Audit Logs role, for example through Compliance Management", "The Audit permission on each warehouse in those workspaces", "Workspace monitoring turned on in every workspace", "The capacity admin role on the capacity they use"],
  "A", "Searching the audit log in the Purview portal requires the Audit Logs role in Exchange Online, which the Compliance Management and Organization Management role groups hold by default. Workspace roles don't grant it, and the warehouse Audit permission covers that warehouse's SQL audit logs only.", source=AUDIT, rev=2,
  why=["The Audit Logs role is what audit log search requires.", "Warehouse Audit covers one warehouse's SQL audit logs, not the Purview audit log.", "Workspace monitoring stores logs in an eventhouse; it grants no audit search.", "Capacity admins manage a capacity, not audit search."]),
Q('sec', 's', "Role SalesReaders has GRANT SELECT ON SCHEMA::sales in a warehouse. One contractor in the role must keep reading every sales table except sales.Commission, while the other members keep full access. What should you run?",
  ["DENY SELECT ON sales.Commission TO [contractor]", "REVOKE SELECT ON sales.Commission FROM [contractor]", "GRANT SELECT on each of the other sales tables TO [contractor]", "REVOKE SELECT ON SCHEMA::sales FROM [contractor]"],
  "A", "Object-level security in a Fabric warehouse uses GRANT, REVOKE and DENY. A DENY on the table to the contractor overrides the SELECT inherited from the role's schema grant. REVOKE only removes a permission granted to that principal at that scope, and the contractor has none on the table itself.", source=DENY, rev=2,
  why=["DENY overrides the schema grant he gets through the role.", "There's no table-level grant to him to revoke; the role's schema grant still applies.", "Grants add up: the role's grant on the schema still covers sales.Commission.", "The grant on the schema belongs to the role, not to the contractor, so there is nothing to revoke."]),
Q('sec', 's', "A sales semantic model passed the BI team's quality review. It must be shown to meet the organization's quality standards and to be ready for use across the organization, and only people approved by the Fabric admin may apply that mark. Which endorsement should you apply?",
  ["Certified", "Promoted", "Featured", "Master data"],
  "A", "Certified means an authorized reviewer found the item meets the organization's quality standards and is ready for use; only users the admin specifies can certify. Master data is also admin-restricted, but it marks a core source of business data, not a passed quality review. Anyone with write access can Promote.", source=ENDORSE,
  why=["Certified needs admin-authorized certifiers and signals a passed quality review.", "Promoted can be applied by item contributors.", "Featured is a home-page placement, not endorsement.", "Master data marks a core source of business data such as customer lists or product codes, not a passed quality review."]),
Q('sec', 's', "A finance partner must query only dbo.Invoices in warehouse WH_Fin. She must not see any other table in WH_Fin or any other item in the workspace. What should you do?",
  ["Share WH_Fin with no extra permissions; GRANT SELECT on the table", "Share WH_Fin with Read all data using SQL, so she can query in T-SQL", "Give her the Viewer role and GRANT SELECT on dbo.Invoices", "Share WH_Fin with Read all data using Apache Spark, for file reads"],
  "A", "Sharing a warehouse with no additional permissions gives only Read, which lets the user connect but not query any table until a T-SQL GRANT gives access to specific objects. Read all data using SQL (ReadData) opens every table and view, and a workspace role reaches every item in the workspace.", source=SHAREWH, rev=2,
  why=["Read lets her connect; the GRANT opens that one table.", "ReadData lets her read every table and view in WH_Fin.", "Viewer gives access to every item in the workspace.", "ReadAll exposes all the warehouse's files through OneLake."]),
Q('orch', 's', "A ForEach copies 40 tables from a source that can't handle concurrent queries. What should you change?",
  ["Select Sequential on the ForEach activity", "Set the batch count to 40", "Wrap the Copy activity in an Until loop", "Add a Wait activity before the ForEach"],
  "A", "Sequential runs one iteration at a time; otherwise ForEach runs iterations in parallel up to the batch count.", source=FOREACH,
  why=["One table at a time.", "A higher batch count increases parallelism.", "Until repeats until a condition; it doesn't serialize ForEach.", "Waiting before the loop doesn't change concurrency inside it."]),
Q('orch', 's', "In a pipeline, a Copy activity runs first and a Notebook activity follows when the Copy succeeds. A Teams activity comes after the Notebook. The team wants a message only when the Notebook ran and didn't work, not when the Copy failed and the Notebook never started. Which condition should connect the Notebook to the Teams activity?",
  ["Upon failure", "Upon completion", "Upon skip", "Upon success"],
  "A", "Upon failure runs the next activity only if the previous one ran and failed. When the Copy fails, the Notebook counts as skipped, not as failed, so no message is sent.", source=ACTS,
  why=["Runs only on failure.", "It also sends a message each time the Notebook succeeds.", "It sends the message in the other case: the Copy failed and the Notebook never started.", "Runs only on success."]),
Q('orch', 's', "Pipeline PL_Publish must start as soon as a Copy job in another workspace finishes a run. There must be no fixed schedule, and the Copy job must not be changed. What should you configure on PL_Publish?",
  ["A trigger on Fabric job events for that Copy job", "A schedule every five minutes that checks its status", "A trigger on OneLake file events in its destination", "An Invoke pipeline step at the end of the Copy job"],
  "A", "Pipeline event triggers can start a pipeline from file events, job events and workspace events. A job event trigger fires when the Copy job's run ends, with no schedule and no change to the Copy job. File events fire per file written, which can happen before the run has finished.", source=RUNS, rev=2,
  why=["Job events fire when the Copy job's run ends.", "Polling on a schedule is what must be avoided.", "File events fire per file, possibly before the run ends.", "A Copy job has no activities, and this would change it."]),
Q('orch', 'dd', "An If Condition must take its True branch only when the Copy activity named CopyOrders wrote at least one row. Complete the expression.\n```\n@{{1}}(activity('CopyOrders').output.{{2}}, 0)\n```",
  [["greater", "equals", "less", "greaterOrEquals"], ["rowsCopied", "filesWritten", "rowsRead", "rowsSkipped"]],
  "AA", "greater returns true when the first value is larger than the second; greaterOrEquals would also be true for 0 rows. The Copy activity's output reports rowsCopied, the number of rows written to the sink. rowsRead also counts rows that were read and then skipped, rowsSkipped counts only those, and filesWritten counts files, not rows.", source=COPYOUT, rev=2),

# ---------------- domain 2: ingest and transform
Q('load', 's', "FactSales has one row per order line. Analysts filter and group the lines by SalesOrderNumber, and the source holds nothing else about an order. Where should SalesOrderNumber go in the star schema?",
  ["Keep SalesOrderNumber as a column in FactSales", "In a DimSalesOrder table with a surrogate key", "In a junk dimension with the order flags", "In a second fact table at the order level"],
  "A", "An attribute that is needed for filtering but has nothing else to describe it is a degenerate dimension: it stays in the fact table. A dimension table of one column adds storage and clutter without adding information.", source=STAR, rev=2,
  why=["A degenerate dimension: the fact keeps the attribute used for filtering.", "A one-column dimension adds a join and storage with nothing to describe.", "Junk dimensions combine a few low-cardinality flags; every order has its own number.", "The lines would have no order number of their own to filter or group by."]),
Q('load', 's', "You load an orders table incrementally: each run takes the rows above the highest watermark value of the last run. Orders are added and later edited in the source. Which column should be the watermark?",
  ["LastModifiedUtc, set on every insert and update", "CreatedDate, set only when the row is inserted", "RowHash, calculated from all the other columns", "OrderId, an identity column that only grows"],
  "A", "The watermark must increase whenever a row changes; LastModifiedUtc captures inserts and updates. An identity column or a created date finds only the new rows.", source=INCR,
  why=["Moves forward on every change.", "Misses updates to existing rows.", "A hash shows that a row changed, but its values have no order over time.", "It finds new orders, but an edited order keeps its old id."]),
Q('load', 'order', "You load a daily file into a warehouse star schema. The staging table is empty when the load starts, and it must not hold the file's rows after the load ends. Put the steps in order.",
  ["Load the file into a staging table with COPY INTO", "Check staging row counts and reject bad rows", "Insert new and changed dimension rows", "Insert fact rows, looking up surrogate keys from the dimensions", "Truncate the staging table"],
  None, "Stage, validate, then dimensions before facts (facts need the surrogate keys), and empty staging last, because its rows must not stay after the load. Loads without that rule often truncate staging at the start instead.", rev=2,
  source="https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-load-tables"),
Q('load', 'm2', "A Copy job loads an Azure SQL table into a lakehouse table every hour. Rows are inserted and updated in the source but never deleted, each row has a LastModified datetime, and CDC isn't enabled. An updated row must replace its earlier version instead of appearing twice. Which two settings should you use? Each correct answer is part of the solution.",
  ["Incremental copy with LastModified as the incremental column", "The Merge update method, keyed on the table's primary key", "Full copy mode with the Append update method", "The Append update method with destination truncation enabled", "CDC-based incremental copy on the source table"],
  "AB", "Watermark-based incremental copy reads only rows inserted or updated since the last run. By default a Copy job appends, so an updated row would be added again; the Merge update method updates rows whose key already exists and inserts the rest.", source=COPYJOB, rev=2,
  why=["Each run reads only rows changed since the last run.", "Merge updates rows with a matching key instead of adding them.", "A full copy appends every row again each hour.", "Truncation only happens before the first full load; later runs still append.", "CDC-based copy needs change data capture enabled on the source."]),
Q('batch', 's', "A Delta table is stored in an ADLS Gen2 container and must stay there. Users have to query it from Spark and from the SQL analytics endpoint of a lakehouse. What should you create?",
  ["A OneLake shortcut in the lakehouse", "An external table in Spark with the ABFS path", "A mount of the container in a notebook", "A view with OPENROWSET in the endpoint"],
  "A", "Shortcuts reference external storage in place; Delta folders under Tables appear as tables, both in Spark and in the SQL analytics endpoint.", source=SHORTCUT,
  why=["No copy; data stays in ADLS.", "Spark can query it, but external Delta tables don't show in the SQL analytics endpoint.", "A mount works only inside the Spark session that made it.", "The view works in T-SQL, but Spark can't read views of the endpoint."]),
Q('batch', 's', "A partner drops a daily .zip archive of CSV files on an SFTP server. The CSV files inside must land unchanged in the lakehouse Files area, with no code and without parsing the CSV rows. What should you configure?",
  ["A Copy activity with Binary format and ZipDeflate compression on the source", "A Copy activity with DelimitedText format on both the source and destination", "A Copy activity with Binary format and no compression on either side", "A Dataflow Gen2 that reads the SFTP folder and writes to Files"],
  "A", "Binary format copies files as-is without parsing them, and source and destination must both use it. Setting the source compression type to ZipDeflate makes the copy write the extracted files; with no compression the archives would land still zipped.", source=BINARY, rev=2,
  why=["Binary skips parsing; ZipDeflate on the source extracts the archive.", "DelimitedText parses every row, which isn't wanted.", "Without decompression the archives land still zipped.", "Dataflow Gen2 parses data into tables; it doesn't move raw files."]),
Q('batch', 's', "You must load 2 TB of Parquet files from ADLS Gen2 into a lakehouse table once, quickly and with no code. What should you use?",
  ["A pipeline Copy activity", "A Dataflow Gen2 with Power Query steps", "A notebook with a pandas read loop", "An eventstream with a custom endpoint"],
  "A", "The Copy activity is built for high-throughput bulk movement without code.", source=COPYACT,
  why=["Bulk, scalable, no code.", "Dataflows suit transformation-heavy, smaller loads.", "pandas runs on one node and is code.", "Eventstreams are for event streams, not bulk files."]),
Q('batch', 's', "A workload needs multi-table transactions and full T-SQL DML (INSERT, UPDATE, DELETE) on relational data. Which store should you choose?",
  ["Warehouse", "Lakehouse SQL analytics endpoint", "Eventhouse", "Semantic model"],
  "A", "The warehouse supports T-SQL DML and multi-table transactions; the lakehouse SQL endpoint is read-only.", source=STORE,
  why=["Full DML with transactions.", "The SQL endpoint is read-only.", "Eventhouses use KQL and are optimized for append-heavy telemetry.", "Semantic models serve reports, not DML."]),
Q('xf', 's', "A customers DataFrame has mobile, home and office phone columns, and any of them can be NULL. You need one contact_phone column that holds the first non-NULL value, in that order. Which expression should you use?",
  ["F.coalesce('mobile', 'home', 'office')", "F.greatest('mobile', 'home', 'office')", "F.nvl2('mobile', 'home', 'office')", "F.first('mobile', ignorenulls=True)"],
  "A", "coalesce returns the first column that is not null, checking them in the order given. greatest returns the largest value, nvl2 only tests its first column, and first works down the rows of a group.", source=PYCOALESCE, rev=2,
  why=["Returns the first non-null value, in the order given.", "Returns the largest value, not the first available one.", "Returns home when mobile has a value, and office when it doesn't.", "An aggregate: the first non-null mobile over many rows, not over the columns of one."]),
Q('xf', 'dd', "List the customers with more than five orders in 2026. Complete the T-SQL.\n```sql\nSELECT CustomerId, COUNT(*) AS Orders\nFROM dbo.Orders\n{{1}} OrderDate >= '2026-01-01' AND OrderDate < '2027-01-01'\nGROUP BY CustomerId\n{{2}} COUNT(*) > 5;\n```",
  [["WHERE", "HAVING", "ON", "QUALIFY"], ["HAVING", "WHERE", "AND", "QUALIFY"]],
  "AA", "WHERE filters rows before they are grouped, so it restricts the orders to 2026. HAVING filters the groups after aggregation, so it can test COUNT(*); an aggregate can't appear in WHERE. QUALIFY comes later still and filters on the result of a window function, and there is none here.", source=HAVING, rev=2),
Q('xf', 's', "Telemetry(DeviceId, Timestamp, Temp) is in an eventhouse. For each device you need the total number of readings and, in the same row, how many of them were above 90. Which query should you use?",
  ["Telemetry | summarize Total = count(), Hot = countif(Temp > 90) by DeviceId", "Telemetry | where Temp > 90 | summarize Total = count(), Hot = count() by DeviceId", "Telemetry | summarize Total = count(), Hot = count() by DeviceId, Temp > 90", "Telemetry | summarize Total = count(), Hot = dcount(Temp) by DeviceId"],
  "A", "countif counts only the rows where its predicate is true, so it can sit next to count() in one summarize. Filtering first would make the total count only hot readings.", source=COUNTIF, rev=2,
  why=["countif counts the hot rows next to the overall count.", "Filtering first makes Total count only hot readings.", "Grouping by the predicate splits each device into two rows.", "dcount counts distinct temperatures, not hot readings."]),
Q('xf', 's', "Sales facts can arrive before their customer exists in dim_customer. Before each load you must list the fact rows whose customer_id has no match in dim_customer yet, keeping only the fact columns. Which join should you use?",
  ["facts.join(dim, 'customer_id', 'left_anti')", "facts.join(dim, 'customer_id', 'left_semi')", "facts.subtract(dim)", "facts.join(dim, 'customer_id', 'left_outer').filter(dim.customer_id.isNull())"],
  "A", "A left anti join returns the rows of the left DataFrame that have no match on the right, with the left columns only: exactly the early-arriving facts. A left semi join returns the opposite set, and a left outer join with a null filter needs one more step to remove the dimension's columns.", source=PYJOIN, rev=2,
  why=["Unmatched fact rows, fact columns only.", "Returns the facts that do have a customer.", "It compares whole rows, and the two tables have different columns.", "It finds the right rows, but adds the dimension's columns to them."]),
Q('stream', 's', "An eventstream must send error events to one eventhouse table and all other events to a lakehouse. What should you do?",
  ["Add two Filter operators on separate branches, each leading to its destination", "Add both destinations to the default stream, which splits the events between them", "Add a Manage fields operator to each branch, and remove the other branch's fields", "Add a Group by operator on the event type, with one destination for each group"],
  "A", "Eventstreams route content by branching the stream through operators such as Filter to different destinations. Without a filter, each branch carries all the events.", source=ESROUTE,
  why=["Content-based routing inside one eventstream.", "Each destination gets every event; nothing is split.", "It removes columns; all the events still go down both branches.", "Group by returns aggregates per time window, not the events themselves."]),
Q('stream', 's', "A structured streaming job runs on a schedule. Each run must process all data that arrived since the last run, then stop. Which trigger should you use?",
  ["trigger(availableNow=True)", "trigger(processingTime='1 minute')", "trigger(continuous='1 second')", "No trigger, with awaitTermination()"],
  "A", "availableNow processes everything available (in batches) and then stops, which suits scheduled incremental runs.", source=SS,
  why=["Process the backlog, then stop.", "Runs forever, every minute.", "Continuous mode runs forever with low latency.", "The default runs continuous micro-batches until stopped."]),
Q('stream', 's', "Other teams must be able to discover and consume your eventstream's cleaned events in the Real-Time hub. What should you add?",
  ["A derived stream after the transformation operators", "A custom endpoint after the transformation operators", "An endorsement on the eventstream's default stream", "A lakehouse destination after the operators"],
  "A", "A derived stream publishes the transformed stream so others can find and use it in the Real-Time hub. The default stream shows up there too, but with the raw events.", source=ES,
  why=["Publishes the processed stream.", "It gives one app a connection to read from; it isn't a stream listed in the hub.", "The default stream carries the raw events, not the cleaned ones.", "A lakehouse stores the events in a table; it doesn't publish a stream."]),
Q('stream', 's', "An eventstream sends readings to an eventhouse destination configured for Direct ingestion. You now need a Filter operator to drop test devices before the data reaches the eventhouse table. What should you do?",
  ["Add the Filter and an eventhouse destination in Event processing mode", "Keep Direct ingestion and filter the rows in the table's ingestion mapping", "Keep Direct ingestion and delete the test rows with a retention policy", "Keep Direct ingestion and add an update policy that drops the rows"],
  "A", "Direct ingestion sends events to the eventhouse without processing. To apply operators such as Filter first, the eventhouse destination must use Event processing before ingestion, added after the operator. Mappings, retention and update policies all act once the rows have already reached the table.", source=ESKQL, rev=2,
  why=["Event processing before ingestion is the mode for destinations fed by operators.", "Ingestion mappings map columns; they don't filter events.", "Retention deletes data by age, not by device.", "An update policy runs after rows land in the source table."]),

# ---------------- domain 3: monitor and optimize
Q('mon', 's', "Six nightly pipelines share one capacity, and the morning reports are sometimes late. For last night, you need to see which pipeline runs overlapped and which ran longest, side by side on a timeline. What should you use?",
  ["The Gantt view of pipeline runs in the Monitoring hub", "The compute page of the Capacity Metrics app", "The Spark UI of each notebook the pipelines run", "The Output tab of each pipeline in its editor"],
  "A", "The Monitoring hub's Gantt view draws each pipeline run as a bar, grouped by pipeline, with the bar's length showing the run's duration, so overlaps and delays stand out. The Capacity Metrics app shows capacity units consumed rather than run timelines.", source=HUBPL, rev=2,
  why=["Runs as bars per pipeline, sized by duration, to spot overlaps and delays.", "Shows capacity units consumed, not run timelines per pipeline.", "Shows Spark stages for one application, not pipeline runs.", "Shows one run at a time while you edit, not a comparison."]),
Q('mon', 's', "A capacity has been overloaded long enough that background jobs, such as scheduled pipelines, are now rejected. Which throttling stage is this?",
  ["Background rejection, after 24 hours of future capacity is consumed", "Background delay, after 10 minutes of future capacity is consumed", "Background rejection, after 60 minutes of future capacity is consumed", "Interactive rejection, after 24 hours of future capacity is consumed"],
  "A", "Stages: interactive delay (10 min), interactive rejection (60 min), background rejection (24 h). Background jobs are spread over 24 hours, so they are the last to be refused.", source=THROTTLE,
  why=["The last stage rejects background work.", "At 10 minutes interactive requests are delayed; there's no delay stage for background jobs.", "At 60 minutes only interactive requests are rejected; background jobs still run.", "Interactive rejection starts at 60 minutes and leaves background jobs alone."]),
Q('mon', 's', "Every night, several parent pipelines start child pipelines, and those run notebooks. One notebook run was slow, and you want to see in the Monitoring hub which pipeline run it belongs to. What should you do?",
  ["Turn on the Upstream run and Downstream runs columns", "Filter the run list by the submitter of the notebook run", "Sort the run list by start time and look one row up", "Turn on the Run kind column and look for the parent"],
  "A", "In the Monitoring hub, the Upstream run and Downstream runs columns (Column options) show the job that triggered each run and the jobs it triggered, so parent and child runs line up.", source=HUBPL, rev=2,
  why=["The hierarchical view shows each run's upstream and downstream runs.", "It lists all the runs of the same person or identity, whichever pipeline they belong to.", "Several pipelines run at once, so the row above can be from another one.", "It shows how a run was started, such as on a schedule, not by which run."]),
Q('mon', 's', "A user's ad hoc query on a warehouse has been running for two hours and is slowing the nightly load. You are workspace Admin and must stop it now. What should you do?",
  ["Find its session_id in sys.dm_exec_requests, then run KILL", "Find it in queryinsights.long_running_queries and cancel it", "Remove the user from the workspace so the query is cancelled", "Pause the capacity, then resume it after the load finishes"],
  "A", "sys.dm_exec_requests lists the requests running now with their session_id; KILL on that session cancels and rolls it back, and only a workspace Admin can run it. Query insights views hold the history of completed queries and can't cancel anything.", source=DMV, rev=2,
  why=["Live requests, then KILL on the session (Admin only).", "Query insights is history; it can't cancel a running query.", "Removing access doesn't end a session already running.", "Pausing the capacity stops every workload, including the load."]),
Q('err', 's', "LH_Gold in workspace WS-Gold has a shortcut, created with the default authentication, to a table in LH_Silver in workspace WS-Silver. An analyst who is a Contributor in WS-Gold, with no access to WS-Silver, gets an access error when she reads the shortcut table from a notebook. What should you do?",
  ["Give her read access to the target table in LH_Silver", "Give WS-Gold's workspace identity the Viewer role in WS-Silver", "Grant her ReadAll on LH_Gold so that it covers the shortcut", "Enable shortcut caching in WS-Gold's OneLake settings"],
  "A", "By default, a shortcut to another OneLake item in the same tenant passes on the identity of the calling user, who must have permission to read the target location. Only a shortcut created with delegated authentication uses another identity.", rev=3,
  source="https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcut-security",
  why=["Internal shortcuts check the caller's own permission on the target.", "The shortcut passes on her identity, not the workspace's.", "Permissions on the shortcut's lakehouse don't extend to the target.", "Caching applies to external shortcuts and doesn't change access."]),
Q('err', 's', "A pipeline loops over 12 source databases with a ForEach and, for each database, must loop over its tables. When you try to put a second ForEach inside the first one, the designer doesn't allow it. What should you do?",
  ["Move the table loop into a child pipeline and invoke it from the ForEach", "Replace the outer ForEach with an Until activity that contains the table loop", "Set the outer ForEach to Sequential so that a nested ForEach is accepted", "Use a Switch activity inside the ForEach to run the table copies"],
  "A", "A ForEach can't be nested inside another ForEach or an Until loop. The workaround is a two-level design: the outer loop calls a child pipeline, and the child holds the inner ForEach.", source=NESTED, rev=2,
  why=["Two levels: the outer loop calls a child pipeline with its own ForEach.", "A ForEach can't be nested inside an Until either.", "Sequential changes concurrency, not what the loop may contain.", "Switch branches on a value; it doesn't iterate."]),
Q('err', 's', "This statement fails in a Fabric warehouse:\n```sql\nALTER TABLE dbo.Orders ADD Channel varchar(20) NOT NULL DEFAULT 'web';\n```\nThe column must exist for every row, with 'web' for the existing orders. What should you do?",
  ["Add Channel as a nullable column, then UPDATE existing rows to 'web'", "Add a clustered index to dbo.Orders before running the ALTER TABLE", "Run the ALTER TABLE on the lakehouse SQL analytics endpoint instead", "Change varchar(20) to nvarchar(20) and run the statement again"],
  "A", "The warehouse supports only a subset of ALTER TABLE: ADD is allowed for nullable columns. Add the column as nullable and set its value for existing rows with UPDATE.", source=TSQLAREA, rev=2,
  why=["Nullable ADD is supported; UPDATE fills the existing rows.", "Indexes don't change which ALTER TABLE operations are allowed.", "The SQL analytics endpoint doesn't support altering tables.", "nvarchar isn't supported, and a NOT NULL column is still blocked."]),
Q('err', 's', "After running VACUUM with the default retention, a query using VERSION AS OF 40 fails. Version 40 is ten days old. Why?",
  ["VACUUM deleted the files version 40 needed", "VERSION AS OF only works on warehouse tables", "The transaction log was truncated by OPTIMIZE", "Time travel requires Z-ORDER on the table"],
  "A", "VACUUM removes unreferenced files older than the retention (7 days by default), so older versions can't be read.", source=VACUUM,
  why=["Files for old versions are gone.", "Delta time travel works on lakehouse tables.", "OPTIMIZE rewrites files; VACUUM deletes them.", "Z-ORDER is unrelated to time travel."]),
Q('opt', 's', "A Spark notebook rewrites the Gold sales table once a night, and Power BI reports in Direct Lake mode and SQL analytics endpoint queries read it hundreds of times a day. Its files are already a healthy size, and no single column dominates the query filters. Which write-time feature should you enable for this table?",
  ["V-Order", "Z-ORDER", "Auto-compaction", "Low shuffle merge"],
  "A", "V-Order is a write-time Parquet optimization that speeds up reads by Fabric engines.", source=VORDER,
  why=["Write-time optimization for Fabric readers.", "Z-ORDER co-locates values for data skipping.", "Auto-compaction combines small files.", "Low shuffle merge speeds MERGE operations."]),
Q('opt', 's', "A five-year Delta table is partitioned by event_date, and only the newest partition gets new small files each night. The nightly OPTIMIZE over the whole table now takes three hours. What should you do?",
  ["Run OPTIMIZE with a WHERE filter on recent event_date values", "Run VACUUM before OPTIMIZE to remove the older partitions", "Repartition the table by event_date and hour for smaller files", "Switch the job to OPTIMIZE ... ZORDER BY (event_date) instead"],
  "A", "OPTIMIZE accepts an optional partition predicate in a WHERE clause, so the nightly job can compact only the partitions that received new files instead of the whole table.", source=DELTAOPT, rev=2,
  why=["A partition predicate limits compaction to the partitions that changed.", "VACUUM deletes unreferenced files; it removes no partitions and doesn't speed OPTIMIZE.", "Finer partitions create even more small files.", "Z-ordering adds work and still covers the whole table."]),
Q('opt', 's', "A frequently run KQL query filters a 3-billion-row table with `where tolower(City) == \"lisbon\"`. City values are stored in mixed case. Which filter returns the same rows and follows KQL performance best practice?",
  ["where City =~ \"lisbon\"", "where City has \"lisbon\"", "where toupper(City) == \"LISBON\"", "where City == \"Lisbon\""],
  "A", "For case-insensitive comparisons, the KQL best practices recommend `Col =~ \"value\"` rather than applying tolower() to the column, which transforms every value before comparing. has looks for a term inside the value, and == compares the case too, so each returns other rows.", source=KQLBP, rev=2,
  why=["Case-insensitive equality without transforming every value.", "It's fast, but also returns longer values such as 'Lisbon Port'.", "toupper has the same per-row cost as tolower.", "It's fast, but misses values such as 'LISBON': == is case-sensitive."]),
Q('opt', 's', "A web app sends the same KQL query to an eventhouse every 30 seconds for about 50 users. Results up to five minutes old are acceptable, and each run uses a lot of CPU. What should you add to the query?",
  ["set query_results_cache_max_age = time(5m);", "A caching policy of five minutes on the table", "set notruncation; at the start of the query", "A retention policy of five minutes on the table"],
  "A", "With query_results_cache_max_age, an identical query within that age gets the cached result instead of running again, at the cost of some staleness. The caching policy decides which data stays in hot storage; it doesn't reuse results.", source=RESCACHE, rev=2,
  why=["Identical queries within five minutes return the cached result.", "Keeps data in hot storage; results are still recomputed.", "Lifts the result-size limit; it saves no work.", "Would delete data older than five minutes."]),
Q('opt', 'yn', "Click data lands as Delta tables in a lakehouse. An eventhouse joins it with live events through a OneLake shortcut, and those queries are slow. You enable query acceleration on the shortcut with a Hot period of 30 days. For each statement, select Yes if it is true.",
  ["Queries over the last 30 days of the shortcut data can perform close to data ingested into the eventhouse.", "You can now create an update policy or a materialized view on the accelerated shortcut.", "The cached and indexed data adds to the eventhouse's storage use and cost."],
  "YNY", "Query acceleration caches and indexes shortcut data as it lands in OneLake, for the number of days set by the Hot property, giving performance comparable to ingested data. Accelerated shortcuts still behave like external tables, so update policies and materialized views aren't supported, and the cached data is billed like native eventhouse storage.", source=QACCEL, rev=2,
  why=["Yes: accelerated data performs comparably to ingested data.", "No: accelerated shortcuts behave like external tables, without those features.", "Yes: it adds to storage consumption, like native tables."]),
]
