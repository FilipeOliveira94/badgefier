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
  ["Object-level security with metadata permission none on it", "A perspective of Sales Model that leaves the column out", "The Is hidden property on the column in Sales Model", "Column-level security on it in the SQL analytics endpoint"],
  "A", "OLS hides the column and its metadata from the role's members, so they can't discover it. Hidden columns and perspectives only change what the field list shows.", case=True, source=OLS,
  why=["OLS removes the column from the role's view.", "A perspective is a view for convenience, not security: the column can still be queried.", "Hiding only tidies the field list; the column can still be found and queried.", "It secures the lakehouse table; the column would still be listed in Sales Model."]),
Q('dl', 's', "You need to meet the requirement about the nightly pipeline. What should you do?",
  ["Turn off automatic updates; refresh when the pipeline ends", "Keep automatic updates on and schedule a model refresh at 03:30", "Switch Sales Model to DirectQuery during the load window", "Set the Direct Lake behavior property to DirectLakeOnly"],
  "A", "With Keep your Direct Lake data up to date turned off, the model keeps its last framing until you reframe it. A refresh at the end of the pipeline exposes the new data only when the load is complete.", case=True, source=DLH,
  why=["Data appears only after the load finishes.", "Automatic updates would reframe during the load.", "DirectQuery would read half-loaded tables.", "Controls fallback, not when data is framed."]),
Q('access', 's', "The Marketing report authors open reports on Sales Model through an app. Analyze in Excel and the export of underlying data fail for them. What should you do to meet their requirement?",
  ["Grant them Build permission on Sales Model", "Endorse Sales Model as Certified for reuse", "Share Sales Model with only the option to share it further", "Make Sales Model discoverable in the OneLake catalog"],
  "A", "Build lets users create content on a semantic model from any workspace without a role in its workspace, and Analyze in Excel and the export of underlying data need it too. Endorsement and discoverability help people find the model but don't give them that permission.", case=True, source=BUILD,
  why=["Build is exactly for authoring on a shared model.", "A badge says the model can be trusted; it gives nobody permission on it.", "That gives Read and Reshare. Building content is a separate option.", "They could find the model and ask for access, but not build on it yet."]),
Q('dax', 's', "You need to meet the requirement for year-to-date, prior-year and year-over-year values. What should you create?",
  ["A calculation group with three calculation items", "A field parameter that lists the forty sales measures", "Three dynamic format strings on each sales measure", "A what-if parameter with the values YTD, PY and YoY"],
  "A", "Calculation items apply one expression to any explicit measure, so three items replace 120 extra measures.", case=True, source=CALCG,
  why=["Reusable logic across all measures.", "Lets users switch measures, doesn't compute YTD.", "Format strings change display, not values.", "What-if parameters hold numbers, not time logic."]),
Q('get', 's', "You need to meet the requirement for the Clicks data. What should you do first?",
  ["Enable OneLake availability on the Clicks table", "Create a shortcut to Clicks in the Gold lakehouse", "Create a materialized view over Clicks in the database", "Turn on query acceleration for the Clicks table"],
  "A", "OneLake availability writes the KQL table as Delta in OneLake, which Direct Lake can read (through a shortcut) without a pipeline. The shortcut comes after it.", case=True, source=EHOL,
  why=["Delta copy readable by Direct Lake.", "That is the next step: until availability is on, there is no Delta copy to point to.", "The view stays inside the eventhouse, so Direct Lake still finds no Delta table.", "It speeds up KQL queries over OneLake shortcuts; it doesn't write Clicks to OneLake."]),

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
  ["A CSV export of a table visual", "A PDF export of the report", "An Analyze in Excel workbook on the model", "A .pbix file downloaded from the service"],
  "A", "Labels persist on Excel, PDF, PowerPoint and .pbix exports and in Analyze in Excel, but not on CSV.", source=PBILAB,
  why=["CSV isn't a supported labeled format.", "PDF keeps the label.", "The workbook gets the label, also while it stays connected.", "The downloaded file gets the label."]),
Q('gov', 's', "A data steward wants the customer lakehouse to carry the Master data badge. Who can apply it?",
  ["Users the Fabric admin authorizes for master data", "Any user who has write permission on the lakehouse item", "Any workspace Admin of the lakehouse workspace", "The lakehouse owner after a promotion request"],
  "A", "Master data, like Certified, is applied only by users the Fabric admin specifies; Promoted needs only write permission.", source=ENDORSE,
  why=["Only admin-authorized users can apply it.", "Write permission is enough only for Promoted.", "Workspace roles don't grant master data.", "No such request flow for master data."]),

