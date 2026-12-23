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
INC = "https://learn.microsoft.com/en-us/fabric/data-factory/incremental-copy-job"
GITSTART = "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/git-get-started"
MVEXPAND = "https://learn.microsoft.com/en-us/kusto/query/mv-expand-operator?view=microsoft-fabric"
NBRUN = "https://learn.microsoft.com/en-us/fabric/data-engineering/notebookutils/notebookutils-notebook-run"
LAST = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.last.html"

_ALL = [
# ---- scenario singles
Q('xf', 's', "Player telemetry lands in an eventhouse table PlayerEvents (UserId, Timestamp, Status). Devices resend events, so the same state appears several times per user. Dashboards must always show each user's latest state without deduplicating at query time. What should you create?",
  ["A materialized view over PlayerEvents: summarize arg_max(Timestamp, *) by UserId", "An update policy that writes arg_max(Timestamp, *) by UserId to a second table", "A stored function over PlayerEvents: summarize arg_max(Timestamp, *) by UserId", "A materialized view over PlayerEvents: summarize take_any(*) by UserId, Timestamp, Status"],
  "A", "A materialized view with arg_max per key keeps the latest record per user incrementally, so dashboards read it without deduplicating at query time. A function computes the same result on each call, and an update policy sees only the newly ingested rows, so older states stay in the target.", source=MV,
  why=["Maintained incrementally; dashboards read the latest row per user.", "It runs on each newly loaded batch and only adds rows, so a user gets a row per batch.", "A function runs its query each time it is called, so it deduplicates at query time.", "It removes the resent copies but still returns every past state of a user."]),
Q('batch', 's', "An Azure SQL Database table has change data capture enabled; rows are inserted, updated and deleted. A lakehouse copy must stay correct, including deleted rows, with the least development effort. What should you use?",
  ["A Copy job using CDC-based incremental copy", "A Copy job using watermark-based incremental copy on a LastModified column", "A Dataflow Gen2 with Append as the update method", "A OneLake shortcut to the Azure SQL Database"],
  "A", "CDC in Copy job replicates inserts, updates and deletes automatically. Watermark copies only see rows whose watermark column changed, so deletes are missed.", source=CDC,
  why=["CDC replicates inserts, updates and deletes with no code.", "Watermarks never see deleted rows.", "Append can't apply updates or deletes.", "Shortcuts don't target SQL databases."]),
Q('alm', 's', "A Dev workspace is connected to the main branch. You changed two notebooks in it, but the source control pane shows incoming updates, so the normal commit is blocked. Your changes must go to a new Git branch for a pull request, and the workspace must stay on main, unchanged. What should you do?",
  ["Commit to a new branch from the source control pane", "Switch the workspace to a new branch, then commit", "Branch out to another workspace and commit there", "Select Update all, then commit the two notebooks to main"],
  "A", "Commit to new branch (a standalone branch) creates a branch from the workspace's last synced state and commits the selected changes to it in one step. It works even when incoming updates block the normal commit, and the workspace stays connected to its branch. Switching branches reconnects the workspace, and branching out creates a new workspace from the branch, which doesn't carry your uncommitted changes.", source=GITSTART, rev=2,
  why=["Creates a new branch with your changes; the workspace stays on main.", "Switching moves the workspace off main, which must not change.", "The new workspace starts from the branch, without your uncommitted changes.", "Updating first can overwrite your edits, and the changes must not go to main."]),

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
Q('xf', 'dd', "Each row of the eventhouse table Orders has a dynamic column Items that holds an array such as `[{\"sku\": \"A1\", \"qty\": 2}, …]`. You need the total units sold per SKU. Complete the KQL.\n```\nOrders\n| {{1}} Item = Items\n| extend Sku = tostring(Item.sku), Qty = {{2}}(Item.qty)\n| summarize Units = sum(Qty) by Sku\n```",
  [["mv-expand", "extend", "parse"], ["toint", "tostring", "todynamic"]],
  "AA", "mv-expand turns each element of the array into its own row, so Item holds one order line. Expanded values stay dynamic, so qty must be converted to a number with toint() before sum() can add it. extend would keep the whole array in one row, and parse needs a string pattern.", source=MVEXPAND, rev=2),
Q('sec', 'dd', "Complete the statement to filter dbo.Sales rows by region in a Fabric warehouse and enable it.\n```\nCREATE SECURITY POLICY sec.RegionFilter\nADD {{1}} PREDICATE sec.fn_region(Region) ON dbo.Sales\nWITH (STATE = {{2}});\n```",
  [["FILTER", "BLOCK", "CHECK"], ["ON", "OFF", "TRUE"]],
  "AA", "Filter predicates silently filter rows on reads; STATE = ON enables the policy. Fabric warehouses support filter predicates.", source=RLS),
Q('orch', 'dd', "A driver notebook must run the notebook LoadRegion once per region, pass it the region name, allow each run up to 10 minutes and read the row count it returns. LoadRegion has a parameters cell with `region` and ends with `notebookutils.notebook.exit(str(row_count))`. Complete the code.\n```python\nfor r in ['EU', 'US', 'APAC']:\n    n = notebookutils.notebook.{{1}}('LoadRegion', {{2}}, {{3}})\n    print(r, int(n))\n```",
  [["run", "exit", "runMultiple"], ["600", "10", "'10m'"], ["{'region': r}", "['region', r]", "'region=' + r"]],
  "AAA", "notebookutils.notebook.run(path, timeout_seconds, arguments) runs the child notebook and returns the string it passed to exit(). The timeout is in seconds, so 10 minutes is 600, and the arguments are a dictionary whose keys match the child's parameters cell. runMultiple takes a list or a DAG, not a single path with a timeout.", source=NBRUN, rev=2),
Q('xf', 'dd', "Sensor readings sometimes arrive with a NULL temp when a probe drops a value. For charts, each NULL must show the last temperature that sensor reported before it. Complete the PySpark.\n```python\nw = (Window.partitionBy('sensor_id').orderBy('ts')\n       .rowsBetween(Window.{{1}}, Window.currentRow))\nfilled = df.withColumn('temp', F.{{2}}('temp', ignorenulls={{3}}).over(w))\n```",
  [["unboundedPreceding", "unboundedFollowing", "currentRow"], ["last", "first", "lag"], ["True", "False", "None"]],
  "AAA", "The frame from the sensor's first row up to the current row holds every earlier reading. last() with ignorenulls=True returns the latest non-null value in that frame, which fills each gap forward. first() would return the oldest reading, and without ignorenulls a NULL row would return its own NULL.", source=LAST, rev=2),

# ---- choose two
Q('batch', 'm2', "You set up a Copy job from Azure SQL Database to a lakehouse. Some tables have a LastModified column that is sometimes NULL, and others have CDC enabled and lose rows to deletes. Before choosing a mode per table, the team checks how incremental copy behaves. Which two statements are true? Each correct answer is a complete solution.",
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
