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
Q('access', 's', "Analysts can connect to a warehouse but have no permission on its objects. They need the rows of sales.vSummary, a view that reads dbo.FactSales. Both have the same owner. What is the least you should grant?",
  ["SELECT on the view only", "SELECT on the view and on dbo.FactSales", "SELECT on the sales schema", "VIEW DEFINITION on the view"],
  "A", "With one owner for both, ownership chaining lets the view read the table without a grant on the table.", source=WCLS,
  why=["View access only.", "The view and the table have the same owner, so the table isn't checked; this grants more than needed.", "It also opens every other object in the schema.", "It shows the view's code, not its rows."]),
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
  ["It is blocked", "It works but is logged", "It asks for a reason", "The default label returns"],
  "A", "Changing or removing encrypting labels is limited to authorized users.", source=PBILAB,
  why=["Enforced.", "The log records label changes; it isn't what protects the label.", "Label policies can ask for one, but it doesn't replace the usage rights.", "Default labels go on unlabeled items; this one stays labeled."]),

# ---------------- D1 lifecycle (3)
Q('alm', 's', "Several developers share one Dev workspace connected to main. Each must work in isolation. What is the recommended setup?",
  ["Per-developer branched workspaces", "One deployment pipeline stage for each", "One workspace, one branch for each", "One workspace, with selective commits"],
  "A", "A workspace connects to one branch, so each developer works in a branched workspace and merges by PR.", source=GIT,
  why=["Isolated, merged by PR.", "Stages move content toward production; they don't isolate developers.", "A workspace connects to one branch at a time, so all would share it.", "Each picks the items to commit, but all still edit the same items."]),
Q('alm', 'yn', "For each statement about Git integration, select Yes if it is true.",
  ["A workspace can sync with only one branch at a time.", "You can commit only some of the changed items.", "Azure DevOps and GitHub are supported providers."],
  "YYY", "One branch per workspace, selective commit and both providers are supported.", source=GIT,
  why=["One branch.", "Selective commit.", "Both supported."]),
Q('alm', 's', "The Dev, Test and Prod stages of a deployment pipeline hold the same reports. After urgent fixes in Prod, you want to deploy all of Prod back to Test, but the pipeline doesn't let you. Why?",
  ["Test isn't an empty stage", "Test has no deployment rules", "The reports in Test and Prod are paired", "Only selected reports can go back, not all"],
  "A", "A pipeline can deploy to an earlier stage only while that stage is empty, and only with all the items.", source=DEPLOYC,
  why=["Backward deployment works only to an empty stage.", "Rules change settings such as data sources during a deployment; none is required.", "Pairing decides which copy a deployment overwrites. Unpaired reports would still be in Test.", "It's the other way round: a backward deployment must include all the items."], rev=2),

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
  ["In a warehouse", "In a KQL database", "In a mirrored database", "In a second lakehouse"],
  "A", "The SQL analytics endpoint is read-only for tables; warehouses support DML.", source=TSQL,
  why=["T-SQL DML supported.", "Not T-SQL DML.", "It follows the source database and is read-only in Fabric.", "Its SQL analytics endpoint is read-only too."]),
Q('get', 's', "A user can't see a shared connection in Manage connections and gateways, although a colleague can. Why?",
  ["It isn't shared with her", "Her license is Fabric Free", "The connection is encrypted", "It belongs to another capacity"],
  "A", "Users see only connections they have access to.", source=CONN,
  why=["Access list per connection.", "Not the cause.", "Not the cause.", "Not the cause."]),

# ---------------- D2 transform (8)
Q('xf', 's', "Three fact views in a warehouse each build their own month names. Nobody can report by fiscal year, and days without facts are missing from the charts. What should you add?",
  ["A DimDate table with a row per day", "A time intelligence calculation group", "A fiscal year column in each fact view", "Auto date/time in the semantic model"],
  "A", "A date dimension enriches facts with calendar and fiscal attributes. Auto date/time only knows calendar periods.", source=STAR,
  why=["One table for all facts.", "It adds versions such as year to date; it needs a date table itself.", "It allows fiscal years, but days without facts are still missing.", "Its hidden tables have calendar periods only, no fiscal year."]),
Q('xf', 's', "Test bookings have BookingRef values starting with 'TEST'. A T-SQL view must exclude them. Which filter should you use?",
  ["WHERE BookingRef NOT LIKE 'TEST%'", "WHERE BookingRef NOT LIKE 'TEST_'", "WHERE BookingRef NOT LIKE 'TEST*'", "WHERE NOT STARTSWITH(BookingRef, 'TEST')"],
  "A", "NOT LIKE with a trailing % removes refs starting with TEST. An underscore matches one character, and * isn't a T-SQL wildcard.", source=TSQL,
  why=["Excludes the prefix.", "The underscore stands for exactly one character, so TEST12 stays.", "T-SQL's wildcard is %; the asterisk is read as a plain character.", "STARTSWITH exists in other languages; T-SQL doesn't have it."]),