# ---------------- D1 lifecycle (3)
Q('alm', 's', "You save a report as a Power BI project (.pbip) in a Git repository. Which file should the default .gitignore keep out of source control?",
  ["The local data cache file cache.abf", "The editor settings file editorSettings.json", "The model diagram file diagramLayout.json", "The item metadata file .platform"],
  "A", "Desktop's default .gitignore excludes .pbi/cache.abf and localSettings.json, which are local state.", source=PBIP,
  why=["Local imported data, not source.", "These settings belong to the model and are shared across environments.", "It holds the diagram that every developer sees; it isn't local state.", "Fabric uses it to identify the item in Git, so it must be committed."]),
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
  ["Impact analysis on the lakehouse, then Notify contacts", "The lineage view of the lakehouse's workspace, with its contact list", "Workspace monitoring, with a query over the semantic model logs", "The Govern tab of the OneLake catalog, then Recommended actions"],
  "A", "Impact analysis lists downstream items across workspaces and can email the affected workspaces' contacts. Lineage view stops at the workspace for downstream items.", source=IMPACT,
  why=["Shows all downstream items and notifies owners.", "It doesn't show downstream items that are in other workspaces.", "It collects logs and metrics of one workspace, not the items that depend on a table.", "It reports on labels, endorsement and refresh, not on what uses a given table."]),
Q('reuse', 's', "An engineer changed a Desktop-authored model through the XMLA endpoint with Tabular Editor. A colleague now can't download the .pbix from the service. Why?",
  ["XMLA writes block downloading the model as a .pbix", "The XMLA endpoint is read-only by default", "The model uses the large semantic model storage format", "Tabular Editor removes the report pages from the model"],
  "A", "After an XMLA write, the service no longer allows downloading the .pbix, so keep the original file.", source=XMLA,
  why=["Known consequence of XMLA writes.", "A write succeeded, so the endpoint was read-write.", "Large format doesn't block downloads.", "Reports aren't part of the model."]),
Q('reuse', 's', "Every analyst must start new reports connected to the approved Azure SQL server and database, choosing their own tables. They sign in with their own accounts. What should you give them?",
  ["A .pbids file with that connection", "A .pbit template made on that database", "A .pbip project made on that database", "A shared cloud connection to the database"],
  "A", "A .pbids file holds one connection without credentials or tables; Desktop opens the Navigator so the user picks tables.", source=PBIDS,
  why=["Connection only, user picks tables.", "It brings the queries and model of the original report, so the tables are already chosen.", "It is a full copy of one report and its model, with the tables already chosen.", "It stores one sign-in, and everyone it is shared with uses that sign-in."]),

# ---------------- D2 get (6)
Q('get', 's', "A team of SQL developers needs to build a star schema with stored procedures that update several tables inside one transaction. Which Fabric item should store the data?",
  ["Warehouse", "Lakehouse", "Eventhouse", "SQL analytics endpoint"],
  "A", "The warehouse supports full T-SQL DML and multi-table transactions.", source=STORE,
  why=["T-SQL DML with transactions.", "Writes happen with Spark, not T-SQL.", "Built for event and time-series data.", "Read-only for tables."]),
Q('get', 's', "Analysts want to see only items that have been certified or promoted when they search for sales data in Fabric. Where should they look?",
  ["The Endorsed items filter of the OneLake catalog", "The tag selector of the OneLake catalog", "The Govern tab of the OneLake catalog", "The domain selector of the OneLake catalog"],
  "A", "OneLake catalog Explore has an Endorsed items filter that lists certified items before promoted ones.", source=EXPLORE,
  why=["Built-in endorsed filter.", "Tags are labels that the organization defines; they are not the endorsement badges.", "It shows insights such as endorsement coverage, not a list to search for data.", "It limits the list to one business area, endorsed or not."]),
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
  ["A VNet data gateway", "A managed private endpoint", "Trusted workspace access", "A private link for the tenant"],
  "A", "VNet data gateways are managed, need no installation and reach sources behind private endpoints. Managed private endpoints do something similar for Spark, but semantic models can't use them.", source=VNETGW,
  why=["Managed gateway into the VNet.", "It serves Spark items and eventstreams, not semantic model refreshes.", "It opens firewall-enabled Azure storage accounts, not Azure SQL Database.", "It protects traffic that goes into Fabric, not Fabric's own calls to your database."]),

