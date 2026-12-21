from common import Q

# Questions in the real exam's interactive formats (ordering, dropdowns in code, choose-two),
# appended to exams 1-5 by FOR_EXAM. Earlier this was a separate 'Practice Exam 6'.
MV = "https://learn.microsoft.com/en-us/kusto/management/materialized-views/materialized-view-use-cases?view=microsoft-fabric"
CDC = "https://learn.microsoft.com/en-us/fabric/data-factory/cdc-copy-job"
BRANCH = "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/manage-branches"
WM = "https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse"
SS = "https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html"
RLS = "https://learn.microsoft.com/en-us/sql/relational-databases/security/row-level-security"
DELTA = "https://docs.delta.io/latest/delta-update.html"
ARGMAX = "https://learn.microsoft.com/en-us/kusto/query/arg-max-aggregation-function?view=microsoft-fabric"
PIPE = "https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/datapipeline-definition"
WIN = "https://spark.apache.org/docs/latest/sql-ref-syntax-qry-select-window.html"
INC = "https://learn.microsoft.com/en-us/fabric/data-factory/incremental-copy-job"

_ALL = [
# ---- scenario singles
Q('xf', 's', "Player telemetry lands in an eventhouse table PlayerEvents (UserId, Timestamp, Status). Devices resend events, so the same state appears several times per user. Dashboards must always show each user's latest state without deduplicating at query time. What should you create?",
  ["A materialized view over PlayerEvents: summarize arg_max(Timestamp, *) by UserId", "An update policy that drops the Status column", "A stored function that runs distinct * when a dashboard loads", "A retention policy of one day on PlayerEvents"],
  "A", "A materialized view with arg_max per key keeps the latest record per user incrementally, so dashboards read it without deduplicating at query time.", source=MV,
  why=["Maintained incrementally; dashboards read the latest row per user.", "Dropping a column doesn't deduplicate.", "Deduplicating at query time is what must be avoided.", "Retention deletes data; it doesn't deduplicate."]),
Q('batch', 's', "An Azure SQL Database table has change data capture enabled; rows are inserted, updated and deleted. A lakehouse copy must stay correct, including deleted rows, with the least development effort. What should you use?",
  ["A Copy job using CDC-based incremental copy", "A Copy job using watermark-based incremental copy on a LastModified column", "A Dataflow Gen2 with Append as the update method", "A OneLake shortcut to the Azure SQL Database"],
  "A", "CDC in Copy job replicates inserts, updates and deletes automatically. Watermark copies only see rows whose watermark column changed, so deletes are missed.", source=CDC,
  why=["CDC replicates inserts, updates and deletes with no code.", "Watermarks never see deleted rows.", "Append can't apply updates or deletes.", "Shortcuts don't target SQL databases."]),
Q('alm', 's', "A shared Dev workspace is connected to the main branch of an Azure DevOps repo. Each engineer must work on features in isolation from that workspace and merge through pull requests. What should engineers do?",
  ["Branch out to a feature workspace, then merge by pull request", "Each engineer commits directly to main from the shared Dev workspace", "Copy Dev into a personal stage with a deployment pipeline", "Export items as files and email them for review"],
  "A", "Branching out creates a feature branch and a workspace connected to it; changes return to main through a pull request.", source=BRANCH,
  why=["Feature branch + its own workspace, merged by PR.", "No isolation and no review.", "Deployment pipelines promote stages; they don't isolate developers.", "Emailing files isn't source control."]),

# ---- ordering
Q('load', 'order', "You build a watermark-based incremental copy pipeline. Put the activities in the order they run.",
  ["Create the watermark table and seed it with an initial value",
   "Lookup: read the old watermark and the new watermark (max modified time in the source)",
   "Copy: copy rows changed after the old watermark and up to the new one",
   "Stored procedure: write the new watermark to the watermark table"],
  None, "The watermark table must exist with a starting value before anything reads it. Then look up where you stopped last time and where you'll stop now, copy the range in between, and store the new position only after the copy succeeds.", source=WM, rev=2),
Q('alm', 'order', "An engineer develops a feature in isolation and gets it into the shared Dev workspace. Put the steps in order.",
  ["Branch out to a new workspace from the source control pane",
   "Make and test the changes in the new workspace",
   "Commit the changes to the feature branch",
   "Create a pull request and merge it into main",
   "Update the shared Dev workspace from Git"],
  None, "Branch out, work, commit to the feature branch, merge through a PR, then Update the workspace connected to main so it picks up the merge.", source=BRANCH),
Q('stream', 'order', "You write a Spark structured streaming job that counts events per 5-minute window and tolerates 10 minutes of lateness. Put the calls in order.",
  ["spark.readStream … .load() (or .table())",
   ".withWatermark('event_time', '10 minutes')",
   ".groupBy(window('event_time', '5 minutes')).count()",
   ".writeStream.outputMode('append').option('checkpointLocation', …)",
   ".start() (or .toTable())"],
  None, "The watermark must be defined before the windowed aggregation; the sink options (output mode, checkpoint) come after the query is defined, and start() runs it.", source=SS),
Q('sec', 'order', "You implement row-level security in a Fabric warehouse. Put the steps in order.",
  ["Create a schema to hold the security objects",
   "Create an inline table-valued predicate function WITH SCHEMABINDING",
   "Create a security policy that adds the function as a FILTER predicate on the table",
   "Test with EXECUTE AS USER for a restricted user"],
  None, "The policy references the predicate function, so the function (in its schema) must exist first; test after the policy is on.", source=RLS),
Q('load', 'order', "A customer's city changes and DimCustomer is a Type 2 slowly changing dimension. Put the processing steps in order.",
  ["Stage the incoming customer rows",
   "Detect rows whose tracked attributes differ from the current version",
   "In one MERGE, expire the current version and insert the new one",
   "Check that each customer has exactly one row with current flag true"],
  None, "Stage, compare to find real changes, then expire the old version and insert the new one in a single MERGE (an atomic Delta commit), and finally check that exactly one current row exists per customer.", source=DELTA, rev=2),

# ---- dropdowns in code
Q('xf', 'dd', "Complete the code to upsert `src` into silver.customer: update matching rows, insert new ones.\n```\n(DeltaTable.forName(spark, 'silver.customer').alias('t')\n  .merge(src.alias('s'), 't.id = s.id')\n  .{{1}}()\n  .{{2}}()\n  .execute())\n```",
  [["whenMatchedUpdateAll", "whenMatchedDelete", "whenNotMatchedBySourceDelete"], ["whenNotMatchedInsertAll", "whenMatchedUpdateAll", "insertAll"]],
  "AA", "An upsert updates matched rows and inserts unmatched rows before execute().", source=DELTA),
Q('stream', 'dd', "Events can arrive up to 10 minutes late. Each 5-minute tumbling window must be written once, when it's final. Complete the code.\n```\n(events.withWatermark('event_time', '{{1}}')\n   .groupBy(F.{{2}}('event_time', '5 minutes'))\n   .count()\n   .writeStream.outputMode('{{3}}')\n   .option('checkpointLocation', '/chk/clicks')\n   .toTable('gold.clicks_5m'))\n```",
  [["10 minutes", "5 minutes", "0 seconds"], ["window", "session_window", "bin"], ["append", "complete", "update"]],
  "AAA", "The watermark matches the allowed lateness; window() with one duration is a tumbling window; append mode emits each window once after the watermark passes it.", source=SS),
Q('xf', 'dd', "Return the latest full row for each device in the last day. Complete the KQL.\n```\nTelemetry\n| where Timestamp > ago(1d)\n| summarize {{1}}(Timestamp, {{2}}) by DeviceId\n```",
  [["arg_max", "max", "take_any"], ["*", "Timestamp", "DeviceId"]],
  "AA", "arg_max(Timestamp, *) returns all columns of the row with the latest timestamp per group; max() returns only the value.", source=ARGMAX),
Q('sec', 'dd', "Complete the statement to filter dbo.Sales rows by region in a Fabric warehouse and enable it.\n```\nCREATE SECURITY POLICY sec.RegionFilter\nADD {{1}} PREDICATE sec.fn_region(Region) ON dbo.Sales\nWITH (STATE = {{2}});\n```",
  [["FILTER", "BLOCK", "CHECK"], ["ON", "OFF", "TRUE"]],
  "AA", "Filter predicates silently filter rows on reads; STATE = ON enables the policy. Fabric warehouses support filter predicates.", source=RLS),
Q('orch', 'dd', "A Lookup named GetTables has First row only cleared and returns rows with a column TableName. Complete the ForEach items and the Copy source table expressions.\n```\nForEach items:      @activity('GetTables').{{1}}\nCopy source table:  @item().{{2}}\n```",
  [["output.value", "output.firstRow", "output.count"], ["TableName", "value", "firstRow"]],
  "AA", "With First row only off, the rows are an array in output.value; inside ForEach, @item() is the current row, so @item().TableName is its column.", source=PIPE),
Q('xf', 'dd', "Keep only the most recent row per order. Complete the PySpark.\n```\nw = Window.partitionBy('{{1}}').orderBy(F.col('updated_at').{{2}}())\nlatest = df.withColumn('rn', F.{{3}}().over(w)).filter('rn = 1')\n```",
  [["order_id", "updated_at", "rn"], ["desc", "asc", "isNull"], ["row_number", "rank", "dense_rank"]],
  "AAA", "Partition by the key, order newest first, and use row_number so exactly one row per order gets rn = 1 (rank and dense_rank can tie).", source=WIN),

# ---- choose two
Q('batch', 'm2', "Which two statements about incremental copy in a Fabric Copy job are true? Each correct answer is a complete solution.",
  ["On subsequent loads, rows with a NULL value in the watermark column are excluded", "CDC-based incremental copy replicates deleted rows", "Watermark-based incremental copy requires CDC enabled on the source", "Copy job must run inside a pipeline", "Watermark columns must be of type string"],
  "AB", "Watermark copies skip NULL watermark values on subsequent loads; CDC replicates inserts, updates and deletes. Watermark copy works without CDC, and Copy job runs without a pipeline.", source=INC,
  why=["Yes: NULL watermark values are skipped on later loads.", "Yes: CDC replicates deletes.", "Watermark copy doesn't need CDC.", "Copy job runs on its own.", "Watermarks can be dates or integers, not only strings."]),
]

# exam number -> indices into _ALL; three per exam, mixing kinds and domains
_MAP = {1: [0, 3, 8], 2: [1, 4, 9], 3: [2, 5, 10], 4: [6, 11, 14], 5: [7, 12, 13]}
assert sorted(i for v in _MAP.values() for i in v) == list(range(len(_ALL)))


def FOR_EXAM(n):
    # stable ids: f<index in _ALL>, so appending base questions later never shifts them
    return [dict(_ALL[i], id=f'f{i + 1}') for i in _MAP[n]]
