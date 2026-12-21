from common import Q

# Exam-level fallback source: these questions were written from the official skills outline and the
# Microsoft Fabric documentation. New questions must pass source="<specific docs URL>" to Q().
VERIFIED = "2026-12"
SOURCE = "https://learn.microsoft.com/credentials/certifications/resources/study-guides/dp-700"

TITLE = "Practice Exam 3"
CASE_NAME = "Northwind Manufacturing"
CASE = """
**Overview.** Northwind Manufacturing builds a Fabric medallion platform on an F64 capacity with Dev, Test and Prod workspaces linked by a deployment pipeline.

**Existing environment.**
- ERP data is in an on-premises Oracle database reachable through an on-premises data gateway. Each table has a LAST_UPDATE_DATE column. Today, nightly full loads take 6 hours.
- Silver transformations run in PySpark notebooks. The Gold layer is a warehouse loaded by T-SQL stored procedures.
- A Direct Lake semantic model reads from the Gold warehouse.

**Requirements.**
- A master pipeline runs: ingest -> transform -> load Gold -> refresh semantic model. Each step must start only if the previous one succeeded.
- If the transform step fails, an email must be sent to the data team and the pipeline run must be marked as failed.
- After a failure, operators must be able to restart from the step that failed instead of rerunning the whole pipeline.
- The nightly ingestion must be reduced to under 1 hour.
- Pipelines must connect to the Test warehouse when deployed to Test and to the Prod warehouse in Prod, without manual edits after deployment.
- Analysts query Gold with T-SQL and must not see the dbo.Employee.SalaryCost column.
"""