# ---------------- D2 transform (9)
Q('xf', 's', "In a lakehouse SQL analytics endpoint you try to run CREATE TABLE dbo.SalesSummary. It fails. You need a reusable object that returns the summary to report authors. What should you create instead?",
  ["A view in the SQL analytics endpoint", "A materialized view in the SQL analytics endpoint", "A global temporary table in the SQL analytics endpoint", "A table made with CREATE TABLE AS SELECT"],
  "A", "The SQL analytics endpoint is read-only for tables but supports views, functions and procedures.", source=TSQL,
  why=["Views are allowed on the endpoint.", "Materialized views aren't part of the T-SQL that Fabric supports.", "Global temporary tables aren't supported in Fabric.", "It fails too: the endpoint is read-only for tables, whatever statement creates them."]),
Q('xf', 's', "A warehouse staging table has several rows per customer, and some customers have two rows with the same latest ModifiedDate. You number the rows and keep those with number 1. Exactly one row per CustomerID must remain, with the latest ModifiedDate. Which expression should number the rows?",
  ["ROW_NUMBER() OVER (PARTITION BY CustomerID ORDER BY ModifiedDate DESC)", "RANK() OVER (PARTITION BY CustomerID ORDER BY ModifiedDate DESC)", "ROW_NUMBER() OVER (PARTITION BY CustomerID ORDER BY ModifiedDate)", "DENSE_RANK() OVER (PARTITION BY CustomerID ORDER BY ModifiedDate DESC)"],
  "A", "Number rows per customer, newest first, then keep row 1. ROW_NUMBER never repeats a number inside a partition, while RANK and DENSE_RANK give tied rows the same one.", source=ROWNUM,
  why=["Unique numbering per customer, newest = 1.", "Two rows that tie on the latest date both get 1.", "The default order is ascending, so number 1 is the oldest row.", "It also gives 1 to both rows of a tie."]),
Q('xf', 's', "Product, Subcategory and Category are separate tables in the source. Report users always filter by category and subcategory. How should you shape the Product dimension for the star schema?",
  ["Join the three tables into one Product dimension", "Keep the chain and set its relationships to filter both ways", "Relate each of the three tables directly to the Sales table", "Keep the chain and build a hierarchy over the three tables"],
  "A", "Denormalizing snowflaked lookups into one dimension gives fewer joins, and only a single table can hold a Category > Subcategory > Product hierarchy.", source=STAR,
  why=["Single denormalized dimension.", "Filters already flow from Category down to Product; filtering both ways only makes queries slower.", "Sales would need two more keys, and authors would still see three tables for one entity.", "A hierarchy can't use columns from more than one table."]),
Q('xf', 's', "Some fact rows have a NULL Region. Reports must show these as 'Unknown'. Which T-SQL expression should the view use?",
  ["COALESCE(Region, 'Unknown')", "NVL(Region, 'Unknown')", "REPLACE(Region, NULL, 'Unknown')", "IIF(Region = NULL, 'Unknown', Region)"],
  "A", "COALESCE returns the first non-null argument. A test for NULL needs IS NULL, not = NULL.", source=COALESCE,
  why=["Replaces NULL with the text.", "NVL belongs to other SQL dialects; T-SQL has COALESCE and ISNULL.", "REPLACE returns NULL when any of its arguments is NULL.", "A comparison with = NULL is never true, so the NULL stays."]),
Q('xf', 's', "A text column Amount holds values such as '12.50', 'n/a' and ''. You must convert it to decimal in a warehouse view, returning NULL for values that can't be converted. What should you use?",
  ["TRY_CAST(Amount AS decimal(10,2))", "CAST(Amount AS decimal(10,2))", "CONVERT(decimal(10,2), Amount)", "STR(Amount, 10, 2)"],
  "A", "TRY_CAST returns NULL when the conversion fails instead of raising an error.", source=TRYCAST,
  why=["NULL on failure.", "Fails the query on 'n/a'.", "Fails the query on 'n/a'.", "Converts numbers to text, the wrong way."]),
Q('xf', 's', "In a Dataflow Gen2 you merge two queries, with Sales as the left table and Product as the right one, matched on ProductID. The result must hold only the Sales rows with a ProductID that Product doesn't have. Which join kind should you use?",
  ["Left anti", "Left outer", "Right anti", "Left semi"],
  "A", "Left anti returns only left rows with no match on the right. Right anti does the same for the right table.", source=ANTI,
  why=["Only unmatched left rows.", "It keeps every Sales row, also those with a match.", "It returns the products that have no sales, since Product is the right table.", "It keeps the Sales rows that do have a match in Product."]),
