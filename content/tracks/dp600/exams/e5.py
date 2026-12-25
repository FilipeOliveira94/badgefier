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
Q('model', 's', "Each new semantic model that developers publish to RC-Analytics stops refreshing once it passes 10 GB, until someone changes its settings. What should you configure so that this doesn't happen to the next models?",
  ["The workspace's default storage format", "The domain's delegated settings", "The workspace's license mode", "The capacity's semantic model workload"],
  "A", "Models in the small format can't grow past 10 GB. A Premium workspace can set Large semantic model storage format as the default for new models.", case=True, source=LARGE,
  why=["Applies to every new model.", "Domains can take over settings such as certification and default labels, not storage format.", "It ties the workspace to a capacity; new models still start in the small format.", "It holds limits such as query memory and timeout, not the format of new models."]),
Q('access', 's', "You need to meet the requirement for marketing analysts. How should you implement RLS?",
  ["One role filtering AnalystCountry by USERPRINCIPALNAME()", "One role per country, each with a fixed Country filter", "A calculated column on Plays that stores each email", "Separate semantic models, one for every analyst"],
  "A", "A mapping table with several rows per user works with one dynamic role; filters flow to the facts.", case=True, source=RLS,
  why=["Dynamic RLS handles many countries per user.", "12 roles plus membership upkeep.", "Can't depend on the query user.", "Duplication."]),
Q('reuse', 's', "You need to meet the requirement for the March 2026 partition. What should engineers use?",
  ["A TMSL refresh of that partition through the XMLA endpoint", "A TMSL createOrReplace of the partition through XMLA", "The Refresh now command of the model in the service", "The Detect data changes option on the refresh policy"],
  "A", "XMLA lets you refresh individual partitions, including backdated ones.", case=True, source=IR,
  why=["Partition-level refresh.", "It redefines the partition; the rows are only loaded by a refresh command.", "It applies the refresh policy to every table; you can't pick a month.", "It checks only the periods inside the refresh window, and only on a normal refresh."]),
Q('query', 's', "You need to meet the requirement for the content team. Which KQL query should you use?",
  ["Plays | where Ts > ago(1d) | summarize V = dcount(UserId) by TitleId | top 10 by V", "Plays | where Ts > ago(1d) | summarize V = dcount(UserId) by TitleId | top 10 by V asc", "Plays | summarize V = dcountif(UserId, Ts > ago(1d)) by TitleId | take 10", "Plays | where Ts > ago(1d) | summarize V = dcount(TitleId) by UserId | top 10 by V"],
  "A", "Filter the day, count distinct users per title, then take the top 10 by that count. top sorts descending by default; take doesn't sort.", case=True, source=KDC,
  why=["Distinct viewers, top 10.", "asc reverses the default order of top and returns the least watched titles.", "The count is right, but take returns any 10 titles, not the highest.", "It counts titles per user, so it returns the 10 users who watched most titles."]),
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
  ["Open definition.pbir", "Open the .platform file", "Open report.json", "Open definition.pbism"],
  "A", "Each report can be opened directly from its definition.pbir.", source=PBIP,
  why=["Report entry file.", "It has the item's name and logical ID for Git integration.", "It holds the report's content; Desktop doesn't open a project from it.", "It belongs to the semantic model folder, not to a report."]),
Q('alm', 'yn', "For each statement about deployment rules, select Yes if it is true.",
  ["Rules are created on the target stage.", "A new rule changes the target item immediately, without deploying.", "You must own the item to create a rule for it."],
  "YNY", "Rules live on the target stage, take effect at the next deployment and need item ownership.", source=DRULES,
  why=["Target stage only.", "Applied at next deployment.", "Ownership required."]),
