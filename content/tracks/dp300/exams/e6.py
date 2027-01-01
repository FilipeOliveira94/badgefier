from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 6"
CASE_NAME = "Woodgrove Credit"
CASE = """
**Overview.** Woodgrove Credit issues consumer loans. Its Loans database is an Azure SQL Database (Business Critical) on the logical server sql-loans in UK South.

**Current environment.**
- The loan app runs in an App Service with VNet integration into vnet-app (UK South).
- The server uses the Redirect connection policy for lower latency.
- PaymentHistory rows are updated when a payment is corrected.

**Requirements.**
- No identity may connect with SQL authentication, and any new logical server the company creates must enforce the same rule.
- The server must be reached only through a private IP in vnet-app.
- TDE must use a company-controlled key; new protectors should follow Microsoft's current key guidance.
- Changes to PaymentHistory must be provable to regulators, and earlier versions of each row must be kept.
- Audit records must be kept for seven years at the lowest storage cost.
- The security team wants weekly scans that flag misconfigurations and excessive permissions.
"""

QS = [
# ---------------- Case study (6)
Q('auth', 's', "How should you make sure every new logical server enforces the authentication rule?",
  ["Use Azure Policy to require Entra-only auth", "Run an elastic job that disables SQL logins every night", "Remove the SQL admin login after each server is created", "Set a database-level firewall rule on every new database"],
  "A", "Azure Policy can force servers to be created with Microsoft Entra-only authentication.", case=True, source=ENTRAONLY,
  why=["Enforced at creation for every server.", "After the fact and incomplete.", "The SQL admin can't be removed.", "Firewall rules don't control authentication."]),
Q('protect', 's', "After you add a private endpoint, which network requirement applies because of the server's connection policy?",
  ["Ports 1433 to 65535 in both directions", "Allow only port 1433 from the client network to the endpoint", "Open port 5022 between the client and the endpoint", "Allow port 3342 to the server's public endpoint"],
  "A", "With the Redirect policy, clients connect to the node directly and need ports 1433 to 65535.", case=True, source=PE,
  why=["Redirect needs the full range.", "That's enough only for Proxy.", "An availability group endpoint port.", "A Managed Instance public endpoint port."]),
Q('protect', 's', "Which key should you create for the new customer-managed TDE protector?",
  ["An AES-256 key in Premium Key Vault or HSM", "An RSA-2048 key in a Key Vault Standard vault", "A certificate stored in the master database", "A SAS token for the database's storage account"],
  "A", "For SQL Database, new customer-managed protectors should be AES-256 keys in Key Vault Premium or Managed HSM.", case=True, source=TDEAZ,
  why=["Current guidance for SQL Database.", "RSA is required for Managed Instance; not the new guidance here.", "That's service-managed or SQL Server TDE.", "Not a key."]),
Q('comply', 's', "Which table design meets the PaymentHistory requirement?",
  ["An updatable ledger table", "An append-only ledger table", "A table with change tracking", "A table with a DML trigger"],
  "A", "Updatable ledger tables allow updates, keep earlier versions in a history table and are cryptographically verifiable.", case=True, source=LEDGERAZ,
  why=["Updates allowed, history kept, verifiable.", "Blocks the updates the app needs.", "No old versions, no proof.", "No proof of integrity."]),
Q('comply', 's', "Where should auditing write to meet the audit retention requirement?",
  ["An Azure Storage account", "A Log Analytics workspace", "An Event Hubs namespace", "A table in the Loans database"],
  "A", "Storage is the low-cost option for long-term audit retention; Log Analytics is for queries and alerts.", case=True, source=AUDIT,
  why=["Cheapest long-term retention.", "Higher cost for long retention.", "Streams; doesn't retain.", "Not an audit destination."]),
Q('comply', 's', "What should you enable for the security team's weekly scans?",
  ["Defender for SQL vulnerability scans", "Data Discovery & Classification recommendations", "Dynamic data masking on sensitive columns", "Intelligent Insights in diagnostic settings"],
  "A", "Vulnerability assessment in Defender for SQL scans for misconfigurations and excessive permissions.", case=True, source=DEFENDER,
  why=["Scans configuration and permissions.", "Finds sensitive columns, not misconfigurations.", "Hides data; no scanning.", "Performance diagnostics."]),

# ---------------- D1 deploy (3)
Q('deploy', 's', "An app uses CLR assemblies and Service Broker. You want a PaaS service with minimal code changes. Which should you choose?",
  ["Azure SQL Managed Instance", "Azure SQL Database Hyperscale", "SQL database in Fabric", "An Azure SQL Database pool"],
  "A", "Managed Instance supports CLR modules and Service Broker.", source=MIOV,
  why=["Supports both features.", "No Service Broker or CLR.", "Same engine limits as SQL Database.", "No Service Broker or CLR."]),
Q('deploy', 's', "You run many small managed instances and want them to share pre-provisioned capacity and reservations. What should you use?",
  ["Instance pools", "Elastic pools", "Failover groups", "Named replicas"],
  "A", "Instance pools save cost when running several managed instances and support reservations.", source=MIOV,
  why=["For managed instances.", "For SQL Database.", "For DR.", "For Hyperscale reads."]),
Q('deploy', 's', "Which updates does the older Automated Patching feature install on SQL Server VMs?",
  ["Only Important or Critical updates", "Every SQL Server cumulative update", "Only Windows feature upgrades", "Only SQL Server service packs"],
  "A", "Automated Patching installs Important or Critical updates; Azure Update Manager also installs cumulative updates.", source=AUTOPATCH,
  why=["Its documented scope.", "That's Azure Update Manager.", "Not its scope.", "Not its scope."]),

# ---------------- D1 scale (3)
Q('scale', 's', "A large read-heavy table is I/O bound while the server has spare CPU. Which change most reduces the pages read?",
  ["Rebuild it with page compression", "Rebuild it with row compression", "Rebuild it with fill factor 80", "Rebuild it with SORT_IN_TEMPDB"],
  "A", "Compression stores more rows per page, cutting I/O at some CPU cost.", source=COMPRESS,
  why=["Fewer pages to read.", "Saves less: page compression includes it and also removes repeated values.", "Leaves pages partly empty, so there are more pages to read.", "Changes where the rebuild sorts, not the size of the table."]),
Q('scale', 'm2', "Which two features come with the Business Critical tier of Azure SQL Database? Each correct answer is a complete solution.",
  ["A free read scale-out replica", "In-Memory OLTP", "Storage up to 128 TB", "Remote storage with 5 to 10 ms latency", "Named replicas with their own size"],
  "AB", "Business Critical includes one read scale-out replica and In-Memory OLTP.", source=VCORE,
  why=["Included.", "Included.", "Hyperscale only.", "General Purpose.", "Hyperscale only."]),
Q('scale', 's', "A SQL Server VM needs sub-millisecond latency for its transaction log. Which disk type should hold the log?",
  ["Premium SSD v2 or Ultra Disk", "Premium SSD with disk bursting", "Premium SSD with read-only caching", "Temporary D: drive"],
  "A", "Premium SSD v2 or Ultra Disks are recommended when the log needs sub-millisecond latency.", source=VMPERF,
  why=["Recommended for low log latency.", "Adds IOPS and throughput for a while, not a lower latency.", "The cache speeds up reads of data files; log writes still take milliseconds.", "Ephemeral; the log would be lost."]),

# ---------------- D1 migrate (3)
Q('migrate', 's', "You use transactional replication to migrate to Azure SQL Database. How must the subscription be set up?",
  ["Push, with a local distributor", "As a pull subscription created in SQL Database", "As a peer-to-peer topology with SQL Database", "As a merge subscription on the SQL Database"],
  "A", "SQL Database supports only push subscriptions; a local distributor is recommended.", source=MIGDB,
  why=["Supported setup.", "Pull isn't supported.", "Not supported.", "Not supported."]),
Q('migrate', 's', "You copy a database between managed instances in different VNets of the same region. What network setup is needed?",
  ["Peering and TCP 5022 and 11000-11999 allowed", "A private endpoint on each managed instance", "A public endpoint on each managed instance", "A shared Azure Storage account for seeding"],
  "A", "Instances in different VNets need connectivity, such as peering, and ports 5022 and 11000 to 11999 open.", source=MICOPY,
  why=["Documented requirement.", "Not used for copy and move.", "Not used for copy and move.", "Seeding is direct, not through storage."]),
Q('migrate', 's', "Before migrating with Log Replay Service, how should you take the source backups?",
  ["WITH CHECKSUM", "WITH COPY_ONLY", "WITH NO_COMPRESSION", "WITH NOINIT"],
  "A", "CHECKSUM is strongly recommended; without it restores are slower and corruption may go unnoticed.", source=LRS,
  why=["Recommended.", "Breaks nothing but isn't the advice.", "Not a recommendation.", "Unrelated."]),

# ---------------- D2 auth (3)
Q('auth', 's', "A partner app needs SQL authentication to only one Azure SQL Database, and the server must not get a new login. What should you create?",
  ["A contained user with a password", "A login in master and a user in the database", "A user WITHOUT LOGIN and an application role", "A Microsoft Entra guest user for the partner"],
  "A", "A contained database user with a password authenticates at the database, with no server login.", source=CUSER,
  why=["No server login needed.", "Adds a server login.", "Can't connect directly.", "Not SQL authentication."]),
Q('auth', 's', "Nobody remembers the password of a logical server's SQL admin login. How do you set a new one?",
  ["Reset it in the Azure portal", "Run ALTER LOGIN in master as an Entra user", "Recreate the logical server with a new admin", "Rename the admin login and set a password"],
  "A", "The server admin password is reset from the Azure portal.", source=LOGINS,
  why=["Documented method.", "Entra admins can't reset the server admin's password.", "Destructive.", "The admin name can't be changed."]),
Q('auth', 's', "You take over an Azure SQL logical server. Which T-SQL tells you whether logins with a user name and a password still work there?",
  ["SELECT SERVERPROPERTY('IsExternalAuthenticationOnly')", "SELECT is_disabled FROM sys.sql_logins", "SELECT SERVERPROPERTY('IsExternalGovernanceEnabled')", "SELECT SERVERPROPERTY('IsIntegratedSecurityOnly')"],
  "A", "The property returns 1 when Microsoft Entra-only authentication is on. Logins with a password are then refused, although they still exist.", source=ENTRAONLY,
  why=["Returns 1 or 0.", "The setting doesn't disable the logins; it only refuses them.", "Tells whether Microsoft Purview access policies are enabled.", "Tells whether a SQL Server accepts only Windows logins."]),

# ---------------- D2 protect (2)
Q('protect', 's', "A database is geo-replicated to a server in another region. After a failover, the same offices must get in from the same public addresses, but nobody keeps the settings of the two servers in step. Which rules should you use?",
  ["Database-level IP firewall rules", "Server-level IP firewall rules", "Outbound firewall rules", "Virtual network rules"],
  "A", "Database-level rules are stored in the database, so they travel with it.", source=FIREWALL,
  why=["Stored in the database.", "Stored in master of one server.", "They limit where a server may connect to, not who gets in.", "They let in Azure subnets, not public addresses, and belong to one server."]),
Q('protect', 's', "Always Encrypted with Intel SGX enclaves on Azure SQL Database needs attestation. Which service provides it?",
  ["Microsoft Azure Attestation", "Host Guardian Service", "Azure Key Vault", "No attestation is used"],
  "A", "SGX enclaves in Azure SQL Database require Microsoft Azure Attestation.", source=AEENC,
  why=["Required for SGX.", "For SQL Server VBS enclaves.", "Stores keys; doesn't attest.", "That's VBS in Azure SQL."]),

# ---------------- D3 monitor (4)
Q('monitor', 's', "You need elastic pool CPU and storage use for each day of the last two weeks. Where should you query?",
  ["sys.elastic_pool_resource_stats in master", "sys.dm_elastic_pool_resource_stats in a pooled database", "sys.dm_db_resource_stats in each pooled database", "sys.dm_os_performance_counters"],
  "A", "sys.elastic_pool_resource_stats keeps 14 days of pool history in master.", source=DMVMON,
  why=["14 days of pool history.", "Recent data only.", "Per database and recent only.", "Not pool history."]),
Q('monitor', 's', "Which storage account setting is required for an Extended Events event_file target from Azure SQL?",
  ["Hot tier, no hierarchical namespace", "Cool tier, with hierarchical namespace", "Premium page blobs with geo-redundancy", "Archive tier with immutable policies"],
  "A", "Use the Hot tier and don't enable hierarchical namespace.", source=XE,
  why=["Documented requirement.", "Wrong tier and namespace.", "Not required.", "Archive can't be written to."]),
Q('monitor', 's', "You want SQL Server VMs checked regularly against Microsoft's configuration best practices. What should you use?",
  ["SQL best practices assessment", "Query Performance Insight", "Azure Advisor score only", "Elastic job assessments"],
  "A", "The SQL IaaS Agent extension provides a SQL best practices assessment.", source=IAAS,
  why=["Built into the extension.", "SQL Database only.", "Too general.", "Not for VMs."]),
Q('monitor', 's', "A request is running right now and you want its current wait type. Which view shows it?",
  ["sys.dm_exec_requests", "sys.dm_exec_query_stats", "sys.resource_stats", "sys.dm_db_index_usage_stats"],
  "A", "sys.dm_exec_requests shows wait_type and wait_time for running requests.", source=DMVMON,
  why=["Current waits.", "Aggregates after completion.", "Resource history.", "Index usage."]),

# ---------------- D3 query (4)
Q('query', 's', "A database must move to half of its vCores, but at the moment it needs more CPU than that. Which Query Store report helps you choose what to tune first?",
  ["Top Resource Consuming Queries", "Regressed Queries", "Queries With High Variation", "Overall Resource Consumption"],
  "A", "Top Resource Consuming Queries ranks queries by a chosen metric such as CPU over a period.", source=QS,
  why=["Ranks by resource use.", "Finds plan regressions.", "Finds unstable queries.", "Shows totals per hour or day, not the single queries."]),
Q('query', 'm2', "Which two wait types point to storage I/O latency? Each correct answer is a complete solution.",
  ["PAGEIOLATCH_SH", "WRITELOG", "PAGELATCH_UP", "LCK_M_S", "RESOURCE_SEMAPHORE"],
  "AB", "PAGEIOLATCH waits are data file reads; WRITELOG is log writes. PAGELATCH without IO isn't storage.", source=DMVMON,
  why=["Data file I/O.", "Log file I/O.", "In-memory latch contention.", "Lock waits.", "Memory grant waits."]),
Q('query', 's', "On a SQL Server 2022 VM with default settings, you use KILL on a session that blocks others. It has run a large UPDATE for 40 minutes. What should you expect?",
  ["A rollback, possibly a long one", "A rollback that is instant in any case", "A wait until the UPDATE has finished", "An end that keeps the rows changed so far"],
  "A", "KILL rolls back the open transaction, which can take as long as the work done so far, and the locks stay until it ends. Azure SQL Database always uses accelerated database recovery, so a rollback is fast there.", source=BLOCK,
  why=["Rollback must finish first.", "Only with accelerated database recovery, which is off by default in SQL Server.", "KILL stops the statement; it doesn't let it finish.", "A statement is atomic; all of its changes are undone."]),
Q('query', 's', "In the Azure portal, where can you see the top queries of an Azure SQL Database by CPU, duration and execution count?",
  ["Query Performance Insight", "Azure Advisor", "Resource health", "Activity log"],
  "A", "Query Performance Insight shows top queries by CPU, duration and execution count.", source=QPI,
  why=["Top queries view.", "General recommendations.", "Availability only.", "Control-plane events."]),

# ---------------- D3 tune (3)
Q('tune', 's', "A large partitioned table gets new rows only in its newest partition. Updating statistics with full scan takes hours. What should you use?",
  ["Incremental statistics", "Filtered statistics", "Asynchronous updates", "A lower sample rate"],
  "A", "Incremental statistics refresh only the partitions that changed.", source=STATS,
  why=["Per-partition refresh.", "For row subsets, not partitions.", "Changes timing, not cost.", "Less accurate."]),
Q('tune', 's', "Queries call a simple scalar function on every row and run slowly. Which IQP feature at compatibility level 150 can help without code changes?",
  ["Scalar UDF inlining", "DOP feedback", "CE feedback", "Adaptive joins"],
  "A", "Scalar UDF inlining turns eligible scalar functions into relational expressions.", source=IQP,
  why=["Inlines the function.", "Level 160; about parallelism.", "Level 160; about estimates.", "Join choice, not functions."]),
Q('tune', 's', "DBCC CHECKDB reports corruption in a SQL Server VM database. You have good backups. What should you do first?",
  ["Restore from the last good backup", "Run REPAIR_ALLOW_DATA_LOSS now", "Run REPAIR_FAST on the database", "Rebuild every index in the database"],
  "A", "Restoring is preferred; REPAIR_ALLOW_DATA_LOSS is a last resort and may lose more data.", source=CHECKDB,
  why=["Recommended first action.", "Last resort only.", "Does nothing now.", "Doesn't fix allocation or page corruption."]),

# ---------------- D4 agent (2)
Q('agent', 's', "On a managed instance, a SQL Agent job must run an SSIS package. How is that supported?",
  ["An Azure-SSIS integration runtime", "SSIS runs inside the managed instance", "SSIS job steps aren't supported at all", "Through a PowerShell step from a file"],
  "A", "SSIS steps are supported, with packages running on the Azure-SSIS IR in Azure Data Factory.", source=MIAGENT,
  why=["Supported via Data Factory.", "SSIS isn't hosted in the instance.", "They are supported.", "Scripts from files aren't supported."]),
Q('agent', 's', "You change a job's owner to a new login. Its PowerShell step now fails, but T-SQL steps work. Why?",
  ["The new owner has no access to the step's proxy", "The job lost its schedule when the owner changed", "PowerShell steps need the owner in db_owner", "The job history table reached its row limit"],
  "A", "If a step uses a proxy, the new owner must have access to it or the job fails.", source=CJOB,
  why=["Proxy access is required.", "Schedules stay.", "Not the requirement.", "Unrelated to failures."]),

# ---------------- D4 iac (3)
Q('iac', 's', "Which PowerShell option previews the changes a template deployment would make, without deploying?",
  ["New-AzResourceGroupDeployment -WhatIf", "New-AzResourceGroupDeployment -Force", "Get-AzResourceGroupDeployment -Name", "Test-AzSqlDatabase -Template"],
  "A", "-WhatIf runs the what-if operation for the deployment.", source=WHATIF,
  why=["Preview only.", "Skips prompts and deploys.", "Shows past deployments.", "Not a real cmdlet."]),
Q('iac', 's', "Which cmdlet adds a server-level IP firewall rule to an Azure SQL logical server?",
  ["New-AzSqlServerFirewallRule", "New-AzSqlServerVirtualNetworkRule", "Set-AzSqlServerFirewallRule", "New-AzSqlServerOutboundFirewallRule"],
  "A", "New-AzSqlServerFirewallRule creates a server IP rule.", source=PSCREATE,
  why=["Server IP rule.", "Lets in a subnet, not an IP address range.", "Changes a rule that already exists.", "Allows connections from the server to another address."]),
Q('iac', 's', "In what-if output a storage account in the resource group shows as Ignore. What does it mean?",
  ["It isn't in the template and stays as is", "It will be deleted when you deploy the template", "It is in the template but won't change at all", "It can't be evaluated by the what-if operation"],
  "A", "Ignore means the resource exists but isn't in the template, so incremental mode leaves it.", source=WHATIF,
  why=["Incremental mode leaves it.", "That's Delete.", "That's NoChange.", "That's closest to Deploy."]),

# ---------------- D4 jobs (3)
Q('jobs', 'yn', "You configure elastic jobs. For each statement, select Yes if it is true.",
  ["Targeting a whole server needs a credential that works in its master database.", "Job execution history is kept for 45 days.", "A system-assigned managed identity can be used for the job agent."],
  "YYN", "Server and pool targets need master access; history older than 45 days is purged; system-assigned identities aren't supported.", source=EJOBS,
  why=["Yes: to enumerate databases.", "Yes: purged after 45 days.", "No: use a user-assigned identity."]),
Q('jobs', 's', "A database must move to a larger size every weekday at 18:00 and back at 06:00. What is the simplest Azure-native option?",
  ["Azure Automation runbooks", "An elastic job running ALTER DATABASE", "A SQL Agent job on a managed instance", "An Extended Events session trigger"],
  "A", "Automation runbooks run Az cmdlets such as Set-AzSqlDatabase on a schedule.", source=AUTOMANAGE,
  why=["Scheduled Azure-level task.", "Possible but awkward for control-plane work.", "Unrelated platform.", "Not a scheduler."]),
Q('jobs', 's', "A runbook connects to Azure SQL with the Automation account's identity. Which line gets a token for the database?",
  ["Get-AzAccessToken -ResourceUrl https://database.windows.net", "Get-AzAccessToken -ResourceUrl https://vault.azure.net", "Get-AzAccessToken -ResourceUrl https://management.azure.com", "Get-AzAccessToken -ResourceUrl https://ossrdbms-aad.database.windows.net"],
  "A", "After Connect-AzAccount -Identity, request a token for database.windows.net and pass it to Invoke-Sqlcmd.", source=AUTOSQL,
  why=["Token for SQL.", "A token to read secrets from Azure Key Vault.", "A token to manage Azure resources, not to sign in to a database.", "The address for Azure Database for PostgreSQL and MySQL."]),

# ---------------- D5 hadr (3)
Q('hadr', 's', "What is the typical RTO of a failover group with a customer-managed policy for SQL Managed Instance?",
  ["Less than 60 seconds", "About 12 hours", "About 1 hour", "About 15 minutes"],
  "A", "Failover groups with customer-managed failover typically recover in under 60 seconds.", source=MIBC,
  why=["Documented figure.", "Geo-restore.", "Microsoft-managed grace period.", "Not a published figure."]),
Q('hadr', 's', "The disaster recovery plan of a managed instance relies on geo-restore. The business now says that losing an hour of orders is too much. What should replace it?",
  ["A failover group", "GZRS backup storage", "A nightly database copy", "A zone-redundant instance"],
  "A", "Microsoft recommends failover groups when a 1-hour RPO from geo-restore isn't acceptable.", source=MIBC,
  why=["RPO of seconds.", "Backups still reach the other region with a delay of up to an hour.", "The copy misses everything since the night before.", "Covers the loss of a zone, not of the region."]),
Q('hadr', 's', "Your HA test script calls Invoke-AzSqlDatabaseFailover twice within five minutes. What happens to the second call?",
  ["Rejected: one per 15 minutes", "It fails over to a geo-secondary", "It succeeds, with a 60-second delay", "It restarts the logical server"],
  "A", "Only one failover call is allowed every 15 minutes per database or pool.", source=HAZONE,
  why=["Rate-limited.", "It's a local HA failover.", "Not allowed.", "Servers aren't restarted."]),

# ---------------- D5 backup (4)
Q('backup', 's', "LTR backups are configured as immutable. An admin tries to delete the logical server. What happens?",
  ["The deletion is blocked", "The backups are deleted", "The backups move to Archive", "The server is soft-deleted"],
  "A", "Immutable LTR backups block deleting the logical server.", source=LTR,
  why=["Immutability protects them.", "Immutable backups can't be deleted.", "Not how LTR works.", "Not described."]),
Q('backup', 's', "Why does a point-in-time restore of a 40 TB Hyperscale database finish in minutes?",
  ["It restores from storage snapshots", "It restores only the changed pages", "It restores to a smaller compute size", "It skips the transaction log entirely"],
  "A", "Hyperscale backups are file snapshots, so restores don't copy data file by file.", source=HYPER,
  why=["Snapshot-based.", "Not how it works.", "Size isn't the reason.", "Not why it's fast."]),
Q('backup', 's', "How is billable backup storage calculated for a single database?",
  ["Total backup size minus the database's max data size", "Total backup size, with nothing free", "Only full backups; logs are free", "Only backups older than 7 days"],
  "A", "Backup storage up to the max data size is included; you pay for the rest.", source=BACKUPS,
  why=["Documented formula.", "Some is included.", "All backups count.", "All backups count."]),
Q('backup', 's', "After a point-in-time restore, the restored copy must take over the original database's name. What should you do?",
  ["Rename the original, then the copy", "Restore again with the overwrite option", "Drop the original and restore it again", "Swap names with sp_rename_database now"],
  "A", "Restores can't overwrite; rename the original, then give the copy its name with ALTER DATABASE.", source=RECOVER,
  why=["Documented approach.", "No overwrite option.", "Loses the original.", "Not a real procedure."]),

# ---------------- D5 repl (4)
Q('repl', 's', "You want a SQL Database failover group with two secondary servers in production. What does the documentation advise?",
  ["It's preview; avoid it in production", "It's GA with up to four secondaries", "Each secondary needs its own listener", "It needs Managed Instance instead"],
  "A", "Multiple secondaries per failover group is a preview feature not recommended for production.", source=FOGDB,
  why=["Preview only.", "Not GA.", "Listeners are per group.", "Not the issue."]),
Q('repl', 's', "Which view on the primary shows how far behind a geo-secondary is?",
  ["sys.dm_geo_replication_link_status", "sys.dm_hadr_physical_seeding_stats", "sys.dm_database_copies", "sys.dm_operation_status"],
  "A", "replication_lag_sec in sys.dm_geo_replication_link_status shows the lag.", source=GEOREP,
  why=["Shows replication lag.", "Seeding progress.", "Copy progress.", "Operation status."]),
Q('repl', 's', "You place AG replicas on Azure VMs in different availability zones. What trade-off should you expect?",
  ["More network latency between replicas", "No protection from a datacenter failure", "No support for a cloud witness", "No support for synchronous commit"],
  "A", "Zones protect against a datacenter failure but add latency, which can delay commits.", source=AGVM,
  why=["Documented trade-off.", "Zones give that protection.", "Cloud witness works.", "Synchronous commit is supported."]),
Q('repl', 'dd', "Complete the T-SQL that adds a geo-secondary, and the command you would run on the secondary during an outage.\n```sql\n-- on the primary server's master database\nALTER DATABASE Loans {{1}} SECONDARY ON SERVER [sql-loans-dr];\n-- later, on the secondary server, during an outage\nALTER DATABASE Loans {{2}};\n```",
  [["ADD", "CREATE", "SET"], ["FORCE_FAILOVER_ALLOW_DATA_LOSS", "FAILOVER WITH DATA_LOSS", "SET PARTNER FORCE_SERVICE"]],
  "AA", "ADD SECONDARY ON SERVER creates the geo-secondary; FORCE_FAILOVER_ALLOW_DATA_LOSS fails over without syncing.", source=GEOREP),
]
