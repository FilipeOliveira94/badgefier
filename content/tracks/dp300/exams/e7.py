from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 7"
CASE_NAME = "Litware Games"
CASE = """
**Overview.** Litware Games runs player profiles and leaderboards for its mobile games on Azure SQL Database. A new platform team is moving every environment to infrastructure as code.

**Current environment.**
- Production: the Leaderboard database, General Purpose, 8 vCores provisioned.
- Development and test: 30 databases that testers use for an hour or two on random days.
- Deployments are done by hand in the Azure portal.

**Requirements.**
- Development and test databases must cost nothing for compute while nobody uses them.
- All new logical servers are deployed from Bicep files in a GitHub Actions pipeline, and must allow only Microsoft Entra authentication from the moment they are created.
- The pipeline must deploy main.bicep to the resource group rg-games.
- Operations want an alert when the Leaderboard database's log I/O stays above 80%.
- Point-in-time restore for Leaderboard must cover the last 14 days.
- A leaderboard procedure is fast for small games and slow for the biggest game because one cached plan is reused for both.
"""

QS = [
# ---------------- Case study (6)
Q('scale', 's', "Which compute option meets the development and test requirement?",
  ["Serverless with auto-pause", "Provisioned compute with 2 vCores", "A Hyperscale database per tester", "A DTU Basic database per tester"],
  "A", "Serverless bills compute per second and pauses when idle, leaving only storage charges.", case=True, source=SERVERLESS,
  why=["No compute billing while paused.", "Billed every hour.", "Billed for provisioned compute.", "Billed every hour."]),
Q('auth', 's', "How can the Bicep files meet the authentication requirement?",
  ["Set Entra-only on the server resource", "Run az sql server ad-only-auth enable after each deployment", "Assign the built-in policy with the Audit effect", "Set an Entra admin on the server"],
  "A", "Entra-only authentication can be set in an ARM or Bicep template when the server is created.", case=True, source=ENTRAONLY,
  why=["Enforced from creation.", "Leaves a window after creation.", "Only reports servers that break the rule.", "Adds an admin; logins with a password still work."]),
Q('iac', 's', "Which command should the pipeline run to deploy main.bicep?",
  ["az deployment group create --resource-group rg-games --template-file main.bicep", "az group create --name rg-games --template-file main.bicep", "az bicep build --file main.bicep --resource-group rg-games", "az sql server create --resource-group rg-games --file main.bicep"],
  "A", "az deployment group create deploys a Bicep or ARM template to a resource group.", case=True, source=BICEP,
  why=["Deploys the template.", "Creates a group; takes no template.", "Only compiles Bicep to JSON.", "Doesn't take a template."]),
Q('monitor', 's', "Which alert rule meets the operations requirement?",
  ["A Log I/O percentage metric alert", "A log search alert on the SQLInsights category", "An activity log alert on database updates", "A metric alert on Deadlocks with count > 1"],
  "A", "Log I/O percentage is a platform metric suited to a static threshold metric alert.", case=True, source=AZMON,
  why=["Matches the requirement.", "Insights, not a log rate threshold.", "Control-plane events only.", "Wrong signal."]),
Q('backup', 's', "How should you meet the restore requirement for Leaderboard?",
  ["Set PITR retention to 14 days", "Set an LTR policy with W=2", "Enable geo-redundant backup storage", "Schedule copy-only backups to a URL"],
  "A", "PITR retention is configurable from 1 to 35 days.", case=True, source=BACKUPS,
  why=["PITR covers any point in 14 days.", "Weekly copies, not any point in time.", "Redundancy, not retention.", "Not supported for SQL Database."]),
Q('tune', 's', "Which feature most directly addresses the leaderboard procedure problem without code changes?",
  ["Parameter sensitive plan optimization", "Batch mode on rowstore", "Scalar UDF inlining", "Optimized locking"],
  "A", "PSP optimization (compatibility level 160) caches several plans for different parameter ranges.", case=True, source=IQP,
  why=["Multiple plans for one procedure.", "Speeds analytics, not plan choice.", "For scalar functions.", "Locking, not plans."]),

# ---------------- D1 deploy (3)
Q('deploy', 's', "You create a SQL Server VM in the Azure portal. On the way, you want to choose the disks for data and log, and get the cache and block size that suit SQL Server without a script. What should you start from?",
  ["An Azure Marketplace SQL Server image", "A Windows Server image plus setup.exe", "A custom image of your own SQL Server VM", "A Windows image with the SQL IaaS Agent extension"],
  "A", "Marketplace SQL Server images come with settings and storage options configured for performance.", source=VMPERF,
  why=["Recommended starting point.", "The portal can't configure storage for SQL Server you install yourself.", "The portal configures storage only for Marketplace SQL Server images.", "The extension adds management, but not this storage setup."]),
Q('deploy', 's', "Sixty SQL Server instances are connected to Azure Arc. You need a list of what would stop each database from running in Azure SQL, without installing anything else. What should you use?",
  ["Arc migration assessment", "Arc SQL Server inventory", "Defender vulnerability assessment", "Arc best practices assessment"],
  "A", "Arc runs a migration assessment on a weekly schedule by default.", source=ARC,
  why=["Built into Arc.", "Lists instances and databases, not what blocks a move.", "Looks for security weaknesses.", "Checks how the instance is configured, not whether it can move."]),
Q('deploy', 's', "A managed instance on General Purpose needs more I/O performance and flexibility, without paying for Business Critical. Which tier should you consider?",
  ["Next-gen General Purpose", "Hyperscale serverless", "Basic with read replicas", "Premium-series DTU"],
  "A", "Next-gen General Purpose upgrades General Purpose performance and resource flexibility.", source=MIOV,
  why=["Managed Instance tier with better I/O.", "A SQL Database tier.", "Not a Managed Instance option.", "Not a Managed Instance option."]),

# ---------------- D1 scale (2)
Q('scale', 's', "How many high-availability secondary replicas can a Hyperscale database have?",
  ["0 to 4", "Exactly 3", "1 to 30", "None"],
  "A", "Hyperscale supports 0 to 4 HA replicas; up to 30 named replicas are separate.", source=HYPER,
  why=["Documented range.", "That's Business Critical.", "That's named replicas.", "HA replicas exist."]),
Q('scale', 's', "Two hundred small customers share the tables of one database, and each table has a TenantId column. A report with a wrong WHERE clause showed one customer the orders of another. What makes the database prevent this, whatever the query says?",
  ["Row-level security on TenantId", "Column permissions on TenantId", "Dynamic data masking on TenantId", "A shard map lookup by TenantId"],
  "A", "RLS filters rows per tenant in multitenant shards.", source=SHARD,
  why=["Filters by tenant.", "Control who reads the column, not which rows come back.", "Hides the values of the column; all the rows still come back.", "Finds the right database, not the right rows in it."]),

# ---------------- D1 migrate (3)
Q('migrate', 's', "A 200 GB database can be offline for a whole weekend. The team wants the simplest move to SQL Managed Instance. What should you use?",
  ["Native backup and RESTORE FROM URL", "Managed Instance link with failback", "Transactional replication to the instance", "Log Replay Service in continuous mode"],
  "A", "When downtime is acceptable, native backup and restore is the simplest path.", source=MIGMI,
  why=["Simple and fits the window.", "More setup than needed.", "More setup than needed.", "Built for minimal downtime."]),
Q('migrate', 's', "Your restore script for a managed instance uses RESTORE DATABASE ... WITH MOVE to place files. What should you change?",
  ["Remove WITH MOVE; file paths aren't used", "Use paths on the D: drive of the instance", "Use a local disk backup instead of URL", "Add the REPLACE option to the restore"],
  "A", "Managed Instance has no physical file paths, so WITH MOVE isn't supported.", source=MIOV,
  why=["The service places files.", "No file system access.", "Restores come from URL.", "Doesn't fix WITH MOVE."]),
Q('migrate', 's', "In SSMS 22, you assessed a SQL Server instance with a login that only has read permissions. Now you want to start the migration. Which login does it need on the source?",
  ["A sysadmin login", "A login that is db_owner in each database", "A login in the dbcreator role", "The same login as for the assessment"],
  "A", "A SQL Server login with sysadmin permissions is required to perform a migration.", source=SSMSMIG,
  why=["Required permission.", "Has no rights on the instance itself.", "Can create and restore databases, but that isn't enough.", "Its permissions cover the assessment only."]),

# ---------------- D2 auth (3)
Q('auth', 's', "Which principals can add a login to a server role such as ##MS_DatabaseManager## on a logical server?",
  ["The server admin or the Microsoft Entra admin", "Any login in the ##MS_LoginManager## role", "Any user in db_owner of a user database", "Any member of the SQL DB Contributor role"],
  "A", "Only the server admin or the Entra admin can add or remove logins from server roles.", source=LOGINS,
  why=["Documented rule.", "Creates logins only.", "Database scope only.", "Azure role; no SQL rights."]),
Q('auth', 's', "Forty analysts need the same read permissions in a database. People join and leave every month, and you don't want to change the database each time. How should you grant access?",
  ["Grant access to their Entra group", "Add an Entra user per analyst", "Create an application role for the analysts", "Make the analysts SQL DB Contributors in Azure"],
  "A", "Granting to an Entra security group keeps permission changes in Entra.", source=LOGINS,
  why=["Membership managed in Entra.", "The database would change with every person who joins or leaves.", "They would all have to share its password.", "The role manages the database, but gives no access to its data."]),
Q('auth', 's', "A developer gets error 40615 when connecting from home to an Azure SQL Database. What is wrong?",
  ["The client IP isn't allowed", "The developer's password has expired", "The database is paused for serverless", "TDE is using a customer-managed key"],
  "A", "Error 40615 means no IP firewall rule matches the client's address.", source=VNETRULE,
  why=["IP rule missing.", "Gives a login failure.", "Resumes on connection.", "Unrelated."]),

# ---------------- D2 protect (4)
Q('protect', 's', "You turned TDE on for an existing 2-TB database an hour ago. Where do you see how far it has got?",
  ["Query sys.dm_database_encryption_keys", "Query sys.databases", "Query sys.column_encryption_key_values", "Query sys.key_encryptions"],
  "A", "This DMV shows encryption state, scan state and percent complete.", source=TDEAZ,
  why=["Shows scan progress.", "Shows whether TDE was set on or off, not how far it is.", "Lists the column keys of Always Encrypted.", "Lists how symmetric keys are encrypted."]),
Q('protect', 's', "A column holds blood types. The app has to read them, but a DBA must not even be able to tell which patients share one. No query filters or joins on the column. Which protection fits?",
  ["Randomized", "Deterministic", "Hashed with SHA2_256", "Masked with default()"],
  "A", "Always Encrypted has two types of encryption. Randomized encryption gives a different result each time, so equal values don't look alike. It gives up searches for equal values, which aren't needed here.", source=AE,
  why=["Strongest, no operations needed.", "Weaker; allows inference.", "The app can't get the value back, and equal values give equal hashes.", "The value is stored as it is, and a DBA can read it."]),
Q('protect', 'm2', "A logical server has a private endpoint in vnet-hub and denies public access. Which two clients can connect? Each correct answer is a complete solution.",
  ["A VM in a VNet peered with vnet-hub in the same region", "An on-premises server over ExpressRoute to vnet-hub", "An office PC whose public IP has a server firewall rule", "A VM in a VNet that is peered only with a spoke of vnet-hub", "An app let in by Allow Azure services on the server"],
  "AB", "Private endpoints are reachable from peered VNets and on-premises over VPN or ExpressRoute.", source=PE,
  why=["Peered VNet.", "ExpressRoute.", "IP rules are for the public endpoint, which is closed.", "Peering isn't transitive, so there's no route to vnet-hub.", "The exception is for the public endpoint, which is closed."]),
Q('protect', 's', "You add a virtual network rule for a subnet in another region than the logical server. What happens?",
  ["No; it must be in the same region", "It works after you enable global peering", "It works if the subnet has a NAT gateway", "It works only with the Proxy connection policy"],
  "A", "Each service endpoint applies to one region; subnets in VNet rules must be in the server's region.", source=VNETRULE,
  why=["Regional scope.", "Peering doesn't change this.", "Unrelated.", "Unrelated."]),

# ---------------- D2 comply (3)
Q('comply', 's', "Agents must see only the last four digits of a card number, as XXXX-XXXX-XXXX-1234. Which mask function should you use?",
  ["partial(0,\"XXXX-XXXX-XXXX-\",4)", "default()", "email()", "random(1000, 9999)"],
  "A", "partial(prefix, padding, suffix) shows the chosen characters with custom padding.", source=DDMAZ,
  why=["Shows the last four.", "Masks the whole value.", "For email addresses.", "For numeric values."]),
Q('comply', 'm2', "A column has a dynamic data mask. Which two principals see the real values? Each correct answer is a complete solution.",
  ["A member of db_owner", "A user granted UNMASK on the column", "A member of db_datareader", "A user granted VIEW DEFINITION", "A member of the public role"],
  "AB", "Administrators, db_owner members and users with UNMASK see real data.", source=DDMAZ,
  why=["Always sees real data.", "UNMASK reveals it.", "Sees masked values.", "Metadata only.", "Sees masked values."]),
Q('comply', 's', "In a SQL Server 2022 database, orders are in updatable ledger tables. An auditor suspects that someone with control of the machine changed old orders in the database files. What shows whether that happened?",
  ["Run ledger verification on digests", "Read the audit log of the database", "Run DBCC CHECKDB on the database", "Query the ledger view of the table"],
  "A", "Verification computes the hashes of the ledger tables again and compares them with digests stored outside the database, so it finds changes that bypassed SQL Server.", source=LEDGERAZ,
  why=["Cryptographic proof.", "Records what people ran in the database, not changes made in the files.", "Checks that the structures are consistent, not that the values are the old ones.", "Shows changes made with SQL, not changes made in the files."]),

# ---------------- D3 monitor (2)
Q('monitor', 's', "An Extended Events session in Azure SQL Database has to record timeouts for a week. On Friday you'll read all of them, even if the database restarts before then. Which target should you use?",
  ["event_file", "ring_buffer, with a larger MAX_MEMORY", "histogram, grouped by query", "ring_buffer, with STARTUP_STATE = ON"],
  "A", "event_file writes to Blob Storage; ring_buffer keeps events in memory only.", source=XE,
  why=["Persisted in storage.", "Holds more events, still only in memory.", "Counts events in memory; it doesn't keep each one.", "The session starts again, but the events in memory are gone."]),
Q('monitor', 's', "What must you configure before Azure Monitor collects platform metrics such as cpu_percent for an Azure SQL Database?",
  ["Nothing; collection is automatic", "A diagnostic setting to Log Analytics", "The Azure Monitor agent on the server", "A Query Store capture policy"],
  "A", "Platform metrics are collected automatically with no configuration.", source=AZMON,
  why=["Automatic.", "Needed for logs, not metrics.", "No agent for PaaS.", "Unrelated."]),

# ---------------- D3 query (4)
Q('query', 's', "A query that uses OPTION (RECOMPILE) is missing from sys.dm_exec_query_stats. Why?",
  ["Its plan isn't kept in the cache", "Query Store is in READ_ONLY mode", "Its statistics are out of date", "It ran on a read-only replica"],
  "A", "Queries with OPTION (RECOMPILE) aren't cached, so they don't appear in that DMV.", source=DMVMON,
  why=["No cached plan.", "Unrelated DMV.", "Unrelated.", "Not the reason."]),
Q('query', 's', "A table has 14 nonclustered indexes, and inserts are slow. What is the likely cause?",
  ["Every insert must update all the indexes", "Statistics on the table are too new", "The clustered index is too narrow", "Query Store is capturing the inserts"],
  "A", "Many indexes slow inserts, updates and deletes because each one must be maintained.", source=IXGUIDE,
  why=["Over-indexing cost.", "Not a cause.", "Narrow keys help.", "Minor overhead."]),
Q('query', 's', "What does a readable geo-secondary of an Azure SQL Database hold in its Query Store?",
  ["A read-only copy of the primary's data", "Its own separate read-write store", "Nothing; it's disabled on secondaries", "Only the plans forced on the secondary"],
  "A", "A geo-secondary holds a read-only copy of the primary's Query Store activity.", source=QSBP,
  why=["Mirrors the primary.", "Not for geo-replicas.", "It holds data.", "Not how it works."]),
Q('query', 's', "An app receives error 1205 a few times a day. What should the app do?",
  ["Retry the victim transaction", "Raise the lock timeout to one hour", "Switch to READ UNCOMMITTED everywhere", "Reconnect with a different login"],
  "A", "1205 is a deadlock victim error; the app should retry, and you should still reduce deadlocks.", source=AZDL,
  why=["Retry the victim.", "Doesn't help deadlocks.", "Risks wrong results.", "Unrelated."]),

# ---------------- D3 tune (3)
Q('tune', 's', "Automatic tuning created an index, but performance didn't improve over the next day. What does the service do?",
  ["Reverts the change automatically", "Keeps it until you drop it yourself", "Creates more indexes to compensate", "Disables Query Store for the database"],
  "A", "Automatic changes are validated and reverted if they don't improve performance.", source=AUTOTUNE,
  why=["Validated and reverted.", "Not for automatic changes.", "Not how it works.", "Unrelated."]),
Q('tune', 's', "Which edition of SQL Server 2025 newly supports Resource Governor, besides Enterprise and Developer?",
  ["Standard", "Express", "Web", "None"],
  "A", "From SQL Server 2025, Resource Governor is available in Standard and Standard Developer too.", source=RG,
  why=["New in 2025.", "Not listed.", "Not listed.", "Standard was added."]),
Q('tune', 's', "At compatibility level 150, a table has 10 million rows. Roughly when does auto update statistics trigger?",
  ["After about 100,000 modifications", "After about 2 million modifications", "After every 500 modifications", "Only after an index rebuild"],
  "A", "From level 130 the threshold is MIN(500 + 0.2n, SQRT(1000n)); SQRT(10 billion) is 100,000.", source=STATS,
  why=["Dynamic threshold.", "The old 20% rule.", "Too few.", "Not required."]),

# ---------------- D4 agent (3)
Q('agent', 'dd', "Complete the T-SQL to attach an existing schedule to a job and target the job at the local server.\n```sql\nEXEC msdb.dbo.{{1}} @job_name = N'Purge sessions', @schedule_name = N'Hourly';\nEXEC msdb.dbo.{{2}} @job_name = N'Purge sessions';\n```",
  [["sp_attach_schedule", "sp_add_jobschedule_link", "sp_update_schedule"], ["sp_add_jobserver", "sp_start_job", "sp_add_jobstep"]],
  "AA", "sp_attach_schedule links a schedule to a job; sp_add_jobserver targets the job at a server.", source=CJOB),
Q('agent', 's', "On a managed instance, a login in SQLAgentReaderRole gets error 229 when viewing jobs. What should you grant?",
  ["EXECUTE on the xp_sqlagent procedures in master", "Membership in the sysadmin server role", "VIEW SERVER STATE to the login", "SELECT on msdb.dbo.sysjobhistory"],
  "A", "Non-sysadmin Agent role members may need EXECUTE on xp_sqlagent_enum_jobs, xp_sqlagent_is_starting and xp_sqlagent_notify.", source=MIAGENT,
  why=["Documented fix.", "Far too broad.", "Doesn't fix 229 here.", "Doesn't fix 229 here."]),
Q('agent', 's', "In sp_add_schedule, what does @freq_type = 1 create?",
  ["A schedule that runs one time", "A schedule that runs daily", "A schedule that runs at Agent start", "A schedule that runs when CPUs idle"],
  "A", "freq_type 1 means once, at the given start time.", source=SCHED,
  why=["Runs once.", "Daily is 4.", "Another value.", "Another value."]),

# ---------------- D4 iac (2)
Q('iac', 's', "You preview a Complete mode deployment. A virtual network in the group isn't in the template. How does what-if show it?",
  ["Delete", "Ignore", "NoChange", "Modify"],
  "A", "In Complete mode, resources not in the template show as Delete.", source=WHATIF,
  why=["Will be removed.", "Incremental mode result.", "Defined and unchanged.", "Defined and changed."]),

Q('iac', 's', "A PowerShell script creates the logical server before its databases. Which cmdlet creates the server?",
  ["New-AzSqlServer", "New-AzSqlInstance", "New-AzSqlDatabase", "New-AzSqlElasticPool"],
  "A", "New-AzSqlServer creates the logical server that databases and pools belong to.", source=PSCREATE,
  why=["Creates the logical server.", "Creates a managed instance.", "Creates a database.", "Creates an elastic pool."]),

# ---------------- D4 jobs (2)
Q('jobs', 's', "A logical server has an elastic pool with one database per customer, plus single databases for your own teams. New databases of both kinds appear every week. A nightly elastic job must update the statistics in the customers' databases and leave those of your teams alone. What should its target group contain?",
  ["The elastic pool as a member", "Each database of the pool as a member", "The server, with today's single databases excluded", "The logical server as a member"],
  "A", "Pools are enumerated at run time, so new pooled databases are included.", source=EJOBS,
  why=["Covers future databases.", "Misses the ones added later.", "Includes single databases that are added later.", "Includes the single databases."]),
Q('jobs', 's', "An elastic job already exists. How do you make it run every 15 minutes?",
  ["jobs.sp_update_job with an interval", "jobs.sp_add_jobstep with a retry count", "jobs.sp_start_job in a WHILE loop", "msdb.dbo.sp_add_schedule on the server"],
  "A", "sp_update_job sets @schedule_interval_type and @schedule_interval_count.", source=EJOBSQL,
  why=["Sets the schedule.", "Adds a step.", "Fragile and manual.", "SQL Agent, not elastic jobs."]),

# ---------------- D5 hadr (3)
Q('hadr', 's', "A General Purpose database's compute node fails. How does built-in HA recover?",
  ["A new compute node attaches to the remote storage", "A new compute node attaches to the page servers", "A replica with its own copy of the data takes over", "A new compute node restores the latest backups"],
  "A", "General Purpose separates compute from remote storage; a new node takes over the same storage.", source=HAZONE,
  why=["Remote storage model.", "That's Hyperscale.", "That's Premium and Business Critical.", "Backups are for lost data, not for a failed node."]),
Q('hadr', 's', "You want Microsoft-managed failover for a managed instance failover group. What must match between the instances?",
  ["Tier, compute and storage", "Instance names and admin logins", "Subnet address ranges and NSGs", "Time zone and collation only"],
  "A", "Microsoft-managed failover requires matching service tier, compute and storage.", source=FOGMI,
  why=["Required match.", "Names must differ.", "Not the requirement.", "Not the requirement."]),
Q('hadr', 's', "On-premises SQL Server 2017 Standard needs a cheap DR copy on an Azure VM in another region. Manual failover is fine. Which option fits?",
  ["Log shipping to the Azure VM", "A failover group in Azure", "Active geo-replication", "An Azure shared disk FCI"],
  "A", "Log shipping works across regions to another SQL Server and fails over manually.", source=LOGSHIP,
  why=["Simple hybrid DR.", "Azure SQL only.", "Azure SQL Database only.", "Needs shared storage in one region."]),

# ---------------- D5 backup (3)
Q('backup', 's', "Someone deletes rows by mistake in a managed instance database. How often do the automatic backups save the changes made since the last differential backup?",
  ["About every 5 to 10 minutes", "About every 12 hours", "About every hour", "At every checkpoint"],
  "A", "Managed Instance takes log backups about every 5 to 10 minutes.", source=MIBC,
  why=["Documented frequency.", "Differential frequency.", "An hour is how much data geo-restore can lose.", "A checkpoint writes changed pages to the data files; it isn't a backup."]),
Q('backup', 's', "You enable an LTR policy for the first time. Which backup is copied to LTR storage first?",
  ["The most recent PITR full backup", "A new full backup taken right away", "The oldest backup in PITR storage", "Nothing until the next year starts"],
  "A", "When LTR is first enabled, the most recent full backup from PITR is copied.", source=LTR,
  why=["Documented behaviour.", "No on-demand backup.", "Not the rule.", "Weekly or monthly can apply sooner."]),
Q('backup', 'yn', "You back up a SQL Server VM database to Azure Blob Storage with backup to URL. For each statement, select Yes if it is true.",
  ["A single block blob holds roughly 195 GB of backup.", "You can stripe one backup across up to 64 URLs.", "RETAINDAYS controls how long the blob is kept."],
  "YYN", "Block blobs hold about 195 GB each; striping uses up to 64 URLs; RETAINDAYS isn't supported for URL.", source=BKURL,
  why=["Yes: 50,000 blocks × 4 MB.", "Yes: up to about 12.8 TB.", "No: not supported."]),

# ---------------- D5 repl (4)
Q('repl', 's', "Who starts the failover when a failover group uses the Microsoft-managed policy?",
  ["Microsoft, after a grace period", "Microsoft, within seconds of any outage", "The application, through the listener", "Nobody; this policy never fails over"],
  "A", "Microsoft initiates forced failover for region-wide outages, after the grace period.", source=FOGDB,
  why=["Documented behaviour.", "There's a grace period.", "Apps don't trigger it.", "It does fail over."]),
Q('repl', 's', "Three databases are replicated to another region, and the app connects to a name that belongs to none of your servers. In a drill, az sql db replica set-primary is refused for one of the databases. What should you do?",
  ["Fail over the whole group", "Run the command for all three databases", "Delete the link and run the command again", "Add --allow-data-loss to the command"],
  "A", "The name is the listener of a failover group. A database in a failover group can't be failed over with the geo-replication command; the group has its own.", source=GEOREP,
  why=["Correct command.", "It's refused for each of them.", "Without the link there's nothing to fail over to.", "It's still the command for geo-replication alone."]),
Q('repl', 's', "You register a SQL Server FCI on Azure VMs with the SQL IaaS Agent extension. What should you expect?",
  ["Only basic registration features", "Every agent feature, including automated backup", "No registration at all for clustered instances", "Automatic conversion to an availability group"],
  "A", "FCIs get basic registration only; agent features like automated backup and patching aren't supported.", source=FCIVM,
  why=["Documented limit.", "Not for FCIs.", "Basic registration works.", "No such conversion."]),
Q('repl', 's', "The Managed Instance link replicates from SQL Server 2022 to Azure. During a disaster, how does failover happen?",
  ["You start it manually", "It happens automatically", "Azure Arc starts it", "The listener starts it"],
  "A", "Failover to the secondary is manual, followed by failback when the disaster ends.", source=MILINK,
  why=["Manual.", "Not automatic.", "Not Arc's role.", "No listener involved."]),
]