Q('alm', 's', "Git integration reports a conflict: the same report changed in your workspace and in the branch. You want the branch version. What can you do?",
  ["Undo your change, then Update", "Commit your change, then Update", "Checkout a new branch and commit there", "Undo your change, then Commit"],
  "A", "Undo returns the item to its last synced state, so Update can bring in the branch version. Update with Accept incoming changes does the same.", source=GIT,
  why=["Keeps the branch version.", "Commit is disabled while the item is in conflict, and it would push your version.", "It stores your version in another branch; the workspace doesn't get the branch version.", "After the undo there is nothing to commit, and the workspace still lacks the branch version."]),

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
Q('get', 's', "Admins want an alert when someone deletes a notebook or a data pipeline. Which Real-Time hub category provides these events?",
  ["Fabric workspace item events", "Fabric capacity overview events", "Fabric job events", "Fabric OneLake events"],
  "A", "Workspace item events are Fabric events in Real-Time hub. OneLake events cover files and folders, and job events cover runs.", source=RTH,
  why=["Item create/delete events.", "They report capacity use and state changes.", "They report runs that start, succeed or fail, such as a pipeline run.", "They report files and folders created or deleted in OneLake, not workspace items."]),
Q('get', 's', "You enable OneLake availability for an existing KQL database that already holds two years of data. The history must also appear in OneLake. What should you select?",
  ["Apply to existing tables", "A shorter target latency", "A longer caching policy", "A table-level shortcut"],
  "A", "Apply to existing tables backfills historical data when enabling at database level.", source=EHOL,
  why=["Backfills history.", "Affects new data only.", "Query cache, not OneLake.", "Doesn't backfill."]),
Q('get', 's', "Users of one F64 capacity can't turn on OneLake integration for their import semantic models. Users of another F64 capacity in the same tenant can. Which admin setting should you check?",
  ["Semantic models can export data to OneLake", "Allow XMLA endpoints and Analyze in Excel", "Users can create Fabric items", "Service principals can use Fabric APIs"],
  "C", "While 'Users can create Fabric items' is off, users can't turn on OneLake integration. Capacity admins can change this setting for their own capacity. The export setting applies to the whole organization.", source=SMOL,
  why=["It applies to the whole organization, so both capacities would have the problem.", "It covers XMLA and Excel connections to semantic models, not OneLake integration.", "It can be turned off for a single capacity, and then OneLake integration can't be turned on there.", "It's about apps that call the Fabric APIs, not about users."], rev=2),
Q('get', 's', "Why should you share a cloud connection only with trusted users?",
  ["Users with access reuse its credentials", "Users with access can read its password", "Users with access can change its server", "Users with access become its co-owners"],
  "A", "Anyone with access can use the stored credentials, including to write to the source.", source=CONN,
  why=["Credentials are reused.", "The stored password is never shown; they can only connect with it.", "Only owners can edit the connection; the User role can't.", "Owner is a separate role; User and User with resharing don't include it."]),
Q('get', 's', "In the OneLake catalog, a user selects a lakehouse in the list. What can she see in the item details without leaving the list?",
  ["Metadata, lineage and permissions", "Capacity units used in 14 days", "Who opened it and exported data", "Pending changes and commit history"],
  "A", "The in-context details show metadata, lineage and permissions.", source=EXPLORE,
  why=["Shown in details.", "The Fabric Capacity Metrics app shows them.", "User activity is in the audit log.", "The workspace's Source control pane and the Git repository show them."]),
Q('get', 's', "You want T-SQL access to eventhouse data through a SQL analytics endpoint. What must be enabled on the KQL database?",
  ["OneLake availability + schema sync", "A caching policy of at least 30 days", "Query acceleration for shortcuts", "A materialized view per table"],
  "A", "The SQL analytics endpoint is available when OneLake availability and schema synchronization are on.", source=EHOL,
  why=["Both are required.", "Not related.", "Different feature.", "Not required."]),

