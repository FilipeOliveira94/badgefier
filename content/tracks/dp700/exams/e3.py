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
  "A", "The 'On fail' path of the transform runs only when that step fails: the Outlook activity sends the email, and Fail then ends the run as failed. The order matters, because nothing that follows Fail on success can run.", case=True),
Q('mon','s', "Which feature meets the restart requirement?",
  ["Rerun from failed activity in the monitoring hub", "An Until activity around each of the four steps", "An Upon Failure path from each of the four steps", "A retry count and interval on every activity"],
  "A", "Pipeline runs can be rerun from the failed activity, skipping succeeded activities. Retries, an Until activity and Upon Failure paths only act while the run is still going.", case=True),
Q('load','s', "During the day, the ERP both adds rows and changes existing ones. How should you meet the ingestion duration requirement?",
  ["Use a watermark-based incremental load that filters on LAST_UPDATE_DATE greater than the last stored watermark","Add more gateway members and keep full loads","Mirror the Oracle tables using open mirroring with full snapshots every night","Increase the Copy activity timeout"],
  "A", "Reading only the rows whose LAST_UPDATE_DATE is later than the stored watermark covers both new and changed rows and drastically reduces the volume. A key-based watermark misses changes, and a full load reads everything however it is written.", case=True),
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
Q('orch','s', "A pipeline receives the parameter source_type, whose value is csv, json, xml or api. Each value needs its own notebook, and any other value must run an error notebook. Which one activity should hold the five notebooks?",
  ["Switch", "Filter", "If Condition", "ForEach"],
  "A", "Switch compares an expression with a list of cases and runs the activities of the case that matches, or the default case when none does. If Condition can only tell two outcomes apart."),
Q('orch','yn', "A pipeline gets a load_date parameter from its trigger and keeps a file counter that a ForEach loop updates. When a file arrives late, a developer wants the run to change load_date halfway through. For each statement, select Yes if true.",
  ["A pipeline parameter value can be changed by a Set variable activity during the run.","A variable can be updated during a run.","Parameters can be supplied by a trigger or an Invoke pipeline activity."],
  "NYY", "Parameters are read-only for the run; variables are mutable; parameters are passed in at invocation."),
Q('orch','s', "Which expression returns 'full' when the parameter is_initial is true, otherwise 'incremental'?",
  ["@if(equals(pipeline().parameters.is_initial, true), 'full', 'incremental')","@iif(is_initial, 'full', 'incremental')","=IF(is_initial,'full','incremental')","@case(pipeline().parameters.is_initial)"],
  "A", "Pipeline expressions use @if(condition, trueValue, falseValue)."),

# ---- D2
Q('batch','s', "Engineers use PySpark to extract tables from scanned PDFs. They want the PDFs and the resulting Delta tables in the same item, and analysts will query the tables with T-SQL. Which store should you use?",
  ["Lakehouse", "Warehouse", "Eventhouse", "SQL database in Fabric"],
  "A", "A lakehouse has a Files folder for unstructured data and a Tables folder for Delta tables. Spark reads and writes both, and the SQL analytics endpoint lets analysts read the tables with T-SQL."),
Q('batch','s', "A large Dataflow Gen2 ingesting 200 million rows from Azure SQL is slow. You want to speed up ingestion without rewriting it. What should you enable?",
  ["Fast copy in the dataflow","Incremental refresh with no filter","Query folding off","A smaller staging lakehouse"],
  "A", "Fast copy uses the pipeline Copy backend for large ingestion in Dataflow Gen2."),
Q('batch','s', "Every night the source sends the complete product list, and a Copy activity loads it into a lakehouse table. Products that are no longer in the list must disappear from the table. Which table action should you use?",
  ["Overwrite", "Append", "Upsert on ProductId", "Append with a partition by date"],
  "A", "Overwrite replaces the table's contents with the new list, so products missing from it are gone. Upsert only inserts and updates, and Append only adds rows."),
Q('batch','s', "You need a zero-copy, point-in-time copy of a warehouse table for testing. What should you use?",
  ["CREATE TABLE dbo.Sales_test AS CLONE OF dbo.Sales;","SELECT * INTO dbo.Sales_test FROM dbo.Sales;","COPY INTO dbo.Sales_test","A shortcut"],
  "A", "Table clones reference the same underlying files (metadata copy) without duplicating data."),
