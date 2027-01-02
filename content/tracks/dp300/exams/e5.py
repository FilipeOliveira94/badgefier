from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 5"
CASE_NAME = "Adatum Manufacturing"
CASE = """
**Overview.** Adatum Manufacturing has a head office and 15 factories. It plans to keep its databases on-premises for now and use Azure for management and disaster recovery.

**Current environment.**
- Head office: SQL Server 2022 Enterprise (latest cumulative update) in a two-replica Always On availability group. The group holds the ERP and Quality databases.
- Factories: SQL Server 2019 Standard instances with perpetual licenses.
- An ExpressRoute circuit connects the head office to a hub virtual network in Azure.

**Requirements.**
- Factory servers must move to monthly licensing billed through Azure, without migrating any database.
- Both databases in the head-office availability group must replicate to one Azure SQL Managed Instance through a single link, and fail back after a disaster.
- The Azure DR copy is passive; its SQL licensing cost must be as low as possible.
- Head-office DBAs must sign in to SQL Server with Microsoft Entra accounts.
- Nightly full backups of the head-office databases must be written straight to Azure Blob Storage.
- The replication traffic must stay on the private network.
"""

QS = [
# ---------------- Case study (6)
Q('deploy', 's', "How should you meet the licensing requirement for the factory servers?",
  ["Azure Arc pay-as-you-go licensing", "Register them with the SQL IaaS Agent extension", "Move their databases to an elastic pool", "Buy Software Assurance for the perpetual licenses"],
  "A", "SQL Server enabled by Azure Arc supports pay-as-you-go licensing billed through Azure for SQL Server 2012 and later.", case=True, source=ARC,
  why=["Monthly billing through Azure, no migration.", "Only for SQL Server on Azure VMs.", "That's a migration.", "Not monthly billing through Azure."]),
Q('repl', 's', "After a disaster, you fail over the link. ERP is online in Azure, but an app that connects through the availability group listener can't reach it. What should you do?",
  ["Put the managed instance's address in its connection string", "Add MultiSubnetFailover=True to its connection string", "Move the listener to the managed instance", "Switch the app to the failover group's listener"],
  "A", "The link doesn't redirect clients. After a failover, you change the connection strings to the host name of the managed instance, and change them again after you fail back.", case=True, rev=2,
  source=MI + "managed-instance-link-disaster-recovery",
  why=["Apps have to be redirected by hand.", "Speeds up connections through the listener, which still leads to the head office.", "The listener belongs to the availability group at the head office and can't move to a managed instance.", "A failover group and its listeners join two managed instances, not SQL Server and an instance."]),
Q('hadr', 's', "How can you keep SQL licensing costs low for the passive managed instance?",
  ["A license-free passive DR replica", "Stop the managed instance whenever it's idle", "Choose the smallest instance pool possible", "Use the DTU purchasing model for the instance"],
  "A", "A passive DR secondary that serves no workload has no SQL Server licensing charge for its vCores.", case=True, source=MILINK,
  why=["License-free passive replica.", "Not supported while linked.", "Doesn't remove licensing charges.", "Managed Instance has no DTU model."]),
Q('auth', 's', "What do you need to enable Microsoft Entra authentication for the head-office SQL Server 2022 instances?",
  ["Connect the instances to Azure Arc", "Install the SQL IaaS Agent extension", "Upgrade them to SQL Server 2025", "Enable Entra-only on a logical server"],
  "A", "Arc-enabled SQL Server 2022 and later support Microsoft Entra authentication.", case=True, source=ARC,
  why=["Arc provides Entra authentication on-premises.", "For Azure VMs only.", "SQL Server 2022 is enough.", "Applies to Azure SQL, not these servers."]),
Q('backup', 's', "You plan to stripe each nightly backup across several blobs. Which credential should the backups use?",
  ["A SAS credential named after the container URL", "A credential that holds the storage account key", "The SQL Server service account's Entra identity", "A database scoped credential in each database"],
  "A", "A SAS credential uses block blobs, which allow striping; an account key writes a single page blob.", case=True, source=BKURL,
  why=["Block blobs and striping.", "Page blobs, no striping.", "Not supported for SQL Server 2022 backup to URL.", "Backup to URL uses a server credential."]),
Q('hadr', 's', "How must the link connect to the managed instance to meet the network requirement?",
  ["Through the instance's VNet-local endpoint over ExpressRoute", "Through the instance's public endpoint on port 3342", "Through a private endpoint created for the instance", "Through an Azure Load Balancer in the hub network"],
  "A", "The link uses the VNet-local endpoint only; public and private endpoints can't carry it.", case=True, source=MILINK,
  why=["Only supported path, and private.", "Public endpoint can't be used for the link.", "Private endpoints can't be used for the link.", "Not part of the link design."]),

# ---------------- D1 deploy (2)
Q('deploy', 's', "You need Always Encrypted with Intel SGX enclaves in Azure SQL Database. Which hardware must the database use?",
  ["DC-series", "Standard-series", "Premium-series", "Fsv2-series"],
  "A", "SGX enclaves need DC-series hardware; other hardware uses VBS enclaves.", source=VCORE,
  why=["Has Intel SGX.", "Uses VBS enclaves.", "Hyperscale hardware without SGX.", "Retired."]),
Q('deploy', 's', "A development managed instance is used only during office hours. How can you cut its cost outside those hours?",
  ["Stop it overnight", "Scale it to 1 vCore every evening", "Move it to an instance pool each night", "Pause it with the serverless setting"],
  "A", "A stopped managed instance bills only for storage.", source=MIOV,
  why=["Only storage is billed while stopped.", "Not a valid size.", "Not a nightly operation.", "Serverless is a SQL Database option."]),

# ---------------- D1 scale (3)
Q('scale', 's', "You want serverless compute for a Hyperscale database on premium-series hardware. What happens?",
  ["It isn't supported; use standard-series", "It works with up to 128 vCores", "It works only in elastic pools", "It works if zone redundancy is off"],
  "A", "Serverless is supported only on standard-series (Gen5) hardware.", source=HYPER,
  why=["Serverless needs standard-series.", "Not supported.", "Not supported.", "Not related."]),
Q('scale', 's', "100 databases use 0.5 vCores each on average. At most 20 peak at once, at 4 vCores each. How many vCores does Microsoft's formula give for the elastic pool?",
  ["80", "50", "400", "130"],
  "A", "Pool size = MAX(100 × 0.5, 20 × 4) = MAX(50, 80) = 80 vCores.", source=POOL,
  why=["The larger of 50 and 80.", "Covers the average, not the peaks.", "Sizes every database for its peak.", "Adds the average and the peaks; the formula takes the larger of the two."]),
Q('scale', 's', "You choose a VM size for a production SQL Server OLTP workload and want the best price-performance. Which series does Microsoft suggest?",
  ["Ebdsv5", "Dsv3", "Bsv2", "Fsv2"],
  "A", "Memory-optimized Ebdsv5 gives the best price-performance for most production SQL workloads.", source=VMPERF,
  why=["Recommended series.", "General purpose, less memory.", "Burstable, not for production SQL.", "Compute optimized, little memory."]),

# ---------------- D1 migrate (3)
Q('migrate', 's', "You loaded data into a new Azure SQL Database and are ready to switch the application. What should you do right after the load?",
  ["Update statistics", "Shrink the database files", "Drop all nonclustered indexes", "Lower the compatibility level"],
  "A", "Post-migration guidance is to update statistics, with a full scan, before testing.", source=MIGDB,
  why=["Accurate plans after loading.", "Not advised.", "Hurts query performance.", "Not a recommended step."]),
Q('migrate', 's', "You need to copy an Azure SQL Database to a server in another subscription of the same tenant. Which method supports this?",
  ["T-SQL CREATE DATABASE ... AS COPY OF", "The Copy button in the Azure portal", "New-AzSqlDatabaseCopy in PowerShell", "az sql db copy in the Azure CLI"],
  "A", "Only T-SQL supports cross-subscription database copy (with matching logins on both servers).", source=DBCOPY,
  why=["Supported with conditions.", "Not across subscriptions.", "Not across subscriptions.", "Not across subscriptions."]),
Q('migrate', 's', "A Log Replay Service migration in continuous mode has been running for 30 days. What happens next?",
  ["The job is cancelled automatically", "The migration completes automatically", "It keeps running until you stop it", "It switches to autocomplete mode"],
  "A", "One LRS job can run for at most 30 days; then it's cancelled.", source=LRS,
  why=["The 30-day limit.", "Continuous mode needs a manual cutover.", "Limited to 30 days.", "Modes don't switch."]),

# ---------------- D2 auth (3)
Q('auth', 's', "After restoring a database to a new SQL Server VM, user Sales_App exists in the database but can't log in, though a login with that name exists. What should you run?",
  ["ALTER USER Sales_App WITH LOGIN = Sales_App", "ALTER USER Sales_App WITH NAME = Sales_App", "ALTER LOGIN Sales_App ENABLE", "GRANT CONNECT TO Sales_App"],
  "A", "The user is orphaned: its SID doesn't match the new login. ALTER USER ... WITH LOGIN remaps it.", source=LOGINS,
  why=["Remaps the orphaned user.", "Only sets the name of the user; the SIDs still differ.", "The login works; it isn't linked to the user.", "The permission is there; no login is linked to the user."]),
Q('auth', 's', "DBAs are in the Entra group sql-dbas. They must sign in to a managed instance as a server-level principal. What should you run in master?",
  ["CREATE LOGIN [sql-dbas] FROM EXTERNAL PROVIDER", "CREATE USER [sql-dbas] FROM EXTERNAL PROVIDER", "CREATE LOGIN [sql-dbas] FROM WINDOWS", "CREATE LOGIN [sql-dbas] WITH PASSWORD = ..."],
  "A", "Entra server principals are created with CREATE LOGIN ... FROM EXTERNAL PROVIDER.", source=CUSER,
  why=["Entra login for the group.", "Creates a user inside one database, not a server-level principal.", "For Windows groups of a domain, not for Entra groups.", "Creates a SQL login with its own password, not one for an Entra group."]),
Q('auth', 's', "A release pipeline deploys schema changes (tables, views, procedures) but never changes permissions or reads data. Which fixed role fits best?",
  ["db_ddladmin", "db_owner", "db_securityadmin", "db_accessadmin"],
  "A", "db_ddladmin can run DDL without managing security or reading data.", source=LOGINS,
  why=["DDL rights only.", "Full control.", "Manages permissions.", "Decides which logins get into the database; it can't change tables."]),

# ---------------- D2 protect (4)
Q('protect', 's', "The TDE protector of a logical server is a key in your company's key vault. A policy asks for a new key every year. Who has to take care of that?",
  ["You do, in Key Vault or Managed HSM", "Microsoft does, as part of the service", "Azure SQL does, by adding a key version", "A DBA does, with a T-SQL statement"],
  "A", "With BYOK you control rotation of the protector in Key Vault or Managed HSM.", source=TDEAZ,
  why=["Customer controls rotation.", "True only when TDE uses the service-managed certificate.", "It can switch to a new version by itself, but it never creates one in your vault.", "The key is in the vault, and T-SQL can't change it there."]),
Q('protect', 's', "A network admin creates a private endpoint for your logical server. Connections still fail. What must happen next?",
  ["Approve the pending connection", "Add the endpoint's IP to the server firewall", "Enable Allow Azure services on the server", "Create a database-level firewall rule"],
  "A", "The SQL admin approves or rejects private endpoint connections on the server.", source=PE,
  why=["Pending connections need approval.", "Firewall rules don't apply to private endpoints.", "Unrelated and too broad.", "Unrelated."]),
Q('protect', 's', "You must encrypt an existing column with Always Encrypted without moving the data out of the database. What makes that possible?",
  ["Secure enclaves", "Deterministic keys", "TDE", "Masking"],
  "A", "Enclaves allow in-place encryption, re-encryption and decryption with ALTER TABLE.", source=AEENC,
  why=["In-place encryption.", "Still needs client-side round trips.", "Different feature.", "Not encryption."]),
Q('protect', 's', "You add a server-level IP rule, but a client can't connect for a few minutes. How do you make the change take effect sooner?",
  ["Run DBCC FLUSHAUTHCACHE", "Restart the logical server", "Recreate the database", "Disable TDE briefly"],
  "A", "Rule changes can take up to five minutes; DBCC FLUSHAUTHCACHE refreshes the cache.", source=FIREWALL,
  why=["Refreshes the cache.", "Not possible.", "Destructive.", "Unrelated."]),

# ---------------- D2 comply (3)
Q('comply', 's', "You want Microsoft Defender for SQL on every Azure SQL server in a subscription, including servers created later. How should you enable it?",
  ["At the subscription level in Defender for Cloud", "On each database's Security page one by one", "With an elastic job that runs on every server", "With a server-level audit to Log Analytics"],
  "A", "Enabling the plan at subscription level covers all current and future servers.", source=DEFENDER,
  why=["Covers new servers too.", "Misses new servers.", "Not how Defender is enabled.", "Auditing isn't Defender."]),
Q('comply', 's', "A web app opens every database connection with the same SQL user. Each customer must see only its own rows. How should the RLS predicate find out whose request it is?",
  ["Read SESSION_CONTEXT(N'TenantId') set by the app", "Read USER_NAME() of the current user", "Read HOST_NAME() of the client connection", "Read ORIGINAL_LOGIN() of the connection"],
  "A", "With a shared login the app sets the tenant with sp_set_session_context and the predicate reads it.", source=RLS,
  why=["Works with a shared login.", "Returns the same user for every customer.", "Returns the name of the web server, which is the same for all customers.", "Returns the same login for every customer."]),
Q('comply', 's', "A mobile app syncs offline data. It only needs to know which rows changed since its last sync, not their old values. What should you enable?",
  ["Change tracking", "Change data capture", "Temporal tables", "Ledger tables"],
  "A", "Change tracking records which rows changed, with little overhead, for sync scenarios.", source=CT,
  why=["Lightweight row change info.", "Keeps full values; more overhead.", "Keeps full history.", "Proves integrity."]),

# ---------------- D3 monitor (3)
Q('monitor', 's', "A deadlock metric alert fires many times a day, but the app retries every deadlock successfully. What should you do?",
  ["Remove or raise the alert; it's only noise", "Enable Microsoft Entra-only authentication", "Move the database to Business Critical", "Turn off Query Store for the database"],
  "A", "Deadlock alerts are noisy when the app expects and handles deadlocks.", source=AZMON,
  why=["Avoids alert fatigue.", "Unrelated.", "Doesn't stop deadlocks.", "Unrelated."]),
Q('monitor', 's', "Every Friday your team reviews that week's deadlock graphs from an Azure SQL Database. How does Microsoft recommend collecting them?",
  ["Create your own deadlock event session to event_file", "Read the built-in dl session with fn_xe_file_target_read_file", "Query sys.dm_tran_locks every few seconds", "Enable trace flag 1222 on the logical server"],
  "A", "A custom session for xml_deadlock_report to an event file is the safe approach; reading the built-in dl session can exhaust memory in master.", source=AZDL, rev=2,
  why=["Recommended capture method.", "Warned against: memory errors.", "Shows current locks only.", "Trace flags aren't available."]),
Q('monitor', 's', "On a SQL Server VM you need to choose a max server memory value. Which counter should you watch to leave enough memory for the OS?",
  ["Memory\\Available Bytes", "Process(sqlservr)\\Working Set", "SQLServer:Buffer Manager\\Page life expectancy", "SQLServer:Memory Manager\\Target Server Memory (KB)"],
  "A", "Available Bytes shows how much memory is left for Windows once SQL Server takes its share.", source=VMPERF,
  why=["Free memory for the OS.", "The memory that SQL Server uses now, not what is left.", "How long pages stay in the buffer pool; it says nothing about Windows.", "What SQL Server would like to use, not what is left."]),

# ---------------- D3 query (4)
Q('query', 's', "A query from a reporting tool slows an Azure SQL Database to a crawl whenever someone starts it. You can't change the tool, and nobody needs this query. What can you use?",
  ["An ABORT_QUERY_EXECUTION hint", "A forced plan in Query Store", "A MAXDOP 1 hint in Query Store", "A RECOMPILE hint in Query Store"],
  "A", "With the ABORT_QUERY_EXECUTION hint in Query Store, the database refuses to run that one query. Other hints change how a query runs, not whether it runs.", source=QSHINT,
  why=["Blocks that query only.", "Fixes the plan, but the query would still run.", "The query would still run, only on one processor.", "The query would still run, with a new plan each time."]),
Q('query', 's', "An actual execution plan shows 120 estimated rows but 4 million actual rows from one table that just had a large load. What is the likely cause?",
  ["Out-of-date statistics", "A small memory grant", "A fragmented index", "A missing index"],
  "A", "Large estimate errors after big loads usually mean statistics are stale.", source=STATS,
  why=["Statistics don't reflect new rows.", "A result of the low estimate, not its cause.", "More pages to read; the estimate comes from statistics, not from pages.", "The scan would be slow, but the row estimate could still be right."]),
Q('query', 's', "On a managed instance, report readers block writers, and writers block readers. The report code can't be changed. Which database setting helps?",
  ["READ_COMMITTED_SNAPSHOT ON", "ALLOW_SNAPSHOT_ISOLATION ON", "DELAYED_DURABILITY = FORCED", "AUTO_UPDATE_STATISTICS_ASYNC ON"],
  "A", "RCSI gives readers the last committed version, so readers and writers don't block each other.", source=BLOCK,
  why=["Row versioning for reads.", "Only helps sessions that ask for snapshot isolation in their code.", "Shortens commits; readers still wait for locks.", "Queries stop waiting for statistics, not for locks."]),
Q('query', 's', "OrderDate is a datetime2 column. A query with WHERE YEAR(OrderDate) = 2026 scans the index on it. Which predicate returns the same rows and can use an index seek?",
  ["OrderDate >= '2026-01-01' AND OrderDate < '2027-01-01'", "DATETRUNC(year, OrderDate) = '2026-01-01'", "DATEPART(year, OrderDate) = 2026", "OrderDate BETWEEN '2026-01-01' AND '2026-12-31'"],
  "A", "A range on the bare column is SARGable and can use an index seek; functions on the column prevent it.", source=IXGUIDE,
  why=["SARGable range.", "Right rows, but a function on the column still forces a scan.", "Function on the column.", "Can seek, but misses the orders of December 31 after midnight."]),

# ---------------- D3 tune (4)
Q('tune', 's', "You want every database on a logical server to use the same automatic tuning options, set in one place. What should you do?",
  ["Set them on the server and inherit", "Set the options in each database's Query Store", "Use an elastic job that sets them each night", "Set them in each database's compatibility level"],
  "A", "Configuring the server and letting databases inherit is the recommended method.", source=AUTOTUNE,
  why=["One place, inherited.", "Not where tuning is set.", "Unnecessary.", "Unrelated setting."]),
Q('tune', 'm2', "Which two IQP features need Query Store to be enabled? Each correct answer is a complete solution.",
  ["DOP feedback", "CE feedback", "Batch mode on rowstore", "Scalar UDF inlining", "Table variable deferred compilation"],
  "AB", "DOP feedback and CE feedback persist their learning in Query Store.", source=IQP,
  why=["Needs Query Store.", "Needs Query Store.", "Doesn't need it.", "Doesn't need it.", "Doesn't need it."]),
Q('tune', 's', "After a database moved to compatibility level 160, many queries of a vendor app expect far fewer rows than they get, and choose slow plans. Before, they didn't. You can't change the code and want to keep the level. What can you do?",
  ["Set LEGACY_CARDINALITY_ESTIMATION = ON", "Set PARAMETER_SNIFFING = OFF", "Set OPTIMIZE_FOR_AD_HOC_WORKLOADS = ON", "Set QUERY_OPTIMIZER_HOTFIXES = ON"],
  "A", "The database scoped configuration switches that database to the legacy estimator.", source=DBSCOPED,
  why=["Per-database legacy CE.", "Plans then use average values; the new estimation model stays.", "Saves plan cache memory; estimates stay the same.", "Turns on later optimizer fixes, not the earlier model."]),
Q('tune', 's', "You plan to scale a managed instance to more vCores. What should you avoid during the operation?",
  ["Long-running transactions", "Read-only queries from reporting users", "Query Store data being written to disk", "Backups taken by the automated service"],
  "A", "Scaling ends with a brief switch; long-running transactions and active connections are interrupted.", source=SCALE,
  why=["Would be rolled back.", "Can reconnect.", "Normal operation.", "Managed by the service."]),

# ---------------- D4 agent (3)
Q('agent', 's', "You try to change a SQL Server Agent property on a managed instance with sp_set_agent_properties. What happens?",
  ["Nothing; settings are read-only", "It works but needs an instance restart", "It works only from the Azure portal", "It works only for jobs owned by sysadmin"],
  "A", "On Managed Instance Agent is always running and its settings are read-only.", source=MIAGENT,
  why=["Settings are read-only.", "Not supported at all.", "Not supported.", "Not supported."]),
Q('agent', 's', "On a SQL Server VM, an operator must get an email as soon as someone creates or drops a table. Which type of SQL Server Agent alert reacts to this?",
  ["WMI event alert", "Performance condition alert", "Severity-based event alert", "Error number event alert"],
  "A", "Agent can listen to WMI events, and SQL Server publishes DDL changes as such events. The other alert types react to logged errors and to performance counters.", source=AGALERTS,
  why=["Responds to WMI events.", "Watches a counter, such as free log space.", "Reacts to logged errors of one severity.", "Creating a table raises no error that gets logged."]),
Q('agent', 's', "On a SQL Server VM, a cleanup job slows down the users. They work in shifts that change from week to week, and nobody tells you when. Which schedule type fits?",
  ["Start whenever the CPUs become idle", "Start automatically when Agent starts", "One time, on Sunday at 03:00", "Recurring, every night at 03:00"],
  "A", "The CPU idle schedule type starts jobs when the CPUs become idle (not available on Managed Instance).", source=SCHED,
  why=["Runs at idle times.", "Runs after a restart, not in the quiet periods.", "Runs once, and the server may be busy then.", "Some nights the server is busy at that time."]),

# ---------------- D4 iac (3)
Q('iac', 'dd', "Complete the Bicep file so the admin password stays secret and the database is created on the server.\n```bicep\n@{{1}}()\nparam adminPassword string\n\nresource db 'Microsoft.Sql/servers/databases@2022-05-01-preview' = {\n  {{2}}: sqlServer\n  name: 'ErpDb'\n  location: location\n}\n```",
  [["secure", "sensitive", "hidden"], ["parent", "scope", "dependsOn"]],
  "AA", "@secure() hides the parameter value; parent makes the database a child of the server.", source=BICEP),
Q('iac', 's', "An office with one fixed public IP address must reach the databases of a logical server. Which Azure CLI command allows this?",
  ["az sql server firewall-rule create", "az sql server conn-policy update", "az sql server outbound-firewall-rule create", "az sql server vnet-rule create"],
  "A", "az sql server firewall-rule create adds an IP range to the server.", source=CLICREATE,
  why=["Server IP rule.", "Chooses between proxy and redirect connections; it lets nobody in.", "Lists the places that the server itself may connect to.", "Lets in a subnet of an Azure virtual network, not a public IP address."]),
Q('iac', 's', "A resource group has 750 entries in its deployment history and your pipeline deploys again. What happens?",
  ["Older deployments are deleted automatically", "The new deployment fails with a quota error", "The history is exported to a storage account", "The resource group becomes read-only"],
  "A", "Above 700 entries, Azure Resource Manager deletes the oldest ones, down to 600. The limit of 800 is hard: a deployment fails there, which happens only if the cleanup can't run or keep up.", source="https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/deployment-history-deletions", rev=2,
  why=["The cleanup starts above 700.", "That happens at the limit of 800.", "Not exported.", "Not locked."]),

# ---------------- D4 jobs (2)
Q('jobs', 's', "An elastic job agent on the JA100 tier targets 300 databases at once. What happens to the extra targets?",
  ["They wait in a queue", "They are skipped for this execution", "The job fails with a capacity error", "They run on another job agent"],
  "A", "Targets beyond the tier's concurrency limit are queued.", source=EJOBS,
  why=["Queued.", "Not skipped.", "Doesn't fail.", "No automatic spillover."]),
Q('jobs', 's', "An elastic job collects sys.dm_db_resource_stats from every database. How do you keep the results in one place?",
  ["Set the job step's output to a table", "Read jobs.job_executions afterward", "Enable auditing on every target", "Write the results to the job log file"],
  "A", "A job step can write its result set to a table in an output database.", source=EJOBSQL,
  why=["Collects results centrally.", "Status only, no results.", "Unrelated.", "Not a feature."]),

# ---------------- D5 hadr (1)
Q('hadr', 's', "What downtime does zone redundancy typically give a managed instance when one zone fails?",
  ["Less than 30 seconds, no data loss", "About 12 hours, up to 1 hour lost", "About 60 seconds, a little data lost", "About 1 hour, no data loss"],
  "A", "Zone-redundant HA typically recovers in under 30 seconds with an RPO of zero.", source=MIBC,
  why=["Zone-redundant HA figures.", "Geo-restore figures.", "Failover group figures.", "Not a published figure."]),

# ---------------- D5 backup (3)
Q('backup', 'yn', "You review automated backups in Azure SQL Database. For each statement, select Yes if it is true.",
  ["A Basic database can keep point-in-time backups for 35 days.", "Differential backups can run every 12 or 24 hours.", "Hyperscale databases use storage snapshots instead of full backups."],
  "NYY", "Basic is limited to 7 days; differential frequency is 12 or 24 hours; Hyperscale uses snapshots.", source=BACKUPS,
  why=["No: Basic allows 1 to 7 days.", "Yes: configurable.", "Yes: snapshot-based."]),
Q('backup', 's', "You geo-restore a database after a regional outage. Why might the newest transactions be missing?",
  ["Geo-replication of backups is asynchronous", "Geo-restore uses only full backups", "Geo-restore skips transaction log backups", "The restore drops any active sessions"],
  "A", "Backups replicate to the paired region asynchronously, so the latest changes may not have arrived.", source=RECOVER,
  why=["Latency in GRS replication.", "Uses the latest replicated backups.", "Logs are used.", "Unrelated."]),
Q('backup', 's', "You want a point-in-time restore of a geo-secondary database to look at yesterday's data. What happens?",
  ["It isn't allowed; restore from the primary", "It restores to a new database on that server", "It restores in place over the secondary", "It restores into the primary database"],
  "A", "PITR can't run on a geo-secondary; restore the primary to a new database instead.", source=RECOVER,
  why=["Not supported on secondaries.", "Not supported.", "Restores never overwrite.", "Restores never overwrite."]),

# ---------------- D5 repl (3)
Q('repl', 's', "How many readable geo-secondaries can one Azure SQL Database have with active geo-replication?",
  ["Up to four", "Only one", "Up to eight", "Up to thirty"],
  "A", "Active geo-replication supports up to four secondaries per primary.", source=GEOREP,
  why=["Documented limit.", "Too few.", "Too many.", "That's Hyperscale named replicas."]),
Q('repl', 's', "Your FCI on Azure VMs is in a single subnet. Which connectivity option does Microsoft recommend for faster failover and no load balancer?",
  ["Distributed network name", "Virtual network name with a load balancer", "Azure Traffic Manager profile", "Public IP on each node"],
  "A", "A DNN gives faster failover with no load balancer to manage or pay for.", source=FCIVM,
  why=["Recommended.", "Needs a load balancer.", "Not for cluster connections.", "Insecure, not a cluster name."]),
Q('repl', 'm2', "Which two statements about failover groups on Azure SQL Managed Instance are true? Each correct answer is a complete solution.",
  ["All user databases on the instance are replicated", "Logins must be recreated on the secondary with the same SIDs", "The secondary must be in the same region", "You can create several failover groups per instance", "msdb jobs replicate to the secondary"],
  "AB", "The group replicates all user databases; system databases (logins, jobs) aren't replicated.", source=FOGMI,
  why=["Whole instance's user databases.", "master isn't replicated.", "Must be another region.", "Only one per instance.", "msdb isn't replicated."]),
]