# ---------------- D2 transform (9)
Q('xf', 's', "You must persist a daily summary of dbo.Sales as a new warehouse table in one statement. What should you use?",
  ["A CTAS statement", "A COPY INTO statement", "A table clone (AS CLONE OF)", "An INSERT ... SELECT"],
  "A", "CTAS creates and fills a table from a query. INSERT ... SELECT and COPY INTO need a table that exists.", source=TSQL,
  why=["Creates a stored table.", "It loads files into a table that already exists; it doesn't summarize dbo.Sales.", "It copies dbo.Sales as it is; a clone can't aggregate.", "The target table must already exist, so it takes a second statement."]),
Q('xf', 's', "A staging table in a warehouse has exact duplicate rows (every column equal). A T-SQL view must return each row once. What is simplest?",
  ["SELECT DISTINCT", "SELECT TOP 1 WITH TIES", "WHERE ROW_NUMBER() = 1", "SELECT UNIQUE"],
  "A", "DISTINCT removes fully identical rows. ROW_NUMBER also works, but only from a CTE or subquery.", source=TSQL,
  why=["Removes exact duplicates.", "It returns only the rows tied for first place in the ORDER BY, not one of each.", "T-SQL doesn't allow window functions in WHERE; it needs a CTE around it.", "Other SQL dialects accept it; T-SQL only has DISTINCT."]),
Q('xf', 's', "You connect to an Excel sheet. Power Query shows the text 'Sales report 2026' as the name of the first column. The real names (Store, Date, Amount) are in the fourth row, below more title lines. What should you do first?",
  ["Remove top rows, then promote headers", "Remove blank rows, then promote headers", "Keep top rows, then promote headers", "Promote headers, then remove top rows"],
  "A", "Drop the title lines above the real names, then promote that row to headers.", source=PQ + "filter-row-position",
  why=["Correct order.", "The title lines have text, so they stay and one becomes the header.", "It keeps the title lines and drops the data below.", "The first title line becomes the header, and the real header row is removed with the rest."]),
Q('xf', 's', "You need a new column with the domain of each email address. You want to type the result for the first two rows and let Power Query write the formula. What should you use?",
  ["Column from examples", "Flash Fill", "Invoke custom function", "Custom column"],
  "A", "Column from examples infers the transformation from sample outputs.", source=PQ + "column-from-example",
  why=["Learns from examples.", "It's an Excel worksheet feature; Power Query doesn't have it.", "It runs a function that already exists on each row; it doesn't learn from typed results.", "You write the M formula yourself."]),
Q('xf', 's', "Money values must be loaded with four decimal places of precision and without floating-point rounding errors. Which Power Query type should you choose?",
  ["Fixed decimal", "Decimal number", "Whole number", "Percentage"],
  "A", "Fixed decimal (currency) stores up to four decimals exactly.", source=TYPES,
  why=["Exact to four decimals.", "Floating point.", "Drops decimals.", "Changes meaning."]),
Q('xf', 'm2', "A warehouse view feeds a Sales fact to Power BI. Which two changes in the view reduce work in the semantic model? Each correct answer is a complete solution.",
  ["Add derived columns such as OrderYear in the view", "Filter out rows older than the reporting window", "Add a ROW_NUMBER column as a unique fact row key", "Return OrderDate as datetime2, with its time part", "Sort the rows with ORDER BY on the date column"],
  "AB", "Compute columns upstream and drop unneeded rows before the model loads them. Columns with many distinct values make the model larger.", source=REDUCE,
  why=["Avoids calculated columns.", "Fewer rows to load.", "A unique value per row compresses badly and makes the model larger.", "The time adds many distinct values; a date column compresses far better.", "A view can't have ORDER BY without TOP, and Power BI orders rows itself when it compresses."]),
Q('xf', 's', "In Power Query you add a custom column with the formula [Street] & \", \" & [City] & \", \" & [Zip]. In rows without a Zip the result is null, although Street and City have values. What should you use to get an address in those rows too?",
  ["Merge columns", "Change type to Text", "Replace errors", "Fill down"],
  "A", "The & operator returns null when one of its values is null. Merge columns puts a separator between the columns, and on the Add column tab it uses Text.Combine, which skips nulls.", source=L + "powerquery-m/table-combinecolumns",
  why=["Joins the columns with a separator and doesn't fail on a null.", "A null stays null in a text column, and & with a null still returns null.", "The result is null, not an error, so the step changes nothing.", "It writes the address of the row above into the empty rows."]),
