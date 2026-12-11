from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 5"
CASE_NAME = "Relecloud Media"
CASE = """
**Overview.** Relecloud Media runs a video streaming service in 12 countries. Its analytics workspace RC-Analytics runs on an F256 capacity with XMLA read-write enabled.

**Existing environment.**
- Playback events land in an eventhouse table Plays(UserId, TitleId, Country, Ts).
- Subscriptions live in a warehouse, WH_Subs.
- Subscriber Model is an Import semantic model with incremental refresh on FactPlays, partitioned by month.

**Requirements.**
- New semantic models created in RC-Analytics must use the large storage format without anyone changing each model.
- Marketing analysts are workspace Viewers. Each may cover several countries, listed in a table AnalystCountry(Email, Country).
- After a data fix in the source, engineers must reload only the March 2026 partition of FactPlays, outside the scheduled refresh.
- The content team needs the 10 titles with the most distinct viewers in the last 24 hours.
- One set of calculation items must add a year-over-year version to any measure.
- Subscriber Model must be shown as the organization's trusted subscriber source when people search for data.
"""

QS = [
# ---------------- Case study (6)
Q('model', 's', "You need to meet the requirement for new semantic models. What should you configure?",
  ["The workspace's default storage format", "Each model's large storage setting", "A capacity-wide XMLA endpoint setting", "A tenant setting for model export"],
  "A", "A Premium workspace can set Large semantic model storage format as the default for new models.", case=True, source=LARGE,
  why=["Applies to every new model.", "Per model, by hand.", "Controls tool access, not format.", "Not related to storage format."]),
Q('access', 's', "You need to meet the requirement for marketing analysts. How should you implement RLS?",
  ["One role filtering AnalystCountry by USERPRINCIPALNAME()", "One role per country, each with a fixed Country filter", "A calculated column on Plays that stores each email", "Separate semantic models, one for every analyst"],
  "A", "A mapping table with several rows per user works with one dynamic role; filters flow to the facts.", case=True, source=RLS,
  why=["Dynamic RLS handles many countries per user.", "12 roles plus membership upkeep.", "Can't depend on the query user.", "Duplication."]),
Q('reuse', 's', "You need to meet the requirement for the March 2026 partition. What should engineers use?",
  ["A TMSL refresh of that partition through the XMLA endpoint", "A full refresh of the model from the service settings", "Publishing the model again from Power BI Desktop", "A dataflow that reloads March and appends the rows"],
  "A", "XMLA lets you refresh individual partitions, including backdated ones.", case=True, source=IR,
  why=["Partition-level refresh.", "Reloads only the policy window, not old partitions.", "Replaces partitions and data.", "Duplicates rows in the model."]),
Q('query', 's', "You need to meet the requirement for the content team. Which KQL query should you use?",
  ["Plays | where Ts > ago(1d) | summarize V = dcount(UserId) by TitleId | top 10 by V", "Plays | where Ts > ago(1d) | summarize V = count() by TitleId | top 10 by V", "Plays | summarize V = dcount(UserId) by TitleId | where Ts > ago(1d) | take 10", "Plays | where Ts > ago(1d) | top 10 by UserId | summarize dcount(TitleId)"],
  "A", "Filter the day, count distinct users per title, then take the top 10 by that count.", case=True, source=KDC,
  why=["Distinct viewers, top 10.", "Counts plays, not viewers.", "Ts no longer exists, and take isn't sorted.", "Wrong order of operations."]),
Q('dax', 's', "You need to meet the requirement for year-over-year items. Which function must the calculation items use to refer to the measure they're applied to?",
  ["SELECTEDMEASURE()", "SELECTEDVALUE()", "ISSELECTEDMEASURE()", "NAMEOF()"],
  "A", "SELECTEDMEASURE is the placeholder for the measure in context.", case=True, source=CALCG,
  why=["Measure in context.", "Returns a column value.", "Tests membership in a list.", "Returns a name as text."]),
Q('gov', 's', "You need to meet the requirement for Subscriber Model. What should be applied to it?",
  ["The Certified badge", "The Promoted badge", "A Public label", "A new description"],
  "A", "Certification marks items as authoritative after review by authorized reviewers.", case=True, source=ENDORSE,
  why=["Trusted and reviewed.", "Creator's claim only.", "Classification, not trust.", "Doesn't signal trust."]),

# ---------------- D1 access (4)
Q('access', 's', "Analysts must query dbo.Employee in a warehouse but must never read the BankAccount column. Which statement should you use?",
  ["GRANT SELECT ON dbo.Employee (Id, Name, Dept) TO Analysts", "GRANT SELECT ON dbo.Employee TO Analysts WITH MASK", "DENY SELECT ON SCHEMA::dbo TO Analysts", "GRANT UNMASK ON dbo.Employee TO Analysts"],
  "A", "Column-level security grants SELECT on a column list.", source=WCLS,
  why=["Only listed columns.", "Not valid syntax.", "Blocks all dbo objects.", "Reveals masked data."]),
Q('access', 'm2', "Which two give a user Build permission on a semantic model? Each correct answer is a complete solution.",
  ["The Contributor role in the model's workspace", "The owner assigning Build on the model's permissions page", "The Viewer role in the model's workspace", "A sensitivity label of General on the model", "Promoted endorsement of the model"],
  "AB", "Contributor and above get Build; owners can also grant it directly.", source=BUILD,
  why=["Contributor+ includes Build.", "Direct assignment.", "Viewer isn't enough by itself.", "Labels grant nothing.", "Endorsement grants nothing."]),
Q('access', 's', "Spark users who read a lakehouse table must see only rows for their own business unit. Workspace roles aren't used for them. What should you configure?",
  ["Row-level security in a OneLake security role", "Row-level security on the SQL analytics endpoint", "Row-level security in the semantic model", "Dynamic data masking on the BusinessUnit column"],
  "A", "OneLake security roles support RLS on tables and apply to Spark and OneLake access.", source=OLSEC,
  why=["Applies to Spark readers.", "Only for T-SQL access.", "Only for model queries.", "Masks values, doesn't filter."]),
Q('access', 's', "You need to check what a specific colleague sees through a dynamic RLS role before telling her the report is ready. What should you use?",
  ["Test as role, then Now viewing as her", "Performance Analyzer with her account", "DAX query view with USERNAME() filters", "Lineage view of the semantic model"],
  "A", "Now viewing as lets you test a specific person or role combination.", source=RLS,
  why=["Tests a specific user.", "Measures time.", "Runs as you.", "Shows dependencies."]),

# ---------------- D1 governance (1)
Q('gov', 's', "A report is labeled Highly Confidential. A workspace Viewer opens it in the Power BI service. What does the label change about her access in the service?",
  ["Nothing; permissions control access", "She is blocked until IT approves", "She sees the report with data masked", "She can view it but not filter it"],
  "A", "In the service, labels don't affect access; protection applies to exported files.", source=PBILAB,
  why=["Labels don't gate service access.", "No such workflow.", "Labels don't mask data.", "No such restriction."]),

# ---------------- D1 lifecycle (3)
Q('alm', 's', "A Power BI project folder holds one semantic model folder and two report folders, but only one .pbip file. How can you open the second report?",
  ["Open definition.pbir", "Rename its folder to .pbix", "Import it as a .pbit file", "Open the model's TMDL file"],
  "A", "Each report can be opened directly from its definition.pbir.", source=PBIP,
  why=["Report entry file.", "Breaks the format.", "Not a template.", "Opens no report."]),
Q('alm', 'yn', "For each statement about deployment rules, select Yes if it is true.",
  ["Rules are created on the target stage.", "A new rule changes the target item immediately, without deploying.", "You must own the item to create a rule for it."],
  "YNY", "Rules live on the target stage, take effect at the next deployment and need item ownership.", source=DRULES,
  why=["Target stage only.", "Applied at next deployment.", "Ownership required."]),
Q('alm', 's', "Git integration reports a conflict: the same report changed in your workspace and in the branch. You want the branch version. What can you do?",
  ["Undo your change, then Update", "Commit your change with force enabled", "Disconnect Git and delete the report", "Deploy the report from another stage"],
  "A", "Discard the workspace change and pull from Git, or resolve in Git with a branch and PR.", source=GIT,
  why=["Keeps the branch version.", "No force commit in Fabric.", "Loses history needlessly.", "Doesn't resolve Git state."]),

# ---------------- D1 reuse (2)
Q('reuse', 's', "Impact analysis on a semantic model lists 3 items as Limited access. What does that mean?",
  ["You lack access to them", "They are reports in a personal workspace", "They depend on the model only partially", "They have sensitivity labels applied"],
  "A", "Items you can't access aren't named, because names may contain personal data.", source=IMPACT,
  why=["Hidden names, no access.", "Not what it means.", "Not what it means.", "Not what it means."]),
Q('reuse', 's', "A model must refresh more than 48 times a day on a Fabric capacity. Which approach has no daily refresh limit?",
  ["Refresh through the XMLA endpoint", "Scheduled refresh every 15 minutes", "Refresh now from the service menu", "Automatic page refresh in reports"],
  "A", "XMLA refreshes aren't limited to 48 per day.", source=XMLA,
  why=["No daily cap.", "Counts toward the cap.", "Counts toward the cap.", "Refreshes visuals, not the model."]),

# ---------------- D2 get (7)
Q('get', 's', "Data scientists store raw audio files, transcripts and Delta tables, and process them with notebooks. Which store should you create?",
  ["A lakehouse", "A warehouse", "A KQL database", "A SQL database"],
  "A", "Lakehouses store any file type and Delta tables for Spark.", source=STORE,
  why=["Files plus Delta for Spark.", "Tables only.", "Events, not audio.", "OLTP, not files."]),
Q('get', 's', "Admins want an alert whenever an item is created or deleted in a workspace. Which Real-Time hub category provides these events?",
  ["Fabric workspace item events", "Microsoft sources: Azure Event Hubs", "Data streams from your eventstreams", "Azure events: storage account events"],
  "A", "Workspace item events are Fabric events in Real-Time hub.", source=RTH,
  why=["Item create/delete events.", "Streams you send yourself.", "Your own streams.", "Storage blobs, not items."]),
Q('get', 's', "You enable OneLake availability for an existing KQL database that already holds two years of data. The history must also appear in OneLake. What should you select?",
  ["Apply to existing tables", "A shorter target latency", "A longer caching policy", "A table-level shortcut"],
  "A", "Apply to existing tables backfills historical data when enabling at database level.", source=EHOL,
  why=["Backfills history.", "Affects new data only.", "Query cache, not OneLake.", "Doesn't backfill."]),
Q('get', 's', "OneLake integration can't be turned on for any semantic model in your tenant. Which admin setting should you check?",
  ["Semantic models can export data to OneLake", "Allow XMLA endpoints and Analyze in Excel", "Users can create Fabric items in workspaces", "Service principals can use Fabric APIs"],
  "A", "That tenant setting controls exporting semantic models to OneLake.", source=SMOL,
  why=["Controls the feature.", "Different feature.", "Also needed, but enabled by default.", "Unrelated."]),
Q('get', 's', "Why should you share a cloud connection only with trusted users?",
  ["Users with access reuse its credentials", "Shared connections stop working after 30 days", "Each user doubles the connection's capacity cost", "Sharing turns off the connection's encryption"],
  "A", "Anyone with access can use the stored credentials, including to write to the source.", source=CONN,
  why=["Credentials are reused.", "Not true.", "Not true.", "Not true."]),
Q('get', 's', "In the OneLake catalog, a user selects a lakehouse in the list. What can she see in the item details without leaving the list?",
  ["Metadata, lineage and permissions", "The capacity's throttling history", "Every query that ran on the item", "The Git commit history of the item"],
  "A", "The in-context details show metadata, lineage and permissions.", source=EXPLORE,
  why=["Shown in details.", "Capacity metrics app.", "Query history lives elsewhere.", "In Git, not the catalog."]),
Q('get', 's', "You want T-SQL access to eventhouse data through a SQL analytics endpoint. What must be enabled on the KQL database?",
  ["OneLake availability + schema sync", "A caching policy of at least 30 days", "Query acceleration for shortcuts", "A materialized view per table"],
  "A", "The SQL analytics endpoint is available when OneLake availability and schema synchronization are on.", source=EHOL,
  why=["Both are required.", "Not related.", "Different feature.", "Not required."]),

# ---------------- D2 transform (9)
Q('xf', 's', "You must persist a daily summary of dbo.Sales as a new warehouse table in one statement. What should you use?",
  ["A CTAS statement", "CREATE VIEW AS SELECT", "SELECT with a CTE", "INSERT INTO a view"],
  "A", "CTAS creates and fills a table from a query.", source=TSQL,
  why=["Creates a stored table.", "Not persisted data.", "Not persisted.", "Views aren't load targets."]),
Q('xf', 's', "A staging table has exact duplicate rows (every column equal). A view must return each row once. What is simplest?",
  ["SELECT DISTINCT", "GROUP BY with SUM", "ROW_NUMBER() = 2", "UNION ALL"],
  "A", "DISTINCT removes fully identical rows.", source=TSQL,
  why=["Removes exact duplicates.", "Changes values.", "Keeps duplicates only.", "Adds duplicates."]),
Q('xf', 's', "An exported Excel sheet has four title lines above the real header row. What should you do first in Power Query?",
  ["Remove top rows, then promote headers", "Remove bottom rows, then transpose the table", "Remove duplicates, then fill the headers down", "Unpivot the columns, then promote the headers"],
  "A", "Drop the junk lines, then promote the header row.", source=PQ + "filter-row-position",
  why=["Correct order.", "Wrong end of the sheet.", "Doesn't remove title lines.", "Reshapes wrongly."]),
Q('xf', 's', "You want a column that extracts the domain from email addresses by typing two example outputs, without writing M code. What should you use?",
  ["Column from examples", "Conditional column", "Index column", "Duplicate column"],
  "A", "Column from examples infers the transformation from sample outputs.", source=PQ + "column-from-example",
  why=["Learns from examples.", "Rule-based, needs conditions.", "Row numbers.", "Copies values."]),
Q('xf', 's', "Money values must be loaded with four decimal places of precision and without floating-point rounding errors. Which Power Query type should you choose?",
  ["Fixed decimal", "Decimal number", "Whole number", "Percentage"],
  "A", "Fixed decimal (currency) stores up to four decimals exactly.", source=TYPES,
  why=["Exact to four decimals.", "Floating point.", "Drops decimals.", "Changes meaning."]),
Q('xf', 'm2', "A warehouse view feeds a Sales fact to Power BI. Which two changes in the view reduce work in the semantic model? Each correct answer is a complete solution.",
  ["Add derived columns such as OrderYear in the view", "Filter out rows older than the reporting window", "Return every source column in case it's needed", "Convert all numeric keys to text with CAST", "Join every dimension into the fact as text"],
  "AB", "Compute columns upstream and drop unneeded rows before the model loads them.", source=REDUCE,
  why=["Avoids calculated columns.", "Fewer rows to load.", "More memory.", "Text keys compress worse.", "Bloats the fact."]),
Q('xf', 's', "In Power Query you must create a FullAddress column from Street, City and Zip with a comma between them. What should you use?",
  ["Merge columns", "Split column", "Pivot column", "Group by"],
  "A", "Merge columns concatenates columns with a separator.", source=L + "powerquery-m/table-combinecolumns",
  why=["Joins with a separator.", "Splits.", "Reshapes.", "Aggregates."]),
Q('xf', 's', "Sales totals must be summarized per store per day in a warehouse view. Which clause produces one row per store per day?",
  ["GROUP BY StoreID, SaleDate", "ORDER BY StoreID, SaleDate", "PARTITION BY StoreID, SaleDate", "DISTINCT ON StoreID, SaleDate"],
  "A", "GROUP BY collapses rows to the chosen grain for aggregation.", source=HAVING,
  why=["Aggregation grain.", "Sorts only.", "Window clause, no collapse.", "Not T-SQL."]),
Q('xf', 's', "A view should expose an OrderYear column for slicing, derived from OrderDate. Which expression should you use?",
  ["YEAR(OrderDate)", "DATEPART(OrderDate)", "CAST(OrderDate AS year)", "FORMAT(OrderDate)"],
  "A", "YEAR returns the year part of a date.", source=CVIEW,
  why=["Returns the year.", "Needs a datepart argument.", "No year type.", "Needs a format."]),

# ---------------- D2 query (6)
Q('query', 's', "You need orders from all of 2026 in a warehouse query, where OrderDate is a datetime2 column. Which filter is safest?",
  ["OrderDate >= '2026-01-01' AND OrderDate < '2027-01-01'", "OrderDate BETWEEN '2026-01-01' AND '2026-12-31'", "YEAR(OrderDate) = 2026 OR YEAR(OrderDate) = 2027", "OrderDate LIKE '2026%' AND OrderDate IS NOT NULL"],
  "A", "A half-open range includes all times on 31 December.", source=TSQL,
  why=["Includes the whole last day.", "Misses times after midnight on 31 Dec.", "Includes 2027.", "LIKE on dates is unreliable."]),
Q('query', 's', "In KQL you need plays of titles whose name contains the word 'live'. Which filter should you use?",
  ["where TitleName contains \"live\"", "where TitleName == \"live\"", "where TitleName startswith \"x\"", "project TitleName = \"live\""],
  "A", "contains matches a substring.", source=KWHERE,
  why=["Substring match.", "Exact match.", "Wrong value.", "Not a filter."]),
Q('query', 's', "You need a DAX query returning products whose color is Red. Which statement is correct?",
  ["EVALUATE FILTER(Product, Product[Color] = \"Red\")", "EVALUATE CALCULATE(Product, Product[Color] = \"Red\")", "SELECT * FROM Product WHERE Color = \"Red\"", "EVALUATE Product WHERE Product[Color] = \"Red\""],
  "A", "FILTER returns a table; EVALUATE outputs it.", source=DQ,
  why=["Valid table query.", "CALCULATE returns a scalar.", "SQL, not DAX.", "No WHERE in DAX."]),
Q('query', 's', "In DAX query view you want a quick summary of a column's min, max and distinct count without writing a query. What should you do?",
  ["Use the column's Show column statistics", "Open Performance Analyzer and select Refresh visuals", "Use the Model view properties pane for that column", "Add a card visual for each statistic to a report"],
  "A", "Quick queries generate a column statistics query for you.", source=DQV,
  why=["Generates the query.", "Measures visuals.", "No statistics there.", "Manual and slow."]),
Q('query', 's', "A mirrored database has a SQL analytics endpoint. A non-coder wants to build a grouped query over it. What can she use?",
  ["The visual query editor", "A KQL queryset", "Tabular Editor", "The XMLA endpoint"],
  "A", "The visual query editor works on warehouses, SQL analytics endpoints and mirrored databases.", source=VQE,
  why=["No-code querying.", "KQL, not SQL sources.", "Model editing tool.", "Semantic model access."]),
Q('query', 's', "In KQL you need the plays sorted from newest to oldest. Which operator should you add?",
  ["sort by Ts desc", "order Ts newest", "top by Ts", "summarize by Ts desc"],
  "A", "sort by orders rows; desc gives newest first.", source=KTOP,
  why=["Valid sort.", "Not KQL.", "Needs a count.", "Aggregates."]),

# ---------------- D3 model (3)
Q('model', 's', "Date relates to Sales twice (OrderDate active, DueDate inactive). Users want two slicers, order month and due month, used together. What should you do?",
  ["Add a separate Due Date table", "Make the DueDate relationship active as well", "Use USERELATIONSHIP inside each visual's filter", "Set the DueDate relationship to filter both ways"],
  "A", "Filtering by two roles at once needs a table per role.", source=ACTIVE,
  why=["Two active paths.", "Only one can be active.", "Not a visual feature.", "Doesn't activate it."]),
Q('model', 's', "Adding a bi-directional relationship gives an error about ambiguous paths between two tables. What is the recommended fix?",
  ["Revert it to single direction", "Add another active relationship between them", "Change all relationships to many-to-many", "Mark the dimension table as a date table"],
  "A", "Ambiguity comes from multiple filter paths; remove bi-directional filtering or use USERELATIONSHIP.", source=REL,
  why=["Removes the extra path.", "More ambiguity.", "Slower, still ambiguous.", "Unrelated."]),
Q('model', 's', "A Product dimension refresh fails with an error about duplicate values in ProductKey. What is the cause?",
  ["The one side of a relationship isn't unique", "The table has too many columns for Import", "The model uses Auto date/time on that table", "Bi-directional filtering is turned on for it"],
  "A", "The one side must hold unique values; duplicates make the refresh fail.", source=REL,
  why=["Uniqueness is enforced.", "Not a limit here.", "Unrelated.", "Unrelated."]),

# ---------------- D3 DAX (3)
Q('dax', 's', "A measure must show a note when the Product table is filtered by any slicer, directly on Product or through a related table. Which function should you test?",
  ["ISCROSSFILTERED(Product[ProductKey])", "ISFILTERED(Product[ProductKey])", "HASONEFILTER(Product[ProductKey])", "ISINSCOPE(Product[ProductKey])"],
  "A", "ISCROSSFILTERED is TRUE for direct or related filters; ISFILTERED only for direct ones.", source=INFO,
  why=["Direct or indirect filters.", "Direct filters only.", "One filtered value only.", "Grouping level only."]),
Q('dax', 's', "A measure must show each category's share of the total for the categories visible after slicers, not of all categories. Which denominator should you use?",
  ["CALCULATE([Sales], ALLSELECTED(Product[Category]))", "CALCULATE([Sales], ALL(Product[Category]))", "CALCULATE([Sales], REMOVEFILTERS())", "CALCULATE([Sales], VALUES(Product[Category]))"],
  "A", "ALLSELECTED keeps filters from outside the visual, such as slicers.", source=ALLSEL,
  why=["Visible total.", "All categories, ignoring slicers.", "Removes every filter.", "Keeps the row's category."]),
Q('dax', 's', "A YoY % calculation item shows values like 0.12 because it uses the base measure's currency format. What should you do?",
  ["Set a format string on that item", "Wrap SELECTEDMEASURE() in FORMAT()", "Change the format of every base measure", "Add a field parameter for the format"],
  "A", "Calculation items can have their own dynamic format string.", source=CALCG,
  why=["Item-level format.", "Returns text.", "Wrong for base values.", "Not a format tool."]),

# ---------------- D3 performance (3)
Q('perf', 's', "A Power Query staging query only feeds two merges and isn't used in reports, but it's loaded into the model. What should you do?",
  ["Turn off Enable load for it", "Hide it in the report view", "Set it to DirectQuery mode", "Mark it as a date table"],
  "A", "Disabling load keeps it out of the model while it still feeds other queries.", source=REDUCE,
  why=["Not loaded, still used.", "Still uses memory.", "Still in the model.", "Unrelated."]),
Q('perf', 's', "Performance Analyzer shows one map visual with a long Visual display time while its DAX query is fast. What is the likely cause?",
  ["The visual's own rendering", "A slow measure in the model", "A slow DirectQuery source", "Too many RLS roles defined"],
  "A", "Visual display is drawing time, including geocoding or images.", source=PA,
  why=["Drawing is slow.", "DAX time is low.", "Would show in Direct query.", "Would show in DAX time."]),
Q('perf', 's', "The first refresh of a very large incremental refresh model would exceed the refresh time limit. What can you do?",
  ["Load partitions via XMLA", "Shorten the scheduled refresh frequency", "Turn off query folding for the source", "Enable Auto date/time before publishing"],
  "A", "XMLA lets you create and process partitions individually for the initial load.", source=IR,
  why=["Load partitions step by step.", "Doesn't shorten the first load.", "Makes it slower.", "Adds work."]),

# ---------------- D3 Direct Lake (3)
Q('dl', 's', "Automatic updates are on for a Direct Lake model, but after a refresh error new data stopped appearing. What should you do?",
  ["Run an on-demand refresh that succeeds", "Turn off the model's large storage format", "Switch the behavior to DirectQueryOnly", "Recreate the model from the lakehouse"],
  "A", "After a non-recoverable error, automatic updates pause until an on-demand refresh succeeds.", source=DLH,
  why=["Resumes automatic updates.", "Unrelated.", "Changes query mode, not framing.", "Unnecessary."]),
Q('dl', 'yn', "For each statement about Direct Lake, select Yes if it is true.",
  ["It can connect through an on-premises data gateway.", "The model must be in the same region as the source data.", "Models can't be created in My Workspace."],
  "NYY", "Direct Lake uses cloud connections only, must match the data's region and isn't supported in personal workspaces.", source=DLO,
  why=["Cloud connections only.", "Same region required.", "Personal workspaces aren't supported."]),
Q('dl', 's', "A Direct Lake on OneLake model uses RLS roles. Which connection setup is strongly recommended?",
  ["A fixed identity connection", "Single sign-on for every query", "An on-premises data gateway", "A personal OAuth connection"],
  "A", "A fixed identity cloud connection is recommended for RLS on Direct Lake.", source=DLO,
  why=["Recommended with RLS.", "Not the recommendation.", "Not supported.", "Tied to one person."]),
]
