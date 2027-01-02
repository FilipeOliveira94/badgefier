from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 2"
CASE_NAME = "Wingtip Tickets"
CASE = """
**Overview.** Wingtip Tickets sells event tickets through a multitenant SaaS app. Each venue (tenant) has its own Azure SQL Database.

**Current environment.**
- 400 tenant databases in General Purpose elastic pools on two logical servers in West Europe.
- A Catalog database on the first server maps venues to databases.
- The app connects with one SQL login that is db_owner in every tenant database.
- Support staff query tenant databases to answer customer questions.

**Requirements.**
- Rebuild statistics in every tenant database nightly, but never in the Catalog database. New tenant databases must be included automatically.
- Support staff must see customer email addresses only in a masked form.
- The app's login must have only the permissions it needs: it calls stored procedures in the dbo schema.
- One large venue's database will grow to 6 TB within a year.
- A busy tenant must not be able to use all the resources of its pool.
- The pooled databases must fail over to North Europe together, and the app must keep its connection string.
"""

QS = [
# ---------------- Case study (6)
Q('jobs', 's', "How should you meet the nightly statistics requirement?",
  ["An elastic job whose target group includes both servers and excludes Catalog", "A SQL Agent job on each logical server that loops through all databases", "An Azure Automation runbook that runs sp_updatestats in each server's master database", "Automatic tuning with CREATE_INDEX set to on for every tenant database"],
  "A", "Target groups with server members are enumerated at run time, so new databases are picked up; an Exclude member skips Catalog.", case=True, source=EJOBSQL,
  why=["Include servers, exclude Catalog, enumerated each run.", "SQL Database has no SQL Agent.", "sp_updatestats covers only the current database, so no tenant database is touched.", "Creates indexes; doesn't update statistics."]),
Q('comply', 's', "Which feature meets the requirement for support staff?",
  ["Dynamic data masking with the email() function", "Dynamic data masking on email, with UNMASK for staff", "Always Encrypted on email, with the keys for staff", "Data classification of email as Confidential"],
  "A", "Masking shows values like aXXX@XXXX.com to users without UNMASK, while the data stays unchanged.", case=True, source=DDMAZ,
  why=["Masked email form for non-privileged users.", "UNMASK does the opposite: staff would see the full address.", "With the keys, staff would see the full address; without them, only ciphertext.", "A label describes the column; queries still return the full address."]),
Q('auth', 's', "Which permission set should the app's database principal get in each tenant database?",
  ["EXECUTE on the dbo schema", "VIEW DEFINITION on the dbo schema", "EXECUTE on the whole database", "ALTER on the dbo schema"],
  "A", "Granting EXECUTE on the schema lets the app call the procedures; ownership chaining covers the tables they use.", case=True, source=LOGINS,
  why=["Only what the app needs.", "Lets the app read the code of procedures, but not run them.", "Also covers the procedures of every other schema.", "Lets the app change or drop objects, but not run a procedure."]),
Q('scale', 's', "What should you do for the venue database that will reach 6 TB?",
  ["Move it to Hyperscale", "Raise its pool's max data size", "Move it to Business Critical", "Add a read scale-out replica"],
  "A", "General Purpose and Business Critical stop at 4 TB; Hyperscale grows to 128 TB.", case=True, source=VCORE,
  why=["Hyperscale supports up to 128 TB.", "General Purpose tops out at 4 TB.", "Business Critical tops out at 4 TB.", "Adds read capacity, not storage."]),
Q('scale', 's', "How should you stop one busy tenant from using all the resources of its pool?",
  ["Set a per-database maximum vCores", "Raise the pool's total vCores", "Move the pool to the serverless tier", "Enable read scale-out on the pool"],
  "A", "Per-database min and max settings cap what any one database can take from the pool.", case=True, source=POOL,
  why=["Caps each database's share.", "Costs more and doesn't cap the tenant.", "Pools are provisioned; this doesn't cap a database.", "Doesn't limit writes or CPU."]),
Q('repl', 's', "You create a failover group from the West Europe server to a new server in North Europe. What must exist on the North Europe server before you add the pooled databases?",
  ["An elastic pool with the same name and enough capacity", "A copy of the Catalog database created with AS COPY OF", "A server-level firewall rule named AllowAllWindowsAzureIps", "A private endpoint in the West Europe virtual network"],
  "A", "Pooled databases are seeded into a pool with the exact same name on the secondary server.", case=True, source=FOGDB,
  why=["Required for pooled secondaries.", "The group seeds the databases itself.", "Not required and too permissive.", "Not required for replication."]),

# ---------------- D1 deploy (3)
Q('deploy', 's', "A new order app needs an OLTP database. Analysts want its data in OneLake in near real time, and the team doesn't want to set up any ETL or replication. What should you deploy?",
  ["SQL database in Fabric", "Azure SQL Managed Instance", "SQL Server on an Azure VM", "Azure SQL Database serverless"],
  "A", "SQL database in Fabric replicates its data to OneLake automatically. The other three can be mirrored into Fabric, but someone has to set the mirroring up.", source=FABSQL, rev=2,
  why=["Replicates to OneLake with nothing to set up.", "Mirroring can copy it to OneLake, but you have to set it up.", "Mirroring can copy it to OneLake, but you have to set it up.", "Mirroring can copy it to OneLake, but you have to set it up."]),
Q('deploy', 's', "Your company has Software Assurance and runs SQL Server on Azure VMs at pay-as-you-go prices. How can it use its licenses without redeploying the VMs?",
  ["Change the license type through the SQL IaaS Agent extension", "Redeploy each VM from a bring-your-own-license image", "Move the databases to an elastic pool with reserved capacity", "Register the VMs with SQL Server enabled by Azure Arc"],
  "A", "The extension lets you switch between pay-as-you-go and Azure Hybrid Benefit in place.", source=IAAS,
  why=["Flexible licensing without redeployment.", "Not needed; the switch is in place.", "A different service altogether.", "Arc is for servers outside Azure."]),
Q('deploy', 's', "You must be able to restore backups of a new managed instance to on-premises SQL Server 2022. Which update policy should you choose?",
  ["SQL Server 2022", "Always-up-to-date", "SQL Server 2025", "Any policy works"],
  "A", "The update policy limits which SQL Server versions can restore the instance's backups.", source=MIOV,
  why=["Backups stay restorable to SQL Server 2022.", "Newer engine features block restores to 2022.", "Restorable to SQL Server 2025, not 2022.", "The policy matters for restore targets."]),

# ---------------- D1 scale (1)
Q('scale', 's', "A partitioned table keeps five years of sales in a clustered columnstore index. Data older than two years is rarely read. How can you cut its storage the most?",
  ["Rebuild the old partitions with COLUMNSTORE_ARCHIVE", "Rebuild all partitions with DATA_COMPRESSION = PAGE", "Add a filtered index on the recent partitions", "Reorganize the index with COMPRESS_ALL_ROW_GROUPS"],
  "A", "Archive compression adds extra compression for rarely read columnstore data, per partition.", source=COMPRESS,
  why=["Extra compression on cold partitions.", "Page compression is for rowstore.", "Adds storage, doesn't reduce it.", "Compresses open rowgroups; no archive level."]),

# ---------------- D1 migrate (3)
Q('migrate', 's', "You migrate a busy database to SQL Managed Instance from full, differential and log backups in Blob Storage. New log backups keep arriving until a cutover you will choose. Which approach fits?",
  ["Log Replay Service in continuous mode", "Log Replay Service in autocomplete mode", "Native RESTORE DATABASE FROM URL", "Database copy with AS COPY OF"],
  "A", "Continuous mode keeps restoring new backups and finishes only when you complete the cutover.", source=LRS,
  why=["Waits for a manual cutover.", "Finishes after the last named file.", "Can't apply later log backups online.", "Only for Azure SQL Database."]),
Q('migrate', 's', "You start a database move between two managed instances. Seeding finishes on Friday evening, but nobody completes the operation over the weekend. What happens?",
  ["It's cancelled and the target is dropped", "It completes automatically after 24 hours", "It waits indefinitely for you to complete it", "The source database is dropped after 24 hours"],
  "A", "You must select Complete within 24 hours of seeding; otherwise the operation is cancelled.", source=MICOPY,
  why=["Documented 24-hour window.", "Completion is always manual.", "The wait is limited to 24 hours.", "The source is kept when cancelled."]),
Q('migrate', 's', "Loading a 2 TB database into Azure SQL Database General Purpose is slow, and the log write rate is at its limit. What should you do during the load?",
  ["Scale up the target temporarily", "Raise the maximum data size of the database", "Switch to locally redundant backup storage", "Switch to the bulk-logged recovery model"],
  "A", "Log generation rate is the main bottleneck; a bigger tier raises it, then you scale down.", source=MIGDB,
  why=["Raises the log rate limit.", "Gives space, but the log rate depends on the compute size.", "Changes where backups are kept, not the log rate limit.", "Helps on SQL Server; Azure SQL Database supports only the full model."]),

# ---------------- D2 auth (3)
Q('auth', 's', "After a geo-failover, users with SQL logins can't connect to the new primary, but contained database users can. What should you have done?",
  ["Recreate the logins with the same SIDs", "Recreate the logins with the same passwords", "Remap the users in the secondary database", "Add the master database to the geo-replication"],
  "A", "Logins live in master and aren't replicated; users map to them by SID.", source=LOGINS,
  why=["Matching SIDs keep users mapped.", "Each new login gets a new SID, so it doesn't match the user.", "A geo-secondary is read-only, so its users can't be changed there.", "Logins live in master, but it can't be geo-replicated."]),
Q('auth', 's', "A monitoring login must query server-level DMVs on an Azure SQL logical server without other admin rights. What should you do?",
  ["Add it to ##MS_ServerStateReader##", "Add it to ##MS_DatabaseConnector##", "Add it to ##MS_DefinitionReader##", "Add it to ##MS_ServerStateManager##"],
  "A", "The ##MS_ServerStateReader## server role grants VIEW SERVER STATE.", source=DMVMON,
  why=["Grants server state access only.", "Lets it connect to every database, but not read server state.", "Shows object definitions in catalog views, not server state.", "Also lets it clear caches and reset counters, which is more than reading."]),
Q('auth', 'm2', "A SQL login must be able to create databases on a logical server without being an administrator. Which two options work? Each correct answer is a complete solution.",
  ["Add the login to the ##MS_DatabaseManager## server role", "Add a user for the login in master to the dbmanager role", "Add the login to the ##MS_LoginManager## server role", "Grant the login CONTROL SERVER", "Assign the SQL DB Contributor Azure role to the login"],
  "AB", "Both the server role and the dbmanager database role in master allow creating databases.", source=LOGINS,
  why=["Allows creating databases.", "Legacy role in master that allows it.", "Manages logins, not databases.", "Far more than needed.", "Azure roles don't apply to SQL logins."]),

# ---------------- D2 protect (4)
Q('protect', 's', "A column is protected with Always Encrypted. Queries filter it with equality comparisons and join on it. Which encryption type should you use?",
  ["Deterministic", "Randomized", "Service-managed", "Cell-level"],
  "A", "Deterministic encryption gives the same ciphertext for the same value, allowing equality, joins and grouping.", source=AE,
  why=["Supports equality and joins.", "Stronger but blocks comparisons without enclaves.", "A TDE key option.", "Not an Always Encrypted type."]),
Q('protect', 's', "Analysts must run LIKE and range queries on a column protected by Always Encrypted in Azure SQL Database on standard-series hardware. What should you use?",
  ["Always Encrypted with VBS secure enclaves", "Always Encrypted with Intel SGX enclaves", "Deterministic encryption without enclaves", "Dynamic data masking on the column instead"],
  "A", "VBS enclaves work on standard-series hardware without attestation; SGX needs DC-series.", source=AEENC,
  why=["Rich queries on non-DC hardware.", "Needs DC-series hardware.", "Allows equality only.", "Not encryption."]),
Q('protect', 's', "Clients in a subnet get error 40914 when they connect to a logical server. What is missing?",
  ["A virtual network rule for that subnet", "A database-level IP firewall rule", "A private DNS zone for the server", "The Microsoft Entra admin on the server"],
  "A", "Error 40914 means no virtual network rule grants the subnet access.", source=VNETRULE,
  why=["Subnet isn't allowed by a VNet rule.", "IP rules return 40615.", "Not related to this error.", "Authentication errors differ."]),
Q('protect', 'yn', "You review TDE in Azure SQL Database. For each statement, select Yes if it is true.",
  ["TDE is on by default for newly created databases.", "A BACPAC export of a TDE-enabled database is encrypted.", "tempdb is encrypted even if user databases aren't."],
  "YNY", "New databases get TDE by default; BACPAC content isn't encrypted; tempdb is always encrypted.", source=TDEAZ,
  why=["Yes: on by default.", "No: exported content isn't encrypted.", "Yes: always encrypted by Microsoft."]),

# ---------------- D2 comply (2)
Q('comply', 's', "You created a ledger database last month. An auditor asks whether it can be switched back to a regular database. What is the answer?",
  ["No, a ledger database can't be converted back", "Yes, by running ALTER DATABASE SET LEDGER = OFF", "Yes, after you drop all its history tables", "Yes, by restoring it with WITH NORECOVERY"],
  "A", "The ledger property is set at creation and can't be removed from the database.", source=LEDGERAZ,
  why=["Permanent by design.", "No such option exists.", "Can't be done.", "Restore doesn't change the property."]),
Q('comply', 's', "The security team wants an alert when a login comes from an unusual location or a SQL injection attempt hits an Azure SQL server. Nobody has time to write detection rules. What should you enable?",
  ["Microsoft Defender for SQL", "Auditing to Log Analytics", "SQL vulnerability assessment", "Azure Web Application Firewall"],
  "A", "Defender for SQL's Advanced Threat Protection detects SQL injection and anomalous access and raises alerts, without rules of your own.", source=DEFENDER,
  why=["Threat detection with alerts.", "Records the events, but you would write the queries and alerts yourself.", "Scans for risky settings; it doesn't watch logins or queries.", "Inspects web requests to an app, not the logins of a SQL server."]),

# ---------------- D3 monitor (3)
Q('monitor', 's', "You need CPU and I/O use of an Azure SQL Database for each 5-minute interval over the last week. Where should you look?",
  ["sys.resource_stats in master", "sys.dm_db_resource_stats", "sys.dm_exec_requests", "sys.dm_os_wait_stats"],
  "A", "sys.resource_stats keeps 5-minute samples for about 14 days.", source=DMVMON,
  why=["14 days of 5-minute data.", "Only about one hour.", "Current requests only.", "Waits, not resource percentages."]),
Q('monitor', 's', "In December 2026 you plan to add database watcher to monitor ten new databases. What should you expect?",
  ["Creation is closed; use Database Hub in Fabric", "Watchers are GA, so create one in each region", "Watchers need an agent installed on each server", "Watchers only monitor SQL Server on VMs"],
  "A", "Database watcher retires in April 2027; creation stopped on 9 November 2026 and the successor is Database Hub in Fabric.", source=WATCHER,
  why=["Creation is closed; move to the successor.", "It never reached GA.", "Nothing is installed on the targets.", "It monitors SQL Database and Managed Instance."]),
Q('monitor', 's', "An Extended Events session in Azure SQL Database writes to Blob Storage by using the server's managed identity. Which role does the identity need on the container?",
  ["Storage Blob Data Contributor", "Storage Account Contributor", "Storage Blob Data Reader", "Reader"],
  "A", "The identity must read, write and delete blobs, which Storage Blob Data Contributor grants.", source=XE,
  why=["Data-plane write access.", "Management plane only.", "Can't write.", "Management plane only."]),

# ---------------- D3 query (4)
Q('query', 's', "A query became slow after statistics changed and Query Store shows two plans for it. How can you restore the faster plan without changing code?",
  ["Force the earlier plan in Query Store", "Clear the plan cache with DBCC FREEPROCCACHE", "Rebuild every index on the tables involved", "Lower the database compatibility level"],
  "A", "Forcing the last good plan in Query Store fixes plan regressions without touching the app.", source=QS,
  why=["Pins the known good plan.", "The same bad plan may compile again.", "Doesn't guarantee the earlier plan.", "Broad change with side effects."]),
Q('query', 's', "Many sessions show PAGELATCH_UP waits with wait_resource values starting 2:1:. What is the problem?",
  ["Allocation contention in tempdb", "Slow reads from the data files", "Transaction log write latency", "Blocking on user table rows"],
  "A", "Database ID 2 is tempdb; PAGELATCH waits there point to allocation page contention, not storage.", source=DMVMON,
  why=["Database 2 is tempdb.", "That shows as PAGEIOLATCH waits.", "That shows as WRITELOG waits.", "That shows as LCK_M waits."]),
Q('query', 's', "Most queries on a 300-million-row Policies table look only at the 2% of rows where CancelDate IS NOT NULL. Which index serves them with the least storage and upkeep?",
  ["A filtered index WHERE CancelDate IS NOT NULL", "A nonclustered index on CancelDate for all rows", "A clustered columnstore index on the table", "A covering index that includes every column"],
  "A", "A filtered index covers just the small subset the queries need, so it is smaller and cheaper to maintain.", source=IXGUIDE,
  why=["Indexes only the rows queried.", "Indexes all 300 million rows.", "Analytics storage, not a small subset.", "Large and costly to maintain."]),
Q('query', 's', "Query Performance Insight in the Azure portal shows no data for a database. What is the most likely reason?",
  ["Query Store is turned off", "Auditing isn't configured", "No metric alert exists", "The database is in a pool"],
  "A", "Query Performance Insight reads from Query Store, so it needs Query Store on.", source=QPI,
  why=["It depends on Query Store.", "Unrelated feature.", "Unrelated feature.", "Pooled databases are supported."]),

# ---------------- D3 tune (4)
Q('tune', 's', "You want a nightly integrity check on a 3 TB SQL Server database that has little effect on the workload, with a full check weekly. What should the nightly job run?",
  ["DBCC CHECKDB WITH PHYSICAL_ONLY", "DBCC CHECKDB WITH NO_INFOMSGS", "DBCC CHECKDB WITH EXTENDED_LOGICAL_CHECKS", "DBCC CHECKDB WITH TABLOCK"],
  "A", "PHYSICAL_ONLY checks page structure and allocation with low overhead.", source=CHECKDB,
  why=["Low-overhead physical check.", "Runs the full check; it only hides the informational messages.", "Adds more checks, such as on indexed views, so it costs more.", "Takes locks and blocks users."]),
Q('tune', 's', "A table gets 20 million new rows each night with ascending dates, and morning queries on the newest dates get bad estimates. What should you add after the load?",
  ["UPDATE STATISTICS", "ALTER INDEX REORGANIZE", "DBCC CHECKTABLE", "DBCC FREEPROCCACHE"],
  "A", "Statistics refreshed after a large load cover the new key range.", source=STATS,
  why=["Fresh histogram covers new dates.", "Reorganize doesn't update statistics.", "Checks integrity only.", "The plans would use the same stale statistics."]),
Q('tune', 's', "One Azure SQL Database runs a reporting workload that should use at most 4 processors per query. Other databases must keep their behaviour. What should you run?",
  ["ALTER DATABASE SCOPED CONFIGURATION SET MAXDOP = 4", "EXEC sp_configure 'max degree of parallelism', 4", "ALTER RESOURCE GOVERNOR with a MAX_DOP setting", "ALTER DATABASE SET COMPATIBILITY_LEVEL = 140"],
  "A", "Database scoped configuration sets MAXDOP per database, and is the way to do it in SQL Database.", source=DBSCOPED,
  why=["Per-database MAXDOP.", "Server option not available in SQL Database.", "Resource Governor isn't user-configurable there.", "Doesn't set parallelism."]),
Q('tune', 's', "A Business Critical database uses memory-optimized tables. Can you scale it down to General Purpose to save money?",
  ["No, not while it has In-Memory OLTP objects", "Yes, scaling preserves all object types", "Yes, but only through a database copy", "No, Business Critical can never scale down"],
  "A", "Databases using In-Memory OLTP can't move to General Purpose or Standard.", source=SCALE,
  why=["In-Memory OLTP blocks the move.", "General Purpose has no In-Memory OLTP.", "The copy would have the same problem.", "Other Business Critical databases can scale down."]),

# ---------------- D4 agent (3)
Q('agent', 's', "On a managed instance, a job runs every minute and the team can't find failures older than a day in its history. Why?",
  ["Agent keeps only 100 history rows for each job", "Job history is kept for 24 hours only", "Agent history is written to the Windows event log", "The job owner isn't a sysadmin member"],
  "A", "SQL Managed Instance fixes job history at 1,000 rows in total and 100 for each job, and neither limit can be changed. A job that runs every minute soon overwrites its own rows.", source=MIAGENT, rev=2,
  why=["A job that runs every minute fills its 100 rows in less than two hours.", "The limits are by rows, not time.", "History is in msdb.", "Owner doesn't affect history retention."]),
Q('agent', 's', "A job step copies files to a share. Some nights the share is busy for a minute, the job fails, and someone copies the files by hand in the morning. What should you set?",
  ["Retry attempts and retry interval on the step", "A failure notification to the operator by email", "A success exit code for the busy share error", "The on failure action Go to the next step"],
  "A", "Each step has retry attempts and a retry interval.", source=CJOB,
  why=["Built-in step retry.", "The operator hears about it sooner, but still copies the files by hand.", "The step would count as a success although no file was copied.", "The job goes on, but the files are still not copied."]),
Q('agent', 's', "You add an operator on a SQL Server VM, but no email arrives when jobs fail. What is the most likely missing piece?",
  ["Database Mail set up for Agent", "A workday schedule for the new operator", "A fail-safe operator in Agent's alert system", "A proxy account for the Agent's email"],
  "A", "Agent sends email notifications through Database Mail, which must be set up for Agent.", source=OPERATOR,
  why=["Email needs Database Mail.", "It limits the hours of pager messages, not of email.", "A fallback for when the other operators can't be reached; it sends nothing by itself.", "Proxies give job steps a security context; they don't send mail."]),

# ---------------- D4 iac (3)
Q('iac', 'dd', "Complete the command to create a 2-vCore General Purpose database on standard-series hardware.\n```azurecli\naz sql db create --resource-group rg-app --server sql-app-01 --name AppDb \\\n  --edition {{1}} --family {{2}} --capacity 2\n```",
  [["GeneralPurpose", "Standard", "Hyperscale"], ["Gen5", "DC", "Gen4"]],
  "AA", "--edition GeneralPurpose selects the tier, --family Gen5 the standard-series hardware and --capacity the vCores.", source=CLICREATE),
Q('iac', 's', "In a Bicep file, how should a Microsoft.Sql/servers/databases resource refer to the logical server it belongs to?",
  ["Set its parent property to the server resource", "Add a dependsOn entry with the server's name", "Repeat the server's properties inside the database", "Deploy it from a separate template afterward"],
  "A", "A child resource uses parent: to name the server; Bicep then sets the name and dependency.", source=BICEP,
  why=["Idiomatic child resource.", "Doesn't make it a child resource.", "Not valid for a child.", "Unnecessary split."]),
Q('iac', 's', "A template deployment to a resource group failed. Where do you find which resource failed and its error message?",
  ["The Deployments page, in operation details", "The Resource health page in Azure Service Health", "The SQL server's Query Performance Insight", "The template's outputs section"],
  "A", "Each deployment shows operation details with the error, plus a correlation ID for support.", source=DEPHIST,
  why=["Lists operations and errors.", "Reports the health of resources that exist, not the errors of a template deployment.", "Query performance only.", "Outputs appear only on success."]),

# ---------------- D4 jobs (1)
Q('jobs', 's', "The operations team wants an email whenever an elastic job execution fails. What should you configure?",
  ["An alert on the Failed Elastic jobs metric", "A SQL Agent operator on the job database", "A Query Store capture policy on the job database", "An Extended Events session on each target"],
  "A", "The elastic job agent exposes a Failed Elastic jobs metric that Azure Monitor alerts can use.", source=EJOBS,
  why=["Native metric plus email action.", "SQL Database has no SQL Agent.", "Unrelated to job status.", "Overly complex and indirect."]),

# ---------------- D5 hadr (3)
Q('hadr', 's', "Which option protects a Business Critical database against an availability zone failure with zero loss of committed data?",
  ["Zone-redundant configuration", "Active geo-replication", "Geo-redundant backups", "Long-term retention"],
  "A", "Zone redundancy spreads replicas across zones, so a zone failure loses no committed data.", source=HAZONE,
  why=["RPO of zero for a zone failure.", "Asynchronous, so small data loss is possible.", "Restore takes hours and loses recent data.", "For audit retention."]),
Q('hadr', 's', "A failover group's secondary managed instance serves no reads and exists only for DR. How can you lower its cost?",
  ["Designate it as a license-free DR replica", "Stop the secondary instance between drills", "Scale it to the smallest possible size", "Change its tier to General Purpose"],
  "A", "A DR-only secondary gets its SQL Server licensing for free; compute and storage are still billed.", source=MIBC,
  why=["No license charge for its vCores.", "Instances in failover groups can't be stopped.", "Should match the primary for failover.", "Tiers should match the primary."]),
Q('hadr', 's', "You must run a quarterly DR drill on a production failover group without losing any data, then return to the original region. What should you do?",
  ["Run a planned failover and fail back", "Run a forced failover, then fail back", "Run Invoke-AzSqlDatabaseFailover twice", "Set the policy to Microsoft managed"],
  "A", "Planned failover syncs data first, so drills and failback lose nothing.", source=FOGDB,
  why=["No data loss, then fail back.", "May lose recent transactions.", "Fails over to a local replica; the region stays the same.", "Microsoft then decides when to fail over; it starts no drill."]),

# ---------------- D5 backup (4)
Q('backup', 's', "What is the longest point-in-time restore retention you can set for a vCore Azure SQL Database?",
  ["35 days", "7 days", "90 days", "10 years"],
  "A", "PITR retention is 1 to 35 days (7 by default); longer needs LTR.", source=BACKUPS,
  why=["Maximum PITR retention.", "The default.", "Not a valid value.", "That's the LTR maximum."]),
Q('backup', 's', "You configured an LTR policy yesterday and want a long-term backup taken right now before a schema change. What can you do?",
  ["None; LTR backups aren't on demand", "Run BACKUP DATABASE with the LTR option", "Use the portal to create an LTR backup", "Raise the yearly policy to WeekOfYear 1"],
  "A", "The service chooses when to copy automated full backups to LTR; the first may take up to 7 days.", source=LTR,
  why=["No manual LTR backups.", "Not supported.", "Not supported.", "Affects future yearly copies only."]),
Q('backup', 's', "On a managed instance, you try a COPY_ONLY backup to URL of a database that uses service-managed TDE. It fails. What should you do?",
  ["Switch the database to a customer-managed TDE key", "Run a full backup without the COPY_ONLY option", "Turn off TDE on the instance before the backup", "Back up to a local disk on the instance first"],
  "A", "Service-managed TDE certificates aren't accessible, so copy-only backups need a customer-managed key.", source=TDEAZ,
  why=["Makes the backup possible.", "Only COPY_ONLY user backups are allowed.", "Weakens security for no reason.", "No local disk is available."]),
Q('backup', 's', "An hour ago someone dropped the SalesDb database. Its server and the other databases are still there. How do you get SalesDb back with the least data loss?",
  ["Restore the deleted database", "Run geo-restore to the same server", "Restore the newest long-term retention backup", "Fail over to a zone-redundant replica"],
  "A", "A deleted database can be restored on the same server up to the time of its deletion, as long as its retention period hasn't ended.", source=RECOVER,
  why=["Recovers everything up to deletion.", "Works, but can miss the last changes, as geo-replicated backups lag behind.", "May be weeks old.", "Every replica belongs to the same database, so all of them are gone."]),

# ---------------- D5 repl (3)
Q('repl', 's', "A geo-secondary has fewer vCores than its primary. During heavy writes, the primary slows down. Why?",
  ["The primary is throttled for the lag", "Geo-replication is synchronous, so commits wait", "The listener sends writes to the secondary", "The smaller secondary disables read scale-out"],
  "A", "A secondary smaller than the primary can lag, and the primary's log rate is throttled.", source=GEOREP,
  why=["Lag leads to throttling.", "It's asynchronous.", "There is no listener in geo-replication.", "Unrelated to throughput."]),
Q('repl', 's', "After committing a critical payment transaction, an application must be sure the change has reached the geo-secondary. What should it call?",
  ["sp_wait_for_database_copy_sync", "sp_replcounters", "sp_flush_log", "sp_posttracertoken"],
  "A", "This procedure waits until committed transactions are replicated to the secondary.", source=GEOREP,
  why=["Waits for replication.", "Returns statistics of transactional replication; it waits for nothing.", "Writes delayed durable transactions to the local disk; it doesn't wait for a secondary.", "Measures the latency of transactional replication, not of geo-replication."]),
Q('repl', 'm2', "You plan a SQL Server FCI on Azure VMs spread across availability zones. Which two shared storage options support zones? Each correct answer is a complete solution.",
  ["Azure shared disks on Premium SSD ZRS", "Premium file shares", "Storage Spaces Direct", "Azure shared disks on Ultra Disks", "Azure Blob Storage block blobs"],
  "AB", "Premium SSD ZRS shared disks and premium file shares work across zones; S2D is availability sets only.", source=FCIVM,
  why=["Supports zones.", "Supports sets and zones.", "Availability sets only.", "Ultra Disks share within one zone.", "Not FCI storage."]),
]
