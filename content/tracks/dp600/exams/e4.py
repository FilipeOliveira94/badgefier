from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 4"
CASE_NAME = "Lamna Healthcare"
CASE = """
**Overview.** Lamna Healthcare runs 14 clinics. Its analytics team uses Fabric on an F64 capacity. Workspaces LM-Dev, LM-Test and LM-Prod are linked by a deployment pipeline, and all three belong to the Clinical domain.

**Existing environment.**
- A Gold lakehouse, LH_Clinical, holds visits, diagnoses and billing tables.
- Clinic Model is a Direct Lake on OneLake semantic model on LH_Clinical. Its source lakehouse is set through M parameters.
- Bedside devices stream vital signs into an eventhouse table Vitals(DeviceId, Metric, Value, Ts).
- Clinic managers keep monthly visit targets in an Excel file.

**Requirements.**
- Billing staff use Clinic Model but must not see or discover the Diagnosis table.
- Billing analysts who aren't workspace members must query LH_Clinical with T-SQL only.
- New items in every Clinical workspace must get the Confidential label by default.
- Clinic Model must add the Excel targets as an Import table while keeping the lakehouse tables in Direct Lake.
- After deployment, Clinic Model in LM-Test must read the LM-Test lakehouse.
- Nurses must see the hourly average of each metric per device for the last 12 hours.
"""

