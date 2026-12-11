from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 8"
CASE_NAME = "Margie's Travel"
CASE = """
**Overview.** Margie's Travel sells flights and hotel stays through 300 partner agencies. It uses Fabric on an F64 capacity.

**Existing environment.**
- Bookings Model is a Direct Lake on OneLake semantic model over lakehouse LH_Bookings, which Spark jobs update many times a day.
- Flight bookings and hotel bookings arrive as two Dataflow Gen2 queries with different column names for the same fields (for example BookingRef and ReservationNo).
- A partner sends flight status events to its own Confluent Kafka cluster.
- Bookings Model has two RLS roles: Agents (filtered by agency) and Managers (TRUE()).
- Model developers maintain a Dev and a Prod copy of Bookings Model with Tabular Editor and ALM Toolkit. XMLA read-write is enabled.

**Requirements.**
- Bookings Model must show new data soon after each Spark job, without refresh schedules.
- Booking figures must be compared with the same months of the previous year in one measure.
- Flight and hotel bookings must end up in one FactBooking table.
- Flight status events must be ingested into Fabric from the Kafka cluster.
- Developers must compare Dev and Prod model metadata and deploy only the differences.
- A regional director belongs to both Agents and Managers.
"""

QS = [
# ---------------- Case study (6)
Q('dl', 's', "You need to meet the requirement for showing new data. What should you do?",
  ["Keep automatic updates on for the model", "Schedule a refresh every fifteen minutes", "Switch the model to DirectQuery mode", "Set the behavior to DirectQueryOnly"],
  "A", "Keep your Direct Lake data up to date reframes the model when the Delta tables change.", case=True, source=DLH,
  why=["Reframes on change.", "A schedule, which isn't wanted.", "Loses Direct Lake.", "Only for Direct Lake on SQL."]),
Q('dax', 's', "You need to meet the requirement for previous-year figures. Which variable gives last year's value for the same period?",
  ["VAR PY = CALCULATE([Bookings], PARALLELPERIOD('Date'[Date], -12, MONTH))", "VAR PY = CALCULATE([Bookings], 'Date'[Year] = YEAR(TODAY()) - 1)", "VAR PY = [Bookings] - CALCULATE([Bookings], ALL('Date'))", "VAR PY = OFFSET(-12, [Bookings], ORDERBY('Date'[Date]))"],
  "A", "PARALLELPERIOD shifts the dates in context back twelve months.", case=True, source=DVAR,
  why=["Same months, prior year.", "Whole prior calendar year, ignores context.", "Difference from total.", "OFFSET returns rows, not a value."]),
Q('xf', 's', "You need to meet the requirement for FactBooking. What should you do in the dataflow?",
  ["Rename columns to match, then Append queries", "Merge the queries on BookingRef and ReservationNo", "Append the queries, then rename the columns", "Pivot both queries, then merge on the date"],
  "A", "Append matches columns by name, so align names first.", case=True, source=APPEND,
  why=["Matching names append cleanly.", "A join, not a union.", "Mismatched names become separate columns with nulls.", "Wrong shape."]),
Q('get', 's', "You need to meet the requirement for flight status events. Where should you start?",
  ["Real-Time hub, connect a Kafka source", "OneLake catalog, Explore the Kafka item", "Manage connections, add a Kafka gateway", "A lakehouse shortcut to the Kafka topic"],
  "A", "Real-Time hub has connectors for Kafka clusters, including Confluent.", case=True, source=RTH,
  why=["Streaming connectors.", "Kafka isn't a Fabric item.", "No such gateway.", "Shortcuts point to storage."]),
Q('reuse', 's', "You need to meet the requirement for developers. What should they use?",
  ["ALM Toolkit connected through XMLA", "A deployment pipeline compare view", "The Git source control pane", "Impact analysis on the Prod model"],
  "A", "ALM Toolkit compares schemas and deploys differences through the XMLA endpoint.", case=True, source=XMLA,
  why=["Schema compare and deploy.", "Their copies aren't in a pipeline.", "They don't use Git.", "Shows dependencies only."]),
Q('access', 's', "You need to know what the regional director sees in Bookings Model. Which rows?",
  ["All rows, from the Managers role", "Only his agency, from the Agents role", "No rows, because the roles conflict", "Rows both roles allow, the intersection"],
  "A", "Roles are additive: membership in a permissive role exposes all rows.", case=True, source=RLSG,
  why=["Union of both roles.", "Roles don't restrict each other.", "No conflict rule.", "Not an intersection."]),

# ---------------- D1 access (4)
Q('access', 's', "Which workspace role can add another user as a workspace Admin?",
  ["Admin", "Member", "Contributor", "Viewer"],
  "A", "Only Admins can add Admins.", source=ROLES,
  why=["Allowed.", "Up to Member only.", "Can't manage access.", "Read only."]),
Q('access', 's', "A Viewer must read one lakehouse table through Spark. What is the only way to grant this without a higher role?",
  ["A OneLake security role", "The workspace Member role", "A GRANT on the SQL endpoint", "A sensitivity label"],
  "A", "Viewers read lakehouse data only through OneLake security roles.", source=OLSEC,
  why=["Grants Spark access.", "A higher role.", "T-SQL only.", "Doesn't grant access."]),
Q('access', 's', "Analysts must query sales.vSummary in a warehouse but not the table under it. What should you grant?",
  ["SELECT on the view only", "SELECT on the table only", "SELECT on both objects", "CONTROL on the schema"],
  "A", "Ownership chaining lets the view read the table without a table grant.", source=WCLS,
  why=["View access only.", "Exposes the table.", "Exposes the table.", "Far too much."]),
Q('access', 's', "An app embeds a report with a service principal as the effective identity. RLS doesn't filter rows. Why?",
  ["They can't be role members", "The app must use Import mode tables", "RLS works only in Power BI Desktop", "The roles lack a USERNAME() filter"],
  "A", "RLS isn't applied when a service principal is the final identity; pass an EffectiveIdentity instead.", source=RLS,
  why=["Root cause.", "Not related.", "Works in the service.", "Not the cause."]),

# ---------------- D1 governance (2)
Q('gov', 's', "Which Power BI item can't be endorsed as Promoted or Certified?",
  ["A dashboard", "A report", "A semantic model", "A dataflow"],
  "A", "All Fabric and Power BI items except dashboards support promotion and certification.", source=ENDORSE,
  why=["Excluded.", "Supported.", "Supported.", "Supported."]),
Q('gov', 's', "A label with encryption is on a report. A user without the right usage rights tries to remove it. What happens?",
  ["It is blocked", "The label is removed silently", "The report is deleted instead", "The label becomes Public"],
  "A", "Changing or removing encrypting labels is limited to authorized users.", source=PBILAB,
  why=["Enforced.", "Not allowed.", "Not the behavior.", "Not the behavior."]),

# ---------------- D1 lifecycle (3)
Q('alm', 's', "Several developers share one Dev workspace connected to main. Each must work in isolation. What is the recommended setup?",
  ["Per-developer branched workspaces", "One workspace with folders per developer", "One workspace and daily Undo of changes", "A copy of each item named per developer"],
  "A", "A workspace connects to one branch, so each developer works in a branched workspace and merges by PR.", source=GIT,
  why=["Isolated, merged by PR.", "Still one branch.", "Loses work.", "Clutter, no isolation."]),
Q('alm', 'yn', "For each statement about Git integration, select Yes if it is true.",
  ["A workspace can sync with only one branch at a time.", "You can commit only some of the changed items.", "Azure DevOps and GitHub are supported providers."],
  "YYY", "One branch per workspace, selective commit and both providers are supported.", source=GIT,
  why=["One branch.", "Selective commit.", "Both supported."]),
Q('alm', 's', "Power BI project files show every line as changed after a colleague commits from another OS. What should you configure?",
  ["Git line endings", "TMDL view in Desktop", "Large storage format", "A new .gitignore file"],
  "A", "Desktop writes CRLF; configure Git line ending handling to avoid noisy diffs.", source=PBIP,
  why=["Line endings cause it.", "Unrelated.", "Unrelated.", "Ignores files, not endings."]),

# ---------------- D1 reuse (2)
Q('reuse', 's', "An author opens a .pbids file for a SQL database. What does Power BI Desktop ask her for?",
  ["Her credentials and tables", "Nothing; data loads directly", "A template description", "A workspace to publish to"],
  "A", ".pbids files hold no credentials or tables; Desktop prompts for both.", source=PBIDS,
  why=["Sign in, then Navigator.", "Credentials are needed.", "That's .pbit export.", "Not part of it."]),
Q('reuse', 's', "You run impact analysis on a SQL Server data source. Only direct children are listed. How do you see the items further downstream?",
  ["Run it on children", "Switch to All downstream", "Browse by workspace", "Open the monitoring hub"],
  "A", "Data sources show one level; run impact analysis on the children to go further.", source=IMPACT,
  why=["Documented approach.", "Not available for data sources.", "Same items.", "Shows runs."]),

# ---------------- D2 get (6)
Q('get', 's', "You create a lakehouse shortcut to ADLS Gen2 using an existing cloud connection, and it fails with a permission error. What do you need?",
  ["Permission on that connection", "The Admin role in the workspace", "ReadAll on the lakehouse", "A personal gateway"],
  "A", "Creating an ADLS or S3 shortcut binds a connection, which needs permission on it.", source=SHORTCUT,
  why=["Bind needs connection access.", "Not the cause.", "Not the cause.", "Not used."]),
Q('get', 's', "Your semantic models run in a Premium Per User workspace. OneLake integration is missing from settings. Why?",
  ["It needs an F or P capacity", "It needs the model to use DirectQuery", "It needs a lakehouse in the workspace", "It needs XMLA read-write turned on"],
  "A", "OneLake integration isn't supported on PPU, Pro or Embedded SKUs.", source=SMOL,
  why=["Capacity requirement.", "Import only.", "Not required.", "Not required."]),
Q('get', 'm2', "Which two kinds of data does Real-Time hub list for users who can access them? Each correct answer is a complete solution.",
  ["Streams from eventstreams", "Tables in KQL databases", "Tables in warehouses", "Semantic model measures", "Power BI dashboards"],
  "AB", "Real-Time hub lists data streams and KQL database tables.", source=RTH,
  why=["Listed.", "Listed.", "Not listed.", "Not listed.", "Not listed."]),
Q('get', 's', "Supply chain analysts query billions of rows of shipment events in Power BI with time-series and geospatial analysis and need fast responses. Which store fits?",
  ["An eventhouse", "A warehouse", "A SQL database", "A lakehouse Files folder"],
  "A", "The decision guide picks an eventhouse for this scale and type of analysis.", source=STORE,
  why=["Scale and time series.", "Batch analytics.", "OLTP.", "Raw files only."]),
Q('get', 's', "Analysts want to transform lakehouse data with T-SQL UPDATE statements. The SQL analytics endpoint rejects them. Where should the transformed tables live?",
  ["In a warehouse", "In a KQL database", "In Files folder", "In a semantic model"],
  "A", "The SQL analytics endpoint is read-only for tables; warehouses support DML.", source=TSQL,
  why=["T-SQL DML supported.", "Not T-SQL DML.", "No T-SQL tables.", "Not a store for ETL."]),
Q('get', 's', "A user can't see a shared connection in Manage connections and gateways, although a colleague can. Why?",
  ["It isn't shared with her", "Her license is Fabric Free", "The connection is encrypted", "It belongs to another capacity"],
  "A", "Users see only connections they have access to.", source=CONN,
  why=["Access list per connection.", "Not the cause.", "Not the cause.", "Not the cause."]),

# ---------------- D2 transform (8)
Q('xf', 's', "A warehouse has no date dimension. Reports need fiscal year and month names for every day. What should you add?",
  ["A DimDate table with a row per day", "A view per fiscal year of the facts", "A calculated column on every fact", "A stored procedure that returns dates"],
  "A", "A date dimension enriches facts with calendar and fiscal attributes.", source=STAR,
  why=["One table for all facts.", "Splits data.", "Repeated in every fact.", "Not a model table."]),
Q('xf', 's', "Test bookings have BookingRef values starting with 'TEST'. A view must exclude them. Which filter should you use?",
  ["WHERE BookingRef NOT LIKE 'TEST%'", "WHERE BookingRef <> 'TEST'", "WHERE BookingRef LIKE '%TEST'", "HAVING BookingRef = 'TEST%'"],
  "A", "NOT LIKE with a trailing wildcard removes refs starting with TEST.", source=TSQL,
  why=["Excludes the prefix.", "Only exact matches.", "Keeps suffix matches.", "Wrong clause."]),
Q('xf', 's', "A view returns one row per booking line. Reports need one row per booking with the total price. What should the view use?",
  ["GROUP BY BookingRef, SUM(Price)", "DISTINCT on BookingRef and Price", "ORDER BY BookingRef, Price DESC", "PARTITION BY BookingRef in a SUM"],
  "A", "GROUP BY collapses lines to bookings while summing price.", source=HAVING,
  why=["Correct grain.", "Keeps lines with different prices.", "Sorts only.", "Keeps every line."]),
Q('xf', 's', "A Price column was loaded as text with values like '199.00'. It is needed as a number in a view. Which expression should you use?",
  ["CAST(Price AS decimal(10,2))", "CAST(Price AS varchar(10))", "FORMAT(Price, 'N2')", "LEN(Price)"],
  "A", "CAST converts the valid text values to decimal.", source=TRYCAST,
  why=["Numeric value.", "Still text.", "Returns text.", "Returns a length."]),
Q('xf', 's', "Hotel has a ChainKey to a HotelChain table (ChainName, Tier). Reports filter hotels by chain and tier. How should the Hotel dimension be built?",
  ["Join HotelChain into Hotel", "Relate HotelChain to the fact", "Keep a Hotel–HotelChain chain", "Add a chain bridge table"],
  "A", "Denormalize the lookup into the hotel dimension.", source=STAR,
  why=["One dimension.", "Wrong grain.", "Snowflake.", "Not many-to-many."]),
Q('xf', 's', "In a Dataflow Gen2, a partner feed repeats bookings. The rule is one row per BookingRef. Which step should you add?",
  ["Remove duplicates on BookingRef", "Keep duplicates on BookingRef", "Remove duplicates on all columns", "Group by BookingRef with All rows"],
  "A", "Remove duplicates on the key keeps one row per BookingRef.", source=DUP,
  why=["One row per key.", "Keeps only repeats.", "Rows differing elsewhere stay.", "Nests rows."]),
Q('xf', 's', "A CancelReason column is null for active bookings. Reports should show 'Not cancelled'. What should you do in Power Query?",
  ["Replace null with a label", "Fill down the CancelReason column", "Remove rows where it is null", "Change its type to True/False"],
  "A", "Replace values handles nulls without losing rows.", source=REPLACE,
  why=["Labels nulls.", "Copies other reasons.", "Loses bookings.", "Wrong type."]),
Q('xf', 's', "Only bookings with a matching Agency row may be loaded into the fact. Which join should the view use?",
  ["INNER JOIN on AgencyID", "LEFT JOIN on AgencyID", "FULL JOIN on AgencyID", "CROSS JOIN on Agency"],
  "A", "An inner join keeps matched rows only.", source=TSQL,
  why=["Matched only.", "Keeps unmatched bookings.", "Keeps everything.", "Multiplies rows."]),

# ---------------- D2 query (7)
Q('query', 's', "You need the top 5 agencies by bookings, including any agencies tied with the fifth. Which clause should you use?",
  ["TOP (5) WITH TIES ... ORDER BY", "TOP (5) PERCENT ... ORDER BY", "TOP (5) ... GROUP BY only", "OFFSET 5 ROWS ... ORDER BY"],
  "A", "WITH TIES returns extra rows that tie with the last one.", source=L + "sql/t-sql/queries/top-transact-sql",
  why=["Includes ties.", "Percentage of rows.", "No ordering.", "Skips five rows."]),
Q('query', 's', "In KQL you need the maximum Delay per Airline. Which query is correct?",
  ["Status | summarize max(Delay) by Airline", "Status | top 1 by Delay by Airline", "Status | extend max(Delay) by Airline", "Status | project max(Delay), Airline"],
  "A", "summarize with max() groups by airline.", source=KSUM,
  why=["Max per airline.", "Invalid.", "Not grouping.", "Not grouping."]),
Q('query', 'm2', "Which two statements about DAX queries are true? Each correct answer is a complete solution.",
  ["A query can contain several EVALUATE statements", "A query-scoped measure can override a model measure", "A query can contain several DEFINE blocks", "ORDER BY must come before EVALUATE", "TOPN sorts by the ORDER BY clause"],
  "AB", "Several EVALUATEs are allowed; DEFINE MEASURE overrides for that query; only one DEFINE; ORDER BY follows EVALUATE; TOPN has its own sort.", source=DQ,
  why=["Allowed.", "For that query only.", "Only one DEFINE.", "It follows EVALUATE.", "TOPN uses its own argument."]),
Q('query', 's', "A DAX query returns bookings sorted by BookingRef. You want results starting at reference 'B5000'. What should you add?",
  ["START AT \"B5000\"", "SKIP \"B5000\"", "WHERE > \"B5000\"", "OFFSET \"B5000\""],
  "A", "START AT inside ORDER BY sets where results begin.", source=DQ,
  why=["Valid DAX.", "Not DAX.", "Not DAX.", "Not this syntax."]),
Q('query', 's', "A business user built a visual query and wants the result in a spreadsheet. What should she use?",
  ["Download Excel file", "Save as view", "Visualize results", "View query"],
  "A", "The visual query editor can download results as an Excel file.", source=VQE,
  why=["Spreadsheet output.", "Creates a view.", "Builds a report.", "Shows SQL."]),
Q('query', 's', "In KQL you need the share of bookings per channel. Which approach is correct?",
  ["Count per channel, divide by toscalar(total)", "summarize percent(Channel) by Channel | sort by Channel", "count by Channel | divide by total count of rows", "top 100 percent by Channel"],
  "A", "Count per channel and divide by the overall count.", source=KSUM,
  why=["Count, then divide.", "Not a function.", "Invalid.", "Invalid."]),
Q('query', 's', "You must find bookings over 5,000 in a warehouse, showing customer name from DimCustomer. Which clause filters the amount?",
  ["WHERE f.Amount > 5000", "HAVING f.Amount > 5000", "ON f.Amount > 5000", "GROUP BY f.Amount > 5000"],
  "A", "Row filters go in WHERE.", source=HAVING,
  why=["Row filter.", "For aggregates.", "Join condition, confusing.", "Invalid."]),

# ---------------- D3 model (4)
Q('model', 's', "Report authors keep summing a UnitPrice column, which gives meaningless totals. What should you do in the model?",
  ["Hide it and add an explicit measure", "Set it to Dual storage mode", "Mark the table as a date table", "Make its relationship bi-directional"],
  "A", "Use explicit measures to control how columns are summarized.", source=STAR,
  why=["Controls aggregation.", "Unrelated.", "Unrelated.", "Unrelated."]),
Q('model', 'yn', "For each statement about storage modes, select Yes if it is true.",
  ["Dual tables can answer queries from the cache.", "DirectQuery queries return data cached at refresh.", "Import tables show source changes only after a refresh."],
  "YNY", "Dual uses the cache when possible; DirectQuery reads the source live; Import needs a refresh.", source=STORAGE,
  why=["Cache when possible.", "No cache; live source.", "Snapshot until refresh."]),
Q('model', 's', "Two DirectQuery tables come from the same SQL database. A many-side key column has NULLs. Can you enable Assume referential integrity?",
  ["No: the many side can't have NULLs", "Yes, NULLs are ignored by the setting", "Yes, if the relationship is both ways", "No, it works only for Import tables"],
  "A", "The many-side column can't contain NULLs for this option.", source=REL,
  why=["Requirement.", "Not true.", "Not true.", "It's for DirectQuery."]),
Q('model', 's', "Two DirectQuery sources are combined in one model, and visuals mix them. What does Power BI recommend for the join columns?",
  ["Low cardinality join columns", "GUID join columns on both", "Bi-directional filtering", "Calculated key columns"],
  "A", "Cross-source joins perform better with low-cardinality columns.", source=COMPOSITE,
  why=["Fewer values in queries.", "High cardinality and casts.", "Slower.", "Prevent index use."]),

# ---------------- D3 DAX (3)
Q('dax', 's', "A measure must count bookings where Price > 1000 for each agency. Which expression is correct?",
  ["CALCULATE(COUNTROWS(Booking), Booking[Price] > 1000)", "COUNTROWS(Booking[Price] > 1000)", "COUNT(Booking, Booking[Price] > 1000)", "FILTER(COUNTROWS(Booking), Price > 1000)"],
  "A", "CALCULATE applies a Boolean filter to the count.", source=CALC,
  why=["Filtered row count.", "Needs a table.", "Wrong arguments.", "Wrong order."]),
Q('dax', 's', "A matrix shows Country > City. A measure must return a city's share of its country on city rows and 100% on country rows. Which function detects city rows?",
  ["ISINSCOPE(Geo[City])", "ISBLANK(Geo[City])", "ISEMPTY(Geo)", "CONTAINS(Geo[City])"],
  "A", "ISINSCOPE is TRUE when City is the grouping level.", source=ISINSCOPE,
  why=["Detects the level.", "Tests a value.", "Tests a table.", "Wrong use."]),
Q('dax', 's', "A measure must rank agencies, but agencies with no bookings should get no rank. What should you return for them?",
  ["BLANK() via IF on bookings", "0, using IFERROR around RANKX", "-1, using a calculated column flag", "The last rank, using MAXX over agencies"],
  "A", "Returning BLANK keeps empty agencies out of visuals.", source=RANKX,
  why=["Hidden in visuals.", "Shows zeros everywhere.", "Shows -1 values.", "Wrong rank."]),

# ---------------- D3 performance (3)
Q('perf', 's', "An incremental refresh policy loads up to the current hour, and reports show partial days. Which option avoids that?",
  ["Only refresh complete days", "Detect data changes", "Archive data starting", "Get the latest data in real time"],
  "A", "Only refresh complete days excludes incomplete days.", source=IR,
  why=["Full days only.", "Skips unchanged partitions.", "History setting.", "Adds even more recent data."]),
Q('perf', 's', "You want to share Performance Analyzer results with a colleague. What should you do?",
  ["Export the log to JSON", "Copy every DAX query", "Take page screenshots", "Publish the report"],
  "A", "Export saves the pane's information to a .json file.", source=PA,
  why=["Shareable log.", "Partial.", "Partial.", "Doesn't include timings."]),
Q('perf', 's', "A model has many bi-directional relationships and slow visuals. What is the guidance?",
  ["Single direction unless needed", "Make every relationship two-way", "Change all of them to one-to-one", "Add more inactive relationships"],
  "A", "Bi-directional filters can slow queries and cause ambiguity; use them only when needed.", source=REL,
  why=["Recommended.", "Slower.", "Wrong cardinality.", "Doesn't help."]),

# ---------------- D3 Direct Lake (2)
Q('dl', 's', "OneLake security changed on a shortcut target used by a Direct Lake on OneLake model. What should you do?",
  ["Refresh the model manually", "Recreate the lakehouse", "Switch to Direct Lake on SQL", "Enable large storage format"],
  "A", "Models must be refreshed manually (or via API) after OneLake security changes.", source=DLM,
  why=["Picks up the change.", "Unnecessary.", "Unnecessary.", "Unrelated."]),
Q('dl', 's', "Queries on a Direct Lake model slow down when many large reports run at once, but none fail. What is the likely cause?",
  ["Paging above the SKU's max memory", "Fallback to DirectQuery on OneLake mode", "Framing on every query that is executed", "Too many calculation groups in the model"],
  "A", "Over max memory, columns page in and out, slowing queries without failing.", source=DLO,
  why=["Paging slows queries.", "OneLake mode has no fallback.", "Framing happens at refresh.", "Unrelated."]),
]
