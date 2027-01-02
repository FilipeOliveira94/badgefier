from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 8"
CASE_NAME = "Proseware University"
CASE = """
**Overview.** Proseware University is consolidating its on-premises databases into Azure.

**Current environment.**
- Server A: SQL Server 2016 Enterprise with the Student database (600 GB). It uses 15 SQL Server Agent jobs and Database Mail.
- Server B: SQL Server 2017 with 25 small departmental databases (under 5 GB each, lightly used). None use SQL Agent or cross-database queries.

**Plans.**
- Student moves to Azure SQL Managed Instance (General Purpose) in West Europe, with minimal downtime.
- The departmental databases move to Azure SQL Database. They can be offline over a weekend.
- A secondary managed instance in North Europe will be added in a failover group.

**Requirements.**
- The Agent jobs must keep running after the move.
- Columns holding student health data must be labelled so audit records show when the data is read.
- One backup per year of Student must be kept for seven years, taken in the first week of the year.
"""

QS = [
# ---------------- Case study (6)
Q('migrate', 's', "Which method should you use for the departmental databases?",
  ["An offline migration with Azure DMS", "A Managed Instance link per database", "Log Replay Service with log backups", "Native RESTORE DATABASE FROM URL"],
  "A", "DMS offline migration targets Azure SQL Database and fits a weekend window.", case=True, source=MIGDB,
  why=["Supports SQL Database, offline.", "Targets Managed Instance only.", "Targets Managed Instance only.", "SQL Database can't restore native backups."]),
Q('migrate', 's', "You migrate Student with the Managed Instance link. The team asks whether they can fail back to Server A after cutover. What is the answer?",
  ["No; it's one-way from 2016", "Yes; every version supports failback", "Yes, but only through a failover group", "No; the link doesn't support 2016"],
  "A", "SQL Server 2016 to 2019 replicate one-way only; failback needs SQL Server 2022 or 2025.", case=True, source=MILINK,
  why=["One-way for 2016 to 2019.", "Only 2022 and 2025.", "Failover groups are Azure-to-Azure.", "2016 is supported, one-way."]),
Q('agent', 's', "How should you move the 15 Agent jobs to the managed instance?",
  ["Script them and run the T-SQL there", "They move with the Managed Instance link automatically", "Recreate them as elastic jobs in a job database", "Export them as a BACPAC and import it into msdb"],
  "A", "Agent jobs are server objects; script them and run the T-SQL on the managed instance.", case=True, source=MIGMI,
  why=["Documented approach.", "The link replicates user databases only.", "Managed Instance has SQL Agent.", "BACPAC is for user databases."]),
Q('comply', 's', "What should you configure for the health data columns?",
  ["Classification plus auditing", "Classification plus Defender for SQL", "Auditing plus data masking", "Auditing plus column permissions"],
  "A", "Classified columns appear in audit records (data_sensitivity_information) when queries return them.", case=True, source=CLASSIFY,
  why=["Labels plus audit visibility.", "Labels the columns, but Defender reports suspicious activity, not each read.", "Reads are recorded, but nothing labels the columns.", "Limits who can read the columns; nothing labels them."]),
Q('backup', 's', "Which LTR policy meets the yearly backup requirement?",
  ["Y = 7 years, WeekOfYear = 1", "M = 84 months", "W = 364 weeks", "PITR = 7 years"],
  "A", "A yearly retention of 7 years with WeekOfYear 1 keeps the first-week backup each year.", case=True, source=LTR,
  why=["Yearly backup from week 1.", "Keeps a backup every month.", "Keeps every weekly backup.", "PITR stops at 35 days."]),
Q('repl', 's', "How should the VNets of the two managed instances be connected for the failover group?",
  ["Global VNet peering", "A public endpoint on each instance", "A private endpoint per database", "VNet service endpoints"],
  "A", "Global VNet peering is recommended between the primary and secondary instance VNets.", case=True, source=FOGMI,
  why=["Recommended connectivity.", "Not the replication path.", "Not how instances replicate.", "Not instance-to-instance."]),

# ---------------- D1 deploy (3)
Q('deploy', 's', "Why does Business Critical cost about 2.7 times General Purpose for the same vCores?",
  ["It runs extra replicas on local SSD storage", "It includes Azure Hybrid Benefit by default", "It stores backups for ten years by default", "It reserves a geo-secondary in another region"],
  "A", "Business Critical keeps three secondary replicas on local SSD.", source=VCORE,
  why=["Replicas and local storage.", "AHB lowers cost.", "LTR isn't default.", "Geo-replicas are extra."]),
Q('deploy', 's', "How is the use of a SQL database in Microsoft Fabric billed?",
  ["Fabric capacity", "Per DTU of the database", "Through an elastic pool", "Per vCore-hour reserved"],
  "A", "Usage is reported against the Fabric capacity; elastic pools aren't supported.", source=FABSQL,
  why=["Fabric capacity.", "DTU is Azure SQL Database.", "Not supported.", "Not the billing model."]),
Q('deploy', 's', "You installed SQL Server yourself on an Azure VM made from a plain Windows image. The portal shows only the VM: nothing about the SQL Server license, backups or patching. How do you get them there?",
  ["Register the VM with the SQL IaaS Agent extension", "Install the Azure Connected Machine agent on the VM", "Redeploy the VM from your own custom image", "Protect the VM's databases with Azure Backup"],
  "A", "Registering with the SQL IaaS Agent extension enables these features for self-installed SQL Server.", source=IAAS,
  why=["Adds SQL VM features.", "Azure Arc is for machines outside Azure.", "A VM from a custom image has to be registered too.", "Backs up the databases; it doesn't manage the license or patching."]),

# ---------------- D1 scale (3)
Q('scale', 's', "Reporting teams need many independent read endpoints for a Hyperscale database. What is the maximum number of named replicas?",
  ["30", "4", "8", "1"],
  "A", "Hyperscale supports up to 30 named replicas.", source=HYPER,
  why=["Documented maximum.", "HA replica maximum.", "Not a limit here.", "Business Critical read replica."]),
Q('scale', 's', "Which allocation unit size should you use when formatting data disks for SQL Server on Azure VMs?",
  ["64 KB", "4 KB", "8 KB", "1 MB"],
  "A", "Format data disks with a 64 KB allocation unit; the temp drive defaults to 4 KB.", source=VMPERF,
  why=["Recommended.", "The D: drive default.", "Page size, not the guidance.", "Not recommended."]),
Q('scale', 's', "A partitioned rowstore table must use page compression on old partitions and none on the current one. Is that possible?",
  ["Yes, it can differ per partition", "No, the whole table shares one setting", "Only with a clustered columnstore index", "Only by splitting it into two tables"],
  "A", "Each partition can have its own compression setting.", source=COMPRESS,
  why=["Per-partition setting.", "Not true.", "Rowstore supports it too.", "Unnecessary."]),

# ---------------- D1 migrate (1)
Q('migrate', 's', "A T-SQL database copy is still running, and you decide to cancel it. What should you do?",
  ["Drop the new database", "End the T-SQL session", "Delete the source", "Pause the server"],
  "A", "Dropping the target cancels the copy; ending the session doesn't stop it.", source=DBCOPY,
  why=["Documented way to cancel.", "The copy continues.", "Destroys the source.", "Not possible."]),

# ---------------- D2 auth (4)
Q('auth', 's', "Microsoft Entra-only authentication is enabled. You try to remove the server's Microsoft Entra admin. What happens?",
  ["Not supported while it's on", "SQL logins are re-enabled automatically", "The CloudSA account becomes the admin", "The server moves to SQL authentication"],
  "A", "Removing the Entra admin isn't supported while Entra-only authentication is enabled.", source=ENTRAONLY,
  why=["Documented limitation.", "Not how it works.", "That account can't connect.", "Not how it works."]),
Q('auth', 's', "A member of dbmanager creates a new database. What rights does it get in that database?",
  ["It becomes the database's db_owner", "It gets db_datareader only", "It gets no rights in the database", "It gets rights on every database"],
  "A", "A dbmanager member who creates a database is mapped to db_owner in it.", source=LOGINS,
  why=["Documented behaviour.", "More than reader.", "It gets db_owner.", "Only that database."]),
Q('auth', 'm2', "Which two statements about contained database users in Azure SQL Database are true? Each correct answer is a complete solution.",
  ["They are stored in the user database", "They replicate to geo-secondaries with the database", "They need a matching login in master", "They can't be created for Entra identities", "They are server-level principals"],
  "AB", "Contained users live in the database, so they move with geo-replicas; Entra users are also contained users.", source=LOGINS,
  why=["Stored in the database.", "Replicate automatically.", "No login needed.", "Entra users are contained users.", "They are database principals."]),
Q('auth', 's', "A managed instance already has a Microsoft Entra admin. Which command makes it refuse logins that use a password?",
  ["az sql mi ad-only-auth enable", "az sql server ad-only-auth enable", "az sql mi ad-admin update", "az sql mi ad-only-auth get"],
  "A", "Managed Instance uses az sql mi ad-only-auth enable.", source=ENTRAONLY,
  why=["Managed Instance command.", "For logical servers.", "Changes who the admin is; passwords still work.", "Only shows whether the setting is on."]),

# ---------------- D2 protect (4)
Q('protect', 's', "You restore a TDE-protected database with service-managed keys to another server by geo-restore. What must you do about encryption?",
  ["Nothing; TDE carries over", "Decrypt the database before the restore", "Export the TDE certificate to the target", "Turn off TDE on the target server first"],
  "A", "Geo-restore, PITR, copies and geo-replication need no decryption; TDE settings carry over.", source=TDEAZ,
  why=["Handled by the service.", "Not needed.", "Not needed for service-managed keys.", "Not needed."]),
Q('protect', 's', "Turning on Allow Azure services and resources to access this server adds which firewall rule?",
  ["0.0.0.0 to 0.0.0.0, AllowAllWindowsAzureIps", "0.0.0.0 to 255.255.255.255, AllowAll", "The region's service tag as a rule", "A VNet rule for every Azure subnet"],
  "A", "It creates a 0.0.0.0 rule named AllowAllWindowsAzureIps, counted as a server-level rule.", source=FIREWALL,
  why=["Documented rule.", "Would allow the internet.", "Not how it works.", "Not how it works."]),
Q('protect', 's', "Which property marks a column master key as enclave-enabled for Always Encrypted?",
  ["ENCLAVE_COMPUTATIONS", "KEY_STORE_PROVIDER_NAME", "ALGORITHM = RSA_OAEP", "ENCRYPTION_TYPE"],
  "A", "Enclave-enabled CMKs have the ENCLAVE_COMPUTATIONS property with a valid signature.", source=AEENC,
  why=["Marks enclave keys.", "Names the key store.", "A CEK algorithm.", "A column setting."]),
Q('protect', 's', "Where must you be connected to run sp_set_firewall_rule for a logical server?",
  ["The master database, as an admin", "Any user database, as db_owner", "The msdb database, as sysadmin", "The Azure portal query editor only"],
  "A", "Server-level rules are managed in master by the server admin or the Entra admin.", source=FIREWALL,
  why=["Documented requirement.", "That's for database-level rules.", "SQL Database has no msdb for this.", "Any client works."]),

# ---------------- D2 comply (2)
Q('comply', 's', "By default, how long does change data capture keep change rows before cleanup?",
  ["3 days", "7 days", "1 day", "30 days"],
  "A", "The CDC cleanup job keeps 4,320 minutes (3 days) by default.", source=CDC,
  why=["Default retention.", "Not the default.", "Not the default.", "Not the default."]),
Q('comply', 's', "The security team wants Azure SQL audit events streamed in near real time to their SIEM. Which destination should you choose?",
  ["Event Hubs", "Blob Storage", "Log Analytics", "A local file"],
  "A", "Event Hubs streams audit events to external systems such as a SIEM.", source=AUDIT,
  why=["Built for streaming.", "For retention.", "For KQL and alerts.", "Not available."]),

# ---------------- D3 monitor (3)
Q('monitor', 's', "How do you check how much memory your Extended Events sessions use in an Azure SQL Database?",
  ["Query sys.dm_xe_database_sessions", "Query sys.dm_os_memory_clerks", "Query sys.dm_db_resource_stats", "Query sys.dm_exec_sessions"],
  "A", "sys.dm_xe_database_sessions shows buffer and target memory per session.", source=XE,
  why=["Per-session memory.", "Not available that way here.", "Overall resource use.", "Connections, not XE."]),
Q('monitor', 's', "A query on sys.resource_stats from a user database fails. What is wrong?",
  ["Run it in master", "It needs Query Store turned on", "It needs the db_owner role", "It only exists in Hyperscale"],
  "A", "sys.resource_stats is in master; sys.dm_db_resource_stats is in each user database.", source=DMVMON,
  why=["View lives in master.", "Unrelated.", "Wrong scope.", "Not tier-specific."]),
Q('monitor', 's', "A database runs on the S2 service objective. You want an alert when it gets close to what S2 allows, whether the cause is CPU, reads or log writes. Which signal should you use?",
  ["DTU Percentage, average > 80", "CPU percentage, average > 80", "DTU used, average > 80", "Data IO percentage, average > 80"],
  "A", "DTU percentage shows how much of the service objective is in use, whichever resource is the busiest. Microsoft suggests an alert when it averages above 80%.", source=AZMON,
  why=["Recommended rule.", "Misses a database that is held back by reads or log writes.", "Counts DTUs, and S2 has 50, so the alert never fires.", "Misses a database that is held back by CPU or log writes."]),

# ---------------- D3 query (4)
Q('query', 's', "You want to force plan 17 for query 42 with T-SQL instead of the SSMS report. What should you run?",
  ["EXEC sp_query_store_force_plan 42, 17", "EXEC sp_recompile 42, 17", "DBCC FREEPROCCACHE (42, 17)", "ALTER DATABASE SET PLAN 17"],
  "A", "sp_query_store_force_plan takes the query_id and plan_id.", source=QS,
  why=["Forces the plan.", "Marks objects for recompile.", "Clears cache.", "Not valid syntax."]),
Q('query', 's', "You have found the head blocker's row in sys.dm_exec_requests. What do you join to it to read the statement it's running?",
  ["sys.dm_exec_sql_text", "sys.dm_exec_query_stats", "sys.dm_exec_plan_attributes", "sys.dm_exec_sessions"],
  "A", "CROSS APPLY sys.dm_exec_sql_text(sql_handle) returns the statement text.", source=BLOCK,
  why=["Returns the text.", "Shows totals for cached plans, with a handle instead of the text.", "Shows attributes of the plan, such as its cache keys.", "Shows the login and the program of the session."]),
Q('query', 's', "A query filters on CustomerId and returns OrderDate and Total. How should you design the index?",
  ["Key on CustomerId, include OrderDate and Total", "Key on OrderDate, Total and CustomerId together", "Key on Total, include CustomerId and OrderDate", "Separate indexes on each of the three columns"],
  "A", "Put predicate columns in the key and returned-only columns as included columns.", source=IXGUIDE,
  why=["Seek plus covering.", "Covers the query, but CustomerId isn't the leading column, so it can't seek.", "Wrong key column.", "No single index covers it."]),
Q('query', 's', "In a SQL Server 2022 database, the Query Store reports show today's durations and plans. Only the report that splits the time between locks, disk and memory is empty. What should you set?",
  ["WAIT_STATS_CAPTURE_MODE = ON", "QUERY_CAPTURE_MODE = ALL", "OPERATION_MODE = READ_WRITE", "INTERVAL_LENGTH_MINUTES = 15"],
  "A", "WAIT_STATS_CAPTURE_MODE turns on per-query wait statistics.", source=QS,
  why=["Captures waits.", "Captures more queries, not what they wait for.", "Already so, since today's data is there.", "Groups the statistics into shorter periods."]),

# ---------------- D3 tune (4)
Q('tune', 'yn', "You plan integrity checks with DBCC CHECKDB. For each statement, select Yes if it is true.",
  ["DBCC CHECKDB includes the work of CHECKALLOC, CHECKTABLE and CHECKCATALOG.", "Repair options can be used while users stay connected.", "An upgraded database may need one clean DATA_PURITY run first."],
  "YNY", "CHECKDB covers the other checks; repairs need single-user mode; upgraded databases need DATA_PURITY once.", source=CHECKDB,
  why=["Yes: no need to run them separately.", "No: single-user mode is required.", "Yes: then it's on by default."]),
Q('tune', 's', "A clustered columnstore index has several open delta rowgroups after a small load. How do you compress them now?",
  ["REORGANIZE WITH (COMPRESS_ALL_ROW_GROUPS = ON)", "REBUILD WITH (DATA_COMPRESSION = PAGE)", "UPDATE STATISTICS WITH FULLSCAN", "DBCC SHRINKFILE on the data file"],
  "A", "This option forces open delta rowgroups into the columnstore.", source=REINDEX,
  why=["Compresses open rowgroups.", "Rowstore option.", "Statistics only.", "Shrinks files."]),
Q('tune', 's', "You want automatic index creation in one Azure SQL Database. Which statement enables it?",
  ["ALTER DATABASE CURRENT SET AUTOMATIC_TUNING (CREATE_INDEX = ON)", "ALTER DATABASE SCOPED CONFIGURATION SET CREATE_INDEX = ON", "EXEC sp_configure 'automatic index', 1", "ALTER DATABASE CURRENT SET QUERY_STORE (CREATE_INDEX = ON)"],
  "A", "Automatic tuning options are set with ALTER DATABASE ... SET AUTOMATIC_TUNING.", source=AUTOTUNE,
  why=["Correct syntax.", "Not a scoped option.", "Not a server option.", "Not a Query Store option."]),
Q('tune', 's', "Multi-statement table-valued functions get poor row estimates. Which IQP feature from compatibility level 140 helps?",
  ["Interleaved execution", "Approximate count distinct", "Optimized plan forcing", "Batch mode on rowstore"],
  "A", "Interleaved execution pauses optimization to use actual row counts from the function.", source=IQP,
  why=["Fixes MSTVF estimates.", "Aggregation only.", "Plan forcing speed.", "Level 150; analytics."]),

# ---------------- D4 agent (2)
Q('agent', 's', "Which mail setup does SQL Managed Instance use for Database Mail?",
  ["An external SMTP server", "The local SMTP service", "Exchange on the host", "Azure Communication Services only"],
  "A", "Database Mail on Managed Instance sends through an external SMTP server.", source=MIOV,
  why=["Documented.", "No local SMTP.", "No host access.", "Not required."]),
Q('agent', 's', "A nightly job failed on Tuesday and has succeeded every night since. Where in SSMS do you see which of its steps failed that night?",
  ["View History, in the Log File Viewer", "Job Activity Monitor's Last Run Outcome column", "The Steps page of the job's properties", "The SQL Server Agent error log"],
  "A", "Right-click the job and select View History to open the Log File Viewer.", source=JOBHIST,
  why=["Shows run history.", "Shows only the last run, which succeeded.", "Defines the steps; it shows no results.", "Holds warnings and errors of the Agent service, not job step results."]),

# ---------------- D4 iac (3)
Q('iac', 'dd', "Complete the command to allow an office IP range through the server-level firewall.\n```azurecli\naz sql server {{1}} create --resource-group rg-uni --server sql-uni \\\n  -n OfficeRange {{2}} 203.0.113.0 --end-ip-address 203.0.113.255\n```",
  [["firewall-rule", "outbound-firewall-rule", "ipv6-firewall-rule"], ["--start-ip-address", "--subnet", "--start-ipv6-address"]],
  "AA", "az sql server firewall-rule create takes --start-ip-address and --end-ip-address.", source=CLICREATE),
Q('iac', 's', "A Bicep file creates two resource groups, with a logical server in each. Which command lists what it would add or change, without deploying anything?",
  ["az deployment sub what-if", "az deployment group what-if", "az deployment sub validate", "az deployment operation sub list"],
  "A", "A file that creates resource groups is deployed at subscription scope. Each scope has its own what-if command, here az deployment sub what-if.", source=WHATIF,
  why=["Subscription scope.", "Works inside one resource group that already exists.", "Checks that the file can be deployed; it doesn't list changes.", "Lists the operations of a deployment that already ran."]),
Q('iac', 's', "You run what-if with the ResourceIdOnly result format. Which change type might appear that FullResourcePayloads doesn't show?",
  ["Deploy", "Create", "Delete", "Ignore"],
  "A", "Deploy appears only with ResourceIdOnly, when what-if can't tell whether properties change.", source=WHATIF,
  why=["Only with ResourceIdOnly.", "Both formats.", "Both formats.", "Both formats."]),

# ---------------- D4 jobs (2)
Q('jobs', 's', "You want to archive an elastic job database as a BACPAC before a cleanup. What happens?",
  ["Not supported for it", "It works like any other database", "It works only from the Azure CLI", "It works if the agent is stopped"],
  "A", "Exporting the job database to BACPAC isn't supported.", source=EJOBS,
  why=["Documented limitation.", "Not supported.", "Not supported.", "Not supported."]),
Q('jobs', 's', "You move a logical server and its elastic job database to another region. What must you do for the elastic jobs?",
  ["Recreate the agent in the new region", "Nothing; the agent follows its database", "Re-enter the schedules in UTC+0 time", "Convert the jobs to SQL Agent jobs"],
  "A", "After a region move, the agent must be recreated and started in the new region.", source=EJOBS,
  why=["Documented requirement.", "It doesn't move.", "Times are already UTC.", "No SQL Agent there."]),

# ---------------- D5 hadr (3)
Q('hadr', 's', "You add a failover group to a managed instance. What do you still have to prepare on the secondary instance yourself?",
  ["Firewall, logins, master permissions", "DNS records for the listeners", "Users and roles of each database", "A first restore of each database"],
  "A", "System databases aren't replicated, so logins and permissions in master, like the firewall rules, have to be in place on the secondary before a failover.", source=MIBC,
  why=["Recommended preparation.", "Azure creates them with the group.", "They are inside the database, so they're replicated with it.", "The group copies the databases itself when it's created."]),
Q('hadr', 's', "Can a serverless General Purpose Azure SQL Database be zone-redundant?",
  ["Yes", "No", "Only in pools", "Only on Hyperscale"],
  "A", "Zone redundancy is available for serverless and provisioned General Purpose databases.", source=HAZONE,
  why=["Supported.", "It is supported.", "Single databases too.", "General Purpose supports it."]),
Q('hadr', 's', "A geo-secondary serves no reads or writes and exists only for DR. How can you lower its cost?",
  ["Make it a license-free standby replica", "Pause it between disaster recovery drills", "Shrink it to the Basic service tier", "Remove it until there is an outage"],
  "A", "Active geo-replication offers a license-free standby replica for DR-only secondaries.", source=GEOREP,
  why=["Documented option.", "Not possible.", "Tiers must match.", "No DR then."]),

# ---------------- D5 backup (3)
Q('backup', 's', "You need to restore an LTR backup of a Hyperscale database to a General Purpose database. What happens?",
  ["It isn't supported", "It works normally", "It needs a copy first", "It needs PowerShell"],
  "A", "Restores between Hyperscale and other service tiers aren't supported.", source=LTR,
  why=["Documented limit.", "Not supported.", "Not a workaround.", "Not supported."]),
Q('backup', 's', "Backups of a SQL Server VM database to URL take too long and use too much storage. Which option helps both?",
  ["WITH COMPRESSION", "WITH COPY_ONLY", "WITH NORECOVERY", "WITH INIT"],
  "A", "Backup compression reduces backup size and usually time.", source=BKURL,
  why=["Smaller and faster.", "Changes the chain only.", "A log backup option.", "Overwrites; no size change."]),
Q('backup', 's', "A database was deleted last week. Can you change how long its PITR backups are kept?",
  ["No, it can't be changed", "Yes, through its LTR policy", "Yes, from the server's settings", "Only after you restore it"],
  "A", "Backups of a deleted database keep their schedule, and the retention can't be changed.", source=BACKUPS,
  why=["Documented.", "LTR is separate.", "Not for deleted databases.", "That creates a new database."]),

# ---------------- D5 repl (3)
Q('repl', 's', "You use an Azure Load Balancer for an availability group listener on Azure VMs. Which load balancer setting is required?",
  ["Direct Server Return (floating IP)", "Session persistence by client IP", "An outbound rule for each replica", "HTTP health probes on port 80"],
  "A", "Both internal and external load balancers for the listener need Direct Server Return.", source=AGVM,
  why=["Required setting.", "Not required.", "Not required.", "Not the listener probe."]),
Q('repl', 'm2', "An FCI on Azure VMs needs FILESTREAM. Which two storage options support it? Each correct answer is a complete solution.",
  ["Azure shared disks", "Storage Spaces Direct", "Premium file shares", "Azure Elastic SAN", "Azure Blob Storage"],
  "AB", "Shared disks and Storage Spaces Direct support FILESTREAM; premium file shares and Elastic SAN don't.", source=FCIVM,
  why=["Supports FILESTREAM.", "Supports FILESTREAM.", "No FILESTREAM.", "No FILESTREAM.", "Not FCI storage."]),
Q('repl', 's', "What does the read-write listener of a managed instance failover group look like?",
  ["<fog-name>.<zone_id>.database.windows.net", "<fog-name>.database.windows.net", "<instance>.secondary.database.windows.net", "<fog-name>.privatelink.database.windows.net"],
  "A", "Managed Instance listeners include the DNS zone ID.", source=FOGMI,
  why=["Managed Instance format.", "SQL Database format.", "Not a listener.", "Private Link zone name."]),
]
