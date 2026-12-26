from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 7"
CASE_NAME = "Coho Winery"
CASE = """
**Overview.** Coho Winery sells wine through distributors in 20 markets. It uses Fabric on an F32 capacity.

**Existing environment.**
- A Dataflow Gen2 loads the ERP data every night into the warehouse WH_Sales.
- Wine Model is an Import semantic model on WH_Sales used by about 200 reports in several workspaces.
- FactSales includes a TransactionGuid column (a unique GUID per row) that no report uses.
- Monthly budgets are stored at month level: one row per market per month, dated on the first day of the month.
- Regional sales leads have the Contributor role in the Wine workspace.

**Requirements.**
- Before changing the data type of WH_Sales.FactSales.Quantity, the owners of every affected report must be told.
- Regional sales leads must be restricted by the RLS roles already defined in Wine Model.
- Wine Model must use less memory.
- A Red Wine Sales measure must always return red wine sales, whatever wine type is selected in slicers.
- Budget must be compared to sales by month in visuals, and show blank at day level.
- Finance needs a warehouse query with each month's sales and its share of that year's total.
"""

QS = [
# ---------------- Case study (6)
Q('reuse', 's', "You need to meet the requirement about the Quantity column. What should you do?",
  ["Run impact analysis on WH_Sales and notify contacts", "Open the lineage view of the Wine workspace", "Email the contact list of the Wine workspace", "Open the usage metrics report of Wine Model"],
  "A", "Impact analysis finds all downstream items in every workspace and emails their contacts. Lineage view stays within one workspace.", case=True, source=IMPACT,
  why=["Finds and notifies.", "It shows one workspace; reports in other workspaces are missing.", "Each workspace has its own contacts, and the reports are in several.", "It counts views and viewers; it doesn't list each report's contacts."]),
Q('access', 's', "You need to meet the requirement for regional sales leads. What should you do?",
  ["Change them to Viewers and grant Build if needed", "Add them to a second, more restrictive RLS role", "Apply a Highly Confidential label to Wine Model", "Turn on Apply security filter in both directions"],
  "A", "RLS doesn't apply to Contributors; as Viewers (with Build for authoring) they're filtered.", case=True, source=RLS,
  why=["RLS applies to Viewers.", "Roles don't apply to editors at all.", "Labels don't filter.", "Doesn't change who RLS applies to."]),
Q('perf', 's', "You need to meet the requirement for Wine Model's memory. What should you do first?",
  ["Remove TransactionGuid from the model", "Set TransactionGuid to Don't summarize", "Turn off Available in MDX for the column", "Move TransactionGuid to its own table"],
  "A", "A unique-per-row column compresses worst; removing unused columns is the biggest win.", case=True, source=REDUCE,
  why=["Drops a huge column.", "It only stops a default total in visuals; storage doesn't change.", "It takes the column out of Excel PivotTables; the GUIDs are still loaded.", "The model would still hold every GUID, plus a second copy of the key."]),
Q('dax', 's', "You need to meet the requirement for Red Wine Sales. Which measure should you write?",
  ["CALCULATE([Sales], Wine[Type] = \"Red\")", "CALCULATE([Sales], KEEPFILTERS(Wine[Type] = \"Red\"))", "IF(SELECTEDVALUE(Wine[Type]) = \"Red\", [Sales])", "FILTER([Sales], Wine[Type] = \"Red\")"],
  "A", "A Boolean filter in CALCULATE replaces any existing filter on Type.", case=True, source=CALC,
  why=["Overrides slicer on Type.", "Intersects: blank when white is selected.", "Blank unless red is selected.", "FILTER needs a table."]),
Q('model', 's', "You need to meet the requirement for Budget. How should you relate it?",
  ["Relate the month's first date to Date; blank the measure below month", "Relate Budget to Date with a many-to-many on the Month column", "Spread each budget row evenly across the days of the month", "Leave Budget unrelated and use TREATAS on every visual"],
  "A", "Higher-grain date facts relate on the period's first date, with a measure that returns BLANK at lower grain.", case=True, source=M2M,
  why=["Recommended date-grain pattern.", "Works but isn't the date pattern.", "Invents daily values.", "Fragile and slow."]),
Q('query', 's', "You need to meet the requirement for Finance. Which expression gives each month's share of its year?",
  ["Sales * 1.0 / SUM(Sales) OVER (PARTITION BY SalesYear)", "RATIO_TO_REPORT(Sales) OVER (PARTITION BY SalesYear)", "Sales * 1.0 / SUM(Sales) OVER (PARTITION BY SalesYear ORDER BY SalesMonth)", "Sales * 1.0 / SUM(Sales) OVER ()"],
  "A", "The windowed SUM per year is the denominator for each month. Adding ORDER BY to the window would turn it into a running total.", case=True, source=OVER,
  why=["Yearly total per row.", "Some other databases have this function; T-SQL doesn't.", "ORDER BY makes it a running total: January is always 100%.", "The denominator is the total of all years."]),

# ---------------- D1 access (4)
Q('access', 's', "Analysts have ReadAll on a lakehouse. You add a OneLake security role that gives them only the Sales table, but in Spark they still read every table. What should you change?",
  ["Edit or delete the DefaultReader role", "Add row-level security to the new role", "Revoke ReadData on the SQL endpoint", "Set the SQL endpoint to user identity mode"],
  "A", "The DefaultReader role gives everyone with ReadAll access to all the data; edit or delete it to remove that. A new, narrower role doesn't take anything away.", source=OLSEC,
  why=["Controls default OneLake read.", "It limits the rows of Sales in that role; the other tables still come from DefaultReader.", "ReadData covers T-SQL; reads through OneLake depend on ReadAll and its role.", "It changes which rules T-SQL queries follow, not who can read OneLake."]),
Q('access', 's', "A warehouse column CreditLimit must show random numbers between 1 and 1000 to Viewers. Which mask should you use?",
  ["random(1, 1000)", "partial(1, \"X\", 1000)", "email()", "default()"],
  "A", "random() masks numeric values with a random number in a range.", source=DDM,
  why=["Random numbers in range.", "For strings.", "For emails.", "Shows zero for numbers."]),
Q('access', 's', "Who can add members to the RLS roles of a semantic model?",
  ["Owners and workspace admins", "Any Viewer of the workspace", "Any user with Build permission", "Only the Fabric administrator"],
  "A", "Only model owners or workspace admins add role members (Contributor+ can manage security).", source=RLSG,
  why=["As documented.", "Viewers can't.", "Build doesn't allow it.", "Not only admins."]),
Q('access', 's', "A user can open a report shared with him, but can't build a new report on its semantic model. Which permission is missing?",
  ["Build", "Reshare", "Write", "ReadAll"],
  "A", "Building content on a model needs Build.", source=BUILD,
  why=["Needed to author.", "Shares onward.", "Edits the model.", "Lakehouse files."]),

# ---------------- D1 governance (2)
Q('gov', 'yn', "For each statement about Fabric domains, select Yes if it is true.",
  ["Assigning a workspace to a domain changes who can access its items.", "Users can filter the OneLake catalog by domain.", "Certification settings can be delegated to domain admins."],
  "NYY", "Domains don't affect access; they help discovery and delegate some settings.", source=DOMAINS,
  why=["Access comes from roles and permissions.", "Domain selector.", "Delegation supported."]),
Q('gov', 's', "Each business area wants its own reviewers for certified items. What allows this?",
  ["Domain-level certification", "Granting Build to each reviewer group", "Promoting items before certification", "Creating one workspace per reviewer"],
  "A", "Certification enablement can be delegated so each domain has its own reviewers.", source=ENDORSE,
  why=["Per-domain reviewers.", "Unrelated.", "Not required.", "Unrelated."]),

# ---------------- D1 lifecycle (3)
Q('alm', 's', "In a Power BI project, where is the semantic model's definition stored?",
  ["In TMDL files under .SemanticModel/definition", "In report.json files under .Report/definition", "In definition.pbism under .SemanticModel", "In diagramLayout.json under .SemanticModel"],
  "A", "The model is stored as TMDL in the definition folder.", source=PBIP,
  why=["TMDL definition folder.", "It describes the report; the model has its own folder.", "It holds general settings of the item, not tables or measures.", "It holds the positions of tables in the model diagrams."]),
Q('alm', 's', "Before deploying, you want to see which items differ between Test and Prod. What should you use?",
  ["The compare view of the pipeline", "The impact analysis of each item", "The lineage view of the Prod stage", "The Git source control pane"],
  "A", "Deployment pipelines compare content between stages.", source=DPIPE,
  why=["Stage comparison.", "Downstream impact, not diffs.", "Dependencies only.", "Workspace vs branch."]),
Q('alm', 's', "A classic Dataflow Gen2 created before 2026 doesn't appear in Git. What should you do?",
  ["Save As a CI/CD version", "Export it as a .pbit and commit that", "Add it to a deployment pipeline first", "Turn on XMLA read-write for the item"],
  "A", "New Dataflow Gen2 items support CI/CD; classic ones convert with Save As.", source=DFG2,
  why=["Converts to CI/CD.", "Not for dataflows.", "Doesn't add Git support.", "Unrelated."]),

# ---------------- D1 reuse (2)
Q('reuse', 's', "A template defines a Market parameter with a list of values. What happens when a user opens the .pbit?",
  ["It prompts for Market", "The first market loads silently", "Data from the author's file loads", "The user must edit the M code"],
  "A", "Opening a template prompts for parameter values, then loads data with the user's credentials.", source=PBIT,
  why=["Enter Parameters dialog.", "Not the behavior.", "Templates hold no data.", "Not needed."]),
Q('reuse', 's', "A B2B guest user connects to your workspace's XMLA endpoint with myorg in the URL and fails. What should the URL use?",
  ["The host tenant's domain", "The guest's home tenant name", "The workspace's capacity name", "The model's object ID"],
  "A", "Guests must use the tenant's domain name instead of myorg.", source=XMLA,
  why=["Required for guests.", "Wrong tenant.", "Not part of the URL.", "Not part of the URL."]),

# ---------------- D2 get (7)
Q('get', 's', "An operational SQL database in Fabric backs a busy app. Analysts want heavy reporting without slowing the app. What should they query?",
  ["Its SQL endpoint", "Its primary connection", "A nightly CSV export", "A Power BI push dataset"],
  "A", "Analytics are offloaded through the SQL analytics endpoint over the OneLake copy.", source=STORE,
  why=["Offloads analytics.", "Loads the OLTP engine.", "Stale and manual.", "Not a reporting source."]),
Q('get', 'm2', "Which two can a user do in Real-Time hub? Each correct answer is a complete solution.",
  ["Connect a Kafka cluster as a streaming source", "Set an alert on a Fabric event", "Change the retention policy of a KQL table", "Schedule a pipeline to run every hour", "Mirror an Azure SQL database into OneLake"],
  "AB", "Real-Time hub connects streaming sources and lets you act on streams and events.", source=RTH,
  why=["Connector available.", "Alerts supported.", "Retention is set in the eventhouse or KQL database.", "Schedules belong to the pipeline; the hub can start one when an event occurs.", "A mirrored database is a workspace item; the hub streams change events instead."]),
Q('get', 's', "A semantic model refreshes from Azure SQL behind a private endpoint. Which gateway supports Power BI semantic models without installing software?",
  ["A VNet data gateway", "A personal gateway", "No gateway at all", "A Kafka connector"],
  "A", "VNet data gateways support semantic models, dataflows and pipelines.", source=VNETGW,
  why=["Managed and supported.", "Installed and personal.", "Private endpoint needs a gateway.", "Unrelated."]),
Q('get', 's', "A data engineer wants to run OPTIMIZE on the OneLake copy of an eventhouse table to compact small files. What happens?",
  ["Nothing: the copy is read-only", "It works like any other Delta table", "It works only from a KQL queryset", "It works after a shortcut is created"],
  "A", "The OneLake table from an eventhouse is read-only and can't be optimized.", source=EHOL,
  why=["Read-only copy.", "Not writable.", "Not writable.", "Shortcut doesn't change that."]),
Q('get', 's', "A Spark job reads an old version of a Delta table exported by semantic model OneLake integration and fails. Why?",
  ["Old versions expire after 3 days", "Exported tables keep only one version", "Spark can't read exported tables at all", "The model must be in DirectQuery mode"],
  "A", "Old Delta versions of exported tables are removed after three days.", source=SMOL,
  why=["Versions expire.", "Several versions exist briefly.", "Spark can read them.", "Import is required."]),
Q('get', 's', "Excel price lists in a SharePoint document library must be reachable from a lakehouse without copying them. What should you create?",
  ["A SharePoint shortcut in Files", "A Tables shortcut to SharePoint", "A mirrored SharePoint site", "An eventstream from SharePoint"],
  "A", "OneDrive and SharePoint are shortcut sources; non-Delta files go in Files.", source=SHORTCUT,
  why=["No copy, any format.", "Excel isn't Delta.", "Not supported.", "For streams."]),
Q('get', 's', "In the OneLake catalog's Endorsed items view, which items are listed first?",
  ["Certified items", "Promoted items", "Newest items", "Largest items"],
  "A", "Certified items appear before promoted ones.", source=EXPLORE,
  why=["Listed first.", "Listed after certified.", "Not the order.", "Not the order."]),

# ---------------- D2 transform (9)
Q('xf', 's', "A sheet has Region plus one column per month, and a new month column appears every month. Which transformation keeps working without edits?",
  ["Unpivot other columns from Region", "Select every month, then Unpivot only selected columns", "Select Region, then Pivot column on it", "Transpose the table, then promote headers"],
  "A", "Unpivot other columns includes columns added later. Unpivot only selected columns works on the columns that were selected, so a new month stays a column.", source=UNPIVOT,
  why=["Picks up new months.", "Lists fixed columns.", "Wrong direction.", "Wrong shape."]),
Q('xf', 's', "You want to inspect the rows that share a duplicated InvoiceID before deciding what to remove. Which Power Query action should you use?",
  ["Keep duplicates", "Remove duplicates", "Group by InvoiceID, Count rows", "Column distribution"],
  "A", "Keep duplicates returns only the repeated rows.", source=DUP,
  why=["Shows the repeats.", "Removes them.", "It shows how often each ID occurs, but not the rows themselves.", "It counts distinct and unique values; it doesn't show the repeated rows."]),
Q('xf', 's', "Column distribution shows Distinct 120 and Unique 80 for ProductCode. What does Unique 80 mean?",
  ["80 values occur exactly once", "80 values occur more than once", "80 values remain without the repeats", "80% of the rows have their own value"],
  "A", "Unique counts values that appear only once; Distinct counts different values.", source=PROFILE,
  why=["Appear once.", "That's distinct minus unique.", "That's Distinct, which is 120 here.", "It's a count of values, not a percentage of rows."]),
Q('xf', 's', "Customer has a GeographyKey to a Geography table (City, State, Country). Users filter customers by all three. How should Customer be shaped?",
  ["Add City, State and Country to Customer", "Keep Geography as a snowflake table", "Add Geography columns to the fact", "Create a bridge from Customer to Geography"],
  "A", "Denormalize the snowflake into the Customer dimension.", source=STAR,
  why=["Single dimension.", "Longer filter chains.", "Bloats the fact.", "Not many-to-many."]),
Q('xf', 's', "You need sales rows whose ProductKey doesn't exist in DimProduct, in T-SQL. Which pattern should you use?",
  ["WHERE NOT EXISTS (SELECT 1 FROM DimProduct p WHERE p.ProductKey = s.ProductKey)", "LEFT ANTI JOIN DimProduct p ON p.ProductKey = s.ProductKey", "LEFT JOIN DimProduct p ON p.ProductKey = s.ProductKey AND p.ProductKey IS NULL", "SELECT ProductKey FROM Sales EXCEPT SELECT ProductKey FROM DimProduct"],
  "A", "NOT EXISTS returns rows without a match (an anti join). A LEFT JOIN also works, but only with the IS NULL test in WHERE.", source=TSQL,
  why=["Orphan rows.", "Spark SQL has this join; T-SQL doesn't.", "The null test sits in ON, so no product matches and every sales row comes back.", "It returns the missing keys once each, not the sales rows."]),
Q('xf', 's', "A customer has MobilePhone, WorkPhone and HomePhone, any of which may be NULL. A view must show the first available number. What should you use?",
  ["COALESCE(MobilePhone, WorkPhone, HomePhone)", "ISNULL(MobilePhone, WorkPhone, HomePhone)", "NULLIF(MobilePhone, WorkPhone)", "CONCAT(MobilePhone, WorkPhone)"],
  "A", "COALESCE takes several arguments and returns the first non-null.", source=COALESCE,
  why=["First non-null of three.", "Takes two arguments.", "Returns NULL on equality.", "Joins the values."]),
Q('xf', 's', "A query returns 60 columns, and the model needs only 8. Which step keeps the query easy to maintain as source columns are added?",
  ["Remove other columns", "Remove columns", "Reorder columns", "Turn off Enable load"],
  "A", "Selecting the needed columns ignores new source columns. Remove columns lists what to drop, so new ones get in.", source=REDUCE,
  why=["Keeps only what's needed.", "The step lists the 52 names, so a new source column passes through.", "It puts the eight first, but the others, old and new, are still loaded.", "It applies to the whole query, not to single columns."]),
Q('xf', 'm2', "Which two are valid data destinations for a Dataflow Gen2? Each correct answer is a complete solution.",
  ["Fabric Lakehouse tables", "Fabric Warehouse", "Azure Databricks tables", "Fabric eventstream", "Power BI semantic model"],
  "AB", "Lakehouse tables and warehouses are among the supported destinations.", source=DFG2,
  why=["Supported.", "Supported.", "Dataflows can read from Databricks, but it isn't in the list of destinations.", "It takes in events; a dataflow can't write to it.", "A model can read the dataflow's output, but isn't a destination."]),
Q('xf', 's', "An OrderDateTime column is needed only as a date in the model. What should you do in Power Query?",
  ["Change its type to Date", "Change its type to Duration", "Transform it to Start of Day", "Extract its first 10 characters"],
  "A", "Converting to Date drops the time part and lowers cardinality.", source=TYPES,
  why=["Date only.", "A duration is a length of time; a date and time can't become one.", "The time becomes 00:00, but the column is still Date/Time.", "The result is text, not a date."]),

# ---------------- D2 query (6)
Q('query', 's', "In one T-SQL query on a warehouse you need total sales and the total of only returned orders per month. Which expression gives the returned total?",
  ["SUM(CASE WHEN IsReturn = 1 THEN Amount ELSE 0 END)", "SUM(Amount) FILTER (WHERE IsReturn = 1)", "SUM(Amount) OVER (PARTITION BY IsReturn)", "SUMIF(Amount, IsReturn = 1)"],
  "A", "Conditional aggregation sums only matching rows.", source=TSQL,
  why=["Conditional sum.", "Other SQL dialects accept FILTER; T-SQL doesn't.", "It adds a total to every row and doesn't keep one row per month.", "SUMIF is an Excel function; T-SQL doesn't have it."]),
Q('query', 's', "In KQL you need readings where Value is from 10 to 20 inclusive. Which filter is correct?",
  ["where Value between (10 .. 20)", "where Value in (10, 20)", "where Value from 10 to 20", "where 10 < Value < 20"],
  "A", "between with a range includes both ends.", source=K + "between-operator",
  why=["Inclusive range.", "Only those two values.", "Not KQL.", "Not valid KQL and exclusive."]),
Q('query', 's', "In KQL you need the number of orders for each Status value. Which query is correct?",
  ["Orders | summarize count() by Status", "Orders | count by Status", "Orders | distinct count(Status)", "Orders | extend count() by Status"],
  "A", "summarize count() by groups and counts.", source=KSUM,
  why=["Count per status.", "count takes no by.", "Invalid.", "extend doesn't group."]),
Q('query', 's', "A DAX query must reuse the first year in the Date table in two expressions. Where should you define it?",
  ["DEFINE VAR FirstYear = MIN('Date'[Year])", "EVALUATE VAR FirstYear = MIN('Date'[Year])", "DEFINE COLUMN FirstYear = MIN('Date'[Year])", "ORDER BY MIN('Date'[Year]) AS FirstYear"],
  "A", "Query-scoped variables are declared in DEFINE.", source=DQ,
  why=["Query-scoped variable.", "Not valid there.", "Internal use only.", "Sorts only."]),
Q('query', 's', "In KQL you need events from the last 7 days only. Which filter should you use?",
  ["where Ts > ago(7d)", "where Ts > 7d", "where ago(Ts) < 7", "where now() - 7"],
  "A", "ago(7d) returns the time 7 days before now.", source=KWHERE,
  why=["Correct relative time.", "Compares to a timespan.", "Invalid.", "Invalid."]),
Q('query', 's', "You need a DAX query of the 5 best-selling products, sorted from highest sales. Which query is correct?",
  ["EVALUATE TOPN(5, VALUES(Product[Name]), [Sales]) ORDER BY [Sales] DESC", "EVALUATE TOPN(5, [Sales]) ORDER BY Product[Name]", "EVALUATE ORDER BY [Sales] DESC TOP 5", "EVALUATE FILTER(Product, [Sales] > 5)"],
  "A", "TOPN picks rows by its own sort; ORDER BY sorts the output.", source=TOPN,
  why=["Top 5, sorted.", "Missing the table.", "Not DAX.", "Sales above 5."]),

# ---------------- D3 model (3)
Q('model', 's', "A model has Import, DirectQuery and Direct Lake requirements. Which combination is supported only in web modeling?",
  ["Import with Direct Lake", "Import tables with DirectQuery tables", "DirectQuery from two SQL databases", "DirectQuery to a semantic model"],
  "A", "Import + Direct Lake is a web modeling feature.", source=COMPOSITE,
  why=["Web modeling only.", "Desktop and service.", "Desktop and service.", "Desktop."]),
Q('model', 's', "An Import model is maintained through the XMLA endpoint and is only 2 GB. Why enable the large storage format anyway?",
  ["Faster XMLA writes", "It reduces the model's size on disk", "It enables RLS for service principals", "It turns on incremental refresh"],
  "A", "The large format is recommended for XMLA writes, whatever the size.", source=LARGE,
  why=["Faster writes.", "Not a compression change.", "Not true.", "Separate feature."]),
Q('model', 's', "What is the largest .pbix you can publish from Power BI Desktop to a Premium workspace?",
  ["10 GB", "1 GB", "100 GB", "No limit"],
  "A", "Desktop upload is limited to 10 GB; large models grow further in the service.", source=LARGE,
  why=["Upload limit.", "Default model size.", "Not the upload limit.", "There is a limit."]),

# ---------------- D3 DAX (3)
Q('dax', 's', "A measure gives a wrong result. You want to see the value of one variable inside it. What is the simplest technique?",
  ["Return the variable", "Add a calculated column for it", "Use Performance Analyzer on it", "Delete the other variables"],
  "A", "Temporarily return the variable instead of the final expression.", source=DVAR,
  why=["Quick debugging.", "Different context.", "Shows time, not values.", "Breaks the measure."]),
Q('dax', 's', "A Currency conversion calculation item must apply only to the measures Sales and Cost. Which function helps limit it?",
  ["ISSELECTEDMEASURE([Sales], [Cost])", "SELECTEDVALUE([Sales], [Cost])", "HASONEVALUE([Sales], [Cost])", "NAMEOF([Sales], [Cost])"],
  "A", "ISSELECTEDMEASURE tests whether the measure in context is in a list.", source=INFO,
  why=["Tests the measure in context.", "Columns, not measures.", "Columns, not measures.", "Takes one object."]),
Q('dax', 's', "You edit the DAX of a field parameter to add a field. Which function is used for each field reference?",
  ["NAMEOF", "SELECTEDMEASURE", "TREATAS", "VALUES"],
  "A", "Each row of a field parameter uses NAMEOF for the column or measure.", source=FP,
  why=["Field reference.", "Calculation items.", "Virtual relationships.", "Distinct values."]),

# ---------------- D3 performance (2)
Q('perf', 's', "While recording in Performance Analyzer you want to measure one slow visual again without refreshing the page. What should you use?",
  ["Analyze this visual", "Copy query", "Pause visuals", "Run in DAX query view"],
  "A", "Analyze this visual refreshes and measures that visual only.", source=PA,
  why=["One visual.", "It copies the visual's DAX to the clipboard; nothing is measured.", "It stops visuals from sending queries while you edit.", "It runs only the visual's query; display and other times aren't measured."]),
Q('perf', 's', "A measure uses IF(HASONEVALUE(Customer[Country]), IF(VALUES(Customer[Country]) = \"Brazil\", [Sales])). What is the recommended simplification?",
  ["IF(SELECTEDVALUE(Customer[Country]) = \"Brazil\", [Sales])", "IF(VALUES(Customer[Country]) = \"Brazil\", [Sales])", "IFERROR(VALUES(Customer[Country]) = \"Brazil\", [Sales])", "IF(MAX(Customer[Country]) = \"Brazil\", [Sales], 0)"],
  "A", "SELECTEDVALUE replaces the HASONEVALUE + VALUES pattern.", source=DSEL,
  why=["Simpler and efficient.", "Errors with several values.", "Slow error handling.", "Changes the result."]),

# ---------------- D3 Direct Lake (3)
Q('dl', 's', "A semantic model reads Delta tables straight from OneLake, and automatic updates are on. This morning's load succeeded, but reports still show yesterday's data. Where in the Fabric portal should you look for the reason?",
  ["Refresh history, Direct Lake tab", "Refresh history, Scheduled tab", "Capacity Metrics app, Compute page", "Lakehouse, Maintenance runs"],
  "A", "The model uses Direct Lake, so it shows new data only after framing. Framing failures are on the Direct Lake tab of the refresh history.", source=DLO,
  why=["Lists framing failures.", "It lists scheduled and on-demand refreshes; framing has its own tab.", "It shows how much capacity each item used, not why framing failed.", "They show OPTIMIZE and VACUUM jobs on the tables, not the model's refreshes."]),
Q('dl', 's', "A Delta table in a Direct Lake model has a column with a complex struct type. What should you do?",
  ["Convert it to a supported type", "Mark it as a date table key", "Set the table to Dual mode", "Enable the large storage format"],
  "A", "Complex Delta types aren't supported; convert them, for example to strings.", source=DLO,
  why=["Required.", "Unrelated.", "Not available here.", "Unrelated."]),
Q('dl', 'yn', "For each statement about relationships in a Direct Lake model, select Yes if it is true.",
  ["The two columns must have matching data types.", "Duplicate values on the one side make queries fail.", "User-defined hierarchies are supported on Direct Lake tables."],
  "YYN", "Relationship columns must match types and the one side must be unique; user-defined hierarchies need Import tables.", source=DLO,
  why=["Types must match.", "Queries fail.", "Not supported on Direct Lake tables."]),
]
