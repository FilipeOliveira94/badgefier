from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 4"
CASE_NAME = "Northwind Freight"
CASE = """
**Overview.** Northwind Freight tracks parcels for retailers. Its tracking database is an Azure SQL Database in the Hyperscale tier.

**Current environment.**
- The Tracking database is 18 TB, provisioned with 8 vCores, in West US 2. It was created as Hyperscale with locally redundant backup storage and no high-availability replicas.
- Every morning at 09:00, 200 dashboard users run heavy read queries that slow down scanner writes.
- Last week the compatibility level was raised to 160, and a few queries got slower plans.

**Requirements.**
- Dashboard reads must run on compute separate from the writes, sized independently.
- Plan regressions must be corrected automatically, with no manual work.
- A weekly integrity check must run on the database.
- The on-call engineer must get an email when average CPU stays above 80% for 15 minutes.
- The database must survive an availability zone failure.
- Backups must also be kept in a paired region.
"""

QS = [
# ---------------- Case study (6)
Q('scale', 's', "How should you meet the requirement for the dashboard reads?",
  ["Add a named replica for them", "Add high-availability replicas to the primary", "Raise the primary to 16 vCores", "Move the database into an elastic pool"],
  "A", "Named replicas have their own compute size and endpoint, isolating reads from the primary.", case=True, source=HYPER,
  why=["Separate, independently sized compute for reads.", "HA replicas match the primary's size and exist for failover.", "Same compute shared by reads and writes.", "Pools share compute; no isolation."]),
Q('tune', 's', "Which setting meets the plan regression requirement?",
  ["FORCE_LAST_GOOD_PLAN set to on", "LEGACY_CARDINALITY_ESTIMATION set to on", "Query Store with capture mode set to NONE", "AUTO_UPDATE_STATISTICS_ASYNC set to on"],
  "A", "Automatic plan correction forces the last good plan when a regression is detected, and reverts if it doesn't help.", case=True, source=AUTOTUNE,
  why=["Detects and fixes regressions automatically.", "Changes estimates for every query, not just regressions.", "Stops collecting the data tuning needs.", "Changes when statistics update."]),
Q('tune', 's', "Which command should the weekly integrity job run against Tracking?",
  ["DBCC CHECKTABLE on each table WITH TABLOCK", "DBCC CHECKDB WITH PHYSICAL_ONLY", "DBCC CHECKDB WITH DATA_PURITY", "DBCC CHECKALLOC with no options"],
  "A", "DBCC CHECKDB isn't supported in Hyperscale; check tables one by one with CHECKTABLE.", case=True, source=CHECKDB,
  why=["The documented Hyperscale alternative.", "CHECKDB isn't supported in Hyperscale.", "CHECKDB isn't supported in Hyperscale.", "Checks allocation only."]),
Q('monitor', 's', "How should you meet the CPU notification requirement?",
  ["A metric alert with an action group", "A diagnostic setting for the Basic metrics", "An activity log alert with an action group", "A SQL Server Agent alert with an operator"],
  "A", "Azure Monitor metric alerts evaluate average CPU over a window and notify through action groups.", case=True, source=AZMON,
  why=["Built for threshold notifications.", "Sends the metrics somewhere to be kept; it notifies nobody.", "Reacts to operations on the resource, such as a deletion, not to a metric.", "Azure SQL Database has no SQL Server Agent."]),
Q('hadr', 's', "What must be true for Tracking to be zone-redundant?",
  ["Recreate it as zone-redundant with an HA replica", "It needs a failover group in another Azure region", "It needs its backup storage policy changed to GRS", "It needs zone redundancy switched on in place now"],
  "A", "Hyperscale zone redundancy is set at creation and needs at least one HA replica and zone-redundant backup storage.", case=True, source=HAZONE,
  why=["Recreate as zone-redundant with an HA replica.", "Covers a region, not zone HA.", "Doesn't make compute zone-redundant.", "Not possible after creation for Hyperscale."]),
Q('backup', 's', "How can you meet the backup requirement for Tracking?",
  ["Recreate it with geo-redundant backups", "Change the backup storage redundancy to GRS in the portal", "Configure a long-term retention policy with yearly backups", "Add a named replica in the paired region for backups"],
  "A", "Hyperscale backup storage redundancy can only be chosen when the database is created.", case=True, source=BACKUPS,
  why=["Redundancy is fixed at creation in Hyperscale.", "Not allowed for an existing Hyperscale database.", "LTR uses the same storage choice.", "Replicas aren't backups."]),

# ---------------- D1 deploy (3)
Q('deploy', 's', "Your company wants to use Azure Hybrid Benefit and reserved capacity for new Azure SQL databases. Which purchasing model must you use?",
  ["vCore", "DTU", "Basic", "eDTU"],
  "A", "Azure Hybrid Benefit and reservations are only available in the vCore model.", source=VCORE,
  why=["Supports AHB and reservations.", "No AHB or reservations.", "A DTU tier.", "Elastic pool DTUs; same limits."]),
Q('deploy', 's', "A trading app needs about 1 to 2 ms storage latency and In-Memory OLTP on a single Azure SQL Database under 1 TB. Which tier fits?",
  ["Business Critical", "General Purpose", "Hyperscale", "Basic"],
  "A", "Business Critical uses local SSD with 1 to 2 ms latency and supports In-Memory OLTP.", source=VCORE,
  why=["Local SSD and In-Memory OLTP.", "5 to 10 ms and no In-Memory OLTP.", "No In-Memory OLTP.", "Low performance tier."]),
Q('deploy', 's', "What must you install on an on-premises Windows server so its SQL Server instance appears in Azure as SQL Server enabled by Azure Arc?",
  ["The Connected Machine agent and the Azure extension for SQL Server", "The SQL IaaS Agent extension and the Azure Monitor agent only", "A self-hosted integration runtime and a gateway", "The Managed Instance link components for SQL Server"],
  "A", "Arc needs the Azure Connected Machine agent plus the Azure extension for SQL Server, with outbound HTTPS.", source=ARC,
  why=["The two required components.", "The IaaS extension is for Azure VMs.", "Used by data integration tools.", "For replication to Managed Instance."]),

# ---------------- D1 scale (2)
Q('scale', 's', "A table is partitioned by month. Each month you must move the oldest month to an archive table in seconds. What should you use?",
  ["ALTER TABLE ... SWITCH PARTITION", "ALTER PARTITION FUNCTION ... MERGE RANGE", "TRUNCATE TABLE ... WITH (PARTITIONS (1))", "ALTER PARTITION SCHEME ... NEXT USED"],
  "A", "Switching a partition is a metadata operation, so it completes almost instantly.", source=PART,
  why=["Metadata-only move.", "Joins two partitions of the same table; no rows leave it.", "As fast, but it deletes the rows instead of moving them.", "Names the filegroup for the next new partition; it moves no rows."]),
Q('scale', 's', "A SQL Server VM needs more data-file IOPS than one data disk provides, up to the VM's limit. What should you do?",
  ["Stripe data disks with Storage Spaces", "Put the data files on the temporary D: drive", "Turn on read/write caching for the data disk", "Use geo-redundant storage for the data disk"],
  "A", "Striping several disks adds their IOPS and throughput together up to the VM limit.", source=VMPERF,
  why=["Combines disk performance.", "Ephemeral; data would be lost.", "Not advised for SQL Server files.", "Not advised; use LRS."]),

# ---------------- D1 migrate (3)
Q('migrate', 's', "During an online DMS migration to SQL Managed Instance, you are ready to cut over. What should you do before you select Complete cutover?",
  ["Stop incoming transactions and take a tail-log backup", "Stop incoming transactions and detach the database", "Keep the app running and take a tail-log backup", "Stop incoming transactions and take a full backup"],
  "A", "Stop writes, take tail-log backups and wait until all backups show Restored, then complete the cutover.", source=MIGMI,
  why=["Ensures no changes are lost.", "The last changes are still missing in the backups that DMS restores.", "Changes made after that backup would be lost.", "DMS continues from the log backups, so it needs the tail of the log."]),
Q('migrate', 's', "Log Replay Service fails to find the backups for a database. The files are in nested subfolders inside one container folder. What should you change?",
  ["Use one flat folder per database", "Rename the files by date and type", "Convert the backups to BACPAC files", "Move the files to an Azure Files share"],
  "A", "LRS expects a separate flat folder per database; it reads headers, so file names don't matter.", source=LRS,
  why=["Required layout.", "File names don't matter.", "LRS uses native backups.", "LRS reads Blob Storage."]),
Q('migrate', 's', "You try to move a database between two managed instances, but the operation isn't allowed. Which condition explains it?",
  ["The database is in a failover group", "The database uses the full recovery model", "The instances are in different subscriptions", "The database has Query Store turned on"],
  "A", "Databases in a failover group or a Managed Instance link can't be copied or moved.", source=MICOPY,
  why=["A documented blocker.", "Normal for Managed Instance.", "Allowed within the same tenant.", "Not a blocker."]),

# ---------------- D2 auth (4)
Q('auth', 's', "Connected as the SQL admin, you run CREATE USER [maria@contoso.com] FROM EXTERNAL PROVIDER and it fails. What should you do?",
  ["Sign in with an Entra account first", "Run it in master instead of the user database", "Add WITH PASSWORD to the statement", "Grant the SQL admin ALTER ANY USER first"],
  "A", "Only Microsoft Entra-authenticated principals can create users for Entra identities.", source=LOGINS,
  why=["Entra users need an Entra-authenticated creator.", "Database users are created in the user database.", "Entra users have no SQL password.", "The admin already has the permission."]),
Q('auth', 's', "A database is geo-replicated. You want its users to work on the secondary after failover without creating anything on the secondary server. What kind of users should you create?",
  ["Contained database users", "Logins in master with users", "Users without login", "Application roles"],
  "A", "Contained users are stored in the database and replicate with it automatically.", source=LOGINS,
  why=["Replicate with the database.", "Logins must be recreated on the secondary.", "Can't be used to connect.", "Need a session to activate them."]),
Q('auth', 's', "Every new colleague needs a user name and a password on an Azure SQL logical server. The help desk must be able to create them there, and nothing more. Which server role should the help desk get?",
  ["##MS_LoginManager##", "##MS_DatabaseConnector##", "##MS_ServerStateManager##", "##MS_SecurityDefinitionReader##"],
  "A", "##MS_LoginManager## allows creating and managing logins.", source=LOGINS,
  why=["Manages logins.", "Connects to every database; it can't create logins.", "Reads server state and clears caches; it can't create logins.", "Reads security metadata, but can't change anything."]),
Q('auth', 'm2', "Which two Azure roles can enable Microsoft Entra-only authentication on a logical server? Each correct answer is a complete solution.",
  ["SQL Security Manager", "Contributor", "SQL Server Contributor", "SQL DB Contributor", "Reader"],
  "AB", "Owner, Contributor and SQL Security Manager can change it; SQL Server Contributor can't.", source=ENTRAONLY,
  why=["Has the azureADOnlyAuthentications actions.", "Has full management rights.", "Explicitly can't.", "Database scope only.", "Read only."]),

# ---------------- D2 protect (4)
Q('protect', 's', "You configure TDE with a customer-managed key for an Azure SQL Managed Instance. Which key type must you use?",
  ["An RSA key", "An AES-128 key", "A certificate in master", "A SAS token"],
  "A", "SQL Managed Instance requires an RSA key as the TDE protector.", source=TDEAZ,
  why=["Required for Managed Instance.", "Not supported as a protector.", "That's service-managed or VM TDE.", "Not a key."]),
Q('protect', 'yn', "You manage IP firewall rules for an Azure SQL logical server. For each statement, select Yes if it is true.",
  ["Database-level rules can be created only with T-SQL.", "You can create a database-level rule before any server-level rule exists.", "Server-level rules are stored in the master database."],
  "YNY", "Database-level rules are T-SQL only and need a first server-level rule; server rules live in master.", source=FIREWALL,
  why=["Yes: T-SQL only.", "No: a server-level rule must exist first.", "Yes: in sys.firewall_rules."]),
Q('protect', 's', "Branch offices connect over site-to-site VPN to a hub VNet. They must reach a logical server privately. A colleague suggests a VNet service endpoint. Why won't it work?",
  ["Service endpoints don't extend to on-premises", "Service endpoints only work for Managed Instance", "Service endpoints need a public IP on each client", "Service endpoints block the default port 1433"],
  "A", "VNet rules cover Azure subnets; on-premises ranges need IP rules or a private endpoint.", source=VNETRULE,
  why=["On-premises traffic isn't covered.", "They're for SQL Database servers.", "Not a requirement.", "They don't change ports."]),
Q('protect', 's', "In Always Encrypted, where should the column master key be kept so database administrators can't use it?",
  ["In Azure Key Vault", "In a database certificate", "In the server's certificate store", "In sys.column_master_keys"],
  "A", "The column master key lives outside the database, for example in Key Vault; the database stores only metadata.", source=AE,
  why=["Outside the database.", "The database must never hold the plaintext key; its admins could use it.", "A valid kind of store, but it belongs on the client machines, away from the DBAs.", "The view shows only where the key is kept, not the key itself."]),

# ---------------- D2 comply (3)
Q('comply', 's', "You need to capture inserted, updated and deleted values for the Shipments table on a managed instance so an ETL process can read them. What should you run first?",
  ["sys.sp_cdc_enable_db, then sys.sp_cdc_enable_table", "ALTER DATABASE SET CHANGE_TRACKING = ON only", "sp_set_session_context for the ETL login", "ALTER TABLE ... ENABLE CHANGE_TRACKING only"],
  "A", "CDC is enabled for the database and then per table; it keeps the changed values.", source=CDC,
  why=["Enables CDC.", "Change tracking keeps no values.", "Unrelated.", "Change tracking keeps no values."]),
Q('comply', 's', "Where can Azure SQL ledger store database digests automatically?",
  ["Confidential Ledger or immutable Blob Storage", "Microsoft Purview or Fabric OneLake", "Append-only ledger tables in the same database", "Log Analytics or Azure Event Hubs"],
  "A", "Automatic digest storage targets immutable storage or Azure Confidential Ledger.", source=LEDGERAZ,
  why=["Tamper-evident locations outside the database.", "Not destinations for digests, which need storage that nobody can alter.", "Whoever can tamper with the database could tamper with the digests, too.", "Destinations for audit records, not for digests."]),
Q('comply', 's', "Support agents see the phone numbers and email addresses of customers masked. Their team lead now has to call customers back and needs nothing more. What should you do?",
  ["Grant UNMASK on the Phone column", "Grant SELECT on the Phone column", "Grant UNMASK on the table's schema", "Grant UNMASK on the database"],
  "A", "UNMASK can be granted at column level, so only that column is revealed.", source=DDMAZ,
  why=["Reveals only that column.", "Lets the lead query the column, which stays masked.", "Reveals every masked column of every table in the schema.", "Reveals every masked column."]),

# ---------------- D3 monitor (2)
Q('monitor', 's', "Twenty databases share 8 vCores and slow each other down. Which view shows how close all of them together came to this limit in the last few minutes?",
  ["sys.dm_elastic_pool_resource_stats", "sys.dm_db_resource_stats", "sys.dm_db_wait_stats", "sys.resource_stats"],
  "A", "This DMV reports pool-level use relative to the pool limits.", source=DMVMON,
  why=["Pool-level usage.", "One database only.", "What the requests of one database waited for, not how much was used.", "One database per row, in 5-minute intervals."]),
Q('monitor', 's', "Which statement creates an Extended Events session in Azure SQL Database?",
  ["CREATE EVENT SESSION s1 ON DATABASE ...", "CREATE EVENT SESSION s1 ON SERVER ...", "CREATE TRACE s1 FOR DATABASE ...", "EXEC sp_trace_create @traceid OUTPUT, 0, ..."],
  "A", "Sessions in SQL Database are database-scoped and use ON DATABASE.", source=XE,
  why=["Database scope.", "Server scope isn't available there.", "Not valid syntax.", "SQL Trace isn't available there."]),

# ---------------- D3 query (4)
Q('query', 's', "You want to know which wait categories affect the most expensive queries over the last day. Which Query Store report should you open?",
  ["Query Wait Statistics", "Tracked Queries", "Queries With Forced Plans", "Overall Resource Consumption"],
  "A", "The Query Wait Statistics report shows top wait categories and the queries behind them.", source=QS,
  why=["Waits by category and query.", "Follows one query you pick.", "Lists forced plans only.", "Totals without waits per query."]),
Q('query', 's', "The session at the head of a blocking chain has had the status sleeping for ten minutes. What is the most likely cause?",
  ["The app left a transaction open", "The app reads its result set too slowly", "The query waits for a memory grant", "The session is rolling back its changes"],
  "A", "Sleeping means that the session runs nothing and waits for the next command from the app. It still blocks others when its transaction was never committed or rolled back.", source=BLOCK,
  why=["Classic orphaned transaction.", "The request would still be active, waiting for the client.", "The request would be suspended, as it has not finished.", "The status would be rollback, not sleeping."]),
Q('query', 's', "On a SQL Server VM, the missing index DMVs suggest twelve new indexes for one busy table. What should you do?",
  ["Review and consolidate them first", "Create all twelve with ONLINE = ON", "Create one index with all suggested columns", "Let automatic tuning create and test them"],
  "A", "Suggestions overlap and each index slows writes, so consolidate and test them.", source=IXGUIDE,
  why=["Avoids over-indexing.", "Online avoids blocking, but twelve overlapping indexes slow every write.", "One very wide index helps few queries and slows every write.", "Only Azure SQL Database creates indexes automatically, not SQL Server."]),
Q('query', 'yn', "You use Query Store in Azure SQL Database with readable secondary replicas. For each statement, select Yes if it is true.",
  ["Query Store is enabled by default for new databases.", "Query data from read workloads on replicas is sent to the primary's Query Store.", "Query Store can be enabled for tempdb."],
  "YYN", "Query Store is on by default; replica data flows to the primary; tempdb and master are excluded.", source=QS,
  why=["Yes: on by default in Azure SQL.", "Yes: one shared store on the primary.", "No: not for master or tempdb."]),

# ---------------- D3 tune (2)
Q('tune', 's', "Queries sometimes wait several seconds while statistics on a large table update during compilation. What should you enable?",
  ["AUTO_UPDATE_STATISTICS_ASYNC", "AUTO_CREATE_STATISTICS", "PERSIST_SAMPLE_PERCENT", "INCREMENTAL statistics"],
  "A", "Asynchronous updates let queries compile with existing statistics instead of waiting.", source=STATS,
  why=["Queries don't wait for updates.", "Creates missing statistics.", "Keeps a sample rate.", "Per-partition statistics."]),
Q('tune', 's', "An index rebuild on a large table won't finish in the 2-hour window. You want to continue it the next night from where it stopped. What should you use?",
  ["ALTER INDEX ... REBUILD WITH (RESUMABLE = ON)", "ALTER INDEX ... REORGANIZE WITH (LOB_COMPACTION = ON)", "ALTER INDEX ... DISABLE before the window", "DBCC DBREINDEX with a smaller fill factor"],
  "A", "A resumable rebuild can be paused and resumed later.", source=REINDEX,
  why=["Pause and resume.", "Not a rebuild and not resumable.", "Makes the index unusable.", "Deprecated and not resumable."]),

# ---------------- D4 agent (3)
Q('agent', 's', "Developers must create and manage only their own SQL Agent jobs on a managed instance. Which msdb role should they get?",
  ["SQLAgentUserRole", "SQLAgentOperatorRole", "db_owner in msdb", "sysadmin"],
  "A", "SQLAgentUserRole lets users manage the jobs they own.", source=MIAGENT,
  why=["Own jobs only.", "Can act on all jobs.", "Far too broad.", "Far too broad."]),
Q('agent', 's', "A job owned by a DBA who left the company now fails. Who can change the job owner?",
  ["A member of the sysadmin role", "Any member of SQLAgentUserRole", "The job's notification operator", "Any user with db_owner in msdb"],
  "A", "Only sysadmin members can change a job's owner.", source=CJOB,
  why=["Only sysadmin can reassign owners.", "Can't change ownership.", "Operators only receive messages.", "Not enough."]),
Q('agent', 'dd', "Complete the T-SQL so the operator DBA Team gets an email only when the job fails.\n```sql\nEXEC msdb.dbo.sp_update_job @job_name = N'Nightly ETL',\n  @notify_level_email = {{1}},\n  @notify_email_operator_name = N'{{2}}';\n```",
  [["2", "1", "3"], ["DBA Team", "AzureManagedInstance_dbmail_profile", "sysadmin"]],
  "AA", "notify_level_email 2 means on failure (1 success, 3 completion); the operator name is the recipient.", source=MIAGENT),

# ---------------- D4 iac (3)
Q('iac', 's', "You deploy a Bicep file from your laptop with az deployment group create. Last month, this reset a setting in production before anyone noticed. You want to keep using one command, but have the chance to stop it in time. Which option do you add?",
  ["--confirm-with-what-if", "--proceed-if-no-change", "--no-prompt", "--what-if"],
  "A", "--confirm-with-what-if (or -c) previews changes and prompts before deploying.", source=WHATIF,
  why=["Previews and prompts.", "Only works together with the preview option, to skip the question when nothing changes.", "Suppresses prompts.", "Lists the changes, but then ends without deploying."]),
Q('iac', 's', "An app uses the database SalesDb at sql-sales.database.windows.net. You write a Bicep file to create the same kind of database for testing. Which resource type do you declare for it?",
  ["Microsoft.Sql/servers/databases", "Microsoft.Sql/servers/elasticPools", "Microsoft.Sql/servers/restorableDroppedDatabases", "Microsoft.Sql/managedInstances/databases"],
  "A", "The address has no DNS zone ID, so it belongs to a logical server, not to a managed instance. A single database is the child resource type servers/databases of that server.", source=BICEP,
  why=["A database.", "An elastic pool.", "A deleted database that can still be restored; you can only read it.", "A database of a managed instance."]),
Q('iac', 's', "When you create a logical server with New-AzSqlServer, which parameter passes the SQL admin login and password?",
  ["-SqlAdministratorCredentials", "-ExternalAdminName", "-AdministratorLogin", "-AdministratorCredential"],
  "A", "The sample passes a PSCredential through -SqlAdministratorCredentials.", source=PSCREATE,
  why=["Takes the admin credential.", "Sets an Entra admin name.", "Used by New-AzSqlDatabaseImport, and it takes only the name.", "The parameter of New-AzSqlInstance, for a managed instance."]),

# ---------------- D4 jobs (2)
Q('jobs', 's', "An elastic job is scheduled for 02:00 while the team works in UTC+3. When does it run?",
  ["At 02:00 UTC", "At 02:00 UTC+3", "At the server's local time", "At the region's local time"],
  "A", "All elastic job dates and times are in UTC.", source=EJOBS,
  why=["Times are UTC.", "Local time isn't used.", "Not used.", "Not used."]),
Q('jobs', 's', "Target servers deny public network access. How can an elastic job agent still reach them?",
  ["Service-managed private endpoints for it", "A server firewall rule for 0.0.0.0", "A Hybrid Runbook Worker on each server", "VNet service endpoints on the job database"],
  "A", "Elastic jobs support service-managed private endpoints to target and output servers, each approved on the server.", source=EJOBS,
  why=["Reaches private servers.", "Doesn't override denied public access.", "Belongs to Azure Automation.", "Doesn't connect the agent."]),

# ---------------- D5 hadr (2)
Q('hadr', 's', "An on-premises SQL Server 2019 availability group needs a DR replica in Azure that you fully control. What should you add?",
  ["A secondary replica on an Azure VM", "A geo-secondary in SQL Database", "A failover group to a managed instance", "Geo-restore of nightly backups"],
  "A", "An Azure VM can join the existing group as an asynchronous replica over VPN or ExpressRoute.", source=AGVM,
  why=["Hybrid AG replica.", "Not compatible with SQL Server AGs.", "Failover groups are Azure-to-Azure.", "Not a replica."]),
Q('hadr', 's', "An operator ran an UPDATE without a WHERE clause on a database that has a failover group. Which recovery option should you use?",
  ["A point-in-time restore", "Forced failover to the secondary server", "Planned failover to the secondary server", "Geo-restore from the paired region"],
  "A", "Replicas receive the bad update too; PITR recovers to a moment before it.", source=RECOVER,
  why=["Goes back before the mistake.", "Secondary already has the bad change.", "Secondary already has the bad change.", "Older and loses more data."]),

# ---------------- D5 backup (3)
Q('backup', 's', "Which factor most affects how long a point-in-time restore of a large General Purpose database takes?",
  ["The amount of transaction log to replay", "The redundancy of the backup storage", "The long-term retention policy", "The length of the PITR retention period"],
  "A", "Recovery time depends on database size, compute size and the log activity to replay.", source=RECOVER,
  why=["Main factor.", "Decides where the copies are kept, not how long the replay takes.", "Keeps extra full backups, which a point-in-time restore doesn't use.", "Decides how far back you can go, not how long it takes."]),
Q('backup', 'm2', "Which two restore types can create the database on a different logical server? Each correct answer is a complete solution.",
  ["Long-term retention restore", "Geo-restore", "Point-in-time restore", "Deleted database restore", "Restore from a geo-secondary's PITR"],
  "AB", "LTR and geo-restore can target other servers; PITR and deleted-database restores use the same server.", source=RECOVER,
  why=["Any server in the subscription.", "Any server in any region.", "Same server only.", "Same server only.", "PITR isn't allowed on a geo-secondary."]),
Q('backup', 's', "A project ends and you delete its logical server. Months later, an auditor needs a database from a yearly LTR backup. Is it available?",
  ["Yes, LTR backups outlive the server", "No, LTR backups go with the server", "Only if the server is restored first", "Only if geo-replication was enabled"],
  "A", "Deleting a server or database doesn't delete LTR backups; restore them to another server.", source=LTR,
  why=["LTR backups remain.", "They aren't deleted.", "Deleted servers can't be restored.", "Unrelated."]),

# ---------------- D5 repl (4)
Q('repl', 's', "Reports should connect to the readable secondary of a SQL Database failover group and follow it after failover. Which connection settings should they use?",
  ["<fog>.secondary.database.windows.net with ApplicationIntent=ReadOnly", "<primary-server>.database.windows.net with ApplicationIntent=ReadOnly", "<secondary-server>.database.windows.net with ApplicationIntent=ReadOnly", "<fog>.database.windows.net with ApplicationIntent=ReadOnly"],
  "A", "The read-only listener routes ReadOnly connections to the secondary.", source=FOGDB,
  why=["Read-only listener.", "Reads from a local replica of the primary, where its tier has one.", "Right until a failover; then this server holds the primary.", "The read-write listener leads to the primary server, whatever the intent."]),
Q('repl', 's', "You add a geo-secondary for a Business Critical database. Which service tier must the secondary use?",
  ["The same tier as the primary", "Any tier with enough storage", "General Purpose to save costs", "Hyperscale for faster seeding"],
  "A", "Primary and secondary must be in the same service tier; matching compute is strongly recommended.", source=GEOREP,
  why=["Same tier required.", "Tiers must match, whatever the storage.", "Different tier.", "Different tier."]),
Q('repl', 's', "You create a failover group for your production databases in Azure SQL Database. Which failover policy does Microsoft recommend?",
  ["Customer managed", "Microsoft managed", "Service managed", "Platform managed"],
  "A", "Customer managed (manual in PowerShell and the CLI) is recommended, as you decide when to fail over. Microsoft-managed failover waits at least one hour and covers only widespread outages of a region.", source=FOGDB,
  why=["Recommended; you control failover.", "Region-wide, after a grace period.", "A term for TDE keys that Azure holds, not a failover policy.", "A term for disk encryption keys, not a failover policy."]),
Q('repl', 's', "Which quorum witness do the Azure portal and quickstart deployments of availability groups on Azure VMs configure?",
  ["Cloud witness", "Disk witness", "File share witness", "No witness"],
  "A", "Automated deployments use a cloud witness in Azure Storage.", source=AGVM,
  why=["Used by automated options.", "Needs shared disks.", "Manual option.", "Not recommended."]),
]
