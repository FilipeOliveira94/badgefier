from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 1"
CASE_NAME = "Fabrikam Pharmacy"
CASE = """
**Overview.** Fabrikam Pharmacy runs 120 stores. Its data platform is one on-premises SQL Server 2019 Enterprise instance in its head office.

**Current environment.**
- Three databases: Orders (1.5 TB), Inventory and Loyalty.
- Stored procedures in Orders join tables in Inventory by three-part names.
- Twelve SQL Server Agent jobs run maintenance and send email through Database Mail when they fail.
- The Prescriptions table in Orders holds a DrugNotes column.

**Requirements.**
- Move to Azure with the least ongoing administration and less than 15 minutes of downtime.
- Database administrators must never be able to read DrugNotes in plain text.
- A secondary copy in another region must take over during a regional outage, and applications must not change connection strings after failover.
- Monthly backups must be kept for ten years.
"""

QS = [
# ---------------- Case study (6)
Q('deploy', 's', "Which target platform should Fabrikam choose for the three databases?",
  ["Azure SQL Managed Instance", "Azure SQL Database single databases", "SQL Server on an Azure virtual machine", "Azure SQL Database in an elastic pool"],
  "A", "Managed Instance supports cross-database queries, SQL Agent and Database Mail while Azure manages patching and backups.", case=True, source=MIOV,
  why=["Keeps three-part names and Agent jobs with PaaS administration.", "No cross-database queries or SQL Agent.", "Works, but you would patch and back up the server yourself.", "Pools share resources but still lack Agent and cross-database queries."]),
Q('migrate', 's', "Which migration method meets the downtime requirement for the Orders database?",
  ["Managed Instance link, then fail over at cutover", "Export a BACPAC file and import it into the target", "Restore a full backup with RESTORE DATABASE FROM URL", "Log Replay Service in autocomplete mode only"],
  "A", "The link replicates continuously from SQL Server 2016 and later, so cutover takes minutes.", case=True, source=MILINK,
  why=["Continuous replication with a short cutover.", "Offline, and slow for 1.5 TB.", "Downtime covers the whole backup, copy and restore.", "Autocomplete needs every backup uploaded first, so writes must stop."]),
Q('repl', 's', "Which feature should you configure to meet the regional failover requirement?",
  ["A failover group for the managed instance", "Active geo-replication for each database", "Zone redundancy on the managed instance", "Geo-restore from geo-redundant backups"],
  "A", "A failover group replicates all user databases to an instance in another region and keeps listener names unchanged.", case=True, source=FOGMI,
  why=["Stable read-write listener across regions.", "Not available for Managed Instance; endpoints would change anyway.", "Protects against a zone, not a region.", "Hours of downtime and a new endpoint."]),
Q('protect', 's', "Which feature should you use for the DrugNotes column?",
  ["Always Encrypted", "Dynamic data masking", "Transparent data encryption", "Row-level security"],
  "A", "Always Encrypted keeps the keys on the client side, so the engine and its administrators see only ciphertext.", case=True, source=AE,
  why=["Keys never reach the server.", "Admins and db_owner see unmasked data.", "Protects files at rest, not query results.", "Filters rows, not column values."]),
Q('agent', 's', "After migration the Agent jobs run but no failure emails arrive. What must you check first?",
  ["The Database Mail profile is named AzureManagedInstance_dbmail_profile", "The jobs use the CPU idle schedule type", "SQL Server Agent is started in the instance settings", "Each job has a pager address for its operator"],
  "A", "On Managed Instance SQL Agent can only send email through a Database Mail profile with that exact name.", case=True, source=MIAGENT,
  why=["Required profile name for Agent mail.", "CPU idle schedules aren't supported at all.", "Agent is always running on Managed Instance.", "Pager notifications aren't supported."]),
Q('backup', 's', "How should you meet the monthly backup requirement?",
  ["Set a long-term retention policy with monthly backups kept for 10 years", "Set point-in-time retention to its maximum value", "Run a monthly SQL Agent job that copies a full backup to a file share", "Enable geo-redundant backup storage on the instance"],
  "A", "LTR keeps automated full backups up to 10 years; a monthly (M) setting keeps the first backup of each month.", case=True, source=LTR,
  why=["LTR supports up to 10 years with monthly backups.", "PITR stops at 35 days.", "Managed Instance only allows COPY_ONLY backups to URL; LTR is built in.", "Changes redundancy, not retention."]),

# ---------------- D1 deploy (2)
Q('deploy', 's', "A company keeps 40 SQL Server 2016 instances in its own datacenter. It wants an inventory of them in the Azure portal, Microsoft Defender coverage and pay-as-you-go licensing, without migrating. What should it use?",
  ["SQL Server enabled by Azure Arc", "Azure SQL Managed Instance link", "Azure Database Migration Service", "SQL IaaS Agent extension"],
  "A", "Arc projects on-premises SQL Server instances into Azure for inventory, Defender, licensing and assessments.", source=ARC,
  why=["Manages existing servers from Azure.", "Replicates databases to a managed instance.", "Moves databases; doesn't manage servers in place.", "Only for SQL Server on Azure VMs."]),
Q('deploy', 's', "You patch SQL Server on Azure VMs with Automated Patching, but cumulative updates aren't installed. You want them applied in a maintenance window. What should you do?",
  ["Move the VMs to Azure Update Manager", "Shorten the Automated Patching window", "Set the license type to pay-as-you-go", "Enable automated backup on the VMs"],
  "A", "Automated Patching installs only Important or Critical updates and retires in 2027; Azure Update Manager installs SQL Server cumulative updates.", source=AUTOPATCH,
  why=["Installs cumulative updates on a schedule.", "Window length doesn't change which updates apply.", "Licensing has no effect on patching.", "Backups don't install updates."]),

# ---------------- D1 scale (3)
Q('scale', 's', "A SaaS vendor has 200 small databases. Each is idle most of the day and peaks for a few minutes at different times. Which option minimizes cost?",
  ["Put them in an elastic pool", "Use a Hyperscale database for each tenant", "Give each one a provisioned General Purpose size", "Move all tenants into one Business Critical database"],
  "A", "Pools fit many databases with low average use and peaks at different times.", source=POOL,
  why=["Shared resources sized for combined use.", "Large-database tier; wasteful here.", "Each pays for its own peak capacity.", "Mixes tenants and costs about 2.7 times GP."]),
Q('scale', 's', "You moved a General Purpose database to Hyperscale three weeks ago. Costs are higher than expected. What can you do?",
  ["Reverse migrate it to General Purpose", "Nothing; it must stay in Hyperscale", "Export it to Business Critical in place", "Convert it to a DTU Standard database"],
  "A", "A database migrated to Hyperscale can go back to General Purpose within 45 days of the migration.", source=HYPER,
  why=["Allowed within 45 days.", "Only databases created as Hyperscale are locked in.", "Reverse migration targets General Purpose only.", "Not a supported direct path back."]),
Q('scale', 's', "On a new SQL Server VM, where should you place tempdb for a standalone (non-FCI) instance?",
  ["On the local ephemeral D: drive", "On the same disk as the log files", "On a geo-redundant data disk", "On the operating system C: drive"],
  "A", "The temporary disk is local to the host and fast; tempdb is recreated at startup, so losing it is harmless.", source=VMPERF,
  why=["Recommended for non-FCI workloads.", "Separate data, log and tempdb drives.", "Use LRS; geo-redundancy isn't advised for SQL disks.", "Never put database files on the OS drive."]),

# ---------------- D1 migrate (2)
Q('migrate', 's', "You must create a transactionally consistent copy of an Azure SQL Database on another logical server in the same subscription by using T-SQL. Where and what do you run?",
  ["In master on the target server: CREATE DATABASE ... AS COPY OF", "In the source database: BACKUP DATABASE ... TO URL", "In master on the source server: RESTORE DATABASE ... FROM URL", "In the target database: ALTER DATABASE ... ADD SECONDARY"],
  "A", "Run CREATE DATABASE ... AS COPY OF server.db in master of the target server; the copy is consistent as of the start.", source=DBCOPY,
  why=["Documented T-SQL copy method.", "SQL Database doesn't support user backups to URL.", "Not supported on SQL Database.", "That creates a geo-secondary, run from the primary."]),
Q('migrate', 's', "A SQL Server 2017 database must move to Azure SQL Database. It can't leave production during the move, and only some tables are needed. Which method fits?",
  ["Transactional replication with SQL Database as a push subscriber", "Managed Instance link from the source server", "Log Replay Service with log backups in Blob Storage", "Native restore of a full backup from a URL"],
  "A", "Replication keeps the subscriber in sync until you switch connection strings and can publish a subset of tables.", source=MIGDB,
  why=["Online and supports a subset of tables.", "Targets Managed Instance only.", "Targets Managed Instance only.", "SQL Database can't restore native backups."]),

# ---------------- D2 auth (4)
Q('auth', 's', "An App Service app uses a system-assigned managed identity named app-orders. What should you run in the Sales database so the app can read data?",
  ["CREATE USER [app-orders] FROM EXTERNAL PROVIDER, then add it to a reader role", "CREATE LOGIN [app-orders] WITH PASSWORD, then create a user for the login", "CREATE USER [app-orders] WITHOUT LOGIN, then grant SELECT on the schema", "ALTER ROLE db_owner ADD MEMBER for the app's service principal object ID"],
  "A", "Entra identities, including managed identities, get contained users with FROM EXTERNAL PROVIDER; then grant only read access.", source=CUSER,
  why=["Contained Entra user with least privilege.", "A SQL login needs a password the app would store.", "A user without login can't be used to connect.", "db_owner breaks least privilege."]),
Q('auth', 'm2', "You enable Microsoft Entra-only authentication on a logical server. Which two statements are true? Each correct answer is a complete solution.",
  ["Existing SQL logins can no longer connect", "A Microsoft Entra admin must already be set", "Existing SQL logins are deleted from master", "The SQL admin login becomes the break-glass account", "Only the SQL Server Contributor role can enable it"],
  "AB", "SQL authentication is blocked but logins remain; the Entra admin is a prerequisite.", source=ENTRAONLY,
  why=["SQL authentication is disabled server-wide.", "Prerequisite for the feature.", "They stay but can't connect.", "No SQL account can connect, including the admin.", "SQL Server Contributor can't change this setting."]),
Q('auth', 's', "A monitoring tool needs to query database-level DMVs in one Azure SQL Database. Which permission follows least privilege?",
  ["VIEW DATABASE STATE", "Membership in db_owner", "CONTROL on the database", "Membership in db_ddladmin"],
  "A", "VIEW DATABASE STATE allows querying database DMVs without any data or schema change rights.", source=DMVMON,
  why=["Exactly what DMV queries need.", "Full control of the database.", "Full control of the database.", "Schema changes, not DMV access."]),
Q('auth', 's', "You need DBAs to administer Entra users on an Azure SQL logical server, and staff changes must not require server edits. How should you set the Microsoft Entra admin?",
  ["Set a Microsoft Entra security group as admin", "Set the most senior DBA's account as admin", "Create a SQL login for each DBA in master", "Give each DBA the Owner role on the server"],
  "A", "A group as Entra admin lets you add or remove DBAs in Entra without touching the server.", source=LOGINS,
  why=["Membership changes happen in Entra.", "Needs a server change when that person leaves.", "SQL logins can't create Entra users.", "Azure RBAC doesn't grant database access."]),

# ---------------- D2 protect (3)
Q('protect', 's', "A database uses TDE with a customer-managed key in Azure Key Vault. A security engineer removes the server identity's access to the key. What happens?",
  ["The database becomes inaccessible", "TDE switches to a service-managed key", "Only new backups stop being encrypted", "Nothing until the key is rotated next"],
  "A", "Without access to the TDE protector the server can't unwrap the database key, so the database goes inaccessible.", source=TDEAZ,
  why=["Key access is required to open the database.", "There is no automatic fallback.", "All access is affected, not just backups.", "The effect isn't delayed to the next rotation."]),
Q('protect', 's', "A logical server must be reachable only from your VNet and from on-premises over ExpressRoute. Nothing may reach its public endpoint. What should you configure?",
  ["A private endpoint and Deny public network access", "A VNet service endpoint and a virtual network rule", "Server-level firewall rules for the office IP ranges", "Allow Azure services and resources to access this server"],
  "A", "A private endpoint gives a private IP reachable over peering, VPN and ExpressRoute; denying public access closes the public endpoint.", source=PE,
  why=["Private IP plus public endpoint closed.", "Uses the public endpoint and doesn't cover on-premises.", "Still uses the public endpoint.", "Opens the server to all Azure tenants."]),
Q('protect', 's', "A database has a database-level IP firewall rule and its server has a server-level rule. A client's IP matches only the database-level rule. What happens when it connects to that database?",
  ["It connects, because database rules are checked first", "It's refused, because server rules are checked first", "It's refused, because both rules must match the IP", "It connects only after DBCC FLUSHAUTHCACHE runs"],
  "A", "The firewall checks the database's rules first; if one matches, the connection is allowed without a server-level match.", source=FIREWALL,
  why=["Database-level match is enough.", "Order is database first, then server.", "Either level can grant access.", "Only refreshes cached rules sooner."]),

# ---------------- D2 comply (3)
Q('comply', 's', "Auditors want every query that returns columns labelled Confidential to show those labels in the audit log. What should you do?",
  ["Classify the columns and enable Azure SQL auditing", "Mask the columns with dynamic data masking", "Turn on change data capture for the tables", "Convert the tables to append-only ledger tables"],
  "A", "Auditing records the sensitivity labels of returned data in data_sensitivity_information.", source=CLASSIFY,
  why=["Labels appear in the audit records.", "Hides values; records nothing.", "Captures changes, not reads.", "Proves integrity; doesn't log reads."]),
Q('comply', 's', "A table of dispensing events must allow inserts only. Any attempt to change or delete a row must fail, and tampering must be provable. What should you create?",
  ["An append-only ledger table", "An updatable ledger table", "A system-versioned temporal table", "A table with an INSTEAD OF trigger"],
  "A", "Append-only ledger tables block updates and deletes and are covered by ledger digests.", source=LEDGERAZ,
  why=["Inserts only, cryptographically verifiable.", "Allows updates and deletes, with history.", "Keeps history but allows changes.", "Admins can disable a trigger; nothing is provable."]),
Q('comply', 'yn', "You compare change tracking with change data capture. For each statement, select Yes if it is true.",
  ["Change tracking records which rows changed but not the old column values.", "Change data capture reads changes from the transaction log.", "Change data capture keeps changes forever unless you configure cleanup."],
  "YYN", "CT is a lightweight row-changed flag; CDC reads the log and keeps three days of changes by default.", source=CDC,
  why=["Yes: CT only tracks that a row changed.", "Yes: CDC captures from the log.", "No: cleanup keeps 3 days by default."]),

# ---------------- D3 monitor (3)
Q('monitor', 's', "Users report a slowdown that started ten minutes ago in an Azure SQL Database. Which view shows CPU, data I/O and log write use at 15-second granularity for the last hour?",
  ["sys.dm_db_resource_stats", "sys.resource_stats in master", "sys.dm_exec_query_stats", "sys.dm_os_performance_counters"],
  "A", "sys.dm_db_resource_stats keeps 15-second samples for about an hour; sys.resource_stats has 5-minute samples for 14 days.", source=DMVMON,
  why=["15-second rows for about one hour.", "5-minute rows; too coarse for this.", "Per-query statistics, not resource use.", "Counters without the per-tier percentages."]),
Q('monitor', 's', "You create an Extended Events session in Azure SQL Database with an event_file target. Where can the file be written?",
  ["To a container in Azure Blob Storage", "To the D: drive of the database server", "To a folder in the user database's filegroup", "To an Azure Files share mounted by the server"],
  "A", "In Azure SQL the event_file target always writes blobs to Azure Storage, using a managed identity or SAS credential.", source=XE,
  why=["Blob Storage is the only option.", "No file system access in SQL Database.", "Not a valid target location.", "Only Blob Storage is supported."]),
Q('monitor', 's', "During a nightly load, avg_log_write_percent stays at 100% while CPU is at 35%. What is the most likely cause of the slow load?",
  ["The tier's transaction log rate limit is reached", "The database is short of CPU and needs more vCores", "Query Store has switched to read-only mode", "Statistics on the target tables are out of date"],
  "A", "Log write percent at 100% means the log generation rate cap is the bottleneck; a bigger size or tier raises it.", source=DMVMON,
  why=["Log rate is the limiting resource.", "CPU is only 35%.", "Doesn't slow inserts.", "Affects plans, not the log write rate."]),

# ---------------- D3 query (4)
Q('query', 's', "Query Store stopped capturing new queries. sys.database_query_store_options shows actual_state_desc READ_ONLY and readonly_reason 65536. What should you do?",
  ["Increase MAX_STORAGE_SIZE_MB or clear old data", "Set QUERY_CAPTURE_MODE to NONE", "Restart the database to reset Query Store", "Enable automatic tuning on the database"],
  "A", "Reason 65536 means the size quota was reached; raise the limit or clean up, then return to READ_WRITE.", source=QSBP,
  why=["Frees space so capture resumes.", "Stops capture altogether.", "Doesn't free space.", "Needs Query Store data; doesn't fix size."]),
Q('query', 's', "Many sessions are waiting with LCK_M_X waits. Which column of sys.dm_exec_requests helps you find the head blocker?",
  ["blocking_session_id", "wait_resource", "granted_query_memory", "open_transaction_count"],
  "A", "Following blocking_session_id up the chain leads to the session that blocks the others.", source=BLOCK,
  why=["Points to the blocking session.", "Shows what is locked, not who holds it.", "Memory grants, unrelated.", "Count of open transactions only."]),
Q('query', 's', "You want root-cause analysis of performance problems in an Azure SQL Database written to Log Analytics automatically. What should you configure?",
  ["A diagnostic setting that sends the SQLInsights log", "An Extended Events session with a ring buffer", "A metric alert on CPU percentage over 80", "Query Store capture mode set to ALL"],
  "A", "Intelligent Insights writes its findings to the SQLInsights resource log, which diagnostic settings can send to Log Analytics.", source=INSIGHTS,
  why=["Intelligent Insights output.", "Collects events; no analysis.", "Alerts; no root cause.", "Captures data; no analysis or export."]),
Q('query', 's', "An actual plan for a hot query shows an index seek followed by a key lookup on 50,000 rows. What change most likely helps?",
  ["Add the looked-up columns as INCLUDE columns", "Rebuild the clustered index with fill factor 70", "Add a NOLOCK hint to the query", "Create a filtered statistic on the key"],
  "A", "Covering the query with included columns removes the lookup into the clustered index.", source=IXGUIDE,
  why=["Index covers the query.", "Lowers page density; no fewer lookups.", "Changes locking, not the plan.", "Doesn't remove the lookup."]),

# ---------------- D3 tune (4)
Q('tune', 's', "You create a new logical server and leave automatic tuning at the Azure defaults. Which options are on for its databases?",
  ["FORCE_LAST_GOOD_PLAN only", "CREATE_INDEX and DROP_INDEX", "FORCE_LAST_GOOD_PLAN and CREATE_INDEX", "All three tuning options"],
  "A", "Azure defaults enable FORCE_LAST_GOOD_PLAN; CREATE_INDEX and DROP_INDEX are off.", source=AUTOTUNE,
  why=["The only default option.", "Both are off by default.", "CREATE_INDEX is off by default.", "Only one is on."]),
Q('tune', 'yn', "You maintain rowstore indexes. For each statement, select Yes if it is true.",
  ["ALTER INDEX ... REORGANIZE updates the index statistics.", "ALTER INDEX ... REBUILD updates the index statistics like a full scan.", "REORGANIZE is always an online operation."],
  "NYY", "Rebuild refreshes statistics as part of the work; reorganize doesn't, but it is always online.", source=REINDEX,
  why=["No: update statistics separately.", "Yes: a rebuild reads every row.", "Yes: it never takes long-term locks."]),
Q('tune', 's', "Reporting logins must never use more than 30% CPU on a SQL Server instance on an Azure VM. What should you configure?",
  ["Resource Governor with a pool and workload group", "A database scoped configuration for MAXDOP", "The cost threshold for parallelism setting", "A lower compatibility level for the database"],
  "A", "Resource Governor classifies sessions into workload groups whose pools cap CPU.", source=RG,
  why=["Caps CPU per group of sessions.", "Limits parallelism only.", "Changes when plans go parallel.", "Changes optimizer behaviour, not CPU caps."]),
Q('tune', 's', "After you raise a database's compatibility level from 140 to 150, which feature can start helping queries without code changes?",
  ["Batch mode on rowstore", "Optional parameter plan optimization", "DOP feedback", "Columnstore archive compression"],
  "A", "Batch mode on rowstore is an IQP feature enabled at level 150.", source=IQP,
  why=["Enabled at 150.", "Needs level 170.", "Needs level 160 and Query Store.", "A storage option, not IQP."]),

# ---------------- D4 agent (2)
Q('agent', 's', "Five maintenance jobs must all run at 01:30 every Sunday. You want to change their time in one place later. What should you do?",
  ["Create one schedule and attach it to all five jobs", "Create a separate schedule in each job", "Create an alert that starts the five jobs", "Make each job start when SQL Server Agent starts"],
  "A", "A schedule can be shared: sp_add_schedule once and sp_attach_schedule to each job.", source=CJOB,
  why=["Shared schedule, one place to change.", "Five places to update.", "Alerts respond to events, not times.", "Runs at Agent start, not on Sunday."]),
Q('agent', 's', "You want an operator emailed when free log space on a SQL Server VM drops under a threshold. Which alert type should you create?",
  ["A SQL Server performance condition alert", "A SQL Server event alert on severity 10", "A WMI event alert on job completion", "A job notification on step failure"],
  "A", "Performance condition alerts fire when a performance counter crosses a threshold.", source=AGALERTS,
  why=["Counter threshold alert.", "Severity 10 is informational and isn't a space check.", "WMI isn't needed for a counter.", "Only reacts to job outcomes."]),

# ---------------- D4 iac (3)
Q('iac', 's', "Before deploying a Bicep file to production, you want to see which resources it would create, change or delete. What should you run?",
  ["az deployment group what-if", "az deployment group validate", "az deployment group show", "az group export"],
  "A", "what-if previews the Create, Modify, Delete and NoChange results of a deployment.", source=WHATIF,
  why=["Previews each change.", "Checks syntax and validity only.", "Shows an existing deployment.", "Exports the current resources."]),
Q('iac', 'dd', "Complete the command to create a single database with the S0 service objective.\n```powershell\n{{1}} -ResourceGroupName rg-sales -ServerName sql-sales-01 `\n  -DatabaseName SalesDb {{2}} \"S0\"\n```",
  [["New-AzSqlDatabase", "New-AzSqlServer", "Set-AzSqlDatabase"], ["-RequestedServiceObjectiveName", "-Edition", "-ComputeGeneration"]],
  "AA", "New-AzSqlDatabase creates the database; -RequestedServiceObjectiveName sets its size, such as S0.", source=PSCREATE),
Q('iac', 's', "A resource group has a logical server, two databases and a storage account. You deploy a template that defines only the server and the databases in Complete mode. What happens to the storage account?",
  ["It is deleted", "It is left as it is", "It is moved to a new group", "The deployment is rejected"],
  "A", "Complete mode deletes resources in the group that aren't in the template; incremental mode leaves them.", source=WHATIF,
  why=["Complete mode removes resources not in the template.", "That's incremental mode.", "Deployments don't move resources.", "Complete mode is valid."]),

# ---------------- D4 jobs (2)
Q('jobs', 's', "An elastic job agent must run T-SQL on 50 Azure SQL databases. Which authentication method is recommended?",
  ["A user-assigned managed identity", "A system-assigned managed identity", "A SQL login stored in each target", "The server admin's SQL credentials"],
  "A", "Elastic jobs recommend Entra authentication with a user-assigned managed identity; system-assigned isn't supported.", source=EJOBS,
  why=["Recommended method.", "Not supported for elastic jobs.", "Works with credentials but isn't recommended.", "Breaks least privilege."]),
Q('jobs', 's', "An Azure Automation runbook must run T-SQL against an Azure SQL Database without storing a password. What should you configure?",
  ["The account's managed identity as a database user", "A Run As account with a certificate", "A SQL login saved as an Automation variable", "A shared access signature for the server"],
  "A", "Grant the Automation account's managed identity a contained user and connect with an access token.", source=AUTOSQL,
  why=["Passwordless token-based access.", "Run As accounts are retired.", "Stores a secret.", "SAS tokens are for storage, not SQL."]),

# ---------------- D5 hadr (3)
Q('hadr', 's', "A managed instance must recover from a regional outage. The business accepts 12 hours of downtime and up to 1 hour of data loss, and wants the lowest cost. What should you rely on?",
  ["Geo-restore from geo-redundant backups", "A failover group with a readable secondary", "Zone redundancy on the instance", "A Managed Instance link to SQL Server"],
  "A", "Geo-restore has about 12 hours RTO and 1 hour RPO and costs nothing extra beyond GRS backup storage.", source=MIBC,
  why=["Meets the targets at the lowest cost.", "Better than needed and more expensive.", "Doesn't cover a regional outage.", "Needs and pays for a SQL Server target."]),
Q('hadr', 's', "Which Azure SQL Database tier can't be made zone-redundant?",
  ["Standard (DTU)", "Premium (DTU)", "General Purpose (vCore)", "Business Critical (vCore)"],
  "A", "Basic and Standard use remote storage without a zone-redundant option.", source=HAZONE,
  why=["No zone redundancy for Standard.", "Supported.", "Supported, provisioned and serverless.", "Supported."]),
Q('hadr', 's', "You want to check that an application reconnects correctly after a local failover of its Azure SQL Database. What should you do?",
  ["Run Invoke-AzSqlDatabaseFailover", "Run ALTER DATABASE ... FORCE_FAILOVER_ALLOW_DATA_LOSS", "Restart the logical server in the portal", "Scale the database to a different tier"],
  "A", "Invoke-AzSqlDatabaseFailover triggers a user-initiated HA failover (at most once every 15 minutes).", source=HAZONE,
  why=["Tests HA failover directly.", "Fails over to a geo-secondary, losing data.", "A logical server can't be restarted.", "Scaling isn't a controlled failover test."]),

# ---------------- D5 backup (3)
Q('backup', 's', "A developer dropped a table in an Azure SQL Database 40 minutes ago. How does point-in-time restore help?",
  ["It restores to a new database on the same server", "It rolls back the existing database in place", "It restores the dropped table into the database", "It restores to a new server in another region"],
  "A", "PITR always creates a new database on the same server; copy the table back or swap names.", source=RECOVER,
  why=["New database, same server.", "Restores never overwrite the original.", "Restore works at database level.", "That's geo-restore."]),
Q('backup', 's', "A database's backup storage redundancy is set to ZRS. The team now wants to be able to geo-restore it. What must change?",
  ["Set backup storage redundancy to GRS or GZRS", "Configure a long-term retention policy", "Increase the PITR retention to 35 days", "Add a geo-secondary with geo-replication"],
  "A", "Geo-restore needs geo-redundant backup storage; the change applies to future backups.", source=BACKUPS,
  why=["Geo-restore requires geo-redundant backups.", "LTR retention doesn't enable geo-restore.", "Retention length isn't the issue.", "A replica isn't a backup option."]),
Q('backup', 'm2', "You back up a 900 GB database on a SQL Server VM to Azure Blob Storage by using backup to URL. Which two actions let the backup succeed and finish faster? Each correct answer is a complete solution.",
  ["Use a SAS credential so the backup uses block blobs", "Stripe the backup across several URLs", "Use a storage account key with a page blob", "Store the backup on premium page blob storage", "Set RETAINDAYS to control the blob size"],
  "AB", "Block blobs hold about 195 GB each, so a big backup needs a SAS credential and striping across URLs.", source=BKURL,
  why=["Block blobs support striping.", "Spreads the backup across blobs.", "Single page blob, no striping.", "Premium storage isn't supported.", "RETAINDAYS isn't supported for URL."]),

# ---------------- D5 repl (3)
Q('repl', 's', "You configure active geo-replication for an Azure SQL Database and then perform a planned failover. What must the application do?",
  ["Connect to the new primary's server name", "Nothing, because a listener redirects it", "Use ApplicationIntent=ReadOnly on writes", "Add the secondary as a failover partner"],
  "A", "Geo-replication has no listener; the primary moves to another server, so the connection must change.", source=GEOREP,
  why=["The endpoint changes.", "Listeners come with failover groups.", "Read-only intent can't write.", "Failover Partner isn't used by Azure SQL."]),
Q('repl', 's', "You deploy an Always On availability group on Azure VMs. You want client connections to follow failovers without an Azure Load Balancer or a distributed network name. How should you deploy the replicas?",
  ["In multiple subnets of the virtual network", "In one subnet inside an availability set", "In one subnet across availability zones", "In separate virtual networks without peering"],
  "A", "With replicas in multiple subnets the listener needs no load balancer or DNN.", source=AGVM,
  why=["No load balancer or DNN needed.", "Single subnet needs a VNN load balancer or DNN.", "Still a single subnet.", "Replicas must be able to talk to each other."]),
Q('repl', 's', "A log shipping secondary must allow read-only reporting queries between restores. How should you configure it?",
  ["Restore the logs in STANDBY mode", "Restore the logs WITH NORECOVERY", "Add a monitor server for the copy job", "Disconnect users after each restore"],
  "A", "STANDBY leaves the database readable between restores; NORECOVERY keeps it restoring.", source=LOGSHIP,
  why=["Readable between restores.", "Database stays in a restoring state.", "Monitors history; doesn't allow reads.", "Only relevant once STANDBY is used."]),
]