Q('xf', 's', "A budget file has the columns Department, Jan, Feb, ..., Dec. The model already has a Date table, and reports must compare budget and sales by month. Which Power Query transformation should you apply to the month columns first?",
  ["Unpivot columns", "Pivot column", "Transpose", "Merge columns"],
  "A", "Unpivot turns the twelve month columns into attribute-value rows, one per department and month. The month can then be turned into a date that relates to the Date table.", source=UNPIVOT,
  why=["Columns to rows.", "It turns row values into new columns, and the months are columns already.", "It swaps the whole table, so the departments become the columns.", "It joins the twelve amounts of a department into one text value."]),
Q('xf', 's', "Report users need sales by region, but each region row should be filtered by a parameter that callers pass, and the result must be usable in a FROM clause. Which warehouse object fits?",
  ["An inline table-valued function", "A stored procedure with a region parameter", "A view with a @Region parameter", "A multi-statement table-valued function"],
  "A", "An inline TVF takes parameters and returns a table you can select from and join. It is the only kind of table-valued function in a Fabric warehouse.", source=CFUNC,
  why=["Parameterized and usable in FROM.", "It takes the parameter, but its result can't be used in a FROM clause.", "A T-SQL view can't declare parameters.", "Fabric warehouses support only inline table-valued functions and scalar functions."]),
Q('xf', 'm2', "Which two operations can you perform in a lakehouse's SQL analytics endpoint? Each correct answer is a complete solution.",
  ["Create a view that joins two Delta tables", "Create a stored procedure that selects data", "Insert rows into a Delta table with T-SQL", "Alter a table to add a new column", "Create a trigger that fires on new rows"],
  "AB", "The endpoint supports views, functions and procedures over Delta tables but no DML or table DDL.", source=TSQL,
  why=["Views are supported.", "Procedures are supported.", "No DML on the endpoint.", "No table DDL on the endpoint.", "Triggers aren't supported in Fabric."]),

# ---------------- D2 query (7)
Q('query', 's', "A business analyst who doesn't write SQL must join two warehouse tables, filter them and keep the result as a reusable view. What should she use?",
  ["The visual query editor, then Save as view", "The SQL query editor with a CREATE VIEW", "A KQL queryset connected to the warehouse", "Performance Analyzer in Power BI Desktop"],
  "A", "The visual query editor builds the query in the Power Query diagram and can save it as a view.", source=VQE,
  why=["No-code, saves as a view.", "Requires writing SQL.", "KQL is for eventhouses.", "Measures visual timings."]),
Q('query', 's', "A warehouse query groups dbo.Sales by Region. It must return only the regions whose total sales exceed 1 million. Which clause should you add?",
  ["HAVING SUM(Amount) > 1000000", "WHERE SUM(Amount) > 1000000", "QUALIFY SUM(Amount) > 1000000", "FILTER (WHERE SUM(Amount) > 1000000)"],
  "A", "HAVING filters groups after aggregation; WHERE filters rows before it, and QUALIFY filters on window functions.", source=HAVING,
  why=["Filters aggregated groups.", "WHERE runs before the grouping and can't contain an aggregate.", "QUALIFY needs a window function in its condition; this SUM is a plain aggregate.", "T-SQL has no FILTER clause for aggregates."]),
Q('query', 's', "In an eventhouse table PageViews(UserId, Page, Timestamp), you need the number of distinct users per page in the last 7 days. Which query should you use?",
  ["PageViews | where Timestamp > ago(7d) | summarize dcount(UserId) by Page", "PageViews | where Timestamp > ago(7d) | summarize count(distinct UserId) by Page", "PageViews | where Timestamp > ago(7d) | summarize count(UserId) by Page", "PageViews | where Timestamp > ago(7d) | summarize make_set(UserId) by Page"],
  "A", "Filter first, then summarize with dcount per page. count() counts rows, and make_set returns the values themselves.", source=KDC,
  why=["Distinct users per page.", "COUNT(DISTINCT ...) is SQL; KQL has dcount and count_distinct.", "It counts the views of each page, so a user who came back is counted again.", "It returns the list of users of each page, not their number."]),
Q('query', 's', "In KQL you need the 3 pages with the most views today. Which operator returns them sorted?",
  ["top 3 by Views desc", "take 3", "sample 3", "limit 3 by Views"],
  "A", "top sorts by an expression and returns the first N rows.", source=KTOP,
  why=["Sorted top N.", "Any 3 rows, unsorted.", "Random rows.", "limit takes no by clause."]),
