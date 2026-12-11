from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 3"
CASE_NAME = "Wide World Importers"
CASE = """
**Overview.** Wide World Importers distributes novelty goods to retailers in 30 countries. It uses Fabric with an Azure DevOps repository for source control.

**Existing environment.**
- Workspace WWI-Data holds lakehouse LH_Sales and a warehouse WH_Inventory.
- Inventory Model uses Direct Lake on SQL over WH_Inventory. Its Direct Lake behavior is Automatic.
- LH_Sales table StockMoves is written by a streaming job; it now has about 9,000 small Parquet files.
- Report developers build reports in Power BI Desktop. The Fabric admin has enabled certification and named a group of data stewards as reviewers.
- Supplier price lists arrive as Excel files in a SharePoint library.

**Requirements.**
- Report developers must work in Desktop, keep every change in the DevOps repository and review changes through pull requests.
- If Inventory Model can't answer a query in Direct Lake mode, the query must fail so the team notices, rather than run slowly.
- Report queries on StockMoves must be faster.
- Country managers are restricted by RLS to their own country, but one visual must compare their country with the total of all countries.
- Sales Model must carry the Certified badge.
- Price lists must be loaded into LH_Sales every morning with a low-code tool.
"""

QS = [
# ---------------- Case study (6)
Q('alm', 's', "You need to meet the requirement for report developers. What should they do in Power BI Desktop?",
  ["Save as a .pbip project in a local clone of the repository", "Save .pbix files to a SharePoint library with versioning", "Export a .pbit after each change and attach it to a work item", "Publish to the service and rely on the workspace version history"],
  "A", "A Power BI project stores report and model as text, so changes can be committed and reviewed in pull requests.", case=True, source=PBIP,
  why=["Text files in Git, PR review.", "No Git, no line-level review.", "Templates aren't source control.", "Not a repository with PRs."]),
Q('dl', 's', "You need to meet the requirement for Inventory Model. What should you change?",
  ["Set Direct Lake behavior to DirectLakeOnly", "Set Direct Lake behavior to DirectQueryOnly", "Turn off automatic updates for the model", "Switch the model to Direct Lake on OneLake mode"],
  "A", "DirectLakeOnly makes queries fail instead of falling back to DirectQuery.", case=True, source=DLH,
  why=["Errors instead of fallback.", "Always slow DirectQuery.", "Controls framing, not fallback.", "Also no fallback, but a larger change than needed."]),
Q('dl', 's', "You need to meet the requirement for StockMoves. What should you do first?",
  ["Compact the table with OPTIMIZE", "Add a SQL view over StockMoves", "Set the model to DirectQueryOnly", "Raise the model's refresh frequency"],
  "A", "Many small files slow transcoding and count against guardrails; compacting them into fewer, larger files helps.", case=True, source=DLO,
  why=["Fewer files, faster loads.", "Views cause fallback or aren't supported.", "Slower, not faster.", "More framing doesn't fix file count."]),
Q('access', 's', "You need to meet the requirement for the comparison visual. What should you do?",
  ["A hidden summary table of country totals", "Write a measure that uses ALL to remove the RLS filter", "Add the managers to a second role that returns TRUE()", "Turn off RLS for the visual in the report settings"],
  "A", "DAX can't override RLS; a summary table that the role doesn't filter provides totals safely (partial RLS).", case=True, source=RLSG,
  why=["Partial RLS pattern.", "DAX can't remove RLS filters.", "Roles are additive: they'd see all rows.", "No such report setting."]),
Q('gov', 's', "You need to meet the requirement for Sales Model. Who can apply the Certified badge?",
  ["A data steward in the reviewer group", "Any user with write permission on it", "The owner of the WWI-Data workspace", "Any Fabric admin, without a request"],
  "A", "Only reviewers authorized by the Fabric admin can certify; others can request certification.", case=True, source=ENDORSE,
  why=["Authorized reviewers certify.", "Write permission allows Promoted only.", "Workspace role isn't enough.", "Certification goes to named reviewers."]),
Q('get', 's', "You need to meet the requirement for the price lists. What should you use?",
  ["A Dataflow Gen2 writing to the lakehouse", "A notebook that reads SharePoint with a Python library", "A Copy job that reads the SharePoint REST endpoint", "An eventstream with a SharePoint custom endpoint"],
  "A", "Dataflow Gen2 is the low-code Power Query tool with SharePoint connectors and lakehouse destinations.", case=True, source=DFG2,
  why=["Low code, Excel and SharePoint support.", "Code, not low code.", "More setup for Excel parsing.", "Streams events, not files."]),

# ---------------- D1 access (4)
Q('access', 's', "An auditor outside the workspace must run T-SQL queries on a warehouse and must not read its files through Spark or OneLake. Which share option should you select?",
  ["Read all data using SQL", "Read all OneLake data", "Build reports", "Share"],
  "A", "ReadData gives T-SQL access only; ReadAll gives file access.", source=SHARE,
  why=["SQL access only.", "Gives file-level access.", "For report building.", "Lets her reshare."]),
Q('access', 'yn', "In a warehouse, Customer.Phone has a partial() mask. For each statement, select Yes if it is true.",
  ["A Viewer sees the masked value.", "A Contributor sees the masked value.", "GRANT UNMASK lets a Viewer see the real value."],
  "YNY", "Viewers see masked data; Admin, Member and Contributor see real values; UNMASK lifts the mask.", source=DDM,
  why=["Viewers are masked.", "Contributors see real data.", "UNMASK removes the mask."]),
Q('access', 's', "Analysts use a Direct Lake on OneLake model over a lakehouse whose SQL analytics endpoint has row-level security. Analysts see every row in reports. What should you do?",
  ["Define RLS roles in the semantic model", "Grant the analysts ReadData on the endpoint", "Switch the model's behavior to Automatic", "Add the analysts as workspace Contributors"],
  "A", "Direct Lake on OneLake doesn't apply SQL-endpoint RLS; semantic-model RLS is supported.", source=DLO,
  why=["Model roles apply to Direct Lake.", "Doesn't make the model enforce SQL RLS.", "Fallback setting is for Direct Lake on SQL.", "Contributors bypass security."]),
Q('access', 's', "You try to add a Microsoft 365 group to an RLS role in the service, and it isn't accepted. What should you use instead?",
  ["A Microsoft Entra security group", "A Power BI workspace role", "A SharePoint site group", "A guest account per user"],
  "A", "RLS supports users, security groups, distribution and mail-enabled groups, not Microsoft 365 groups.", source=RLS,
  why=["Supported and managed centrally.", "Workspace roles aren't model roles.", "Not supported.", "Unnecessary and hard to manage."]),

# ---------------- D1 governance (1)
Q('gov', 's', "A user can open a lakehouse but the sensitivity label menu is greyed out for her. Which prerequisite is she most likely missing?",
  ["Edit permission on the item", "The Fabric administrator role", "Build permission on the item", "A Microsoft 365 E5 license"],
  "A", "Applying labels needs edit permission on the item (and a Pro or PPU license).", source=LABELS,
  why=["Edit rights are needed.", "Not needed.", "Build isn't edit.", "Not the documented prerequisite."]),

# ---------------- D1 lifecycle (2)
Q('alm', 's', "In a deployment pipeline you changed 3 of 25 items in Test. Only those 3 should go to Prod. What should you do?",
  ["Select those items and deploy them", "Deploy the whole Test stage to Prod", "Create a new pipeline for the 3 items", "Copy the items to Prod by hand"],
  "A", "Pipelines support selective deployment of chosen items.", source=DPIPE,
  why=["Deploys only the selection.", "Deploys everything.", "Unnecessary.", "Loses pipeline tracking."]),
Q('alm', 's', "A colleague merged changes into the branch your workspace is connected to. The source control pane shows updates. What should you do to bring them into the workspace?",
  ["Select Update", "Select Commit", "Select Undo", "Select Branch out"],
  "A", "Update pulls changes from Git into the workspace; Commit pushes workspace changes to Git.", source=GIT,
  why=["Git to workspace.", "Workspace to Git.", "Discards local changes.", "Creates a new branch."]),

# ---------------- D1 reuse (3)
Q('reuse', 's', "You want to connect SQL Server Management Studio to the semantic models in workspace Sales Analytics. What should you enter as the server name?",
  ["powerbi://api.powerbi.com/v1.0/myorg/Sales%20Analytics", "https://app.fabric.microsoft.com/groups/Sales Analytics", "Sales Analytics.datawarehouse.fabric.microsoft.com", "onelake.dfs.fabric.microsoft.com/Sales Analytics"],
  "A", "The XMLA endpoint uses the powerbi:// URL with the URI-encoded workspace name.", source=XMLA,
  why=["XMLA connection format.", "Portal URL.", "Not the XMLA format.", "OneLake storage endpoint."]),
Q('reuse', 'm2', "Which two items does a Power BI template (.pbit) file contain? Each correct answer is a complete solution.",
  ["The report pages and visuals", "The queries and their parameters", "The imported table data", "The data source credentials", "The workspace role assignments"],
  "AB", "Templates hold pages, model and queries with parameters, but no data or credentials.", source=PBIT,
  why=["Included.", "Included.", "Excluded.", "Never included.", "Workspace setting, not file content."]),
Q('reuse', 's', "Impact analysis on a dataflow shows 2 child items, but you know that 9 reports depend on it indirectly. How do you see all of them?",
  ["Switch to the All downstream items tab", "Run impact analysis on each workspace", "Open the monitoring hub for the dataflow", "Use Browse by item type in the panel"],
  "A", "The All downstream items tab lists every affected item, not just direct children.", source=IMPACT,
  why=["All levels.", "No such option.", "Shows runs only.", "Groups the current tab only."]),

# ---------------- D2 get (6)
Q('get', 's', "You must be alerted when a new file is created in a specific OneLake folder. Where do you find the events to build the alert?",
  ["Real-Time hub, Fabric events", "OneLake catalog, Explore tab", "Monitoring hub, recent runs", "Lineage view of the lakehouse"],
  "A", "Real-Time hub exposes Fabric events such as OneLake events for alerts.", source=RTH,
  why=["OneLake events live there.", "Finds items, no events.", "Job runs, not file events.", "Dependencies only."]),
Q('get', 's', "A data engineering team uses PySpark and stores JSON logs, images and Delta tables together. Analysts will query the tables with T-SQL. Which store fits best?",
  ["A lakehouse", "A warehouse", "A SQL database", "An eventhouse"],
  "A", "Lakehouses hold any file type for Spark, and T-SQL users read tables through the SQL analytics endpoint.", source=STORE,
  why=["Files plus Delta, Spark plus T-SQL.", "Structured tables only.", "OLTP, not files.", "Events, not images."]),
Q('get', 's', "You turned on OneLake integration for an Import semantic model, but no Delta tables appear in OneLake. What should you do?",
  ["Refresh the semantic model", "Enable XMLA read-write mode", "Create a lakehouse shortcut", "Restart the Fabric capacity"],
  "A", "Tables are exported during refresh; nothing appears until a refresh runs.", source=SMOL,
  why=["Export happens on refresh.", "Only for TMSL export.", "Shortcut needs the tables first.", "Not related."]),
Q('get', 's', "Spark engineers need to read a table that lives in a warehouse from their lakehouse notebooks, without copying it. What should you create?",
  ["A shortcut to the warehouse table", "A Copy activity from the warehouse", "A view in the lakehouse endpoint", "A mirrored database of the warehouse"],
  "A", "Internal shortcuts can point from a lakehouse to warehouse tables.", source=SHORTCUT,
  why=["No copy, Spark readable.", "Copies data.", "Views aren't read by Spark.", "Warehouses aren't mirrored."]),
Q('get', 's', "OneLake availability is enabled on an eventhouse table. An engineer tries to rename the table and it fails. What should he do?",
  ["Turn availability off, rename, then turn it on", "Rename the Delta folder in OneLake directly", "Create a shortcut with the new table name", "Grant himself the database admin role first"],
  "A", "Renaming isn't allowed while OneLake availability is on.", source=EHOL,
  why=["Required sequence.", "OneLake copy is read-only.", "Doesn't rename the table.", "Permissions aren't the issue."]),
Q('get', 's', "A semantic model must refresh from an Oracle database on servers in your own data center. What must be in place?",
  ["An on-premises data gateway", "A OneLake shortcut to Oracle", "A VNet data gateway", "An eventstream source"],
  "A", "On-premises sources need an on-premises data gateway for refresh.", source=CONN,
  why=["Needed for on-premises sources.", "Shortcuts don't target Oracle.", "For Azure virtual networks.", "For streaming data."]),

# ---------------- D2 transform (9)
Q('xf', 's', "In a warehouse you must insert new products from stg.Product into dbo.DimProduct and update changed ones, in one statement. What should you use?",
  ["MERGE", "INSERT ... SELECT", "CREATE TABLE AS SELECT", "TRUNCATE then INSERT"],
  "A", "MERGE handles matched updates and unmatched inserts together; it's supported in Fabric Warehouse.", source=TSQL,
  why=["Upsert in one statement.", "Inserts only.", "Creates a new table.", "Two statements and a full reload."]),
Q('xf', 's', "Facts with a CustomerKey that is missing from DimCustomer must still appear in totals under an Unknown customer. Which join should the fact view use?",
  ["LEFT JOIN, with COALESCE on the name", "INNER JOIN DimCustomer on CustomerKey", "RIGHT JOIN DimCustomer on CustomerKey", "CROSS JOIN DimCustomer with a WHERE filter"],
  "A", "A left join keeps all facts; COALESCE labels missing names Unknown.", source=COALESCE,
  why=["Keeps every fact.", "Drops unmatched facts.", "Keeps customers, may drop facts.", "Multiplies rows."]),
Q('xf', 's', "A view must convert the text column OrderDateText ('2026-12-01') to a date. Every value is valid. Which expression is simplest?",
  ["CAST(OrderDateText AS date)", "STR(OrderDateText)", "CAST(OrderDateText AS int)", "FORMAT(OrderDateText)"],
  "A", "CAST converts a valid ISO date string to date.", source=TRYCAST,
  why=["Valid conversion.", "Converts numbers to text.", "Not a number.", "Formats values as text."]),
Q('xf', 'm2', "A Dataflow Gen2 query has null values in Discount and in Region. Discount nulls must become 0, Region nulls must take the value from the previous row. Which two steps should you use? Each correct answer is part of the solution.",
  ["Replace values on Discount", "Fill down on Region", "Remove empty on Discount", "Fill up on Region", "Keep errors on Region"],
  "AB", "Replace values swaps nulls for 0; Fill down copies the previous row's value.", source=REPLACE,
  why=["null → 0.", "Copies from the row above.", "Removes rows instead.", "Copies from the row below.", "Keeps error rows only."]),
Q('xf', 's', "A FullName column holds 'Last, First'. You need two columns, LastName and FirstName, in Power Query. What should you use?",
  ["Split column by delimiter", "Merge columns with a comma", "Extract the first characters", "Unpivot the FullName column"],
  "A", "Split by the comma delimiter creates two columns.", source=PQ + "split-columns-delimiter",
  why=["Splits at the comma.", "Joins, not splits.", "Fixed length, names vary.", "Reshapes rows."]),
Q('xf', 's', "A view for a Product dimension must show each product with its subcategory and category names from three normalized tables. What should the view do?",
  ["Join the three tables on their keys", "Union the three tables into one", "Pivot the category names into columns", "Return each table as its own result"],
  "A", "Joining the hierarchy denormalizes it into one dimension.", source=STAR,
  why=["Denormalizes the hierarchy.", "Stacks rows, wrong shape.", "Wrong shape.", "Views return one result set."]),
Q('xf', 's', "In Power Query, a Quantity column was detected as text, so sums fail in the model. What should you do?",
  ["Change the column type to Whole number", "Add a DAX measure that uses VALUE()", "Set the column's format to Number", "Mark the column as a date table key"],
  "A", "Fix types in Power Query so the model stores numbers.", source=TYPES,
  why=["Correct type at load.", "Works around it every query.", "Format doesn't change the type.", "Irrelevant."]),
Q('xf', 's', "You need a count of orders per customer in a Dataflow Gen2 before loading. Which Group by operation should you use?",
  ["Count rows", "All rows", "Sum", "Median"],
  "A", "Count rows returns the number of rows per group.", source=GROUPBY,
  why=["Number of orders.", "Nests the rows as a table.", "Sums a column.", "Middle value."]),
Q('xf', 's', "Reports compute Margin = Revenue - Cost with a DAX calculated column on 800 million rows. The model is slow to refresh. Where should Margin be computed?",
  ["In the source view or Power Query", "In a second calculated column", "In a calculated table of margins", "In a visual-level calculation"],
  "A", "Columns computed upstream compress better and avoid calculated-column overhead.", source=REDUCE,
  why=["Upstream is preferred.", "Same overhead.", "Duplicates data.", "Repeats work in every visual."]),

# ---------------- D2 query (7)
Q('query', 's', "You need a DAX query that returns all rows of Sales for 2026 only. Which expression should follow EVALUATE?",
  ["CALCULATETABLE(Sales, 'Date'[Year] = 2026)", "CALCULATE(Sales, 'Date'[Year] = 2026)", "FILTER('Date', 'Date'[Year] = 2026)", "SUMMARIZE(Sales, 2026)"],
  "A", "CALCULATETABLE returns a table evaluated under the filter.", source=DQ,
  why=["Filtered table.", "CALCULATE returns a scalar.", "Returns Date rows.", "Invalid grouping."]),
Q('query', 's', "You want any 10 rows of a large KQL table quickly to inspect its columns. Which operator should you use?",
  ["take 10", "top 10 by Timestamp", "sort by Timestamp | take 10", "summarize by 10"],
  "A", "take returns arbitrary rows without sorting.", source=KTOP,
  why=["Fast, unsorted sample.", "Sorts first.", "Sorts first.", "Invalid."]),
Q('query', 's', "In KQL you need a new column DurationMin computed from DurationSec, keeping all existing columns. Which operator should you use?",
  ["extend", "project", "summarize", "distinct"],
  "A", "extend adds computed columns and keeps the rest.", source=KEXT,
  why=["Adds a column.", "Keeps only listed columns.", "Aggregates.", "Removes duplicates."]),
Q('query', 's', "You need the number of different customers who ordered in each month in a warehouse. Which aggregate should you use?",
  ["COUNT(DISTINCT CustomerID)", "COUNT(CustomerID)", "SUM(CustomerID)", "MAX(CustomerID)"],
  "A", "COUNT(DISTINCT) counts unique values.", source=L + "sql/t-sql/functions/count-transact-sql",
  why=["Unique customers.", "Counts orders.", "Meaningless sum.", "One value."]),
Q('query', 's', "A query must show each order with the amount of the previous order for the same customer. Which function should you use?",
  ["LAG(Amount) OVER (PARTITION BY CustomerID ORDER BY OrderDate)", "LEAD(Amount) OVER (PARTITION BY CustomerID ORDER BY OrderDate)", "FIRST_VALUE(Amount) OVER (ORDER BY CustomerID, OrderDate)", "LAG(Amount) OVER (PARTITION BY OrderDate ORDER BY CustomerID)"],
  "A", "LAG reads the previous row in the window order.", source=LAG,
  why=["Previous order per customer.", "Next order.", "First order overall.", "Wrong partition."]),
Q('query', 's', "In the visual query editor, you need to join a table from warehouse Sales with a table from warehouse Marketing in the same workspace. What should you do?",
  ["Drag both tables to the canvas and merge them", "Create a shortcut in Sales to Marketing first", "Export both tables to Excel and join them", "Write a KQL query that joins the two tables"],
  "A", "The visual query editor supports cross-warehouse merges on one canvas.", source=VQE,
  why=["Cross-warehouse merge supported.", "Not needed.", "Manual and offline.", "KQL is for eventhouses."]),
Q('query', 's', "You open DAX query view in the Fabric portal for a semantic model but can't run queries. Which requirement is missing?",
  ["Write permission on the semantic model", "Build permission on every report", "An F64 or larger Fabric capacity", "The XMLA endpoint in read-write mode"],
  "A", "Web DAX query view requires write permission on the model (and the web editing setting).", source=DQV,
  why=["Required for web DAX query view.", "Not required.", "Not the requirement.", "Not the requirement."]),

# ---------------- D3 model (4)
Q('model', 's', "Flights has DepartureAirport and ArrivalAirport, both related to Airport. Reports must filter by both at once, and RLS is defined. What should you do?",
  ["Add a second airport table, one per role", "Keep one table and use USERELATIONSHIP", "Make both relationships bi-directional", "Merge both airports into the Flights table"],
  "A", "Duplicated role-playing tables keep active relationships, which RLS needs, and allow filtering by both roles.", source=ACTIVE,
  why=["Active paths for each role.", "One role at a time, RLS ignores it.", "Can't make both active.", "Bloats facts."]),
Q('model', 's', "Sales targets are stored per product category, while Product is at product level with a Category column. How should Targets relate to Product?",
  ["Many-to-many on Category, single direction", "One-to-many from Targets to Product on Category", "One-to-one between Targets and Product on Category", "No relationship; use LOOKUPVALUE in each measure"],
  "A", "Higher-grain facts on a non-date attribute use a single-direction many-to-many relationship.", source=M2M,
  why=["Recommended for category grain.", "Category isn't unique in Product.", "Neither side is unique.", "Slow and hard to maintain."]),
Q('model', 'yn', "A model has a limited relationship between two tables. For each statement, select Yes if it is true.",
  ["RELATED can return values from the one side.", "Unmatched rows are dropped instead of grouped under blank.", "A many-to-many relationship is always limited."],
  "NYY", "Limited relationships use inner-join semantics, add no blank row and block RELATED; many-to-many is always limited.", source=REL,
  why=["RELATED doesn't work.", "Inner-join semantics.", "No guaranteed one side."]),
Q('model', 's', "Model C uses DirectQuery to Model B, which uses DirectQuery to Model A. Someone wants Model D on top of Model C. What happens?",
  ["It isn't supported: chains are limited to three", "It works, with each level adding its own cache", "It works only if all models use Import mode", "It works if all four models are in one workspace"],
  "A", "Chains of DirectQuery to semantic models have a maximum length of three.", source=COMPOSITE,
  why=["Max chain length is 3.", "Not supported beyond 3.", "Import isn't the point.", "Location doesn't lift the limit."]),

# ---------------- D3 DAX (4)
Q('dax', 's', "A measure must rank each product by sales among all products, ignoring the product filter of the current row. Which expression is correct?",
  ["RANKX(ALL(Product[Name]), [Sales])", "RANKX(VALUES(Product[Name]), [Sales])", "RANKX(Product, Product[Name])", "RANK.EQ([Sales], Product[Name])"],
  "A", "RANKX needs the full list of products, so remove the row's filter with ALL.", source=RANKX,
  why=["Ranks against all products.", "Only the current product: always 1.", "Ranks by name, not sales.", "Works on columns, not measures here."]),
Q('dax', 's', "A Margin % measure returns an error when Revenue is zero. What is the recommended fix?",
  ["Use DIVIDE([Margin], [Revenue])", "Use IFERROR([Margin] / [Revenue], 0)", "Use [Margin] / ([Revenue] + 1)", "Use FORMAT([Margin] / [Revenue], \"0%\")"],
  "A", "DIVIDE returns BLANK (or an alternate result) when the denominator is 0.", source=DDIV,
  why=["Safe and fast division.", "Slower error handling.", "Wrong result.", "Still divides by zero."]),
Q('dax', 's', "A model has two calculation groups: Time (YTD, PY) and Currency (USD, EUR). Currency must be applied before Time. What controls this?",
  ["The precedence of each calculation group", "The sort order of the calculation items", "The display folder of each calculation group", "The order of the groups in the field list"],
  "A", "Precedence sets the order in which calculation groups apply.", source=CALCG,
  why=["Precedence orders the groups.", "Sorts items for display.", "Display only.", "Display only."]),
Q('dax', 's', "A Sales measure must show the currency symbol of the country selected in a slicer while staying numeric for charts. What should you use?",
  ["A dynamic format string on the measure", "FORMAT() in the measure expression", "A calculated column with the symbol", "A field parameter with currencies"],
  "A", "Dynamic format strings change the format by context while the value stays numeric.", source=DFS,
  why=["Numeric with dynamic format.", "Returns text, breaks charts.", "Doesn't format the measure.", "Switches fields, not formats."]),

# ---------------- D3 performance (3)
Q('perf', 's', "Performance Analyzer shows a slow DAX query for one visual. You want to change the measure and test the query alone. What should you do?",
  ["Copy the query and run it in DAX query view", "Export the log and reopen the report file", "Clear the results and record the page again", "Use Refresh visuals and compare durations"],
  "A", "Run in DAX query view (or copy the query) to iterate on the query outside the report.", source=PA,
  why=["Isolates and tests the query.", "Doesn't run the query.", "Same visual, no isolation.", "Same visual, no isolation."]),
Q('perf', 's', "An incremental refresh policy reloads the last 60 days every night, but only a few old orders change. The table has a LastUpdated column. Which option reduces refresh work?",
  ["Detect data changes using LastUpdated", "Only refresh complete days in the policy", "Get the latest data in real time with DirectQuery", "Archive data starting 60 days before refresh"],
  "A", "Detect data changes refreshes only partitions whose max LastUpdated changed.", source=IR,
  why=["Skips unchanged partitions.", "Excludes partial days only.", "Adds a live partition.", "Changes history, not work."]),
Q('perf', 's', "A DirectQuery fact table has 3 billion rows. Most visuals show monthly totals by product. How can you speed them up without importing the detail?",
  ["An Import aggregation table over the detail", "Set the fact table to Dual storage mode in the model", "Enable Auto date/time so months are precomputed", "Mark the fact table as a date table in the model"],
  "A", "Aggregation tables answer summary queries from memory; detail queries still go to DirectQuery.", source=AGG,
  why=["Imported summaries, live detail.", "Dual would import all 3 billion rows.", "Adds tables, not aggregates.", "Not a date table."]),

# ---------------- D3 Direct Lake (1)
Q('dl', 's', "You suspect some tables in a Direct Lake model fall back to DirectQuery. Which DAX query helps you check?",
  ["EVALUATE TABLETRAITS()", "EVALUATE INFO.TABLES()", "EVALUATE COLUMNSTATISTICS()", "EVALUATE ROW(\"x\", 1)"],
  "A", "TABLETRAITS returns DirectLakeFallbackInfo; None means the table uses Direct Lake.", source=DLH,
  why=["Shows fallback info.", "Lists tables only.", "Column statistics only.", "Returns a constant."]),
]