Q('xf', 's', "A view selects BookingRef and SUM(Price) OVER (PARTITION BY BookingRef). The totals are right, but a booking with four lines appears four times in the report. What should the view use instead?",
  ["SUM(Price) with GROUP BY BookingRef", "SUM(Price) with GROUP BY BookingRef, Price", "DISTINCT BookingRef, SUM(Price) OVER ()", "SUM(Price) OVER (ORDER BY BookingRef)"],
  "A", "GROUP BY collapses lines to bookings while summing price. A window SUM keeps every line.", source=TGROUP,
  why=["Correct grain.", "It gives one row per booking and price, not per booking.", "One row per booking, but each with the total of all bookings.", "It returns a running total, and still one row per booking line."]),
Q('xf', 's', "A Price column was loaded as text with values like '199.90'. A T-SQL view must return it as a number, with the cents. Which expression should you use?",
  ["CAST(Price AS decimal(10,2))", "CAST(Price AS int)", "CAST(Price AS decimal)", "TO_NUMBER(Price, '999.99')"],
  "A", "CAST converts the valid text values to decimal. Without a scale, decimal keeps no digits after the point.", source=TRYCAST,
  why=["Numeric value.", "The conversion fails on text that has a decimal point.", "The default scale is 0, so 199.90 becomes 200.", "Other SQL dialects have it; T-SQL uses CAST or CONVERT."]),
Q('xf', 's', "Hotel has a ChainKey to a HotelChain table (ChainName, Tier). Reports filter hotels by chain and tier. How should the Hotel dimension be built?",
  ["Join HotelChain into Hotel", "Relate HotelChain to the fact", "Keep a Hotel–HotelChain chain", "Add a chain bridge table"],
  "A", "Denormalize the lookup into the hotel dimension.", source=STAR,
  why=["One dimension.", "Wrong grain.", "Snowflake.", "Not many-to-many."]),
Q('xf', 's', "In a Dataflow Gen2, a partner feed repeats bookings. The rule is one row per BookingRef. Which step should you add?",
  ["Remove duplicates on BookingRef", "Keep duplicates on BookingRef", "Remove duplicates on all columns", "Group by BookingRef with All rows"],
  "A", "Remove duplicates on the key keeps one row per BookingRef.", source=DUP,
  why=["One row per key.", "Keeps only repeats.", "Rows differing elsewhere stay.", "Nests rows."]),
Q('xf', 's', "CancelReason has no value for active bookings, and reports should show 'Not cancelled' there. In Power Query you replaced empty text with 'Not cancelled', but nothing changed. What should you do instead?",
  ["Replace null with a label", "Replace errors with a label", "Merge it with a fixed text column", "Change its type to Text"],
  "A", "The missing values are nulls, not empty text. Replace values can swap null for a label without losing rows.", source=REPLACE,
  why=["Labels nulls.", "A missing value isn't an error, so the step finds nothing.", "Cancelled bookings would show the fixed text next to their reason.", "A null stays null whatever the type of the column."]),
Q('xf', 's', "Only bookings with a matching Agency row may be loaded into the fact. Which join should the T-SQL view use, with bookings as the first table?",
  ["INNER JOIN on AgencyID", "LEFT JOIN on AgencyID", "LEFT SEMI JOIN on AgencyID", "RIGHT JOIN on AgencyID"],
  "A", "An inner join keeps matched rows only. LEFT SEMI JOIN is Spark SQL, not T-SQL.", source=TSQL,
  why=["Matched only.", "Keeps unmatched bookings.", "Spark SQL has this join; T-SQL doesn't.", "It adds a row for each agency without bookings."]),

# ---------------- D2 query (7)
Q('query', 's', "In a T-SQL query you need the top 5 agencies by bookings, including any agencies tied with the fifth. Which clause should you use?",
  ["TOP (5) WITH TIES ... ORDER BY", "TOP (5) PERCENT ... ORDER BY", "TOP (5) ... ORDER BY", "FETCH NEXT 5 ROWS WITH TIES"],
  "A", "WITH TIES returns extra rows that tie with the last one.", source=L + "sql/t-sql/queries/top-transact-sql",
  why=["Includes ties.", "Percentage of rows.", "It stops at five rows and drops agencies tied with the fifth.", "T-SQL's FETCH only accepts ONLY; other dialects accept WITH TIES."]),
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
Q('query', 's', "An analyst with read-only access to a warehouse built a query in its visual query editor. She wants to work on the rows in a pivot table. What should she use?",
  ["Download Excel file", "Save as view", "Visualize results", "Save as table"],
  "A", "The visual query editor can download results as an Excel file.", source=VQE,
  why=["Spreadsheet output.", "It creates a view in the warehouse, and read-only access doesn't allow that.", "Builds a report.", "It creates a table in the warehouse, and read-only access doesn't allow that."]),