Q('load','s', "You implement SCD Type 1 for dbo.DimProduct in a warehouse from stg.Product. Which statement is correct?",
  ["MERGE dbo.DimProduct AS t USING stg.Product AS s ON t.ProductCode = s.ProductCode WHEN MATCHED THEN UPDATE SET t.Name = s.Name WHEN NOT MATCHED THEN INSERT (ProductCode, Name) VALUES (s.ProductCode, s.Name);","INSERT INTO dbo.DimProduct SELECT * FROM stg.Product;","TRUNCATE TABLE stg.Product;","UPDATE dbo.DimProduct SET IsCurrent = 0;"],
  "A", "Type 1 overwrites attributes in place for matched keys and inserts new ones. A previous-value column is Type 3, and an IsCurrent flag with a new row for each version is Type 2."),
Q('load','s', "In PySpark you must assign new surrogate keys to new dimension rows, continuing after the current max key in the table. Which approach is correct?",
  ["max_key + row_number() over an ordered window applied to the new rows","monotonically_increasing_id() alone","uuid() converted to int","hash(business_key) % 1000"],
  "A", "row_number() gives consecutive integers; offset by the current max key. monotonically_increasing_id isn't consecutive."),
Q('load','s', "Late-arriving facts for 2026-12-01 must be reprocessed. You want to overwrite only that date's data in a Delta table partitioned by date. What should you use?",
  ["df.write.mode('overwrite').option('replaceWhere', \"date = '2026-12-01'\").saveAsTable('fact')","df.write.mode('overwrite').saveAsTable('fact')","VACUUM fact","df.write.mode('append')"],
  "A", "replaceWhere overwrites only rows matching the predicate."),
Q('xf','s', "You need to compare each reading with the previous reading for the same sensor. Which window function should you use?",
  ["lag('value').over(Window.partitionBy('sensor').orderBy('ts'))", "lead('value').over(Window.partitionBy('sensor').orderBy('ts'))", "lag('value').over(Window.orderBy('ts'))", "lag('value').over(Window.partitionBy('sensor').orderBy(desc('ts')))"],
  "A", "lag returns the previous row's value within the ordered partition, so the window needs one partition per sensor and an ascending timestamp. lead looks at the next row, and so does lag over a descending order."),
Q('xf','s', "In KQL you must keep every Orders row and add the Customer name where a match exists. Which join should you use?",
  ["Orders | join kind=leftouter Customers on CustomerId", "Customers | join kind=leftouter Orders on CustomerId", "Orders | join Customers on CustomerId", "Orders | join kind=leftsemi Customers on CustomerId"],
  "A", "leftouter keeps all rows of the left table, which is Orders here. The default innerunique dedupes left keys and drops non-matches."),
Q('xf','s', "In a warehouse you need to list distinct customers whose latest order is pending. Which construct correctly gets each customer's latest order?",
  ["ROW_NUMBER() OVER (PARTITION BY CustomerId ORDER BY OrderDate DESC) and filter = 1","GROUP BY OrderDate","SELECT TOP 1 * FROM Orders","DISTINCT OrderId"],
  "A", "ROW_NUMBER partitioned by customer ordered by date desc identifies the latest order."),
Q('stream','s', "Inserts and updates in an Azure SQL Database must flow as events into an eventstream with no code. Which source should you add?",
  ["Azure SQL Database CDC connector", "Azure Event Hubs fed by the database", "SQL Server on VM DB CDC connector", "OneLake events on a mirrored copy of the database"],
  "A", "Eventstream has a CDC connector for each supported database, such as Azure SQL Database, PostgreSQL, MySQL and Cosmos DB. It takes a snapshot and then sends each row change as an event, with no code."),
Q('stream','s', "Sensor events reach an eventstream with an unused RawPayload field and with Temp as text. The eventhouse must receive Temp as a number and no RawPayload. Which operator should you add?",
  ["Manage fields", "Filter", "Aggregate", "Expand"],
  "A", "Manage fields lets you add, remove, rename and change data types of fields. Filter works on whole events, not on their fields."),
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
Q('mon','s', "The nightly load of a warehouse took an hour longer than usual. You want to compare its rows read, rows written and throughput with the night before. Where do you find these numbers for each run?",
  ["The Copy activity run details/output in the pipeline run view","The lakehouse SQL endpoint","OneLake catalog","Workspace settings"],
  "A", "Copy activity run details show rows read/written, data volume, duration and throughput. The monitoring hub and the Gantt view stop at status and duration."),
Q('mon','s', "You want an alert whenever any pipeline in a workspace fails, without editing each pipeline. What should you use?",
  ["An Activator rule on Fabric job events from the Real-Time hub","A Teams activity in every pipeline","Scheduled refresh notifications","Capacity Metrics app"],
  "A", "Job events in the Real-Time hub can drive Activator alerts on job failures, with no change to the pipelines. Workspace item events and capacity events come from the same hub, but report other things."),
