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
  ["Save as a .pbip project in a local clone of the repository", "Script to TMDL and commit the script to the repository", "Save as a .pbix file in a local clone of the repository", "Save as a .pbit template in a local clone of the repository"],
  "A", "A Power BI project stores report and model as text, so changes can be committed and reviewed in pull requests.", case=True, source=PBIP,
  why=["Text files in Git, PR review.", "TMDL view scripts the semantic model only; report pages and visuals stay out of Git.", "The .pbix is a binary file, so a pull request can't show what changed in it.", "A template is one packaged file, so a pull request can't show which visual or measure changed."]),
Q('dl', 's', "You need to meet the requirement for Inventory Model. What should you change?",
  ["Set Direct Lake behavior to DirectLakeOnly", "Set Direct Lake behavior to DirectQueryOnly", "Turn off automatic updates for the model", "Move the model to a capacity with a larger SKU"],
  "A", "DirectLakeOnly makes queries fail instead of falling back to DirectQuery.", case=True, source=DLH,
  why=["Errors instead of fallback.", "Always slow DirectQuery.", "Controls framing, not fallback.", "The guardrails are higher, but a query that can't use Direct Lake still falls back."]),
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
Q('access', 's', "You shared a warehouse with an auditor and selected no additional permission. They can connect in SQL Server Management Studio, but every SELECT on a table is refused. Which option gives them what they need and nothing more?",
  ["Read all data using SQL", "Audit", "Monitor", "Read all data using Apache Spark"],
  "A", "Read all data using SQL grants ReadData, which works like db_datareader. ReadAll is for reading the files with Spark. With no option selected, the recipient can only connect.", source=SHARE,
  why=["SQL access only.", "It lets them set up and query the audit logs, not the data in the tables.", "It opens the DMVs and query insights, not the data in the tables.", "It grants ReadAll, for the files in OneLake. T-SQL queries need ReadData, and the two don't overlap."]),
Q('access', 'yn', "In a warehouse, Customer.Phone has a partial() mask. For each statement, select Yes if it is true.",
  ["A Viewer sees the masked value.", "A Contributor sees the masked value.", "GRANT UNMASK lets a Viewer see the real value."],
  "YNY", "Viewers see masked data; Admin, Member and Contributor see real values; UNMASK lifts the mask.", source=DDM,
  why=["Viewers are masked.", "Contributors see real data.", "UNMASK removes the mask."]),
Q('access', 's', "Analysts use a Direct Lake on OneLake model over a lakehouse whose SQL analytics endpoint has row-level security. Analysts see every row in reports. What should you do?",
  ["Define RLS roles in the semantic model", "Grant the analysts ReadData on the endpoint", "Switch the model's behavior to Automatic", "Add the analysts as workspace Contributors"],
  "A", "Direct Lake on OneLake doesn't apply SQL-endpoint RLS; semantic-model RLS is supported.", source=DLO,
  why=["Model roles apply to Direct Lake.", "Doesn't make the model enforce SQL RLS.", "Fallback setting is for Direct Lake on SQL.", "Contributors bypass security."]),
Q('access', 's', "You try to add a Microsoft 365 group to an RLS role in the service, and it isn't accepted. What should you use instead?",
  ["A Microsoft Entra security group", "A service principal", "A Power BI app audience", "The workspace's Viewer role"],
  "A", "RLS supports users, security groups, distribution and mail-enabled groups, not Microsoft 365 groups.", source=RLS,
  why=["Supported and managed centrally.", "Service principals can't be added to an RLS role.", "An audience decides who sees which app content; it isn't a member type for RLS.", "RLS applies to Viewers, but a workspace role can't be a member of a model role."]),

# ---------------- D1 governance (1)
Q('gov', 's', "A user can open a lakehouse but the sensitivity label menu is greyed out for her. Which prerequisite is she most likely missing?",
  ["Edit permission on the item", "The Fabric administrator role", "Build permission on the item", "A Microsoft 365 E5 license"],
  "A", "Applying labels needs edit permission on the item (and a Pro or PPU license).", source=LABELS,
  why=["Edit rights are needed.", "Not needed.", "Build isn't edit.", "Not the documented prerequisite."]),

# ---------------- D1 lifecycle (2)
Q('alm', 's', "In a deployment pipeline you changed 3 of 25 items in Test. Only those 3 should go to Prod. What should you do?",
  ["Select those items and deploy them", "Attach a deployment plan that lists them", "Unassign the workspace and assign it again", "Add deployment rules for the other 22"],
  "A", "Pipelines support selective deployment of chosen items.", source=DPIPE,
  why=["Deploys only the selection.", "A plan adds order and actions; the items you select still set the scope.", "Assignment works on a whole workspace, and unassigning loses the stage's history and rules.", "Rules change data sources, parameters or the default lakehouse; they don't exclude items."]),
