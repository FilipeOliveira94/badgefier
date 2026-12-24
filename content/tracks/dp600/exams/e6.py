from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 6"
CASE_NAME = "Trey Research"
CASE = """
**Overview.** Trey Research runs market surveys for retail clients. It uses Fabric on an F64 capacity and Power BI for client reporting.

**Existing environment.**
- Survey responses land in lakehouse LH_Survey. Client master data is mirrored from Azure SQL Database into the mirrored database CRM.
- Survey Model is a semantic model over LH_Survey tables. Workspaces TR-Dev, TR-Test and TR-Prod exist; models are built in Power BI Desktop.
- Client staff sign in as Microsoft Entra B2B guest users and read reports through RLS.
- The measure Responses (Complete) is CALCULATE([Responses], FILTER(Responses, Responses[Status] = "Complete")) on a 900-million-row fact table.

**Requirements.**
- Survey Model must combine tables from LH_Survey and CRM in Direct Lake mode and must never switch to DirectQuery.
- Each guest must see only the rows of their own client company.
- Visuals that use Responses (Complete) must get faster.
- A trend chart must show a three-month moving average of completed responses.
- Researchers must be able to find every item tagged Survey in the OneLake catalog.
- Model changes must move from TR-Dev to TR-Test and TR-Prod, with each stage reading its own data.
"""