Q('err','s', "Two items read the same on-premises Oracle table every night, with the same Oracle account but through different gateways. Last night the dataflow succeeded, and the pipeline's Copy activity failed before it read a row. What should you check first for the Copy activity?",
  ["That the gateway machine and service are running and connected, and the connection uses that gateway","The lakehouse V-Order setting","The warehouse statistics","The Spark pool size"],
  "A", "The dataflow's success rules out the database and the account. What only the Copy activity uses is its own gateway, so check that it is online and that the connection is bound to it."),
Q('err','s', "A Dataflow Gen2 has loaded an existing lakehouse table for months. Since the source started to send OrderNo as text, such as '10482', the refresh fails when it writes. Reports need OrderNo to stay an integer. What should you do?",
  ["Fix the column type in the query or adjust the destination column mapping/schema settings","Increase the gateway timeout","Disable staging","Add a Wait activity"],
  "A", "Set the column back to a whole number in the query, so its output matches the destination table. A dynamic schema would also end the error, but by changing the table to text."),
Q('err','s', "All notebooks of a workspace use the same environment. After you updated one of its libraries, every new session fails with an ImportError, because the library needs another version of a package that is also in the environment. How do you fix it for all notebooks?",
  ["Pin compatible library versions in the environment and republish it","Switch to the Starter pool","Clear the notebook outputs","Disable high concurrency"],
  "A", "Dependency conflicts are resolved by pinning compatible versions in the environment and publishing it again, which reaches every notebook that uses it. Files in the environment's Resources folder aren't installed as libraries."),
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
Q('opt','s', "Three Copy activities load unrelated tables, and each is linked to the next by 'On success'. The run takes as long as the three copies together, but it should take only as long as the slowest one. What should you do?",
  ["Remove the dependencies so the three Copy activities run in parallel","Add Wait activities","Put them in a sequential ForEach","Increase retry interval"],
  "A", "Activities without dependencies between them start at the same time, so the run lasts as long as the longest copy. 'On completion' also makes an activity wait, whatever the result of the one before."),
Q('opt','s', "Which change most improves this KQL query performance?\n```\nLogs | where Message contains \"timeout\" | where Timestamp > ago(1d)\n```",
  ["Filter on Timestamp first and use has instead of contains: Logs | where Timestamp > ago(1d) | where Message has \"timeout\"","Add | order by Timestamp","Use tolower(Message)","Add | take 1000000"],
  "A", "Time filters prune extents early; has uses the term index, unlike contains and contains_cs, which look for the text inside every value."),
Q('opt','s', "An eventstream with a high event rate shows backlog and increasing latency. What setting can you raise to increase throughput?",
  ["The eventstream's event throughput level (e.g., Medium/High)","The hot cache period","The number of Activator rules","The workspace license mode"],
  "A", "Eventstream settings include an event throughput level that scales its processing capacity."),
Q('batch','m2', "Partner files sit in an ADLS Gen2 container and an Amazon S3 bucket, and operational data sits in SQL Server and Azure SQL Database. A lakehouse must expose data without copying it, through shortcuts wherever possible. Which two sources can a OneLake shortcut point to? Each correct answer is a complete solution.",
  ["Azure Data Lake Storage Gen2","Amazon S3","An on-premises SQL Server table","An Azure SQL Database table","A Power BI semantic model"],
  "AB", "Shortcut targets include OneLake, ADLS Gen2, Azure Blob, S3, S3-compatible, GCS and Dataverse. Databases are brought in with mirroring instead."),
Q('xf','s', "An eventhouse table has a dynamic column Payload such as {\"temp\": 21.5, \"unit\": \"C\"}. You need temp as a real number. Which KQL should you use?",
  ["T | extend Temp = toreal(Payload.temp)","T | extend Temp = Payload['temp'] as real","T | parse Payload with temp","T | project Temp = todouble(Payload)"],
  "A", "Access dynamic properties with dot/bracket notation and cast with toreal()/todouble()."),
Q('mon','m2', "Users say the warehouse is slow at this moment. As a workspace admin, you need the queries that are running now and the login behind each one. Which two views should you query? Each correct answer is part of the solution.",
  ["sys.dm_exec_requests", "sys.dm_exec_sessions", "queryinsights.exec_requests_history", "queryinsights.long_running_queries", "sys.dm_exec_connections"],
  "AB", "sys.dm_exec_requests lists the active requests, and sys.dm_exec_sessions gives the login of each session; join them on session_id. The queryinsights views are historical."),
]

# Interactive-format questions (ordering, dropdowns in code), each with its own source.
from formats import FOR_EXAM
QS += FOR_EXAM(3)

# Dropped to keep the exam at 50 questions after the format questions were added (overlapping topics).
DROP = [13, 27, 30]
