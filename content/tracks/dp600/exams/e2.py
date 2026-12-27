from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 2"
CASE_NAME = "Adatum Insurance"
CASE = """
**Overview.** Adatum Insurance handles motor and home claims. It has a Fabric F128 capacity and a workspace AD-Claims for analytics.

**Existing environment.**
- The claims system runs on Azure SQL Database and is mirrored into AD-Claims as the mirrored database ClaimsMirror.
- A warehouse, WH_Gold, holds the dimensional tables built from ClaimsMirror.
- Claims Model is an Import semantic model on WH_Gold with six years of history (about 400 million rows in FactClaim). A full refresh takes four hours.
- XMLA read-write is enabled on the capacity. The model was first published from Power BI Desktop.

**Requirements.**
- Nightly refreshes must reload only recent claims and keep the history already loaded.
- Adjusters must see claims logged today in the same report visuals as history, with a delay of minutes.
- Claims Model is labeled Highly Confidential. Reports built on it must get the same label without authors setting it.
- The partner team must reuse Claims Model in their own workspace and add an Excel table of regional targets.
- Model developers must deploy measure changes to the published model without reloading the existing partitions.
- Analysts must join ClaimsMirror tables to WH_Gold dimensions in one T-SQL query.
"""

QS = [
# ---------------- Case study (6)
Q('perf', 's', "You need to meet the requirement for nightly refreshes. What should you configure on FactClaim?",
  ["An incremental refresh policy on the table", "A scheduled refresh that runs four times a night", "A DirectQuery storage mode for the whole table", "A Dual storage mode for the FactClaim table"],
  "A", "Incremental refresh keeps the archive partitions and reloads only the recent window.", case=True, source=IR,
  why=["Reloads only the refresh window.", "Still a full reload each time.", "Loses Import performance for history.", "Dual still loads all rows."]),
Q('model', 's', "You need to meet the requirement for claims logged today. What should you add to the incremental refresh policy?",
  ["Get the latest data in real time with DirectQuery", "Detect data changes based on the ModifiedDate column", "Only refresh complete days in the policy", "A refresh window of one day instead of thirty"],
  "A", "The real-time option adds a DirectQuery partition after the refresh window, making the table a hybrid table.", case=True, source=IR,
  why=["Adds a live partition for new rows.", "Skips unchanged partitions, no live data.", "Excludes today's data.", "Data still waits for the next refresh."]),
Q('gov', 's', "You need to meet the requirement for report labels. What makes new reports get Highly Confidential?",
  ["Inheritance of the label from the semantic model", "A mandatory labeling policy for report authors", "Master data endorsement of the semantic model", "A domain default label on the AD-Claims workspace"],
  "A", "New reports inherit the label of the semantic model they're created from.", case=True, source=PBILAB,
  why=["Reports inherit the parent model's label.", "Forces authors to choose, not automatic.", "Endorsement doesn't set labels.", "Applies a default, not necessarily this label."]),
Q('model', 's', "You need to meet the requirement for the partner team. What should they do in Power BI Desktop?",
  ["Use Make changes to this model, then import the Excel table", "Export Claims Model to a .pbit file and import the Excel table into it", "Connect live to Claims Model and add the Excel table as a report measure", "Download Claims Model as a .pbix file and import the Excel table into it"],
  "A", "Make changes to this model creates a composite model with DirectQuery to the semantic model plus local tables.", case=True, source=COMPOSITE,
  why=["Composite model over the shared model.", "Creates a separate copy to refresh.", "Live connections can't add tables.", "XMLA-modified models may not download, and it's a copy."]),
Q('reuse', 's', "You need to meet the requirement for model developers. What should they use?",
  ["ALM Toolkit over the XMLA endpoint to deploy metadata only", "Publish from Power BI Desktop with Replace selected", "A deployment pipeline that deploys Claims Model onto itself again", "Download the .pbix, edit it and upload it again"],
  "A", "Republishing from Desktop replaces partitions and data; metadata-only deployment through XMLA keeps them.", case=True, source=IR,
  why=["Keeps partitions, changes metadata.", "Overwrites partitions and data.", "Pipelines deploy between stages.", "Incremental refresh models can't be downloaded."]),
Q('query', 's', "You need to meet the requirement for analysts. How should they reference the mirrored table in their warehouse query?",
  ["ClaimsMirror.dbo.Claim with a three-part name", "OPENROWSET over the mirrored Parquet files", "A linked server named ClaimsMirror", "A shortcut table created inside WH_Gold"],
  "A", "Items in the same workspace can be joined in T-SQL with three-part names.", case=True, source=STORE,
  why=["Cross-item query by name.", "Unneeded file-level access.", "Linked servers aren't used in Fabric.", "Warehouses don't hold shortcuts like lakehouses."]),

# ---------------- D1 access (5)
Q('access', 's', "A team member must publish reports, create dataflows and schedule refreshes in a workspace, but must not add people to it. Which workspace role should you assign?",
  ["Contributor", "Member", "Viewer", "Admin"],
  "A", "Contributors create, edit and run items but can't manage access.", source=ROLES,
  why=["Edit and run, no access management.", "Can add users.", "Read only.", "Full control."]),
Q('access', 's', "A data scientist with the Viewer role must read only the Policies table of a lakehouse with Spark. Other tables must stay hidden from her. What should you configure?",
  ["A OneLake security role on the Policies table", "The ReadAll permission on the whole lakehouse", "A GRANT SELECT on the SQL analytics endpoint", "The Contributor role on the lakehouse workspace"],
  "A", "OneLake security roles grant read on specific tables or folders for Spark and OneLake access.", source=OLSEC,
  why=["Table-scoped OneLake access.", "Grants every table.", "SQL grants don't govern Spark.", "Contributors read everything."]),
Q('access', 'yn', "You secure a semantic model with roles. For each statement, select Yes if it is true.",
  ["Row-level security can hide the Salary column from a role.", "Object-level security can hide the Salary column from a role.", "Both apply only to users who can't edit the model."],
  "NYY", "RLS filters rows, OLS hides tables or columns, and both apply to Viewers rather than editors.", source=OLS,
  why=["RLS never hides columns.", "OLS hides objects and their metadata.", "Admin, Member and Contributor bypass them."]),
Q('access', 's', "Dynamic RLS filters a UserRegion table by USERPRINCIPALNAME(). UserRegion relates to Region in a many-to-one relationship, and Region filters Sales. Users see all rows. What should you change?",
  ["Apply security filter in both directions on it", "Change the role's DAX filter to use USERNAME() instead", "Make the UserRegion to Region relationship inactive", "Move the RLS filter from UserRegion to the Sales table"],
  "A", "Filters flow from the one side; the security table is on the many side, so the filter must cross in both directions.", source=RLS,
  why=["Lets the security filter reach Region.", "Same identity issue, same direction.", "Inactive relationships don't carry RLS.", "Sales has no user column."]),
Q('access', 's', "Before publishing, you want to confirm that a dynamic RLS role shows a manager only the West region. What should you use?",
  ["View as with that role in Power BI Desktop", "Performance Analyzer with recording turned on", "The lineage view of the semantic model", "DAX query view with an EVALUATE query"],
  "A", "View as (Test as role in the service) shows the report as a role member.", source=RLSG,
  why=["Validates role output.", "Measures time, not security.", "Shows dependencies.", "Runs as you, without the role."]),

# ---------------- D1 governance (1)
Q('gov', 's', "A report labeled General is built on a semantic model labeled Confidential. A user downloads the report as a .pbix. Which label does the file get?",
  ["Confidential", "General", "No label", "The user chooses"],
  "A", "When report and model labels differ, the more restrictive label is applied to the .pbix.", source=PBILAB,
  why=["More restrictive label wins.", "Less restrictive.", "Downloads keep labels.", "Not a user choice."]),

# ---------------- D1 lifecycle (3)
Q('alm', 'm2', "A workspace is connected to Git. Which two Power BI items can be committed to the repository? Each correct answer is a complete solution.",
  ["Reports", "Semantic models", "Dashboards", "Push semantic models", "Workbooks"],
  "AB", "Reports and semantic models are supported; dashboards and push datasets aren't.", source=GIT,
  why=["Supported.", "Supported.", "Not supported.", "Excluded.", "Not supported."]),
Q('alm', 's', "You deploy an Import semantic model from Dev to Test for the first time with a deployment pipeline. Reports in Test show no data. What should you do?",
  ["Refresh the semantic model in the Test stage", "Deploy the reports again from Dev to the Test stage", "Add a parameter rule for the model in Dev", "Assign the Test workspace to a new pipeline"],
  "A", "Pipelines deploy metadata, not data; the model in Test must be refreshed.", source=DPIPE,
  why=["Loads data in the target stage.", "Reports aren't the problem.", "Rules can't be set in the first stage.", "Doesn't load data."]),
Q('alm', 's', "A report and its semantic model are deployed together from Dev to Test. Which model does the report in Test use?",
  ["The semantic model in the Test stage", "The semantic model in the Dev stage", "The semantic model in the Prod stage", "The one chosen in a report rule"],
  "A", "Deployment rebinds items to their dependencies in the same stage (autobinding).", source=DPIPE,
  why=["Bound within the stage.", "Not after deployment.", "Not deployed there yet.", "Reports have no rules."]),

# ---------------- D1 reuse (2)
Q('reuse', 's', "Five regional teams need the same report layout and measures, each loading data for its own region by typing a region code when they open the file. What should you distribute?",
  ["A .pbit template with a Region parameter", "A .pbids file with a Region option", "A shared semantic model that uses dynamic RLS", "A .pbip project in a Git repository"],
  "A", "Templates hold pages, model and queries without data, and prompt for parameters when opened.", source=PBIT,
  why=["Layout + parameter prompt.", "Only one connection, no layout.", "One model, not separate loads.", "Developer format, no prompt."]),
Q('reuse', 's', "An analyst opens impact analysis on a lakehouse but the option is unavailable. She has Read permission on it. What does she need?",
  ["Write permission on the item", "The Fabric administrator role", "Build permission on every model", "A Premium Per User license"],
  "A", "Impact analysis requires write permission on the item.", source=IMPACT,
  why=["Required for impact analysis.", "Not required.", "Not the requirement.", "Not the requirement."]),

# ---------------- D2 get (7)
Q('get', 's', "Delta tables written by another team live in an ADLS Gen2 account. You must query them from a lakehouse and the SQL analytics endpoint without copying data. What should you create?",
  ["A shortcut in the lakehouse Tables folder", "A Copy activity into the lakehouse Tables", "A Dataflow Gen2 that loads the Delta files", "An external table in the warehouse"],
  "A", "A Tables shortcut to Delta data is discovered as a table with no copy.", source=SHORTCUT,
  why=["No copy, shows as a table.", "Copies data.", "Copies data.", "Not how Fabric reads ADLS Delta."]),
Q('get', 's', "Machine telemetry arrives at 50,000 events per second, and analysts query recent hours with sub-second response. Which store fits best?",
  ["An eventhouse", "A warehouse", "A lakehouse", "A SQL database"],
  "A", "Eventhouses are built for high-rate event and time-series data with KQL.", source=STORE,
  why=["Streaming time-series store.", "Batch analytics.", "Batch and files.", "OLTP workloads."]),
Q('get', 's', "You created a shared cloud connection to a CRM API. A colleague will select it in his own dataflows, refresh them on a schedule and share the tables they load with his team. He should get no more rights on the connection than this needs. Which role should he get on it?",
  ["User", "Owner", "User with resharing", "Connection creator"],
  "A", "User is enough to select the connection in items and refresh them. User with resharing and Owner add rights over the connection itself, which he doesn't need to share the loaded tables.", source=CONN,
  why=["Use only.", "It would also let him change the credentials and manage who has access.", "It would let him give the connection itself to others; sharing the loaded tables doesn't need that.", "This is a role on a gateway, for adding connections to it; a cloud connection doesn't have it."]),
Q('get', 's', "A governance lead wants a view of governance insights and recommended actions across Fabric, such as items without endorsement. Which OneLake catalog tab should she open?",
  ["Govern", "Explore", "Secure", "Monitor"],
  "A", "The Govern tab shows governance insights and recommended actions.", source=CATALOG,
  why=["Governance health and actions.", "Finding items.", "Roles and permissions.", "Not a catalog tab."]),
Q('get', 's', "An Import semantic model with RLS roles has OneLake integration turned on. Which users can read its exported Delta tables in OneLake?",
  ["Users with write access", "Every user with Read on the model", "Every user with Build on the model", "Only members of the RLS roles"],
  "A", "With RLS/OLS roles defined, only users with write access get read on the exported data.", source=SMOL,
  why=["Write access only.", "Too broad with RLS present.", "Applies only without roles.", "Role members aren't granted file access."]),
Q('get', 's', "An engineer turned off OneLake availability for an eventhouse table, and a lakehouse report that reads its Delta copy lost its data. The table still has all its rows. What happens when the engineer turns it on again?",
  ["The copy returns with the table's history", "The copy returns with new rows only", "The copy returns as it was, without the rows added since", "The copy stays empty until the rows are ingested again"],
  "A", "Turning OneLake availability off soft-deletes the data in OneLake. When it is turned on again, all the table's data is available there, including the historic backfill.", source=EHOL,
  why=["All the data is available again, history included.", "The service backfills the history too, not only the new rows.", "The copy doesn't go back to an old state: all the table's data is in it.", "The backfill uses the rows the table already holds; nothing has to be ingested again."], rev=2),
Q('get', 's', "An Azure SQL Database must be available in OneLake as Delta tables, kept current in near real time, without building pipelines. What should you use?",
  ["Mirroring", "A Copy job", "A shortcut", "A Dataflow Gen2"],
  "A", "Mirroring continuously replicates supported databases into OneLake.", source=STORE,
  why=["Continuous replication.", "Scheduled copies.", "Shortcuts don't point at Azure SQL.", "Scheduled loads."]),

# ---------------- D2 transform (9)
Q('xf', 's', "Several pipelines must run the same load in a warehouse, each for a different load date: empty a staging table, fill it and update two dimension tables. One definition must serve all the pipelines. What should you create?",
  ["A stored procedure with parameters", "A Script activity with parameters", "An inline table-valued function with parameters", "A T-SQL notebook that uses the warehouse"],
  "A", "Procedures run multi-statement DML with parameters, are stored in the warehouse and can be called from any pipeline.", source=CPROC,
  why=["Multi-step DML with parameters.", "The statements belong to one pipeline; the others would need their own copy.", "It takes parameters, but a function can only return rows; it can't change tables.", "It is a separate item, and a T-SQL notebook can't use a parameter that a pipeline passes."]),
Q('xf', 's', "In a Dataflow Gen2, a customer extract has several rows for the same CustomerID, each with a different phone number. It doesn't matter which one stays, but the output needs one complete row per CustomerID. What should you do?",
  ["Select CustomerID and use Remove duplicates", "Select CustomerID and use Keep duplicates", "Select all columns and use Remove duplicates", "Group by CustomerID with the Count rows operation"],
  "A", "Remove duplicates looks only at the selected column and keeps one whole row per value. Power Query doesn't guarantee which row it keeps, so this fits only when any of them will do.", source=DUP,
  why=["One row per key.", "It does the opposite: it shows only the rows whose ID repeats.", "The phone numbers differ, so no two rows are equal and all of them stay.", "It gives one row per customer, but only with the ID and a count."]),
Q('xf', 's', "An Excel report shows the region name only in the first row of each block; the other rows of the Region column are null. In Power Query, every row must have its region before you go on. Which step should you use on the Region column?",
  ["Fill down", "Fill up", "Replace values", "Conditional column"],
  "A", "Fill down copies the value from the row above into the null cells below.", source=FILL,
  why=["Copies values downward.", "It takes the value from below, so the rows would get the region of the next block.", "It puts the same value in every null, whatever the block.", "Its rules compare values of the same row; they can't look at the row above."]),
Q('xf', 's', "A Customer table moves from SQL Server to a Fabric warehouse. CREATE TABLE fails on its Name column, which is nvarchar(100). Names can have up to 100 characters, in Latin, Greek or Japanese script. Which type should the column have?",
  ["varchar(400)", "varchar(100)", "nchar(100)", "ntext"],
  "A", "Warehouse tables have no nvarchar, nchar or ntext. Their varchar columns use a UTF-8 collation, so they hold any script, but the length counts bytes: a character can take up to 4.", source=WTYPES,
  why=["UTF-8 text, with room for 4 bytes per character.", "The length is in bytes, and a Japanese character takes 3, so long names don't fit.", "Warehouse tables don't support nchar either.", "Warehouse tables don't support ntext; the documented replacement is varchar."], rev=2),
Q('xf', 's', "Each of three regions delivers a CSV with the same columns. The model needs one Sales table with all rows. Which Power Query operation combines them?",
  ["Append queries", "Merge queries", "Group by", "Pivot column"],
  "A", "Append stacks rows from tables with the same columns.", source=APPEND,
  why=["Stacks rows.", "Joins columns by key.", "Aggregates.", "Reshapes values to columns."]),
Q('xf', 's', "A fact table must be loaded at the daily grain per store, but the source has one row per receipt line. Which Power Query transformation should you apply?",
  ["Group by date and store with Sum of the amount", "Group by date and store with the All rows operation", "Pivot the store column with Sum of the amount", "Remove duplicates on the date and store columns"],
  "A", "Group by aggregates rows to the chosen grain.", source=GROUPBY,
  why=["Aggregates to the daily grain.", "It gives the right rows, but with the receipt lines nested in a table and no total.", "It gives one row per date, with a separate column for each store.", "It keeps one receipt line per store and day and drops the other amounts."]),
Q('xf', 's', "Column quality in Power Query shows 0% errors for OrderDate, but a refresh fails on a bad date far down the file. Why did profiling miss it?",
  ["Profiling uses the top 1,000 rows by default", "Column quality ignores date columns entirely", "Errors appear only in the column distribution", "Profiling runs only after the dataflow is published"],
  "A", "Profile the entire data set to catch values beyond the first 1,000 rows.", source=PROFILE,
  why=["Default sample is 1,000 rows.", "Dates are profiled.", "Errors show in column quality.", "Profiling runs in the editor."]),
Q('xf', 's', "Analysts need an AgeBand column (Under 30, 30-49, 50+) derived from Age, without writing M code. What should you add in Power Query?",
  ["A conditional column", "A Replace values step", "A custom column", "A cluster values column"],
  "A", "A conditional column builds if-then-else rules in a dialog.", source=PQ + "add-conditional-column",
  why=["Rule-based bands.", "It replaces one value with another in Age itself; it has no rule such as less than 30.", "It would work, but its formula has to be written in M.", "It groups similar text, such as spelling variants, not ranges of numbers."]),
Q('xf', 's', "In a sales star schema, OrderNumber is needed to filter facts, but it has no other attributes. Where should it live?",
  ["In the fact table as a degenerate dimension", "In a new one-column OrderNumber dimension", "In the Customer dimension as an extra attribute", "In a bridge table between Sales and Date"],
  "A", "A degenerate dimension is a fact-table attribute used for filtering.", source=STAR,
  why=["Accepted star schema pattern.", "Extra table, no benefit.", "Wrong grain.", "Bridges solve many-to-many."]),

# ---------------- D2 query (6)
Q('query', 's', "You need a running total of Amount by OrderDate for each store in a warehouse query. Which expression should you use?",
  ["SUM(Amount) OVER (PARTITION BY StoreID ORDER BY OrderDate)", "SUM(Amount) OVER (ORDER BY StoreID, OrderDate) / 2", "SUM(Amount) GROUP BY StoreID, OrderDate", "RUNNING_SUM(Amount, StoreID, OrderDate)"],
  "A", "A windowed SUM with PARTITION BY and ORDER BY gives a cumulative total per store.", source=OVER,
  why=["Cumulative per store.", "Not per store, and divided.", "Not valid in a select list.", "Not a T-SQL function."]),
Q('query', 's', "You need the five products with the highest revenue in a warehouse. Which query is correct?",
  ["SELECT TOP 5 Product, SUM(Rev) AS R FROM S GROUP BY Product ORDER BY R DESC", "SELECT Product, SUM(Rev) AS R FROM S GROUP BY Product ORDER BY R DESC FETCH FIRST 5 ROWS ONLY", "SELECT TOP 5 Product, SUM(Rev) AS R FROM S GROUP BY Product ORDER BY R", "SELECT Product, SUM(Rev) AS R FROM S GROUP BY Product ORDER BY R DESC LIMIT 5"],
  "A", "TOP with ORDER BY ... DESC returns the highest values. LIMIT and FETCH FIRST without OFFSET belong to other SQL dialects.", source=L + "sql/t-sql/queries/top-transact-sql",
  why=["Highest five by revenue.", "In T-SQL, FETCH needs an OFFSET clause before it.", "ORDER BY sorts ascending by default, so it returns the lowest five.", "T-SQL has no LIMIT clause; it uses TOP or OFFSET ... FETCH."]),
Q('query', 's', "In an eventhouse table Calls(Agent, DurationSec, Ts), you need each agent's average call duration for today. Which query should you use?",
  ["Calls | where Ts > startofday(now()) | summarize avg(DurationSec) by Agent", "Calls | summarize avg(DurationSec) | where Ts > startofday(now()) by Agent", "Calls | where Ts > startofday(now()) | project avg(DurationSec), Agent", "Calls | extend avg(DurationSec) by Agent | where Ts > startofday(now())"],
  "A", "Filter with where, then aggregate per agent with summarize.", source=KSUM,
  why=["Filter then aggregate.", "Invalid order and syntax.", "project doesn't aggregate.", "extend doesn't aggregate by group."]),
Q('query', 's', "In KQL you need only the Agent and DurationSec columns of calls longer than 10 minutes. Which query is correct?",
  ["Calls | where DurationSec > 600 | project Agent, DurationSec", "Calls | project Agent, DurationSec | filter > 600", "Calls | select Agent, DurationSec where DurationSec > 600", "Calls | summarize Agent, DurationSec by DurationSec > 600"],
  "A", "where filters rows and project keeps the listed columns.", source=KWHERE,
  why=["Filter, then choose columns.", "filter needs a predicate.", "SQL syntax in KQL.", "summarize aggregates."]),
Q('query', 's', "You need a DAX query that returns the 10 customers with the highest sales. Which expression belongs after EVALUATE?",
  ["TOPN(10, VALUES(Customer[Name]), [Sales], DESC)", "FILTER(Customer, [Sales] > 10)", "SAMPLE(10, Customer, [Sales])", "ROW(\"Top\", 10, [Sales])"],
  "A", "TOPN returns the top rows of a table by an expression.", source=TOPN,
  why=["Top 10 by sales.", "Sales over 10, not top 10.", "Sample isn't ranked.", "One row, not customers."]),
Q('query', 'yn', "Analysts use the visual query editor in a warehouse. For each statement, select Yes if it is true.",
  ["They can save the result as a table, which runs CREATE TABLE AS SELECT.", "They can use it to run UPDATE statements on a table.", "They can see the T-SQL that their steps generate."],
  "YNY", "The editor is read-only (SELECT), but can save results as a view or as a table via CTAS and shows the generated SQL.", source=VQE,
  why=["Save as table uses CTAS.", "Only read-only SELECT.", "View query shows the SQL."]),

# ---------------- D3 model (2)
Q('model', 's', "A DirectQuery model joins Sales to Product on ProductKey. Every sales row has a valid product, enforced by a foreign key. How can you make the generated SQL faster?",
  ["Assume referential integrity on it", "Set the relationship to filter in both directions", "Change the relationship cardinality to many-to-many", "Set Product to DirectQuery and Sales to Import"],
  "A", "Assume referential integrity lets Power BI use INNER JOIN instead of OUTER JOIN.", source=DQG,
  why=["Inner joins are cheaper.", "Adds cost.", "Limited relationship, slower.", "Reverses the usual pattern."]),
Q('model', 's', "You try to mark a Calendar table as a date table, but validation fails. Which issue causes this?",
  ["The Date column has gaps between some days", "The table has dates later than today", "Sales relates to it on an integer date key", "The Date column has the Date type, not Date/Time"],
  "A", "The date column must be unique, non-null and contiguous.", source=DATET,
  why=["Dates must be contiguous.", "Validation checks for gaps, nulls and repeated dates, not for future ones.", "Relationships can use a surrogate key; that is a common reason to mark the table.", "Both types are accepted."]),

# ---------------- D3 DAX (4)
Q('dax', 's', "A growth measure computes the prior-year sales expression twice, once in the numerator and once in the denominator. How should you rewrite it?",
  ["Store the prior-year value in a variable and reuse it", "Move the prior-year expression into a calculated column", "Wrap both expressions in IFERROR to avoid repeats", "Split the measure into two visuals on the page"],
  "A", "Variables are evaluated once and reused.", source=DVAR,
  why=["One evaluation, clearer code.", "Static, wrong grain.", "Doesn't avoid the repeat.", "Doesn't change the measure."]),
Q('dax', 's', "A card must show the selected product name, or 'Multiple' when more than one product is selected. Which expression should you use?",
  ["SELECTEDVALUE(Product[Name], \"Multiple\")", "VALUES(Product[Name])", "FIRSTNONBLANK(Product[Name], 1)", "MAX(Product[Name])"],
  "A", "SELECTEDVALUE returns the single value or the alternate result.", source=DSEL,
  why=["Single value or alternate text.", "Errors with several values.", "Returns one of many.", "Returns one of many."]),
Q('dax', 's', "Report readers must switch a chart between Sales, Margin and Units with a slicer, without bookmarks. What should you create?",
  ["A field parameter with the three measures", "A calculation group with three calculation items", "A dynamic format string on each measure", "A what-if parameter from 1 to 3"],
  "A", "Field parameters let readers pick the measures or columns a visual uses.", source=FP,
  why=["Switches measures in visuals.", "Changes calculations, not which measure.", "Changes display format.", "Creates a numeric slicer only."]),
Q('dax', 's', "You need a cumulative sales total by month that restarts each year. Which function call returns the right rows for each month?",
  ["WINDOW(1, ABS, 0, REL, ..., PARTITIONBY('Date'[Year]))", "OFFSET(-1, ..., PARTITIONBY('Date'[Year]))", "INDEX(1, ..., PARTITIONBY('Date'[Year]))", "WINDOW(-1, REL, 1, REL, ..., ORDERBY('Date'[Year]))"],
  "A", "From the first row of the partition (1, ABS) to the current row (0, REL) is a running window per year.", source=WINDOW,
  why=["Start of year to current month.", "Only the previous month.", "Only the first month.", "A 3-month moving window."]),

# ---------------- D3 performance (2)
Q('perf', 'm2', "A DirectQuery report sends a query to the source each time a user ticks an item in a multi-select slicer. Which two Query reduction options reduce the number of queries? Each correct answer is a complete solution.",
  ["Add an Apply button to slicers", "Disable cross-highlighting by default", "Raise the maximum connections per data source", "Turn off Multi-select with Ctrl on slicers", "Turn on Assume referential integrity on relationships"],
  "AB", "Apply buttons batch selections, and disabling cross-highlighting stops interactions from querying.", source=DQG,
  why=["Sends one query on Apply.", "Fewer interaction queries.", "The same queries are sent, only more of them at the same time.", "Users can tick items without the Ctrl key, and each tick still sends a query.", "Each query uses inner joins and may run faster, but their number stays the same."]),
Q('perf', 's', "A measure uses CALCULATE([Sales], FILTER('Product', 'Product'[Color] = \"Red\")). What is the recommended faster form?",
  ["CALCULATE([Sales], KEEPFILTERS('Product'[Color] = \"Red\"))", "CALCULATE([Sales], FILTER(ALL('Product'), 'Product'[Color] = \"Red\"))", "SUMX(FILTER('Product', 'Product'[Color] = \"Red\"), [Sales])", "CALCULATE([Sales], FILTER(Sales, RELATED('Product'[Color]) = \"Red\"))"],
  "A", "A Boolean column filter (with KEEPFILTERS to keep existing filters) is faster than filtering a table.", source=DFILT,
  why=["Boolean filter, same semantics.", "Still a table filter, and ignores filters.", "Iterates the table.", "Scans the fact table."]),

# ---------------- D3 Direct Lake (3)
Q('dl', 's', "A Direct Lake on OneLake model on an F8 capacity fails to refresh after a table grew to 450 million rows. What should you do?",
  ["Use a capacity whose guardrails allow it", "Set Direct Lake behavior to Automatic for fallback", "Turn on automatic updates for the semantic model", "Create a SQL view that selects the table's rows"],
  "A", "F2–F32 allow 300 million rows per table; OneLake mode has no fallback, so refresh fails until the limit is met.", source=DLO,
  why=["Higher SKUs raise the guardrail.", "Behavior applies to Direct Lake on SQL only.", "Refresh would still fail.", "Views aren't supported on OneLake mode."]),
Q('dl', 's', "What does a refresh of a Direct Lake semantic model do?",
  ["Points the model at the latest Delta table version", "Copies all Delta table rows into the model's memory", "Rebuilds every Parquet file with V-Order applied", "Recalculates the model's import partitions"],
  "A", "Refresh is framing: metadata only, typically seconds.", source=DLH,
  why=["Framing updates file references.", "Data loads on demand later.", "Engines writing the table do that.", "Direct Lake has no import partitions."]),
Q('dl', 's', "A Direct Lake on SQL model reads a table protected by row-level security on the SQL analytics endpoint. Behavior is Automatic. What happens to queries on that table?",
  ["They fall back to DirectQuery and enforce the RLS", "They ignore the RLS and read the Delta files directly", "They fail with an error until the RLS is removed", "They read a cached copy refreshed every hour"],
  "A", "SQL-endpoint RLS forces fallback to DirectQuery so the rules are applied.", source=DLM,
  why=["Fallback keeps security.", "Direct Lake on SQL respects it.", "That would be DirectLakeOnly.", "No such cache."]),
]