Q('alm', 's', "A colleague merged a pull request into the branch your workspace is connected to. The items in the workspace still have their old definitions, and you have no uncommitted changes. What should you do?",
  ["Select Update", "Wait for the next sync", "Select Undo", "Select Checkout new branch"],
  "A", "Update syncs the workspace to the latest commit in the branch; Commit goes the other way. Undo and Checkout new branch both work from the last synced state.", source=GIT,
  why=["Git to workspace.", "The workspace doesn't take in new commits by itself; someone has to start it.", "It reverts uncommitted workspace changes to the last synced version, which predates the merge.", "It creates a branch from the last synced commit and leaves the workspace content as it is."]),

# ---------------- D1 reuse (3)
Q('reuse', 's', "You want to connect SQL Server Management Studio to the semantic models in workspace Sales Analytics. What should you enter as the server name?",
  ["powerbi://api.powerbi.com/v1.0/myorg/Sales%20Analytics", "https://app.fabric.microsoft.com/groups/Sales Analytics", "Sales Analytics.datawarehouse.fabric.microsoft.com", "onelake.dfs.fabric.microsoft.com/Sales Analytics"],
  "A", "The XMLA endpoint uses the powerbi:// URL with the URI-encoded workspace name.", source=XMLA,
  why=["XMLA connection format.", "Portal URL.", "Not the XMLA format.", "OneLake storage endpoint."]),
Q('reuse', 'm2', "Which two items does a Power BI template (.pbit) file contain? Each correct answer is a complete solution.",
  ["The report pages and visuals", "The queries and their parameters", "The rows of calculated tables", "The scheduled refresh settings", "The members of the RLS roles"],
  "AB", "Templates hold pages, model and queries with parameters, but no data. Refresh schedules and role members are set in the service.", source=PBIT,
  why=["Included.", "Included.", "Only the DAX definition is kept; a template has no data.", "Set on the semantic model in the service, not saved in the file.", "Members are added in the service; Desktop only defines the roles."]),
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
  ["MERGE", "INSERT ... ON CONFLICT", "UPDATE ... FROM", "COPY INTO"],
  "A", "MERGE handles matched updates and unmatched inserts together; it's supported in Fabric Warehouse.", source=TSQL,
  why=["Upsert in one statement.", "Syntax from other databases; T-SQL's INSERT has no ON CONFLICT clause.", "It changes rows that already exist; it can't add the new products.", "COPY INTO loads files, not tables, and only appends rows."]),
Q('xf', 's', "Facts with a CustomerKey that is missing from DimCustomer must still appear in totals under an Unknown customer. Which join should the fact view use?",
  ["LEFT JOIN, with COALESCE on the name", "LEFT JOIN, with NULLIF on the name", "RIGHT JOIN, with COALESCE on the name", "LEFT JOIN, with CONCAT on the name"],
  "A", "A left join keeps all facts; COALESCE labels missing names Unknown. NULLIF does the opposite, and CONCAT leaves an empty string.", source=COALESCE,
  why=["Keeps every fact.", "NULLIF returns null when two values are equal; it never replaces a null.", "It keeps every customer and drops the facts that have no match.", "CONCAT turns the null into an empty string, so the row is blank, not Unknown."]),
Q('xf', 's', "A view must convert the text column OrderDateText ('2026-12-01') to a date. Every value is valid. Which expression is simplest?",
  ["CAST(OrderDateText AS date)", "STR(OrderDateText)", "CAST(OrderDateText AS int)", "FORMAT(OrderDateText)"],
  "A", "CAST converts a valid ISO date string to date.", source=TRYCAST,
  why=["Valid conversion.", "Converts numbers to text.", "Not a number.", "Formats values as text."]),
Q('xf', 'm2', "In a Dataflow Gen2 query, the source writes Region only when it differs from the row above and leaves it null otherwise. Discount is null when there was none. Reports need a region on every row and 0 for no discount. Which two steps should you use? Each correct answer is part of the solution.",
  ["Replace values on Discount", "Fill down on Region", "Replace errors on Discount", "Fill up on Region", "Replace values on Region"],
  "AB", "Replace values swaps nulls for 0; Fill down copies the previous row's value.", source=REPLACE,
  why=["null → 0.", "Copies from the row above.", "A null isn't an error, so the step changes nothing.", "Copies from the row below.", "It writes one fixed value in every null, not the value from the row above."]),
Q('xf', 's', "Each order has a Tags column with values such as 'gift,express,fragile', and the number of tags varies. You need one row per order and tag in Power Query. What should you use?",
  ["Split column by delimiter", "Split column by number of characters", "Extract text before delimiter", "Unpivot columns"],
  "A", "Split column by delimiter can split into rows instead of columns, so every tag gets its own row. Unpivot works on several columns, not on several values in one.", source=PQ + "split-columns-delimiter",
  why=["Splits at the comma.", "It cuts at a fixed length, but tags vary in length.", "It returns only the first tag of each order.", "It turns several columns into rows; here all the tags are in one column."]),
