from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 1"
CASE_NAME = "Contoso Outdoors"
CASE = """
**Overview.** Contoso Outdoors sells camping gear in 120 stores across four regions. It uses one Fabric F64 capacity. Workspaces CO-Dev, CO-Test and CO-Prod are linked by a deployment pipeline.

**Existing environment.**
- Engineers load a Gold lakehouse every night with a pipeline that finishes around 03:00.
- A Direct Lake semantic model, Sales Model, sits on the Gold lakehouse tables. It has about 40 explicit measures.
- Website clickstream events land in an eventhouse KQL database, table Clicks.

**Requirements.**
- Regional managers must see only the rows of their own region in Sales Model. Managers are workspace Viewers. A table UserRegion maps each manager's sign-in name to a region.
- Store managers must not be able to see, or discover, the Product[UnitCost] column.
- Reports must not show partially loaded data while the nightly pipeline runs.
- Report authors in the Marketing workspace must build their own reports on Sales Model without getting access to CO-Prod.
- Year-to-date, prior-year and year-over-year versions are needed for every sales measure, without writing three extra versions of each measure.
- Clicks data must be added to Sales Model in Direct Lake mode, with no extra pipeline.
"""

QS = [
# ---------------- Case study (6)
Q('access', 's', "You need to meet the requirement for regional managers. What should you add to Sales Model?",
  ["A role with the filter UserRegion[Email] = USERPRINCIPALNAME()", "A role per region with a fixed filter on Region", "A calculated column that stores USERNAME() for each row", "A security policy on the lakehouse SQL analytics endpoint tables"],
  "A", "Dynamic RLS: one role filters the mapping table by the signed-in user's UPN, and the relationship carries the filter to the facts. Managers are Viewers, so RLS applies to them.", case=True, source=RLS,
  why=["One role, filtered per user.", "Works but needs four roles to maintain.", "Calculated columns don't know the query user.", "SQL-endpoint RLS isn't used by Direct Lake on OneLake."]),
Q('access', 's', "You need to meet the requirement for the Product[UnitCost] column. What should you configure?",
  ["Object-level security with metadata permission none on it", "A row-level security filter that returns FALSE for that column", "Hide the column in report view and save the model", "Dynamic data masking on the source lakehouse column"],
  "A", "OLS hides the column and its metadata from the role's members, so they can't discover it.", case=True, source=OLS,
  why=["OLS removes the column from the role's view.", "RLS filters rows, never columns.", "Hidden columns are still queryable and visible in the field list for authors.", "Masking isn't applied to Direct Lake reads and still shows the column."]),
Q('dl', 's', "You need to meet the requirement about the nightly pipeline. What should you do?",
  ["Turn off automatic updates; refresh when the pipeline ends", "Keep automatic updates on and schedule a model refresh at 03:30", "Switch Sales Model to DirectQuery during the load window", "Set the Direct Lake behavior property to DirectLakeOnly"],
  "A", "With Keep your Direct Lake data up to date turned off, the model keeps its last framing until you reframe it. A refresh at the end of the pipeline exposes the new data only when the load is complete.", case=True, source=DLH,
  why=["Data appears only after the load finishes.", "Automatic updates would reframe during the load.", "DirectQuery would read half-loaded tables.", "Controls fallback, not when data is framed."]),
Q('access', 's', "You need to meet the requirement for the Marketing report authors. What should you do?",
  ["Grant them Build permission on Sales Model", "Add them to CO-Prod as Contributors", "Share the Sales report with them as Viewers", "Copy Sales Model into the Marketing workspace"],
  "A", "Build lets users create reports on a semantic model from any workspace without a role in its workspace.", case=True, source=BUILD,
  why=["Build is exactly for authoring on a shared model.", "Gives edit rights over every item in CO-Prod.", "Viewers of a report can't author new reports on the model.", "Creates a second model to keep in sync."]),
Q('dax', 's', "You need to meet the requirement for year-to-date, prior-year and year-over-year values. What should you create?",
  ["A calculation group with three calculation items", "A field parameter that lists the forty sales measures", "Three dynamic format strings on each sales measure", "A what-if parameter with the values YTD, PY and YoY"],
  "A", "Calculation items apply one expression to any explicit measure, so three items replace 120 extra measures.", case=True, source=CALCG,
  why=["Reusable logic across all measures.", "Lets users switch measures, doesn't compute YTD.", "Format strings change display, not values.", "What-if parameters hold numbers, not time logic."]),
Q('get', 's', "You need to meet the requirement for the Clicks data. What should you do first?",
  ["Enable OneLake availability on the Clicks table", "Create a Copy job from the KQL database to the lakehouse", "Add the KQL database to the model in DirectQuery mode", "Export Clicks to CSV files in the lakehouse Files folder"],
  "A", "OneLake availability writes the KQL table as Delta in OneLake, which Direct Lake can read (through a shortcut) without a pipeline.", case=True, source=EHOL,
  why=["Delta copy readable by Direct Lake.", "That is an extra pipeline to run.", "Not Direct Lake mode.", "Manual export, and CSV isn't Delta."]),

# ---------------- D1 access (2)
Q('access', 'yn', "Sales Model has a dynamic RLS role. For each statement, select Yes if it is true.",
  ["A user with the workspace Contributor role sees all rows.", "A user who belongs to two roles sees only the rows both roles allow.", "You assign users to the role in the Power BI service, not in Desktop."],
  "YNY", "RLS applies only to Viewers (and Build users), roles are additive (union), and members are added in the service.", source=RLS,
  why=["Contributors can edit the model, so RLS doesn't apply.", "Roles combine as a union, not an intersection.", "Desktop defines roles; the service assigns members."]),
Q('access', 's', "A finance analyst reports that RLS doesn't filter anything for her, while her Viewer colleagues see only their rows. She has the Member role in the workspace. What is the cause?",
  ["Members can edit the model, so RLS doesn't apply", "Her account isn't in the Microsoft Entra security group", "RLS filters apply only to reports opened in Desktop", "The model needs a refresh after members are assigned"],
  "A", "Admin, Member and Contributor have edit permission on the semantic model and bypass RLS.", source=RLS,
  why=["Edit rights bypass model roles.", "Missing membership would show no data, not all data.", "RLS applies in the service.", "Role membership takes effect without a data refresh."]),

# ---------------- D1 governance (2)
Q('gov', 's', "A report on a semantic model labeled Confidential is exported in several formats. In which export does the label NOT travel with the file?",
  ["A CSV export of a table visual", "A PDF export of the report", "An Excel export of a visual's data", "A PowerPoint export as images"],
  "A", "Labels persist on Excel, PDF, PowerPoint (image) and .pbix exports, but not on CSV.", source=PBILAB,
  why=["CSV isn't a supported labeled format.", "PDF keeps the label.", "Excel keeps the label.", "PowerPoint as image keeps the label."]),
Q('gov', 's', "A data steward wants the customer lakehouse to carry the Master data badge. Who can apply it?",
  ["Users the Fabric admin authorizes for master data", "Any user who has write permission on the lakehouse item", "Any workspace Admin of the lakehouse workspace", "The lakehouse owner after a promotion request"],
  "A", "Master data, like Certified, is applied only by users the Fabric admin specifies; Promoted needs only write permission.", source=ENDORSE,
  why=["Only admin-authorized users can apply it.", "Write permission is enough only for Promoted.", "Workspace roles don't grant master data.", "No such request flow for master data."]),

# ---------------- D1 lifecycle (3)
Q('alm', 's', "You save a report as a Power BI project (.pbip) in a Git repository. Which file should the default .gitignore keep out of source control?",
  ["The local data cache file cache.abf", "The TMDL files in the definition folder", "The definition.pbir file of the report", "The .pbip pointer file in the root folder"],
  "A", "Desktop's default .gitignore excludes .pbi/cache.abf and localSettings.json, which are local state.", source=PBIP,
  why=["Local imported data, not source.", "TMDL is the model source.", "Entry point of the report definition.", "Small pointer file, safe to commit."]),
Q('alm', 's', "In a deployment pipeline, the semantic model must use the server sql-test in Test and sql-prod in Prod. The connection uses Power Query parameters Server and Database. What should you configure?",
  ["Parameter rules on the model in the Test and Prod stages", "A data source rule on the model in the Development stage only", "Separate copies of the model, one per workspace", "A variable library referenced by the semantic model"],
  "A", "Rules are set on the target stage; parameter rules override parameter values and are the recommended way for parameterized sources.", source=DRULES,
  why=["Rules on each target stage override the values.", "Rules can't be created in the first stage, and parameterized sources don't support data source rules.", "Defeats the purpose of a pipeline.", "Not the documented way to vary a model source per stage."]),
Q('alm', 's', "Two developers edit the same semantic model and want to review each other's measure changes line by line in pull requests. What should they do?",
  ["Save the model as a Power BI project with TMDL", "Store the .pbix file in a SharePoint library", "Export a .pbit template after each change", "Use the XMLA endpoint to script the model"],
  "A", "A .pbip project stores the model as TMDL text files, so Git shows readable diffs.", source=PBIP,
  why=["Text definitions give readable diffs.", "Binary file, no line diff.", "Template is also a single file and loses history.", "Scripts aren't a source-controlled workflow by themselves."]),

# ---------------- D1 reuse (3)
Q('reuse', 's', "You plan to rename a column in a Gold lakehouse table. You must see which semantic models and reports in all workspaces depend on it and tell their owners. What should you use?",
  ["Impact analysis on the lakehouse, then Notify contacts", "The monitoring hub, filtered to runs of the lakehouse", "The lineage view of your own workspace, one item at a time", "Workspace settings and the contact list"],
  "A", "Impact analysis lists downstream items across workspaces and can email the affected workspaces' contacts.", source=IMPACT,
  why=["Shows all downstream items and notifies owners.", "Shows runs, not dependencies.", "Misses items in other workspaces.", "Doesn't show dependencies."]),
Q('reuse', 's', "An engineer changed a Desktop-authored model through the XMLA endpoint with Tabular Editor. A colleague now can't download the .pbix from the service. Why?",
  ["XMLA writes block downloading the model as a .pbix", "The XMLA endpoint is read-only by default", "The model uses the large semantic model storage format", "Tabular Editor removes the report pages from the model"],
  "A", "After an XMLA write, the service no longer allows downloading the .pbix, so keep the original file.", source=XMLA,
  why=["Known consequence of XMLA writes.", "A write succeeded, so the endpoint was read-write.", "Large format doesn't block downloads.", "Reports aren't part of the model."]),
Q('reuse', 's', "Every analyst must start new reports connected to the approved Azure SQL server and database, choosing their own tables. They sign in with their own accounts. What should you give them?",
  ["A .pbids file with that connection", "A .pbit file with the full model", "A .pbix file with sample data", "A shared semantic model in a workspace"],
  "A", "A .pbids file holds one connection without credentials or tables; Desktop opens the Navigator so the user picks tables.", source=PBIDS,
  why=["Connection only, user picks tables.", "Templates fix the model and queries.", "Carries data and a fixed model.", "Doesn't let them pick their own tables."]),

# ---------------- D2 get (6)
Q('get', 's', "A team of SQL developers needs to build a star schema with stored procedures that update several tables inside one transaction. Which Fabric item should store the data?",
  ["Warehouse", "Lakehouse", "Eventhouse", "SQL analytics endpoint"],
  "A", "The warehouse supports full T-SQL DML and multi-table transactions.", source=STORE,
  why=["T-SQL DML with transactions.", "Writes happen with Spark, not T-SQL.", "Built for event and time-series data.", "Read-only for tables."]),
Q('get', 's', "Analysts want to see only items that have been certified or promoted when they search for sales data in Fabric. Where should they look?",
  ["The Endorsed items filter of the OneLake catalog", "The monitoring hub filtered to semantic models", "The Real-Time hub list of data streams", "The workspace list sorted by last refresh"],
  "A", "OneLake catalog Explore has an Endorsed items filter that lists certified items before promoted ones.", source=EXPLORE,
  why=["Built-in endorsed filter.", "Shows activity, not endorsement.", "Lists streaming data.", "Doesn't filter by endorsement."]),
Q('get', 's', "An analyst needs to find an Azure Event Hubs stream that colleagues already connect to Fabric, preview it and create an alert on it. Where should she start?",
  ["Real-Time hub", "OneLake catalog Govern tab", "Manage connections and gateways", "The lakehouse explorer"],
  "A", "Real-Time hub lists data streams and Microsoft sources and lets you preview, process and alert on them.", source=RTH,
  why=["Central place for streams.", "Governance insights, not streams.", "Lists connections, not streams.", "Shows tables and files."]),
Q('get', 's', "A finance Import semantic model is the only place where some adjusted figures exist. Data engineers want to read those tables from Spark without rebuilding the logic. What should you do?",
  ["Turn on OneLake integration for the model and refresh it", "Enable the XMLA endpoint in read-write mode", "Change the model's tables to Direct Lake mode", "Publish the model again to a workspace with a Pro license"],
  "A", "OneLake integration writes imported tables as Delta during refresh; engineers read them through a shortcut.", source=SMOL,
  why=["Delta export on refresh.", "XMLA doesn't give Spark access to tables.", "Direct Lake reads Delta, it doesn't produce it.", "Pro doesn't support OneLake integration."]),
Q('get', 's', "A Dataflow Gen2 must read from SQL Server running on a server in your office network. Nothing is exposed to the internet. What do you need?",
  ["An on-premises data gateway", "A VNet data gateway in Azure", "A OneLake shortcut", "A mirrored database"],
  "A", "On-premises sources need an on-premises data gateway installed inside the network.", source=CONN,
  why=["Reaches sources inside the office network.", "For Azure virtual networks, not office servers.", "Shortcuts point to storage, not SQL Server.", "Mirroring doesn't solve network reach by itself."]),
Q('get', 's', "An Azure SQL Database is reachable only through a private endpoint in an Azure virtual network. A semantic model must refresh from it without installing any gateway software. What should you use?",
  ["A VNet data gateway", "An on-premises data gateway", "A personal mode gateway", "A public firewall rule"],
  "A", "VNet data gateways are managed, need no installation and reach sources behind private endpoints.", source=VNETGW,
  why=["Managed gateway into the VNet.", "Requires installing software on a machine.", "For one user's Desktop refreshes only.", "Breaks the private-only requirement."]),

# ---------------- D2 transform (9)
Q('xf', 's', "In a lakehouse SQL analytics endpoint you try to run CREATE TABLE dbo.SalesSummary. It fails. You need a reusable object that returns the summary to report authors. What should you create instead?",
  ["A view in the SQL analytics endpoint", "A temp table in the SQL analytics endpoint", "A table with SELECT INTO in the endpoint", "A trigger on the source Delta table"],
  "A", "The SQL analytics endpoint is read-only for tables but supports views, functions and procedures.", source=TSQL,
  why=["Views are allowed on the endpoint.", "Not a reusable shared object.", "Table creation isn't allowed there.", "Triggers aren't supported."]),
Q('xf', 's', "A warehouse staging table has duplicate customer rows. You must keep only the latest row per CustomerID based on ModifiedDate. Which expression should rank the rows?",
  ["ROW_NUMBER() OVER (PARTITION BY CustomerID ORDER BY ModifiedDate DESC)", "RANK() OVER (ORDER BY CustomerID, ModifiedDate ASC)", "COUNT(*) OVER (PARTITION BY CustomerID ORDER BY ModifiedDate)", "DENSE_RANK() OVER (PARTITION BY ModifiedDate ORDER BY CustomerID DESC)"],
  "A", "Number rows per customer, newest first, then keep row 1.", source=ROWNUM,
  why=["Unique numbering per customer, newest = 1.", "No partition: numbers the whole table.", "Counts rows, doesn't pick one.", "Partitions by the wrong column."]),
Q('xf', 's', "Product, Subcategory and Category are separate tables in the source. Report users always filter by category and subcategory. How should you shape the Product dimension for the star schema?",
  ["Join the three tables into one Product dimension", "Keep three tables related in a chain in the model", "Move category columns into the Sales fact table", "Create one bridge table that links all three"],
  "A", "Denormalizing snowflaked lookups into one dimension gives fewer joins and simple hierarchies.", source=STAR,
  why=["Single denormalized dimension.", "Snowflake: longer filter chains.", "Bloats the fact with attributes.", "Bridges are for many-to-many."]),
Q('xf', 's', "Some fact rows have a NULL Region. Reports must show these as 'Unknown'. Which T-SQL expression should the view use?",
  ["COALESCE(Region, 'Unknown')", "NULLIF(Region, 'Unknown')", "CAST(Region AS 'Unknown')", "ISNUMERIC(Region, 'Unknown')"],
  "A", "COALESCE returns the first non-null argument.", source=COALESCE,
  why=["Replaces NULL with the text.", "Returns NULL when equal, the opposite.", "Not valid CAST syntax.", "ISNUMERIC takes one argument."]),
Q('xf', 's', "A text column Amount holds values such as '12.50', 'n/a' and ''. You must convert it to decimal in a warehouse view, returning NULL for values that can't be converted. What should you use?",
  ["TRY_CAST(Amount AS decimal(10,2))", "CAST(Amount AS decimal(10,2))", "CONVERT(decimal(10,2), Amount)", "STR(Amount, 10, 2)"],
  "A", "TRY_CAST returns NULL when the conversion fails instead of raising an error.", source=TRYCAST,
  why=["NULL on failure.", "Fails the query on 'n/a'.", "Fails the query on 'n/a'.", "Converts numbers to text, the wrong way."]),
Q('xf', 's', "In a Dataflow Gen2 you need the Sales rows whose ProductID has no match in the Product query, to report orphan keys. Which merge join kind should you use?",
  ["Left anti", "Left outer", "Inner", "Full outer"],
  "A", "Left anti returns only left rows with no match on the right.", source=ANTI,
  why=["Only unmatched left rows.", "Returns matched rows too.", "Returns matched rows only.", "Returns everything from both sides."]),
Q('xf', 's', "A budget file has the columns Department, Jan, Feb, ..., Dec. The model needs one row per department and month. Which Power Query transformation should you apply to the month columns?",
  ["Unpivot columns", "Pivot column", "Transpose", "Group by"],
  "A", "Unpivot turns the twelve month columns into attribute-value rows.", source=UNPIVOT,
  why=["Columns to rows.", "Rows to columns, the opposite.", "Swaps all rows and columns.", "Aggregates rows, doesn't reshape."]),
Q('xf', 's', "Report users need sales by region, but each region row should be filtered by a parameter that callers pass, and the result must be usable in a FROM clause. Which warehouse object fits?",
  ["An inline table-valued function", "A stored procedure with a parameter", "A view with a WHERE clause on Region", "A scalar function that returns Region"],
  "A", "An inline TVF takes parameters and returns a table you can select from and join.", source=CFUNC,
  why=["Parameterized and usable in FROM.", "Procedures can't be used in FROM.", "Views take no parameters.", "Returns one value, not rows."]),
Q('xf', 'm2', "Which two operations can you perform in a lakehouse's SQL analytics endpoint? Each correct answer is a complete solution.",
  ["Create a view that joins two Delta tables", "Create a stored procedure that selects data", "Insert rows into a Delta table with T-SQL", "Alter a table to add a new column", "Create a trigger that fires on new rows"],
  "AB", "The endpoint supports views, functions and procedures over Delta tables but no DML or table DDL.", source=TSQL,
  why=["Views are supported.", "Procedures are supported.", "No DML on the endpoint.", "No table DDL on the endpoint.", "Triggers aren't supported in Fabric."]),

# ---------------- D2 query (7)
Q('query', 's', "A business analyst who doesn't write SQL must join two warehouse tables, filter them and keep the result as a reusable view. What should she use?",
  ["The visual query editor, then Save as view", "The SQL query editor with a CREATE VIEW", "A KQL queryset connected to the warehouse", "Performance Analyzer in Power BI Desktop"],
  "A", "The visual query editor builds the query in the Power Query diagram and can save it as a view.", source=VQE,
  why=["No-code, saves as a view.", "Requires writing SQL.", "KQL is for eventhouses.", "Measures visual timings."]),
Q('query', 's', "You need the regions whose total sales exceed 1 million. Which clause filters on the aggregated total?",
  ["HAVING SUM(Amount) > 1000000", "WHERE SUM(Amount) > 1000000", "TOP (1000000) WITH TIES", "ORDER BY SUM(Amount) DESC"],
  "A", "HAVING filters groups after aggregation; WHERE filters rows before it.", source=HAVING,
  why=["Filters aggregated groups.", "Aggregates aren't allowed in WHERE.", "Limits row count, not totals.", "Sorts, doesn't filter."]),
Q('query', 's', "In an eventhouse table PageViews(UserId, Page, Timestamp), you need the number of distinct users per page in the last 7 days. Which query should you use?",
  ["PageViews | where Timestamp > ago(7d) | summarize dcount(UserId) by Page", "PageViews | where Timestamp > ago(7d) | count by Page, UserId", "PageViews | summarize count() by Page | where Timestamp > ago(7d) | top 10", "PageViews | distinct Page | where Timestamp > ago(7d) | count"],
  "A", "Filter first, then summarize with dcount per page.", source=KDC,
  why=["Distinct users per page.", "count isn't grouped this way.", "Timestamp is gone after summarize.", "Loses users and timestamps."]),
Q('query', 's', "In KQL you need the 3 pages with the most views today. Which operator returns them sorted?",
  ["top 3 by Views desc", "take 3", "sample 3", "limit 3 by Views"],
  "A", "top sorts by an expression and returns the first N rows.", source=KTOP,
  why=["Sorted top N.", "Any 3 rows, unsorted.", "Random rows.", "limit takes no by clause."]),
Q('query', 's', "You need a DAX query that returns total sales per year from a semantic model. Which query is correct?",
  ["EVALUATE SUMMARIZECOLUMNS('Date'[Year], \"Sales\", [Total Sales])", "SELECT 'Date'[Year], [Total Sales] FROM Sales", "EVALUATE [Total Sales] BY 'Date'[Year]", "DEFINE SUMMARIZECOLUMNS('Date'[Year], [Total Sales])"],
  "A", "A DAX query starts with EVALUATE and a table expression such as SUMMARIZECOLUMNS.", source=SUMCOLS,
  why=["Valid grouping query.", "SQL syntax isn't DAX.", "EVALUATE needs a table expression.", "DEFINE can't run without EVALUATE."]),
Q('query', 's', "In DAX query view you want to test a new version of the existing measure [Margin %] without changing the model. What should you do?",
  ["Redefine it with DEFINE MEASURE in the query", "Edit the measure in the Data pane, then undo", "Create a calculated column with the new logic", "Copy the model and change the copy"],
  "A", "A query-scoped measure with the same name overrides the model measure for that query only.", source=DQ,
  why=["Query-scoped override, model unchanged.", "Changes the model.", "Wrong object and changes the model.", "Unnecessary duplication."]),
Q('query', 's', "In an eventhouse you need hourly order counts for the last day, for a line chart. Which query should you use?",
  ["Orders | where Ts > ago(1d) | summarize count() by bin(Ts, 1h)", "Orders | where Ts > ago(1d) | summarize count() by Ts", "Orders | summarize count() by hour | where Ts > ago(1d)", "Orders | where Ts > ago(1h) | summarize count() by bin(Ts, 1d)"],
  "A", "bin() groups timestamps into hourly buckets after filtering the last day.", source=KBIN,
  why=["Hourly buckets for one day.", "One row per distinct timestamp.", "hour isn't a column, and Ts is gone.", "Swaps the window and bin size."]),

# ---------------- D3 model (4)
Q('model', 's', "Sales is a DirectQuery fact table. Date and Product are used by slicers and are also related to an Import table of targets. What storage mode should Date and Product use?",
  ["Dual", "Import", "DirectQuery", "Direct Lake"],
  "A", "Dual dimensions answer slicer queries from cache and join to DirectQuery facts at the source, avoiding limited relationships.", source=STORAGE,
  why=["Works with both Import and DirectQuery tables.", "Creates limited relationships with Sales.", "Slow slicers and limited joins to targets.", "Not available for these sources."]),
Q('model', 's', "Customers can share bank accounts, and one customer can have several accounts. Transactions relate to accounts. Users must filter transactions by customer. How should you model it?",
  ["Add a CustomerAccount bridge table with two one-to-many relationships", "Relate Customer to Account directly with a one-to-one relationship type", "Merge Customer into the Transactions table in Power Query", "Relate Customer to Transactions with a many-to-many relationship"],
  "A", "A bridge table resolves the many-to-many between dimensions; one bi-directional relationship lets customer filters reach transactions.", source=M2M,
  why=["Recommended bridge pattern.", "The data isn't one-to-one.", "Duplicates facts per owner.", "No shared key between these tables."]),
Q('model', 's', "Sales has OrderDate and ShipDate, both related to Date. Most visuals use order date; one measure must count orders by ship date. What should you do?",
  ["Keep ShipDate inactive and use USERELATIONSHIP in the measure", "Make both relationships active at the same time", "Set both relationships to filter in both directions", "Delete the ShipDate relationship and use LOOKUPVALUE in the measure"],
  "A", "Only one active path is allowed; USERELATIONSHIP activates the inactive one inside a calculation.", source=USEREL,
  why=["Standard role-playing pattern.", "Only one active path is allowed.", "Creates ambiguity, doesn't help.", "Slow and loses the relationship."]),
Q('model', 's', "An Import model on an F64 capacity will grow to 25 GB after compression. Refreshes in the service fail when the model passes 10 GB. What should you enable?",
  ["Large semantic model storage format", "Query caching for the semantic model", "Automatic aggregations in the model", "Enhanced metadata format in Desktop"],
  "A", "The large storage format lets models grow beyond 10 GB up to the capacity limit.", source=LARGE,
  why=["Removes the 10 GB limit.", "Caches query results only.", "Speeds queries, doesn't raise the size cap.", "Metadata format, not size."]),

# ---------------- D3 DAX (3)
Q('dax', 's', "A measure must return sales for red products while still respecting a user's slicer selection on Color. Which filter argument should you use in CALCULATE?",
  ["KEEPFILTERS('Product'[Color] = \"Red\")", "'Product'[Color] = \"Red\"", "ALL('Product'[Color])", "REMOVEFILTERS('Product')"],
  "A", "KEEPFILTERS intersects with the existing Color filter instead of replacing it.", source=KEEPF,
  why=["Intersects with slicer selection.", "Overrides the slicer on Color.", "Removes Color filters.", "Removes all product filters."]),
Q('dax', 's', "A matrix shows months by year. A measure must return the previous month's sales on each row. Which function finds the previous row in that order?",
  ["OFFSET", "INDEX", "RANKX", "EARLIER"],
  "A", "OFFSET(-1, ..., ORDERBY(...)) returns the row before the current one.", source=OFFSET,
  why=["Relative row, -1 = previous.", "Absolute position, not relative.", "Returns a rank number.", "Row-context helper, not ordering."]),
Q('dax', 's', "A % of parent measure must use a different denominator on subcategory rows, category rows and the grand total in a matrix. Which function tells which level is being evaluated?",
  ["ISINSCOPE", "HASONEVALUE", "ISBLANK", "ISEMPTY"],
  "A", "ISINSCOPE is TRUE when the column is a grouping level at the current row.", source=ISINSCOPE,
  why=["Detects the hierarchy level.", "TRUE with a single filter value too.", "Tests a value for blank.", "Tests whether a table is empty."]),

# ---------------- D3 performance (3)
Q('perf', 's', "Performance Analyzer shows a page where most visuals spend little time in DAX query but a lot in Other. The page has 35 visuals. What should you do?",
  ["Use fewer visuals and move detail to drillthrough", "Rewrite every measure on the page to use variables", "Enable the large semantic model storage format", "Switch all tables to DirectQuery mode"],
  "A", "Other is time waiting for other visuals; too many visuals queue behind each other.", source=PA,
  why=["Fewer visuals, less queuing.", "DAX time is already low.", "Size format doesn't change queuing.", "Adds source queries, slower."]),
Q('perf', 'm2', "An Import model is too large. Which two changes reduce its size? Each correct answer is a complete solution.",
  ["Remove columns that no report or relationship uses", "Disable Auto date/time and use one date table", "Add calculated columns instead of Power Query columns", "Set every relationship to filter in both directions", "Turn on the Dual storage mode for the fact table"],
  "AB", "Unused columns and hidden auto date tables waste memory.", source=REDUCE,
  why=["Biggest single saving.", "Removes hidden date tables.", "Calculated columns compress worse.", "Filter direction doesn't change size.", "Dual still imports the data."]),
Q('perf', 's', "You configure incremental refresh on a large Orders table from Azure SQL. After publishing, each refresh still reads every row. What is the most likely cause?",
  ["The RangeStart/RangeEnd filter doesn't fold to the source", "The archive period is longer than the incremental refresh period", "Detect data changes is turned off in the policy", "The model isn't in the large storage format"],
  "A", "Without query folding, the date filter runs after all rows are retrieved.", source=IR,
  why=["No folding = full reads.", "Normal configuration.", "Optional setting.", "Unrelated to filtering."]),

# ---------------- D3 Direct Lake (2)
Q('dl', 's', "A semantic model must combine Delta tables from two lakehouses in different workspaces in Direct Lake mode. Which option should you choose?",
  ["Direct Lake on OneLake", "Direct Lake on SQL endpoint", "DirectQuery to each endpoint", "Import mode for both tables"],
  "A", "Direct Lake on OneLake can use tables from several Fabric items; on SQL uses one source item.", source=DLO,
  why=["Several items allowed.", "Single source item only.", "Not Direct Lake.", "Not Direct Lake."]),
Q('dl', 'yn', "A model uses Direct Lake on SQL with the Direct Lake behavior property set to Automatic. For each statement, select Yes if it is true.",
  ["A query that uses a SQL view on the endpoint falls back to DirectQuery.", "Setting the property to DirectLakeOnly makes such queries fail instead.", "A model refresh copies all table data into the model."],
  "YYN", "Automatic allows fallback for views and SQL RLS; DirectLakeOnly turns fallback into an error; refresh is framing, which copies metadata only.", source=DLH,
  why=["Views cause fallback.", "No fallback, so the query errors.", "Framing updates file references only."]),
]