QS = [
# ---------------- Case study (6)
Q('dl', 's', "You need to meet the requirement for Survey Model's storage. Which option should you use?",
  ["Direct Lake on OneLake", "Direct Lake on SQL with Automatic", "DirectQuery to both SQL endpoints", "Import mode with hourly refresh"],
  "A", "Direct Lake on OneLake can span several items and has no DirectQuery fallback.", case=True, source=DLO,
  why=["Multi-item, no fallback.", "One source and can fall back.", "Not Direct Lake.", "Not Direct Lake."]),
Q('access', 's', "You need to meet the requirement for guest users with dynamic RLS. What should you store in the user mapping table?",
  ["The exact value USERPRINCIPALNAME() returns for each guest", "The guests' email addresses as typed in their invitations", "The guests' display names from Microsoft Entra ID", "The object ID of the guest group in Microsoft Entra ID"],
  "A", "For B2B guests, USERPRINCIPALNAME() may return an email or an #EXT# UPN; store exactly what it returns and test with a real guest.", case=True, source=RLS,
  why=["Matches what the filter compares.", "May differ from the UPN returned.", "Not returned by the function.", "A group ID doesn't match a user."]),
Q('perf', 's', "You need to meet the requirement for Responses (Complete). How should you rewrite the filter?",
  ["Responses[Status] = \"Complete\" as a Boolean filter", "FILTER(ALL(Responses), Responses[Status] = \"Complete\")", "A calculated column flag, then FILTER on that column", "SUMX over Responses with an IF on the Status column"],
  "A", "A Boolean column filter is far cheaper than iterating the 900-million-row table.", case=True, source=DFILT,
  why=["Column filter, no table scan.", "Still scans and ignores filters.", "Still iterates the table.", "Iterates every row."]),
Q('dax', 's', "You need to meet the requirement for the trend chart. Which WINDOW arguments define the three months for each row?",
  ["-2, REL, 0, REL", "1, ABS, 0, REL", "-1, REL, 1, REL", "0, REL, 2, REL"],
  "A", "Two rows back through the current row is a three-month trailing window.", case=True, source=WINDOW,
  why=["Current and two prior months.", "Running total from the start.", "Centered window, includes the future.", "Future months."]),
Q('get', 's', "You need to meet the requirement for researchers. What should they use in the OneLake catalog?",
  ["The tags selector", "The tag filter for workspaces", "The Govern tab", "The Endorsed items filter"],
  "A", "When tags are enabled, the tags selector shows items with the chosen tags.", case=True, source=EXPLORE,
  why=["Filters by tag.", "It finds workspaces that carry a tag, not the items in them.", "It shows the governance state of the items you own, with suggested actions.", "It lists promoted and certified items, whatever their tags."]),
Q('alm', 's', "You need to meet the requirement for moving model changes. What should you use?",
  ["A deployment pipeline with rules on the target stages", "Three .pbix files published to each workspace by hand", "A .pbit template imported in TR-Test and TR-Prod", "Workspace copies created with the Save as option"],
  "A", "Deployment pipelines promote content between stages; rules keep stage-specific data sources.", case=True, source=DPIPE,
  why=["Promotion with per-stage settings.", "Manual and error-prone.", "Templates aren't a release process.", "Not a release process."]),

# ---------------- D1 access (4)
Q('access', 's', "A data scientist outside the workspace must read all lakehouse tables and files with Spark notebooks. Which share option should you select?",
  ["Read all Apache Spark data", "Read all SQL endpoint data", "Build reports on the model", "Share with no extra options"],
  "A", "ReadAll gives OneLake and Spark access to the lakehouse data.", source=SHARE,
  why=["Spark and file access.", "T-SQL only.", "Report building only.", "No data access."]),
Q('access', 'm2', "Which two can stop a role from seeing a Salary column? Each correct answer is a complete solution.",
  ["Object-level security in the semantic model", "A column list GRANT in a warehouse", "Row-level security in the semantic model", "A sensitivity label on the semantic model", "Dynamic data masking on the warehouse column"],
  "AB", "OLS hides model columns; warehouse CLS limits the columns a role can select. Masking changes the values shown but leaves the column in place.", source=OLS,
  why=["Hides the column.", "Column-level security.", "Filters rows only.", "The label classifies the model and can protect exports; it doesn't hide a column.", "The role still sees the column, with masked values."]),
Q('access', 's', "In a warehouse, role Readers has SELECT on the sales schema. It must not read sales.Payroll. What should you run?",
  ["DENY SELECT ON sales.Payroll TO Readers", "REVOKE SELECT ON SCHEMA::sales FROM Readers", "GRANT SELECT ON sales.Payroll TO public", "ALTER TABLE sales.Payroll ADD MASKED"],
  "A", "A DENY on one object overrides the schema-level GRANT.", source=WCLS,
  why=["DENY wins over GRANT.", "Removes the whole schema.", "Opens it to everyone.", "Not valid, and masking isn't hiding."]),
Q('access', 's', "You design dynamic RLS for a sales model. Where should the role's DAX filter usually go?",
  ["On a dimension table, letting relationships filter facts", "On every fact table, repeating the same user test", "On a disconnected table with LOOKUPVALUE calls", "On the date table so each period is restricted"],
  "A", "Filter dimensions and let active relationships propagate to facts.", source=RLSG,
  why=["Recommended pattern.", "Duplicated and slower.", "Avoid LOOKUPVALUE when a relationship works.", "Dates aren't the security attribute."]),

# ---------------- D1 governance (2)
Q('gov', 's', "A semantic model imports tables from an Azure SQL Database whose columns carry Microsoft Purview sensitivity labels. What can happen to the model?",
  ["It may inherit the source's label", "It is blocked from refreshing the data", "Its columns are masked in every visual", "Its labels are copied into each column"],
  "A", "Models connected to labeled Azure SQL or Synapse data can inherit those labels.", source=PBILAB,
  why=["Inheritance from data sources.", "No such block.", "Labels don't mask.", "Labels apply to items, not columns."]),
Q('gov', 's', "A default label policy gives every new report the label General. Compliance wants each report to have the label that fits its content, but authors leave General on confidential reports. What should replace the policy?",
  ["Mandatory labeling", "A default label policy with Confidential", "A default sensitivity label for the domain", "A Purview DLP policy"],
  "A", "Mandatory labeling makes users choose a label before they can save. A default label, from a policy or a domain, applies one for them.", source=PBILAB,
  why=["Forces a choice.", "It labels every new report Confidential, also those that aren't.", "It also gives new items one label, whatever their content.", "It detects sensitive data and alerts or restricts access; it doesn't ask for a label."]),

# ---------------- D1 lifecycle (2)
Q('alm', 's', "A semantic model reaches a workspace through Git integration. Reports on it show no data. Why?",
  ["Git deploys metadata only; refresh it", "Git removes the model's relationships", "Git blocks refresh until it is labeled", "Git stores data only for Import tables"],
  "A", "Git integration and REST APIs deploy definitions; Desktop publish also uploads the cache.", source=PBIP,
  why=["Needs a refresh.", "Not true.", "Not true.", "Git never stores data."]),
Q('alm', 's', "How many stages can a Fabric deployment pipeline have?",
  ["From 2 to 10", "Exactly 3", "From 1 to 5", "Up to 20"],
  "A", "Pipelines support 2 to 10 stages.", source=DPIPE,
  why=["Supported range.", "Only the default.", "Wrong range.", "Wrong range."]),

# ---------------- D1 reuse (3)
Q('reuse', 's', "You want to give authors a .pbids file for the server and database you're connected to in an open report. Where do you create it?",
  ["Data source settings, Export PBIDS", "File, Export, Power BI template", "Model view, Manage relationships", "Publish, then download from service"],
  "A", "Export PBIDS is in Data source settings.", source=PBIDS,
  why=["Exports the connection.", "Creates a .pbit.", "Unrelated.", "Downloads a .pbix."]),
Q('reuse', 's', "A user has Build permission but no workspace role. What can she do through the XMLA endpoint?",
  ["Query the model, with RLS applied", "Deploy model changes with TMSL", "Refresh any partition of the model", "Read data without any RLS filters"],
  "A", "Build users are like database readers: they can query, and RLS is enforced.", source=XMLA,
  why=["Read access with RLS.", "Needs Contributor or higher.", "Needs write rights.", "RLS still applies."]),
Q('reuse', 's', "You deploy a model from Visual Studio through the XMLA endpoint. Deployment succeeds but processing fails. What should you do?",
  ["Set data source credentials in the service", "Set the XMLA endpoint to Read Write", "Run a full refresh from Management Studio", "Set Processing Option to Do Not Process"],
  "A", "Credentials can't be deployed through XMLA; set them in the model's settings, then refresh.", source=XMLA,
  why=["Credentials are missing.", "It already is, or the metadata couldn't have been deployed.", "The service still has no credentials for the source, so the refresh fails too.", "The deployment would end without an error, but the model would stay empty."]),

# ---------------- D2 get (6)
Q('get', 's', "A team has both T-SQL developers and Spark engineers. Data will be written mainly with T-SQL stored procedures. Which item should be the main store?",
  ["A warehouse", "A lakehouse", "An eventhouse", "A KQL queryset"],
  "A", "T-SQL writes need a warehouse; Spark users can still read its tables.", source=STORE,
  why=["T-SQL writes.", "Writes happen with Spark.", "Events.", "Not a store."]),
Q('get', 'yn', "A lakehouse has a shortcut to an ADLS Gen2 folder. For each statement, select Yes if it is true.",
  ["Deleting the shortcut deletes the files in ADLS.", "Deleting a file through the shortcut can delete it in ADLS.", "A Tables shortcut must be at the top level of Tables."],
  "NYY", "Deleting a shortcut leaves the target; deleting through it deletes the target file if you have write access; Tables shortcuts can't be in subfolders.", source=SHORTCUT,
  why=["Target is untouched.", "Write access deletes the real file.", "Top level only."]),
Q('get', 's', "An eventhouse table keeps 90 days of data and has OneLake availability on. How long does the OneLake copy keep the data?",
  ["90 days, as in the KQL tables", "Forever, until you delete it", "30 days, the default for Delta", "Until the next OPTIMIZE runs"],
  "A", "The KQL retention policy also applies to the OneLake copy.", source=EHOL,
  why=["Retention carries over.", "Not true.", "Not true.", "Not true."]),
Q('get', 's', "Engineers want to use the Delta tables exported by a semantic model's OneLake integration in their lakehouse. What should they create?",
  ["A OneLake shortcut to the model's tables", "A Copy job from the model to the lakehouse", "A Dataflow Gen2 reading the model with DAX", "A mirrored database of the semantic model"],
  "A", "Shortcuts give live access to the exported tables without copying.", source=SMOL,
  why=["No copy.", "Copies data.", "Copies data.", "Models aren't mirrored."]),
Q('get', 's', "Business users want to search for Fabric data without leaving Microsoft Teams or Excel. What makes this possible?",
  ["The catalog is embedded there", "The scanner API feeds both apps", "OneLake file explorer syncs to both", "Analyze in Excel opens the catalog"],
  "A", "The OneLake catalog is also embedded in Teams, Excel and Copilot Studio.", source=CATALOG,
  why=["Embedded catalog.", "Admins use it to export metadata to their own tools; it adds no search to apps.", "It shows OneLake files in Windows File Explorer, not in Teams or Excel.", "It starts from a model you've already found and opens a workbook on it."]),
Q('get', 's', "A lakehouse shortcut named 'daily sales' points to a Delta table, but it doesn't show up as a table. What is the most likely cause?",
  ["The space in the name", "The table is too large", "The target is in Tables", "The lakehouse is new"],
  "A", "Delta doesn't support spaces in table names, so the shortcut isn't recognized as a table.", source=SHORTCUT,
  why=["Spaces aren't allowed.", "Size isn't the issue.", "That's where it should be.", "Irrelevant."]),

# ---------------- D2 transform (9)
Q('xf', 's', "A T-SQL view stacks the North and South sales tables with UNION. Its total is lower than the totals of the two tables added up. What should the view use instead?",
  ["UNION ALL", "INTERSECT", "FULL OUTER JOIN", "APPEND"],
  "A", "UNION removes duplicate rows, so equal sales are counted once. UNION ALL keeps every row.", source=CVIEW,
  why=["Keeps every row.", "It returns only the rows that are in both tables.", "It puts the columns of both tables side by side and pairs rows that match.", "Power Query's name for stacking tables; T-SQL doesn't have it."]),
Q('xf', 's', "A merge on CustomerID finds no matches, although the IDs look the same in both queries. The CustomerID heading has an ABC icon in one query and a 123 icon in the other. What should you do?",
  ["Set both columns to the same type", "Turn on fuzzy matching in the merge", "Ignore the privacy levels of both", "Trim and clean both columns"],
  "A", "The icons show the data types: ABC is text and 123 is whole number. Join keys must have the same type to match.", source=TYPES,
  why=["Types must match.", "Fuzzy matching works on text columns only, and one of these is a number.", "Privacy levels can block combining sources with an error; they don't cause zero matches.", "It removes spaces and control characters; the types still differ."]),
Q('xf', 's', "In Power Query you need, per customer, the order count, the total amount and the latest order date in one step. What should you use?",
  ["Group by, Advanced option", "Column statistics, one per column", "Group by, Basic option", "Group by, All rows operation"],
  "A", "Advanced Group by adds several aggregations at once. Basic allows only one.", source=GROUPBY,
  why=["Multiple aggregations.", "It returns one value for the whole column, not one per customer.", "Basic takes one grouping column and one aggregation.", "It nests each customer's rows in a table; the three values need more steps."]),
Q('xf', 's', "You want a joined result as a separate query while leaving both source queries unchanged. Which command should you use?",
  ["Merge queries as new", "Merge queries", "Append queries", "Reference query"],
  "A", "Merge queries as new creates a new query from the join.", source=MERGE,
  why=["New query from the join.", "Changes the selected query.", "Stacks rows.", "Copies one query."]),
Q('xf', 's', "A dimension must keep history for customers who change segments (Type 2 SCD). Where should this logic be built?",
  ["In the warehouse load", "In Power Query during model refresh", "In a DAX calculated table at refresh", "In a calculation group on the model"],
  "A", "Power Query can't track versions; Type 2 logic belongs in the warehouse ETL.", source=STAR,
  why=["Warehouse handles versioning.", "Can't keep history.", "Recomputed each refresh.", "Not data logic."]),
Q('xf', 's', "A Store dimension from a spreadsheet has no unique key. Relationships need one. What can you add in Power Query?",
  ["An index column", "A column from examples", "A dense rank column", "A merged column"],
  "A", "An index column provides a surrogate key.", source=STAR,
  why=["Unique surrogate key.", "It derives values from other columns, which don't identify a store.", "Stores with equal values get the same rank, so it can repeat.", "Not guaranteed unique."]),
Q('xf', 'm2', "You merge Sales, as the first query, with Product, which has one row per ProductID. You choose the Inner join kind, and the total of Sales[Amount] is lower after the merge. Which two join kinds avoid this? Each correct answer is a complete solution.",
  ["Left outer", "Full outer", "Left semi", "Right outer", "Left anti"],
  "AB", "Inner drops the Sales rows without a matching product. Left outer and full outer keep all left rows.", source=MERGE,
  why=["Keeps all left rows.", "Keeps all rows.", "It returns only the Sales rows that have a match.", "It keeps every Product row and drops Sales rows without a match.", "Unmatched left only."]),
Q('xf', 's', "A Dataflow Gen2 loads five years of history, but reports need only the last 13 months. What should you do?",
  ["Filter rows on the order date early", "Set the destination to Append", "Use a relative date filter in the report", "Turn on staging for the query"],
  "A", "Filter early so fewer rows move and load.", source=REDUCE,
  why=["Fewer rows loaded.", "It adds rows on each refresh; it doesn't leave old ones out.", "The report shows less, but all five years are still loaded.", "It stores all five years in the staging lakehouse first."]),
Q('xf', 's', "A Region column in Power Query has a value only in the first row of each block, and the cells below look empty. You use Fill down, but nothing changes. What should you do first?",
  ["Replace '' with null", "Remove empty in the filter", "Trim the column", "Replace errors with null"],
  "A", "Fill down only fills nulls, and these cells hold empty strings. Replace values can swap them for null.", source=REPLACE,
  why=["Empty → null.", "It drops the rows that need a region.", "It removes spaces around the text; an empty string stays an empty string.", "An empty string isn't an error, so nothing changes."]),

# ---------------- D2 query (7)
Q('query', 's', "You need the top 3 products by sales in each category in a warehouse. Which approach is correct?",
  ["ROW_NUMBER per Category, then filter <= 3 outside", "TOP 3 WITH TIES, with GROUP BY Category, Product", "NTILE(3) per Category, then filter = 1 outside", "ROW_NUMBER per Category, with <= 3 in the same WHERE"],
  "A", "Number rows within each category, then filter in an outer query. NTILE makes groups of equal size, not a fixed number of rows.", source=ROWNUM,
  why=["Top N per group.", "It returns the best three of all categories together, plus ties.", "It returns the best third of each category, however many products that is.", "T-SQL doesn't allow window functions in WHERE."]),
Q('query', 's', "In KQL, Orders | join Customers on CustomerId returns fewer rows than Orders has. Customers has one row per customer, some customers have several orders, and guest orders have no customer. The result must have a row for each order. Which join should you use?",
  ["join kind=leftouter", "join kind=inner", "join kind=leftsemi", "join kind=rightouter"],
  "A", "A join without a kind is innerunique: it keeps one order per customer and drops guest orders. leftouter keeps all left rows.", source=KJOIN,
  why=["All orders kept.", "It brings back all orders of known customers, but still drops the guest orders.", "It returns every order of a known customer, but still drops the guest orders.", "It keeps every customer and drops orders without one."]),
Q('query', 's', "You want a KQL query result drawn as a line chart over time in the query editor. What should you add at the end?",
  ["render timechart", "project chart", "summarize line", "extend timechart"],
  "A", "render displays results as a chart.", source=K + "render-operator",
  why=["Draws a time chart.", "Not a chart.", "Not a chart.", "Not a chart."]),
Q('query', 's', "In a DAX query you need sales by year and by product category. Which expression should follow EVALUATE?",
  ["SUMMARIZECOLUMNS('Date'[Year], 'Product'[Category], \"S\", [Sales])", "SUMMARIZECOLUMNS([Sales], 'Date'[Year], 'Product'[Category])", "GROUPBY([Sales]) BY 'Date'[Year], 'Product'[Category]", "TOPN('Date'[Year], 'Product'[Category], [Sales])"],
  "A", "Group columns come first, then name/expression pairs.", source=SUMCOLS,
  why=["Valid grouping.", "Wrong argument order.", "Not DAX syntax.", "Wrong function."]),
Q('query', 's', "You want to see a single measure's value in DAX query view. Which query works?",
  ["EVALUATE {[Total Sales]}", "EVALUATE [Total Sales]", "SELECT [Total Sales]", "RETURN [Total Sales]"],
  "A", "A table constructor turns the scalar into a one-row table.", source=DQ,
  why=["Valid table.", "EVALUATE needs a table.", "SQL syntax.", "Not a query."]),
Q('query', 's', "In a warehouse query you need data from table Orders in lakehouse LH_Sales in the same workspace. How do you reference it?",
  ["LH_Sales.dbo.Orders", "LH_Sales::Orders", "[LH_Sales/Orders]", "OPENQUERY(LH_Sales)"],
  "A", "Three-part names reach other items in the workspace.", source=STORE,
  why=["Three-part name.", "Not T-SQL.", "Not T-SQL.", "Not supported."]),
Q('query', 's', "In KQL you need the list of different countries in the Plays table. Which operator is simplest?",
  ["distinct Country", "project Country", "take Country", "extend Country"],
  "A", "distinct returns unique values.", source=KSUM,
  why=["Unique values.", "Every row.", "Invalid.", "Adds a column."]),

# ---------------- D3 model (4)
Q('model', 's', "Reports on a 5 TB Azure SQL table must show data that is minutes old, and importing it isn't practical. Which storage mode should the table use?",
  ["DirectQuery", "Import", "Dual", "Hybrid"],
  "A", "DirectQuery reads the source at query time without importing.", source=STORAGE,
  why=["Live, no import.", "Too large, not fresh.", "Imports data too.", "Not a table storage mode."]),
Q('model', 's', "Two tables relate one-to-one on CustomerID and are always used together. What does the guidance suggest?",
  ["Merge them into a single table", "Set the relationship to both directions", "Change it to a many-to-many relationship", "Hide one table and use LOOKUPVALUE"],
  "A", "One-to-one relationships store redundant data; combining the tables is usually better.", source=REL,
  why=["One table is simpler.", "One-to-one is already both.", "Wrong cardinality.", "Slower and complex."]),
Q('model', 's', "Desktop warns when you create a composite model mixing a SQL source and an Excel file. What is the warning about?",
  ["Values from one source can be sent to another", "The Excel file will be converted to DirectQuery", "Relationships between them can't be created", "The model can't be published to the service"],
  "A", "Queries to one source can include values from another, which affects data security.", source=COMPOSITE,
  why=["Cross-source data in queries.", "Not true.", "They can be related.", "It can be published."]),
Q('model', 's', "A model has an Import aggregation table and a DirectQuery aggregation over the same detail table. Which should be considered first?",
  ["The higher-precedence table", "The one created most recently", "The DirectQuery one, always", "The one with fewer columns"],
  "A", "Higher precedence aggregations are considered first.", source=AGG,
  why=["Precedence decides.", "Not used.", "Not true.", "Not used."]),

# ---------------- D3 DAX (3)
Q('dax', 's', "A Unit Price measure should show a value only when exactly one product is in context, otherwise BLANK. Which function should guard it?",
  ["HASONEVALUE", "ISBLANK", "ISEMPTY", "ISFILTERED"],
  "A", "HASONEVALUE checks for a single value in context.", source=INFO,
  why=["One value only.", "Tests a value.", "Tests a table.", "Filtered isn't one value."]),
Q('dax', 's', "A Customer calculated column must hold each customer's total sales. SUM(Sales[Amount]) returns the grand total on every row. What fixes it?",
  ["Wrap it in CALCULATE", "Wrap it in VALUES", "Use DISTINCT instead", "Use SUMX over Customer"],
  "A", "CALCULATE triggers context transition, turning the row into a filter.", source=CALC,
  why=["Context transition.", "Not a fix.", "Not a fix.", "Still no context transition."]),
Q('dax', 's', "A user clears every selection in a field parameter slicer. What does the visual show?",
  ["All fields in the parameter", "No fields and an empty visual", "Only the first field listed", "The fields from last session"],
  "A", "Selecting nothing is the same as selecting all fields.", source=FP,
  why=["Same as all.", "Not possible.", "Not the behavior.", "Not the behavior."]),

# ---------------- D3 performance (2)
Q('perf', 's', "An incremental refresh policy archives 5 years and refreshes 10 days. What happens to rows from 3 months ago on each refresh?",
  ["They stay as loaded", "They are reloaded", "They are deleted", "They go to DirectQuery"],
  "A", "Only the incremental window is reloaded; archived partitions are kept.", source=IR,
  why=["Archive isn't refreshed.", "Only the last 10 days are.", "Within the 5-year window.", "Only with real-time option, and only new rows."]),
Q('perf', 's', "A DirectQuery report page has 40 visuals. The source is almost idle and answers each query in under a second, but the last visuals appear only after ten seconds. Which setting can help?",
  ["Max connections per source", "Automatic page refresh", "A longer query timeout", "Max intermediate row set count"],
  "A", "DirectQuery sends only a limited number of queries to a source at the same time, and the rest wait. Raising the maximum lets more of them run in parallel.", source=DQG,
  why=["More parallel queries.", "It sends the page's queries again at an interval, so the load grows.", "No query here is close to a timeout; they wait for a free connection.", "It limits the rows a DirectQuery query may return, not how many run together."]),

# ---------------- D3 Direct Lake (2)
Q('dl', 'yn', "A Direct Lake on SQL model with fallback enabled has a table that exceeds the capacity's guardrails. For each statement, select Yes if it is true.",
  ["Refresh succeeds with a warning.", "Queries on the table use DirectQuery.", "Queries on the table fail with an error."],
  "YYN", "With fallback enabled, refresh succeeds with a warning and queries run in DirectQuery, more slowly.", source=DLO,
  why=["Warning, not failure.", "Fallback applies.", "Fallback prevents errors."]),
Q('dl', 's', "A Direct Lake on OneLake model needs data that is currently defined as a non-materialized SQL view. What should you use instead?",
  ["A materialized view", "The same SQL view as it is", "A DAX calculated table", "A DirectQuery fallback"],
  "A", "Non-materialized views aren't supported in OneLake mode; materialized views are.", source=DLO,
  why=["Supported in OneLake mode.", "Not supported.", "Can't reference Direct Lake tables freely.", "OneLake mode has no fallback."]),
]