Q('xf', 's', "A warehouse keeps products, subcategories and categories in three related tables. Report authors need a Category > Subcategory > Product hierarchy in the semantic model. What should the view for the Product dimension do?",
  ["Join the three tables on their keys", "Union the three with a parent key column", "Return only Product, with two foreign keys", "Return only Product, and relate the other two"],
  "A", "Joining the snowflaked tables gives one denormalized dimension. Power BI can't build a hierarchy with columns from several tables.", source=STAR,
  why=["Denormalizes the hierarchy.", "It gives a parent-child table; a hierarchy needs one column per level.", "The keys are numbers without names; the levels would still be in other tables.", "A hierarchy can't use columns from more than one model table."]),
Q('xf', 's', "In Power Query, a Quantity column was detected as text, so sums fail in the model. What should you do?",
  ["Change the column type to Whole number", "Add a DAX measure that uses VALUE()", "Set the column's format to Number", "Mark the column as a date table key"],
  "A", "Fix types in Power Query so the model stores numbers.", source=TYPES,
  why=["Correct type at load.", "Works around it every query.", "Format doesn't change the type.", "Irrelevant."]),
Q('xf', 's', "A delivery file has one row per attempt, with OrderID, Carrier and Date. Two attempts on the same day give identical rows. In a Dataflow Gen2 you group by OrderID to get the number of attempts. Which Group by operation should you use?",
  ["Count rows", "All rows", "Count distinct values of Date", "Count distinct rows"],
  "A", "Count rows returns the number of rows per group, repeats included. Count distinct rows counts equal rows once.", source=GROUPBY,
  why=["Counts every attempt.", "Nests the rows as a table.", "It returns the number of days with an attempt, not the attempts.", "It counts identical rows once, so a second attempt on the same day is lost."]),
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
  ["take 10", "top 10 by Timestamp", "sample-distinct 10 of Timestamp", "getschema"],
  "A", "take returns arbitrary rows without sorting.", source=KTOP,
  why=["Fast, unsorted sample.", "Sorts first.", "It returns distinct values of one column, not rows.", "It lists column names and types, but returns no rows of the table."]),
Q('query', 's', "In KQL you need a new column DurationMin computed from DurationSec, keeping all existing columns. Which operator should you use?",
  ["extend", "project", "summarize", "distinct"],
  "A", "extend adds computed columns and keeps the rest.", source=KEXT,
  why=["Adds a column.", "Keeps only listed columns.", "Aggregates.", "Removes duplicates."]),
Q('query', 's', "You need the number of different customers who ordered in each month in a warehouse. Which aggregate should you use?",
  ["COUNT(DISTINCT CustomerID)", "COUNT(ALL CustomerID)", "DISTINCTCOUNT(CustomerID)", "COUNT_BIG(CustomerID)"],
  "A", "COUNT(DISTINCT) counts unique values. COUNT and COUNT_BIG count every row with a value, also with ALL.", source=L + "sql/t-sql/functions/count-transact-sql",
  why=["Unique customers.", "ALL is the default of COUNT, so it counts every order, not each customer once.", "It's a DAX function; T-SQL doesn't have it.", "It counts every order with a customer; it differs from COUNT only in its bigint result."]),
Q('query', 's', "A query must show each order with the amount of the previous order for the same customer. Which function should you use?",
  ["LAG(Amount) OVER (PARTITION BY CustomerID ORDER BY OrderDate)", "LEAD(Amount) OVER (PARTITION BY CustomerID ORDER BY OrderDate)", "LAST_VALUE(Amount) OVER (PARTITION BY CustomerID ORDER BY OrderDate)", "LAG(Amount) OVER (ORDER BY CustomerID, OrderDate)"],
  "A", "LAG reads the previous row in the window order. PARTITION BY CustomerID keeps it within the same customer.", source=LAG,
  why=["Previous order per customer.", "Next order.", "The default frame ends at the current row, so it returns the order's own amount.", "Without a partition, a customer's first order shows the amount of another customer."]),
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
  ["Copy the query and run it in DAX query view", "Copy the query into a new measure on a card", "Copy the query and run it in TMDL view", "Pause visuals, then edit the measure"],
  "A", "Run in DAX query view (or copy the query) to iterate on the query outside the report.", source=PA,
  why=["Isolates and tests the query.", "A visual's query is an EVALUATE statement; a measure takes only an expression.", "TMDL view scripts changes to the model's objects; it doesn't run DAX queries.", "Pausing holds back the visuals' queries; it doesn't run one on its own."]),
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