Q('query', 's', "You need a DAX query that returns total sales per year from a semantic model. Which query is correct?",
  ["EVALUATE SUMMARIZECOLUMNS('Date'[Year], \"Sales\", [Total Sales])", "SELECT 'Date'[Year], [Total Sales] FROM Sales", "EVALUATE [Total Sales] BY 'Date'[Year]", "DEFINE SUMMARIZECOLUMNS('Date'[Year], [Total Sales])"],
  "A", "A DAX query starts with EVALUATE and a table expression such as SUMMARIZECOLUMNS.", source=SUMCOLS,
  why=["Valid grouping query.", "SQL syntax isn't DAX.", "EVALUATE needs a table expression.", "DEFINE can't run without EVALUATE."]),
Q('query', 's', "In DAX query view you want to test a new version of the existing measure [Margin %] without changing the model. What should you do?",
  ["Redefine it with DEFINE MEASURE in the query", "Edit the measure in TMDL view and select Preview", "Put the new logic in a DEFINE VAR in the query", "Add the new logic with DEFINE COLUMN in the query"],
  "A", "A query-scoped measure with the same name overrides the model measure for that query only.", source=DQ,
  why=["Query-scoped override, model unchanged.", "Preview shows how the script would change the model; it runs no query.", "A variable is evaluated once, and [Margin %] in the query still uses the model's formula.", "It defines a column with a value per row; the measure keeps the model's formula."]),
Q('query', 's', "In an eventhouse you need hourly order counts for the last day, for a line chart. Which query should you use?",
  ["Orders | where Ts > ago(1d) | summarize count() by bin(Ts, 1h)", "Orders | where Ts > ago(1d) | summarize count() by Ts step 1h", "Orders | where Ts > ago(1d) | summarize count() by startofhour(Ts)", "Orders | where Ts > ago(1d) | summarize count() by bin(1h, Ts)"],
  "A", "bin() groups timestamps into hourly buckets after filtering the last day.", source=KBIN,
  why=["Hourly buckets for one day.", "step belongs to make-series; summarize doesn't accept it.", "KQL has startofday, startofweek, startofmonth and startofyear, but no startofhour.", "The arguments are swapped: bin() takes the value first, then the bin size."]),

# ---------------- D3 model (4)
Q('model', 's', "Sales is a DirectQuery fact table. Date and Product are used by slicers and are also related to an Import table of targets. What storage mode should Date and Product use?",
  ["Dual", "Import", "DirectQuery", "Direct Lake"],
  "A", "Dual dimensions answer slicer queries from cache and join to DirectQuery facts at the source, avoiding limited relationships.", source=STORAGE,
  why=["Works with both Import and DirectQuery tables.", "Creates limited relationships with Sales.", "Slow slicers and limited joins to targets.", "Not available for these sources."]),
Q('model', 's', "Customers can share bank accounts, and one customer can have several accounts. Transactions relate to accounts. Users must filter transactions by customer. How should you model it?",
  ["Add a CustomerAccount bridge table with two one-to-many relationships", "Relate Customer directly to Account with many-to-many cardinality", "Merge Customer into Account, with one row per customer and account", "Add CustomerID to Transactions, with one row per account owner"],
  "A", "A bridge table resolves the many-to-many between dimensions; one bi-directional relationship lets customer filters reach transactions.", source=M2M,
  why=["Recommended bridge pattern.", "Neither table holds the other's IDs, and the guidance is not to relate the two dimensions directly.", "A shared account would repeat its AccountID, so Account can't be the one side for Transactions.", "A transaction on a shared account would be in the table twice and double the totals."]),
Q('model', 's', "Sales has OrderDate and ShipDate, both related to Date. Most visuals use order date; one measure must count orders by ship date. What should you do?",
  ["Keep ShipDate inactive and use USERELATIONSHIP in the measure", "Make both relationships active at the same time", "Set both relationships to filter in both directions", "Delete the ShipDate relationship and use LOOKUPVALUE in the measure"],
  "A", "Only one active path is allowed; USERELATIONSHIP activates the inactive one inside a calculation.", source=USEREL,
  why=["Standard role-playing pattern.", "Only one active path is allowed.", "Creates ambiguity, doesn't help.", "Slow and loses the relationship."]),
Q('model', 's', "An Import model on an F64 capacity will grow to 25 GB after compression. Refreshes in the service fail when the model passes 10 GB. What should you enable?",
  ["Large semantic model storage format", "Query scale-out for the semantic model", "A higher Max Offline Semantic Model Size", "An incremental refresh policy on the model"],
  "A", "The large storage format lets models grow beyond 10 GB up to the capacity limit.", source=LARGE,
  why=["Removes the 10 GB limit.", "It adds read-only replicas for more users, and it needs the large format itself.", "In the small format, a ceiling of 10 GB applies on an F64 whatever this setting says.", "It loads fewer rows per refresh, but the model still can't pass 10 GB."]),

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