Q('query', 's', "In KQL you need the share of bookings per channel. Which approach is correct?",
  ["Count per channel, divide by toscalar(total)", "summarize percent(Channel) by Channel | sort by Channel", "Count per channel, divide by dcount(Channel)", "top 100 percent by Channel"],
  "A", "Count per channel and divide by the overall count.", source=KSUM,
  why=["Count, then divide.", "Not a function.", "dcount(Channel) is the number of different channels, not the number of bookings.", "Invalid."]),
Q('query', 's', "You must find bookings over 5,000 in a warehouse, showing customer name from DimCustomer. Which clause filters the amount?",
  ["WHERE f.Amount > 5000", "HAVING f.Amount > 5000", "LEFT JOIN ... ON f.Amount > 5000", "QUALIFY f.Amount > 5000"],
  "A", "Row filters go in WHERE. In a LEFT JOIN, a condition in ON doesn't remove rows of the first table.", source=HAVING,
  why=["Row filter.", "For aggregates.", "A left join keeps every booking; the condition only decides which names appear.", "QUALIFY filters the result of a window function, and there is none here."]),

# ---------------- D3 model (4)
Q('model', 's', "Report authors keep summing a UnitPrice column, which gives meaningless totals. What should you do in the model?",
  ["Hide it and add an explicit measure", "Change its type to Fixed decimal", "Move it to its own display folder", "Format it as Currency in the model"],
  "A", "Use explicit measures to control how columns are summarized.", source=STAR,
  why=["Controls aggregation.", "It changes precision; the column is still summed.", "It moves the column in the Data pane; authors can still sum it.", "It changes how the total looks; authors can still sum it."]),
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
  ["BLANK() via IF on bookings", "0 via IF on bookings", "RANKX with the Skip option", "\"N/A\" via IF on bookings"],
  "A", "Returning BLANK keeps empty agencies out of visuals. A 0 or a text would still be shown.", source=RANKX,
  why=["Hidden in visuals.", "A visual shows 0 like any other value, so they'd appear at the top or bottom.", "Skip only decides which rank follows a tie; every agency still gets one.", "The text is a value too, so these agencies still get a row."]),

# ---------------- D3 performance (3)
Q('perf', 's', "An incremental refresh policy loads a sales table at noon every day, and the line by day always ends in a sharp drop. Which setting avoids that?",
  ["Only refresh complete days", "Detect data changes", "A fixed RangeEnd date", "Get the latest data in real time"],
  "A", "Only refresh complete days leaves out today, whose sales aren't complete yet. Getting real-time data would add even more of today.", source=IR,
  why=["Full days only.", "Skips unchanged partitions.", "The service sets RangeStart and RangeEnd itself; the value in Desktop only filters the preview.", "Adds even more recent data."]),
Q('perf', 's', "You want to share Performance Analyzer results with a colleague. What should you do?",
  ["Export the log to JSON", "Save the .pbix and send it", "Copy query on each visual", "Send the DAX query view tabs"],
  "A", "Export saves the pane's information to a .json file.", source=PA,
  why=["Shareable log.", "The pane's results aren't saved in the report file.", "It copies the DAX, without the durations.", "They hold queries, not the timings of the visuals."]),
Q('perf', 's', "A semantic model on an F256 capacity uses scale-out. After a scheduled refresh, reports show the new numbers. After a refresh through the XMLA endpoint, SQL Server Management Studio shows the new numbers, but reports keep the old ones. What should you do?",
  ["Synchronize the read-only replicas", "Repeat the refresh with the type full", "Refresh with ?readonly in the XMLA address", "Turn on automatic page refresh"],
  "A", "With scale-out, reports read from read-only replicas, while XMLA tools connect to the read-write model. Scheduled refreshes always sync the replicas. After an XMLA refresh, they need a manual sync when automatic sync is off.", source=SCALEOUT,
  why=["Copies the refreshed data to the replicas that serve reports.", "It loads the read-write model again, which already has the new data.", "Replicas are read-only; a refresh can only write to the read-write model.", "Visuals would query the same replicas again; no new data reaches them."], rev=2),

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