Q('xf', 's', "A warehouse view summarizes sales with GROUP BY ROLLUP (StoreID, SaleDate). A report that adds up the rows of the view shows three times the real sales. Which clause should the view use instead?",
  ["GROUP BY StoreID, SaleDate", "GROUP BY CUBE (StoreID, SaleDate)", "PARTITION BY StoreID, SaleDate", "GROUP BY GROUPING SETS ((StoreID, SaleDate), ())"],
  "A", "ROLLUP adds a subtotal per store and a grand total to the rows per store and day, so every sale is counted three times. A plain GROUP BY returns only the rows per store and day.", source=HAVING,
  why=["Aggregation grain.", "It adds even more subtotals: per store, per day and a grand total.", "Window clause, no collapse.", "The empty set adds a grand total row, so the report shows twice the sales."]),
Q('xf', 's', "A view should expose an OrderYear column for slicing, derived from OrderDate. Which expression should you use?",
  ["YEAR(OrderDate)", "DATEPART(OrderDate)", "CAST(OrderDate AS year)", "FORMAT(OrderDate)"],
  "A", "YEAR returns the year part of a date.", source=CVIEW,
  why=["Returns the year.", "Needs a datepart argument.", "No year type.", "Needs a format."]),

# ---------------- D2 query (6)
Q('query', 's', "You need orders from all of 2026 in a warehouse query, where OrderDate is a datetime2 column. Which filter is safest?",
  ["OrderDate >= '2026-01-01' AND OrderDate < '2027-01-01'", "OrderDate BETWEEN '2026-01-01' AND '2026-12-31'", "OrderDate BETWEEN '2026-01-01' AND '2027-01-01'", "OrderDate > '2026-01-01' AND OrderDate < '2027-01-01'"],
  "A", "A half-open range includes all times on 31 December and nothing from 2027. BETWEEN includes both of its ends.", source=TSQL,
  why=["Includes the whole last day.", "Misses times after midnight on 31 Dec.", "BETWEEN includes both ends, so orders at midnight on 1 January 2027 get in.", "It misses orders stamped exactly at midnight on 1 January 2026."]),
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
  ["Revert it to single direction", "Apply the security filter in both directions", "Change its cardinality to one-to-one", "Change its cardinality to many-to-many"],
  "A", "Ambiguity comes from multiple filter paths; remove bi-directional filtering or use USERELATIONSHIP.", source=REL,
  why=["Removes the extra path.", "It extends RLS filters across the relationship; it doesn't remove a path.", "One-to-one relationships always filter in both directions, so the extra path stays.", "Cardinality doesn't remove a filter path while both directions stay on."]),
Q('model', 's', "The source now adds a row to Product each time a price changes, with the same ProductKey as before. Since then the refresh of the semantic model fails. Sales relates to Product on ProductKey. What is the cause?",
  ["The one side of a relationship isn't unique", "Several fact tables relate to the same key", "Some ProductKey values in Sales have no match", "The Sales table repeats each ProductKey"],
  "A", "The one side must hold unique values; duplicates make the refresh fail.", source=REL,
  why=["Uniqueness is enforced.", "One dimension can filter many fact tables.", "The model adds a blank row for them; the refresh doesn't fail.", "The many side is expected to hold repeated values."]),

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
  ["The visual's own rendering", "Its field parameters", "The filters of an RLS role", "A wait for other visuals to finish"],
  "A", "Visual display is drawing time, including geocoding or images. Waiting for other visuals is counted under Other.", source=PA,
  why=["Drawing is slow.", "Their time has its own line, Evaluated parameters.", "They run inside the query, so the time would show under DAX query.", "Performance Analyzer counts waiting under Other."]),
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