QS = [
Q('orch','s', "How should you meet the transform-failure requirement?",
  ["On the transform activity's 'On fail' path, add an Office 365 Outlook activity followed by a Fail activity","Set the transform retry count to 0","Add an If Condition at the start of the pipeline","Wrap the transform in a ForEach"],
  "A", "Handling the failure path swallows the error, so add a Fail activity to explicitly mark the run as failed after sending the email.", case=True),
Q('mon','s', "Which feature meets the restart requirement?",
  ["Rerun from failed activity in the monitoring hub","Deployment pipeline backward deployment to the Dev stage","Git revert","Re-create the pipeline trigger"],
  "A", "Pipeline runs can be rerun from the failed activity, skipping succeeded activities.", case=True),
Q('load','s', "How should you meet the ingestion duration requirement?",
  ["Use a watermark-based incremental load that filters on LAST_UPDATE_DATE greater than the last stored watermark","Add more gateway members and keep full loads","Mirror the Oracle tables using open mirroring with full snapshots every night","Increase the Copy activity timeout"],
  "A", "Loading only changed rows via the LAST_UPDATE_DATE watermark drastically reduces volume.", case=True),
Q('alm','s', "How should you meet the pipeline connection requirement across stages?",
  ["Store connection values per stage in a variable library and reference the variables in the pipelines","Use a deployment rule on the pipelines","Use a notebook parameter cell","Edit the pipeline JSON after each deployment"],
  "A", "Variable libraries hold value sets per stage that pipelines resolve at run time, making them stage-aware after deployment.", case=True),
Q('sec','s', "How should you meet the SalaryCost requirement?",
  ["GRANT SELECT on dbo.Employee with a column list excluding SalaryCost to the analysts role","Add a dynamic data mask with default()","Create a row-level security policy","Remove analysts from the workspace"],
  "A", "Column-level security hides the column entirely. Masking still reveals the column (obfuscated) and can be inferred.", case=True),
Q('orch','s', "Which activity should you use to refresh the Direct Lake semantic model as the last step?",
  ["Semantic model refresh activity","Web activity calling the Power BI REST API with a PAT","Stored procedure activity","Dataflow activity"],
  "A", "Pipelines have a native semantic model refresh activity.", case=True),

# ---- D1
Q('ws','yn', "A Fabric admin organizes workspaces by business area. Finance wants separate areas for Payables and Receivables inside it, one workspace is used by both Finance and Sales, and each area's lead should manage that area's settings. For each statement, select Yes if true.",
  ["A domain can contain subdomains.","A workspace can belong to multiple domains at the same time.","A Fabric admin can assign domain admins who manage domain settings."],
  "YNY", "Domains support subdomains; a workspace belongs to one domain; Fabric admins create domains and assign domain admins."),
Q('ws','s', "A custom Spark pool must scale between 1 and 10 nodes based on workload and release executors when idle within a job. Which two settings achieve this? (Pick the option that lists both.)",
  ["Autoscale and dynamic executor allocation","High concurrency and V-Order","Starter pool and native execution engine","Optimize write and autotune"],
  "A", "Autoscale adjusts node count; dynamic allocation scales executors within a session."),
Q('ws','s', "A notebook requires Spark runtime 2.0 while the workspace default is 1.3. Other notebooks must stay on 1.3. What should you do?",
  ["Create an environment with runtime 2.0 and attach it to that notebook","Change the workspace default runtime","Create a new capacity","Use %pip install pyspark==4.1"],
  "A", "Environments can set their own runtime and be attached per notebook.", source="https://learn.microsoft.com/en-us/fabric/data-engineering/runtime"),
Q('sec','s', "You share a warehouse with an external auditor who must only query data with T-SQL. Which permission option should you select when sharing?",
  ["Read all data using SQL (ReadData)","Read all OneLake data (ReadAll)","Build reports on the default semantic model","No additional permissions"],
  "A", "ReadData grants SELECT on all objects via SQL. ReadAll is for OneLake/Spark access."),
Q('sec','s', "Which function definition is valid for a warehouse row-level security predicate?",
  ["CREATE FUNCTION sec.fn_region(@Region AS VARCHAR(20)) RETURNS TABLE WITH SCHEMABINDING AS RETURN SELECT 1 AS ok WHERE @Region = USER_NAME() OR USER_NAME() = 'boss@contoso.com';","CREATE FUNCTION sec.fn_region() RETURNS INT AS BEGIN RETURN 1 END;","CREATE PROCEDURE sec.fn_region AS SELECT 1;","CREATE VIEW sec.fn_region AS SELECT * FROM dbo.Sales;"],
  "A", "RLS predicates are inline table-valued functions, typically WITH SCHEMABINDING, returning a row when access is allowed."),
Q('sec','s', "Phone numbers must display as XXX-XXX-1234 (last 4 digits visible). Which mask should you use?",
  ["partial(0,\"XXX-XXX-\",4)","email()","default()","random(1000,9999)"],
  "A", "partial(prefix, padding, suffix) exposes the first/last characters and pads the middle."),
Q('sec','yn', "A semantic model with salary data is labeled Highly Confidential. Analysts build reports on it and export them to Excel, and the HR lead asks whether the label by itself stops other employees from querying the warehouse table behind the model. For each statement, select Yes if true.",
  ["A label can be inherited by downstream items such as reports created from a labeled semantic model.","Sensitivity labels restrict who can query a warehouse table.","Labels persist when supported items are exported to files such as Excel or PDF."],
  "YNY", "Labels classify and protect exports and flow downstream; they don't replace permissions for query access."),
Q('alm','s', "You and a colleague edited the same notebook: you in your workspace, the colleague in Git. The source control pane shows a conflict. What is a supported way to resolve it?",
  ["Resolve the conflict in Git (e.g., merge in a branch/PR) or choose to revert/keep one version in the workspace, then update/commit","Delete the workspace","Deploy with the deployment pipeline","Disable Git sync for 24 hours"],
  "A", "Conflicts are resolved either in the workspace (choosing a version) or in Git, then synced."),
Q('alm','s', "In a deployment pipeline, a report in Test is paired with a semantic model that was also deployed to Test. What happens to the report's connection after deployment?",
  ["It autobinds to the Test semantic model","It stays bound to the Dev semantic model","It's disconnected and must be rebound manually","It binds to the Prod semantic model"],
  "A", "When dependent items exist in the target stage, deployment autobinds to them."),
Q('orch','s', "A pipeline must branch to one of four different notebooks based on the value of a parameter source_type. What is the cleanest activity to use?",
  ["Switch","Until","Nested If Conditions only","ForEach"],
  "A", "Switch routes to the case matching an expression value; nested Ifs work but are messier."),
Q('orch','yn', "A pipeline gets a load_date parameter from its trigger and keeps a file counter that a ForEach loop updates. When a file arrives late, a developer wants the run to change load_date halfway through. For each statement, select Yes if true.",
  ["A pipeline parameter value can be changed by a Set variable activity during the run.","A variable can be updated during a run.","Parameters can be supplied by a trigger or an Invoke pipeline activity."],
  "NYY", "Parameters are read-only for the run; variables are mutable; parameters are passed in at invocation."),
Q('orch','s', "Which expression returns 'full' when the parameter is_initial is true, otherwise 'incremental'?",
  ["@if(equals(pipeline().parameters.is_initial, true), 'full', 'incremental')","@iif(is_initial, 'full', 'incremental')","=IF(is_initial,'full','incremental')","@case(pipeline().parameters.is_initial)"],
  "A", "Pipeline expressions use @if(condition, trueValue, falseValue)."),

# ---- D2
Q('batch','s', "You must store raw images, PDFs and structured Delta tables together and process them with Spark. Which store should you use?",
  ["Lakehouse","Warehouse","Eventhouse","SQL database in Fabric"],
  "A", "Lakehouses store unstructured files and Delta tables, processed with Spark."),
Q('batch','s', "A large Dataflow Gen2 ingesting 200 million rows from Azure SQL is slow. You want to speed up ingestion without rewriting it. What should you enable?",
  ["Fast copy in the dataflow","Incremental refresh with no filter","Query folding off","A smaller staging lakehouse"],
  "A", "Fast copy uses the pipeline Copy backend for large ingestion in Dataflow Gen2."),
Q('batch','s', "A pipeline Copy activity loads a daily extract into a lakehouse table. Each run should replace the table's contents. Which table action should you use?",
  ["Overwrite","Append","Upsert by key with no key","None"],
  "A", "Overwrite replaces the table; Append adds rows."),
Q('batch','s', "You need a zero-copy, point-in-time copy of a warehouse table for testing. What should you use?",
  ["CREATE TABLE dbo.Sales_test AS CLONE OF dbo.Sales;","SELECT * INTO dbo.Sales_test FROM dbo.Sales;","COPY INTO dbo.Sales_test","A shortcut"],
  "A", "Table clones reference the same underlying files (metadata copy) without duplicating data."),
Q('load','s', "You implement SCD Type 1 for dbo.DimProduct in a warehouse from stg.Product. Which statement is correct?",
  ["MERGE dbo.DimProduct AS t USING stg.Product AS s ON t.ProductCode = s.ProductCode WHEN MATCHED THEN UPDATE SET t.Name = s.Name WHEN NOT MATCHED THEN INSERT (ProductCode, Name) VALUES (s.ProductCode, s.Name);","INSERT INTO dbo.DimProduct SELECT * FROM stg.Product;","TRUNCATE TABLE stg.Product;","UPDATE dbo.DimProduct SET IsCurrent = 0;"],
  "A", "Type 1 overwrites attributes in place for matched keys and inserts new ones."),
Q('load','s', "In PySpark you must assign new surrogate keys to new dimension rows, continuing after the current max key in the table. Which approach is correct?",
  ["max_key + row_number() over an ordered window applied to the new rows","monotonically_increasing_id() alone","uuid() converted to int","hash(business_key) % 1000"],
  "A", "row_number() gives consecutive integers; offset by the current max key. monotonically_increasing_id isn't consecutive."),
Q('load','s', "Late-arriving facts for 2026-12-01 must be reprocessed. You want to overwrite only that date's data in a Delta table partitioned by date. What should you use?",
  ["df.write.mode('overwrite').option('replaceWhere', \"date = '2026-12-01'\").saveAsTable('fact')","df.write.mode('overwrite').saveAsTable('fact')","VACUUM fact","df.write.mode('append')"],
  "A", "replaceWhere overwrites only rows matching the predicate."),
Q('xf','s', "You need to compare each reading with the previous reading for the same sensor. Which window function should you use?",
  ["lag('value').over(Window.partitionBy('sensor').orderBy('ts'))","lead('value') without partition","first('value')","sum('value').over(Window.partitionBy('sensor'))"],
  "A", "lag returns the previous row's value within the ordered partition."),
Q('xf','s', "In KQL you must keep every Orders row and add the Customer name where a match exists. Which join should you use?",
  ["Orders | join kind=leftouter Customers on CustomerId","Orders | join kind=inner Customers on CustomerId","Orders | join kind=innerunique Customers on CustomerId","Orders | union Customers"],
  "A", "leftouter keeps all left rows. The default innerunique dedupes left keys and drops non-matches."),
Q('xf','s', "In a warehouse you need to list distinct customers whose latest order is pending. Which construct correctly gets each customer's latest order?",
  ["ROW_NUMBER() OVER (PARTITION BY CustomerId ORDER BY OrderDate DESC) and filter = 1","GROUP BY OrderDate","SELECT TOP 1 * FROM Orders","DISTINCT OrderId"],
  "A", "ROW_NUMBER partitioned by customer ordered by date desc identifies the latest order."),
Q('stream','s', "Inserts and updates in an Azure SQL Database must flow as events into an eventstream with no code. Which source should you add?",
  ["Azure SQL Database CDC connector","Custom endpoint called by the SQL database","Sample data","Azure Blob Storage events"],
  "A", "Eventstream supports CDC sources for Azure SQL DB, PostgreSQL, MySQL and Cosmos DB."),
Q('stream','s', "In an eventstream you need to drop the column RawPayload and cast Temp to a double before sending to the eventhouse. Which operator should you use?",
  ["Manage fields","Filter","Union","Expand"],
  "A", "Manage fields lets you add, remove, rename and change data types of fields."),
Q('stream','s', "A streaming job should process all data that has arrived since the last run and then stop, run on a schedule. Which trigger should you use?",
  ["trigger(availableNow=True)","trigger(continuous='1 second')","trigger(processingTime='10 seconds')","No trigger"],
  "A", "availableNow processes all available data (in multiple batches) and stops, ideal for scheduled incremental runs."),
Q('stream','s', "Data in a KQL database must also be readable by Spark notebooks and lakehouses without duplicating ingestion pipelines. What should you enable?",
  ["OneLake availability for the table","A caching policy","An update policy","Continuous export to an external SQL table"],
  "A", "OneLake availability exposes eventhouse data as Delta in OneLake for other engines."),

# ---- D3
Q('mon','s', "A Dataflow Gen2 refresh partially failed. You need to see which query/table failed and the error details. Where should you look?",
  ["The dataflow's refresh history, drilling into the run's per-table activities","The Capacity Metrics app","Query insights","Git history"],
  "A", "Dataflow refresh history shows per-table/activity status, duration and error messages."),
Q('mon','s', "You need to know how many rows were read and written and the throughput of a Copy activity run. Where is this shown?",
  ["The Copy activity run details/output in the pipeline run view","The lakehouse SQL endpoint","OneLake catalog","Workspace settings"],
  "A", "Copy activity run details show rows read/written, data volume, duration and throughput."),
Q('mon','s', "You want an alert whenever any pipeline in a workspace fails, without editing each pipeline. What should you use?",
  ["An Activator rule on Fabric job events from the Real-Time hub","A Teams activity in every pipeline","Scheduled refresh notifications","Capacity Metrics app"],
  "A", "Job events in the Real-Time hub can drive Activator alerts on job failures across items."),
Q('err','s', "A nightly pipeline Copy activity from on-premises Oracle fails with 'The gateway is either offline or could not be reached'. What should you check?",
  ["That the gateway machine and service are running and connected, and the connection uses that gateway","The lakehouse V-Order setting","The warehouse statistics","The Spark pool size"],
  "A", "Gateway offline errors are resolved on the gateway host/cluster."),
Q('err','s', "A Dataflow Gen2 refresh fails writing to an existing lakehouse table because a source column changed from integer to text. What should you do?",
  ["Fix the column type in the query or adjust the destination column mapping/schema settings","Increase the gateway timeout","Disable staging","Add a Wait activity"],
  "A", "Destination schema mismatches are fixed by aligning the query output types with the destination schema (or using dynamic schema)."),
Q('err','s', "After you updated a library in the workspace environment, a notebook fails with an ImportError from a dependency. What should you do?",
  ["Pin compatible library versions in the environment and republish it","Switch to the Starter pool","Clear the notebook outputs","Disable high concurrency"],
  "A", "Dependency conflicts are resolved by pinning compatible versions in the environment."),
Q('err','s', "A KQL query returns an error that the result set exceeded limits (over 500,000 rows / 64 MB). What should you do first?",
  ["Filter and aggregate (summarize/take) to return less data","Increase the hot cache","Enable OneLake availability","Add an update policy"],
  "A", "Query result truncation limits are best addressed by reducing results; notruncation is a last resort."),
Q('err','s', "Two eventstreams read the same Event Hub and one shows intermittent receiver errors (epoch/consumer conflicts). What should you change?",
  ["A dedicated consumer group per eventstream","Lower the eventstream throughput setting to Low","Change the destination to a lakehouse","Disable the Activator"],
  "A", "Each reader should use its own consumer group to avoid receiver conflicts."),
Q('err','s', "A T-SQL query in Warehouse A joins a table in Warehouse B in another workspace using a three-part name and fails with 'Invalid object name'. What should you do?",
  ["Create a shortcut to B's table in a lakehouse in A's workspace (or move items into the same workspace)","Use a four-part name with a linked server","Grant CONTROL on B","Enable V-Order"],
  "A", "Cross-database queries work within the same workspace; use shortcuts to bring other workspaces' data in."),
Q('opt','yn', "A lakehouse table is slow in Direct Lake reports and keeps old files from many overwrites. An analyst who doesn't write Spark code wants to fix both from the lakehouse UI and keep the table readable by every engine. For each statement, select Yes if true.",
  ["You can run OPTIMIZE with V-Order from the table maintenance dialog.","You can run VACUUM with a retention threshold from the same dialog.","Table maintenance rewrites the data into CSV format."],
  "YYN", "The lakehouse maintenance dialog offers optimize (optional V-Order) and vacuum with retention; files stay Parquet/Delta."),
Q('opt','s', "A notebook reads the same filtered DataFrame in five subsequent actions, recomputing it each time. What should you do?",
  ["df.cache() (or persist) before the actions","Increase shuffle partitions","Call collect() first","Use coalesce(1)"],
  "A", "Caching avoids recomputing the lineage for each action."),
Q('opt','s', "A Spark job creates thousands of tiny shuffle partitions for small data. What should you do?",
  ["Enable AQE partition coalescing and/or reduce spark.sql.shuffle.partitions","Disable AQE","Increase executor cores to 1","Use broadcast for both sides"],
  "A", "AQE coalesces small shuffle partitions; fewer shuffle partitions reduce overhead for small data."),
Q('opt','s', "A pipeline runs three independent Copy activities chained one after another (on success). Total time is too long. What should you do?",
  ["Remove the dependencies so the three Copy activities run in parallel","Add Wait activities","Put them in a sequential ForEach","Increase retry interval"],
  "A", "Independent activities without dependencies run concurrently."),
Q('opt','s', "Which change most improves this KQL query performance?\n```\nLogs | where Message contains \"timeout\" | where Timestamp > ago(1d)\n```",
  ["Filter on Timestamp first and use has instead of contains: Logs | where Timestamp > ago(1d) | where Message has \"timeout\"","Add | order by Timestamp","Use tolower(Message)","Add | take 1000000"],
  "A", "Time filters prune extents early; has uses the term index, unlike contains."),
Q('opt','s', "An eventstream with a high event rate shows backlog and increasing latency. What setting can you raise to increase throughput?",
  ["The eventstream's event throughput level (e.g., Medium/High)","The hot cache period","The number of Activator rules","The workspace license mode"],
  "A", "Eventstream settings include an event throughput level that scales its processing capacity."),
Q('batch','m2', "Partner files sit in an ADLS Gen2 container and an Amazon S3 bucket, and operational data sits in SQL Server and Azure SQL Database. A lakehouse must expose data without copying it, through shortcuts wherever possible. Which two sources can a OneLake shortcut point to? Each correct answer is a complete solution.",
  ["Azure Data Lake Storage Gen2","Amazon S3","An on-premises SQL Server table","An Azure SQL Database table","A Power BI semantic model"],
  "AB", "Shortcut targets include OneLake, ADLS Gen2, Azure Blob, S3, S3-compatible, GCS and Dataverse. Databases are brought in with mirroring instead."),
Q('xf','s', "An eventhouse table has a dynamic column Payload such as {\"temp\": 21.5, \"unit\": \"C\"}. You need temp as a real number. Which KQL should you use?",
  ["T | extend Temp = toreal(Payload.temp)","T | extend Temp = Payload['temp'] as real","T | parse Payload with temp","T | project Temp = todouble(Payload)"],
  "A", "Access dynamic properties with dot/bracket notation and cast with toreal()/todouble()."),
Q('mon','m2', "Users say the warehouse is slow at this moment. You need the queries that are executing now and the sessions and logins behind them, not last week's history. Which two views should you query? Each correct answer is part of the solution.",
  ["sys.dm_exec_requests","sys.dm_exec_sessions","queryinsights.exec_requests_history","queryinsights.frequently_run_queries","sys.dm_db_index_usage_stats"],
  "AB", "The DMVs show live activity; queryinsights views are historical."),
]

# Interactive-format questions (ordering, dropdowns in code), each with its own source.
from formats import FOR_EXAM
QS += FOR_EXAM(3)

# Dropped to keep the exam at 50 questions after the format questions were added (overlapping topics).
DROP = [13, 27, 30]