QS = [
# ---------------- Case study (6)
Q('access', 's', "You need to meet the requirement for billing staff. What should you configure in Clinic Model?",
  ["Table-level object-level security", "A row-level security filter of FALSE()", "A hidden Diagnosis table in Model view", "A perspective without the Diagnosis table"],
  "A", "OLS with metadata permission none hides the whole table from the role.", case=True, source=OLS,
  why=["Hides the table and its metadata.", "Rows are hidden, the table stays visible.", "Hidden tables are still queryable.", "Perspectives aren't security."]),
Q('access', 's', "You need to meet the requirement for billing analysts. How should you share LH_Clinical?",
  ["Share it with Read all SQL endpoint data", "Share it with Read all Apache Spark data", "Add the analysts as workspace Viewers", "Share it with no extra permissions"],
  "A", "ReadData gives T-SQL access through the SQL analytics endpoint without file access.", case=True, source=SHARE,
  why=["SQL-only data access.", "Grants file access.", "Gives workspace-wide access.", "Read alone gives no data."]),
Q('gov', 's', "You need to meet the requirement for default labels. What should you configure?",
  ["A default label for the Clinical domain", "A default label policy for the clinic staff", "A mandatory label policy in Microsoft Purview", "Downstream inheritance from LH_Clinical"],
  "A", "A domain-level default label applies to new items in every workspace of the domain. Default and mandatory label policies target users, and inheritance follows the data source.", case=True, source=DOMAINS,
  why=["Domain default label.", "It follows the users it's published to, into any workspace, not the workspaces.", "It makes users choose a label; it doesn't apply Confidential for them.", "Only items built on the lakehouse inherit its label; other new items stay unlabeled."]),
Q('dl', 's', "You need to meet the requirement for the Excel targets. Where should you add the Import table?",
  ["In web modeling for the Direct Lake on OneLake model", "In Power BI Desktop with a live connection to the model", "In the SQL analytics endpoint as a new view of targets", "In a second Direct Lake on SQL model that you merge"],
  "A", "Direct Lake on OneLake models can mix in Import tables through web modeling.", case=True, source=COMPOSITE,
  why=["Import + Direct Lake via web modeling.", "Live connections can't add tables.", "Views aren't supported in OneLake mode.", "Models can't be merged."]),
Q('alm', 's', "You need to meet the requirement for LM-Test. What should you configure in the pipeline?",
  ["A parameter rule for the model in the Test stage", "A data source rule for the model in the Test stage", "A default lakehouse rule for the model in Test", "Autobinding of the model to the Dev lakehouse"],
  "A", "Data source rules aren't supported for Direct Lake on OneLake; use M parameters and parameter rules.", case=True, source=DLO,
  why=["Recommended for Direct Lake on OneLake.", "Not supported for this model type.", "That rule type is for notebooks.", "Would point at the wrong stage."]),
Q('query', 's', "You need to meet the requirement for nurses. Which KQL query should you use?",
  ["Vitals | where Ts > ago(12h) | summarize avg(Value) by DeviceId, Metric, bin(Ts, 1h)", "Vitals | where Ts < ago(12h) | summarize avg(Value) by DeviceId, Metric, bin(Ts, 1h)", "Vitals | where Ts > ago(12h) | summarize avg(Value) by DeviceId, Metric | extend bin(Ts, 1h)", "Vitals | where Ts > ago(12h) | summarize avg(Value) on Ts step 1h by DeviceId, Metric"],
  "A", "Filter 12 hours, then average per device, metric and hourly bin.", case=True, source=KBIN,
  why=["Hourly average per device and metric.", "It keeps the readings older than 12 hours, not the recent ones.", "Ts no longer exists after summarize, so extend fails.", "on ... step belongs to make-series; summarize needs bin()."]),

# ---------------- D1 access (3)
Q('access', 'yn', "For each statement about workspace roles, select Yes if it is true.",
  ["A Viewer can query a warehouse with T-SQL.", "A Viewer can read lakehouse files with Spark.", "A Member can add users as Contributors."],
  "YNY", "Viewers read through SQL only; Members can add Members, Contributors and Viewers.", source=ROLES,
  why=["SQL read is allowed.", "No Spark or OneLake access.", "Members manage lower roles."]),
Q('access', 's', "In a warehouse, an inline function checks Region against the user's mapping. What makes it restrict rows in dbo.Sales?",
  ["A FILTER predicate security policy", "EXECUTE on the function", "A BLOCK predicate security policy", "SCHEMABINDING on the function"],
  "A", "CREATE SECURITY POLICY ... ADD FILTER PREDICATE applies the function to every read of the table. BLOCK predicates act on writes.", source=WRLS,
  why=["Binds the predicate to the table.", "It lets users call the function; queries on dbo.Sales still return every row.", "BLOCK predicates stop writes that break the rule; reads still return every row.", "It ties the function to the objects it uses; dbo.Sales still doesn't call it."]),
Q('access', 's', "A partner must be able to share a report you gave him with his own team. Which permission does he need on the report?",
  ["Reshare", "Build", "Write", "ReadAll"],
  "A", "Reshare allows the recipient to share the item onward.", source=SHARE,
  why=["Allows onward sharing.", "Builds content on models.", "Edits the item.", "Lakehouse file access."]),

# ---------------- D1 governance (1)
Q('gov', 's', "A report author wants to signal that her semantic model is ready for others to reuse. No admin approval is set up. What can she do?",
  ["Mark it as Promoted", "Mark it as Certified", "Mark it as Master data", "Apply a sensitivity label"],
  "A", "Promotion needs only write permission; Certified and Master data need admin-authorized users.", source=ENDORSE,
  why=["Any writer can promote.", "Needs authorized reviewers.", "Needs authorized users.", "Labels classify, not endorse."]),

# ---------------- D1 lifecycle (2)
Q('alm', 'yn', "A workspace is connected to a GitHub repository. For each statement, select Yes if it is true.",
  ["Semantic model definitions are committed as text.", "Sensitivity labels of items are committed.", "Lakehouse table data is committed."],
  "YNN", "Git stores item definitions, never data, permissions or labels.", source=GIT,
  why=["Definitions are stored.", "Labels aren't in Git.", "Data isn't in Git."]),
Q('alm', 's', "You can't assign LM-Prod to the Production stage of a deployment pipeline. What permission are you most likely missing?",
  ["Admin role on LM-Prod", "Build on the models", "Viewer role on LM-Prod", "Fabric admin role"],
  "A", "Assigning a workspace to a stage requires the workspace Admin role.", source=DPIPE,
  why=["Required to assign.", "Not related.", "Too low.", "Not required."]),

# ---------------- D1 reuse (3)
Q('reuse', 's', "Tabular Editor can read a model through the XMLA endpoint but fails to save changes. What should a capacity admin change?",
  ["Set XMLA Endpoint to Read Write", "Enable large storage format for the whole capacity", "Grant the user Build permission on the model", "Turn on OneLake integration for the semantic model"],
  "A", "XMLA is read-only by default; writes need Read Write on the capacity.", source=XMLA,
  why=["Enables write operations.", "Doesn't enable writes.", "Build gives read, not write.", "Unrelated."]),
Q('reuse', 's', "You create a .pbids file for a SQL Server source and want every author to use DirectQuery without being asked. What should the file set?",
  ["\"mode\": \"DirectQuery\"", "\"options\": {\"live\": true}", "\"protocol\": \"directquery\"", "\"version\": \"DirectQuery\""],
  "A", "The optional mode property sets DirectQuery or Import; when missing, users are prompted.", source=PBIDS,
  why=["Sets the connection mode.", "Not a valid option.", "Protocol is the source type.", "Version is the file format."]),
Q('reuse', 's', "Ten departments build their own reports but must use the same KPIs and definitions. What should you provide?",
  ["A certified shared semantic model", "A certified shared dataflow", "A scorecard with the KPI goals", "A template app per department"],
  "A", "A shared, endorsed semantic model gives one set of measures to many reports. A dataflow shares tables without measures.", source=BUILD,
  why=["One governed model.", "It shares prepared tables; each department would still write its own measures.", "It tracks goals against targets; reports can't be built on its definitions.", "Each install creates its own copy of the model, and the copies drift apart."]),

# ---------------- D2 get (7)
Q('get', 's', "A finance user wants to browse only the items of the Finance business area in the OneLake catalog. What should she use?",
  ["The domain selector", "The workspace filter", "The My items filter", "The Secure tab"],
  "A", "The domain selector scopes Explore to a domain's workspaces and items.", source=EXPLORE,
  why=["Scopes to the domain.", "One workspace at a time.", "Only her own items.", "Shows roles, not items."]),
Q('get', 's', "A new web app needs a relational store with many small inserts and updates, enforced foreign keys and full ACID transactions. Which Fabric item fits?",
  ["SQL database", "Warehouse", "Mirrored Azure SQL Database", "Cosmos DB database"],
  "A", "SQL database in Fabric is the OLTP option. A warehouse accepts foreign keys only as NOT ENFORCED.", source=STORE,
  why=["OLTP store.", "Analytics store.", "A read-only replica of a database that lives in Azure; the app can't write to it.", "It takes many small writes, but stores JSON documents without foreign keys."]),
Q('get', 's', "Partner data sits in Amazon S3 as Parquet. You must read it from Spark in Fabric without copying it. What should you create?",
  ["An S3 shortcut", "A cloud connection to the bucket", "A mirrored Unity Catalog", "An external data share"],
  "A", "Shortcuts point to S3 without copying data.", source=SHORTCUT,
  why=["No copy.", "It only stores the credentials; a shortcut still has to use it.", "It needs tables registered in Azure Databricks; loose files in S3 aren't.", "It shares OneLake data with another Fabric tenant; it doesn't reach into S3."]),
Q('get', 's', "Plant telemetry flows through Azure IoT Hub. An analyst wants to connect it to Fabric from a central catalog of streaming sources. Where should she go?",
  ["Real-Time hub", "OneLake catalog", "Lineage view", "Admin portal"],
  "A", "Real-Time hub lists Microsoft sources such as IoT Hub and connects them.", source=RTH,
  why=["Streaming sources live there.", "Fabric items, not sources.", "Dependencies only.", "Settings only."]),
Q('get', 's', "Data scientists will work in notebooks on the Delta tables that OneLake integration writes for an Import model. Which part of the model will they have to rebuild themselves?",
  ["A measure", "A date table loaded from Excel", "A hidden dimension table", "A table with a calculated column"],
  "A", "Measures, DirectQuery tables, hybrid tables and calculation groups aren't exported.", source=SMOL,
  why=["Measures aren't data tables.", "The source doesn't matter; any Import table is exported.", "Hiding only affects the report view; it's still an Import table and is exported.", "It's an Import table, and those are exported."]),
Q('get', 's', "A nightly pipeline reads Azure SQL Database through a shared connection. It has failed since the engineer who created the connection had to reset their password. Which authentication should the connection use?",
  ["Service principal", "OAuth2 as the pipeline owner", "Basic through a data gateway", "Single sign-on of the viewer"],
  "A", "Service principal authentication isn't tied to a person's sign-in.", source=CONN,
  why=["Non-personal identity.", "The token belongs to a person; a password change can make it invalid.", "The gateway stores the credentials, but they are still a user's password.", "It passes on the identity of the person who opens a report; at night there is none."]),
Q('get', 's', "A security lead wants one view of workspace roles and OneLake security roles across items to review who can read data. Which OneLake catalog tab should she use?",
  ["Secure", "Explore", "Govern", "Create"],
  "A", "The Secure tab shows workspace and OneLake security roles and lets admins audit access.", source=CATALOG,
  why=["Roles and access review.", "Finding items.", "Governance insights.", "Not a catalog tab."]),

# ---------------- D2 transform (9)
Q('xf', 's', "A view must add a SizeBand column that is 'Small' when Quantity < 10, otherwise 'Large'. Which expression should you use?",
  ["CASE WHEN Quantity < 10 THEN 'Small' ELSE 'Large' END", "IIF(Quantity, 'Small', 'Large') OVER (ORDER BY Quantity)", "COALESCE(Quantity < 10, 'Small', 'Large')", "CHOOSE(Quantity < 10, 'Small', 'Large')"],
  "A", "CASE returns a value per condition.", source=CVIEW,
  why=["Standard conditional logic.", "Invalid use of IIF and OVER.", "COALESCE handles nulls, not conditions.", "CHOOSE needs an index, not a test."]),
Q('xf', 's', "A Dataflow Gen2 must join customer names from two systems where spellings differ slightly ('Contoso Ltd' vs 'Contoso Ltd.'). What should you enable in the merge?",
  ["Fuzzy matching", "Left anti join", "Query folding", "Fill down"],
  "A", "Fuzzy matching finds approximate matches on text columns.", source=MERGE,
  why=["Approximate text matching.", "Returns non-matches.", "Pushes work to the source.", "Fills nulls."]),
Q('xf', 's', "In a Dataflow Gen2 you changed a column to Whole number, and the cells with 'n/a' now show Error. Every row must stay, with null in those cells. Which step should you add next?",
  ["Replace errors", "Replace values", "Remove errors", "Detect data type"],
  "A", "Replace errors swaps error cells for a value such as null. Replace values could only have helped before the type change, while the cells still held 'n/a'.", source=REPLACE,
  why=["Errors to null.", "It looks for a value in the cell; an error cell holds none, so nothing matches.", "It deletes the rows with errors, and every row must stay.", "It picks a type from the values; it doesn't turn an error into null."]),
Q('xf', 's', "A CSV from a French system has dates like 31/12/2026. Changing the type to Date gives errors. What should you do?",
  ["Change type using a locale", "Set the file origin to Western European", "Use Detect data type on the column", "Change to Date/Time first, then to Date"],
  "A", "Using locale tells Power Query how to parse culture-specific dates.", source=TYPES,
  why=["Parses with the right culture.", "File origin is the character encoding; it doesn't change how dates are read.", "Detection uses the current locale too, so 31/12 still isn't a valid date.", "Both changes read the text with the same regional setting, so the error stays."]),
Q('xf', 's', "Rows hold Metric and Value columns (Revenue, Cost, Units). Reports need one column per metric. Which Power Query transformation should you apply?",
  ["Pivot column", "Unpivot columns", "Transpose the table", "Group by Metric"],
  "A", "Pivot turns distinct Metric values into columns filled with Value. Unpivot does the reverse.", source=UNPIVOT,
  why=["Rows to columns.", "Columns to rows.", "It makes a column from every source row, so each metric repeats many times.", "It gives one row per metric, not one column."]),
Q('xf', 's', "A Sales fact has eight low-cardinality flags (IsPromo, IsOnline, PaymentType...). The field list is cluttered. What should you build?",
  ["A junk dimension", "A role-playing dimension", "A field parameter", "A degenerate dimension"],
  "A", "A junk dimension consolidates small flags into one table. A degenerate dimension stays in the fact, so the list would remain cluttered.", source=STAR,
  why=["Groups small attributes.", "One dimension used in several roles, such as order date and ship date.", "It lets readers switch the column in a visual; the eight columns stay in the fact.", "Single attribute kept in the fact."]),
Q('xf', 's', "A Quantity column in a warehouse is NULL when nothing was shipped. A T-SQL view must return 0 in that case. Which expression should you use?",
  ["ISNULL(Quantity, 0)", "NULLIF(Quantity, 0)", "COALESCE(0, Quantity)", "IFNULL(Quantity, 0)"],
  "A", "ISNULL replaces NULL with the given value. NULLIF does the reverse, and COALESCE needs the column first.", source=COALESCE,
  why=["NULL to 0.", "Turns 0 into NULL.", "It returns the first non-null value, which is always 0.", "Other SQL dialects have it; T-SQL calls the function ISNULL."]),
Q('xf', 'm2', "You design a sales star schema in a warehouse for Power BI. Which two practices should you follow? Each correct answer is a complete solution.",
  ["Give each dimension a unique key used by the fact table", "Keep numeric measures in the fact table at a declared grain", "Relate facts on the business key, also with type 2 history", "Set every fact relationship to filter in both directions", "Rely on PRIMARY KEY constraints to reject duplicate keys"],
  "AB", "Dimensions need unique keys; facts hold measures at a known grain.", source=STAR,
  why=["The one side must be unique.", "Clear grain for measures.", "Type 2 keeps several rows per business key, so it isn't unique.", "It slows queries and can create ambiguous filter paths.", "A warehouse only has NOT ENFORCED keys, so duplicates get in."]),
Q('xf', 's', "A reusable query must return orders above a minimum amount that callers pass in, and callers join the result to other tables. Which object should you create?",
  ["An inline table-valued function", "A scalar function with a parameter", "A stored procedure with a parameter", "A shared query in the SQL editor"],
  "A", "Inline TVFs take parameters and can be joined like a table.", source=CFUNC,
  why=["Parameterized and joinable.", "It returns a single value, not a set of orders.", "It takes the amount, but its result can't be joined in a FROM clause.", "Colleagues can open and run it, but other queries can't refer to it."]),

# ---------------- D2 query (6)
Q('query', 's', "In a T-SQL query you rank products by sales. Ties share a rank and the next rank isn't skipped (1, 1, 2). Which function should you use?",
  ["DENSE_RANK()", "RANK()", "RANKX()", "PERCENT_RANK()"],
  "A", "DENSE_RANK gives ties the same rank without gaps.", source=OVER,
  why=["Ties share, no gaps.", "Ties share, gaps follow.", "A DAX function; its Dense option gives this result, but only in a semantic model.", "It returns a relative rank between 0 and 1."]),
Q('query', 's', "In KQL you need, per device, how many readings had Value above 100. Which aggregation should you use in summarize?",
  ["countif(Value > 100)", "count(Value > 100)", "dcount(Value > 100)", "sum(Value) > 100"],
  "A", "countif counts rows where the predicate is true.", source=KSUM,
  why=["Conditional count.", "count takes no predicate.", "Counts distinct values.", "A comparison, not a count."]),
Q('query', 's', "In KQL you need the latest reading per device, with all its columns. Which query is correct?",
  ["Vitals | summarize arg_max(Ts, *) by DeviceId", "Vitals | summarize max(Ts) by DeviceId | project DeviceId", "Vitals | top 1 by Ts | by DeviceId", "Vitals | distinct DeviceId, max(Ts)"],
  "A", "arg_max returns the row with the maximum Ts per group, with all columns.", source=KARG,
  why=["Whole latest row per device.", "Only the timestamp.", "Invalid syntax.", "Invalid syntax."]),
Q('query', 's', "A DAX query returns sales per country. You need the rows sorted by sales, highest first. What should you add?",
  ["ORDER BY [Sales] DESC", "SORTBY [Sales] DESC", "TOPN([Sales], DESC)", "RANKX([Sales]) ASC"],
  "A", "ORDER BY after EVALUATE sorts the result.", source=DQ,
  why=["Sorts query results.", "Not DAX syntax.", "Wrong arguments.", "Not a sort clause."]),
Q('query', 's', "A long warehouse query computes a monthly total and then filters on it. You want the steps readable without creating objects. What should you use?",
  ["A CTE defined with WITH", "A VAR for each step, then RETURN", "A DECLARE variable per step", "A let statement for each step"],
  "A", "CTEs name intermediate results inside one query.", source=TSQL,
  why=["Readable, no objects.", "VAR and RETURN are DAX; T-SQL doesn't have them.", "A T-SQL variable holds one value, not the rows of a step.", "let names a step in KQL; T-SQL doesn't have it."]),
Q('query', 's', "A DAX query must return sales by year for the West region only, using SUMMARIZECOLUMNS. Where should the West filter go?",
  ["A filter argument, e.g. TREATAS({\"West\"}, Geo[Region])", "A START AT clause after ORDER BY, e.g. START AT \"West\"", "A Boolean argument, e.g. Geo[Region] = \"West\"", "An outer FILTER on the result, testing Geo[Region]"],
  "A", "SUMMARIZECOLUMNS accepts filter table arguments, and TREATAS builds one. A Boolean condition only works in functions such as CALCULATE.", source=SUMCOLS,
  why=["Filter argument applies.", "START AT sets where the sorted result begins; it doesn't filter the sales.", "CALCULATE accepts this form; SUMMARIZECOLUMNS needs a table as its filter.", "The result holds only year and sales, so there's no region left to test."]),

# ---------------- D3 model (4)
Q('model', 's', "A bridge table links Customer and Account. Filters on Customer don't reach Transactions. What should you change?",
  ["Make the bridge-to-Account link bi-directional", "Make the Account-to-Transactions link bi-directional", "Make the bridge-to-Customer link bi-directional", "Merge both bridge keys into one combined column"],
  "A", "One bi-directional relationship on the bridge lets the filter flow through to Account and facts.", source=M2M,
  why=["One bi-directional link is enough.", "Transactions would filter Account; Customer's filter still stops at the bridge.", "Customer already filters the bridge; the filter still stops before Account.", "The combined key matches no column in Customer or in Account."]),
Q('model', 's', "In Desktop you changed a DirectQuery table to Import by mistake. What can you do?",
  ["Re-add the table in DirectQuery mode", "Switch it back to DirectQuery directly", "Set it to Dual, then back to DirectQuery", "Change it in the table's query settings"],
  "A", "DirectQuery → Import/Dual is one-way in Desktop; you must re-add the table.", source=STORAGE,
  why=["The only way back.", "Not allowed.", "Not allowed.", "No such option."]),
Q('model', 's', "A composite model has Import tables and DirectQuery tables from another database. A relationship between them behaves as limited. Why?",
  ["They're in different source groups", "The Import table isn't in Dual mode", "Assume referential integrity is off", "The relationship filters in one direction"],
  "A", "Relationships across source groups are limited.", source=COMPOSITE,
  why=["Cross source group.", "Dual only helps when both tables come from the same source; here they don't.", "It changes the join type in DirectQuery queries, not the kind of relationship.", "The filter direction doesn't decide whether a relationship is regular or limited."]),
Q('model', 's', "A large Import model is evicted from memory when idle, and the first query after that is slow. Which feature of the large storage format helps?",
  ["On-demand load", "Automatic aggregations", "Query caching per user", "Hybrid table partitions"],
  "A", "On-demand load pages in only needed data after eviction.", source=LARGE,
  why=["Faster availability after eviction.", "Different feature.", "Different feature.", "Different feature."]),

# ---------------- D3 DAX (4)
Q('dax', 's', "Sales has Quantity and UnitPrice but no amount column. Which measure returns total revenue?",
  ["SUMX(Sales, Sales[Quantity] * Sales[UnitPrice])", "SUM(Sales[Quantity]) * SUM(Sales[UnitPrice])", "SUM(Sales[Quantity] * Sales[UnitPrice])", "CALCULATE(Sales[Quantity] * Sales[UnitPrice])"],
  "A", "An iterator multiplies per row, then sums.", source=SUMX,
  why=["Row-level product, then sum.", "Product of totals is wrong.", "SUM takes one column.", "Needs an aggregation."]),
Q('dax', 's', "A Targets table has a Region column but no relationship to Geography. A measure must filter Targets by the regions selected in a Geography slicer. What should you use?",
  ["TREATAS(VALUES(Geography[Region]), Targets[Region])", "RELATED(Geography[Region]) in a Targets filter", "USERELATIONSHIP(Targets[Region], Geography[Region])", "ALL(Geography[Region]) inside CALCULATE"],
  "A", "TREATAS applies values from one column as a filter on another, unrelated column.", source=TREATAS,
  why=["Virtual relationship.", "Needs a relationship.", "Needs an existing relationship.", "Removes the filter."]),
Q('dax', 's', "A measure must return the sales of the first month in the current year's selection, for every row. Which window function returns the row at an absolute position?",
  ["INDEX", "OFFSET", "WINDOW", "RANK"],
  "A", "INDEX returns the row at an absolute position, such as 1 for the first.", source=INDEX,
  why=["Absolute position.", "Relative position.", "A range of rows.", "A rank number."]),
Q('dax', 's', "After you add a calculation group, report authors can no longer drag a numeric column into Values to get a sum. Why?",
  ["Discourage implicit measures was turned on", "The column became hidden in the model", "Calculation groups convert columns to text", "The model switched to DirectQuery mode"],
  "A", "Calculation items apply only to explicit measures, so implicit measures are discouraged.", source=CALCG,
  why=["Required by calculation groups.", "Columns aren't hidden.", "Types don't change.", "Storage mode doesn't change."]),

# ---------------- D3 performance (3)
Q('perf', 's', "A table visual lists 2 million order lines, sorted by amount from high to low. It loads slowly, and readers never look past the first screen. What should you do?",
  ["Add a Top N visual filter by amount", "Add an aggregation table of amount per day", "Turn off cross-highlighting on the page", "Turn on Apply buttons for the page's slicers"],
  "A", "Sorting changes the order, but the table still covers every order line. The guidance is not to leave a large table unfiltered: a Top N filter reduces the number of items it shows.", source=OPT,
  why=["Fewer rows.", "Aggregations answer summary queries; this visual lists order lines, so it can't use the new table.", "A click elsewhere no longer changes the table, but it still works on all the order lines.", "Fewer queries run while readers pick filters; this visual still works on all the order lines."]),
Q('perf', 'm2', "A DateTime column with second precision uses a lot of memory. Which two changes reduce its size? Each correct answer is a complete solution.",
  ["Split it into a date column and a time column", "Round the time to the minute or hour needed", "Store it as text in yyyy-mm-dd hh:mm:ss form", "Add a calculated column with the same value", "Turn on Auto date/time for the column"],
  "AB", "Lower cardinality compresses better.", source=REDUCE,
  why=["Two low-cardinality columns.", "Fewer distinct values.", "Text compresses worse.", "Duplicates data.", "Adds hidden tables."]),
Q('perf', 's', "An incremental refresh filter uses OrderDate >= RangeStart and OrderDate <= RangeEnd. Some orders appear twice, but each order must be loaded exactly once. How should you fix it?",
  ["Use < RangeEnd for the upper bound", "Use > RangeStart and < RangeEnd", "Add Remove duplicates to the query", "Turn on Detect data changes for it"],
  "A", "With one bound inclusive and the other exclusive, a row on the boundary belongs to exactly one partition.", source=IRCONF,
  why=["The lower bound stays inclusive, so a boundary row is in one partition.", "With no equal sign, an order exactly on a boundary is in no partition.", "Each partition runs the query on its own, so the copy in the other partition stays.", "It only skips refreshing periods without changes."]),

# ---------------- D3 Direct Lake (2)
Q('dl', 's', "The first query on a Direct Lake model after a refresh is slower than later ones. Why?",
  ["Columns are loaded into memory on first use", "The model copies all data on the first query", "Direct Lake falls back for the first query", "Framing runs again on every first query"],
  "A", "Transcoding loads needed columns on demand; later queries reuse resident columns.", source=DLH,
  why=["On-demand column loading.", "Only needed columns load.", "Fallback isn't triggered by this.", "Framing happens at refresh."]),
Q('dl', 's', "A Direct Lake model fails to refresh with an access denied error, although the user running the refresh can read the tables. What should you check?",
  ["The model owner's access to the tables", "The user's Build permission on the model", "The XMLA endpoint read-write setting", "The model's large storage format"],
  "A", "Framing uses the model owner's permissions, whoever triggers the refresh.", source=DLM,
  why=["Owner access is checked.", "Not used for framing.", "Not related.", "Not related."]),
]
