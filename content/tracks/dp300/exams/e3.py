from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 3"
CASE_NAME = "Lucerne Hospital"
CASE = """
**Overview.** Lucerne Hospital runs its patient system on SQL Server 2022 Enterprise on Azure virtual machines.

**Current environment.**
- Two Windows Server 2022 VMs host an Always On availability group with synchronous commit. Both VMs are in one subnet, in different availability zones of East US 2.
- The Patients database is 800 GB and uses the full recovery model. Full backups run on Sunday, differential backups nightly and log backups every 15 minutes.
- Data files and log files are on separate Premium SSD disks.

**Requirements.**
- Applications must connect through the availability group listener, and the team doesn't want to manage an Azure Load Balancer.
- A third replica in Central US must take over if East US 2 is lost. Write latency in East US 2 must not increase.
- The Diagnosis column must stay encrypted from DBAs, yet doctors must run range and LIKE searches on it.
- Clinicians must sign in to the reporting replica with their Microsoft Entra accounts.
- Disk settings must follow Microsoft's performance guidance.
"""

QS = [
# ---------------- Case study (6)
Q('repl', 's', "How should you provide the listener in the current subnet design?",
  ["A distributed network name (DNN) listener", "A listener with one IP address for each VM", "A Traffic Manager profile for both VMs", "A virtual network name (VNN) listener"],
  "A", "In a single subnet, a DNN listener avoids the load balancer and gives faster failover.", case=True, source=AGVM,
  why=["Single subnet without a load balancer.", "That works when each VM is in its own subnet; here both share one.", "It checks whether a VM answers, not which one is the primary replica.", "In a single subnet, a VNN listener needs an Azure Load Balancer."]),
Q('repl', 's', "How should you add the Central US replica?",
  ["As an asynchronous-commit replica with manual failover", "As a synchronous-commit replica with automatic failover", "As a log shipping secondary in standby mode", "As a failover cluster instance node in Central US"],
  "A", "Asynchronous commit doesn't make the primary wait for the remote region, so local write latency stays the same.", case=True, source=AGVM,
  why=["No added commit latency; DR across regions.", "Commits would wait for the remote region.", "A separate technology outside the group.", "An FCI isn't part of the availability group."]),
Q('protect', 's', "Which technology meets the Diagnosis column requirement on these servers?",
  ["Always Encrypted with VBS enclaves", "Always Encrypted with SGX enclaves", "Transparent data encryption", "Dynamic data masking"],
  "A", "SQL Server 2019 and later support VBS enclaves, which allow range and LIKE operations on encrypted columns.", case=True, source=AEENC,
  why=["VBS enclaves are SQL Server's option.", "SGX is for Azure SQL Database DC-series only.", "DBAs can still query plaintext.", "Not encryption; DBAs see data."]),
Q('auth', 's', "What should you use to enable Microsoft Entra authentication on the SQL Server VMs?",
  ["The SQL IaaS Agent extension", "Microsoft Entra-only authentication", "A failover group listener", "Azure SQL auditing"],
  "A", "Entra authentication for SQL Server on Azure VMs is configured through the SQL IaaS Agent extension.", case=True, source=IAAS,
  why=["Provides Entra authentication for SQL VMs.", "A setting for SQL Database and Managed Instance.", "Not related to authentication.", "Records events; no sign-in."]),
Q('scale', 's', "Which host caching settings should you use for the disks?",
  ["Read-only for data disks and none for log disks", "Read/write for data disks and read-only for log disks", "None for data disks and read/write for log disks", "Read/write for both the data and the log disks"],
  "A", "Read-only caching helps data reads; log disks should have no caching, and read/write isn't advised for SQL files.", case=True, source=VMPERF,
  why=["Microsoft's recommendation.", "Read/write risks data and isn't advised.", "Wrong for both disk types.", "Not advised for SQL Server files."]),
Q('backup', 'order', "A user deletes rows at 10:42 on Wednesday. Log backups ran at 10:30 and 10:45. You must restore Patients to 10:41 on a test server. Put the steps in order.",
  ["Restore Sunday's full backup WITH NORECOVERY", "Restore Tuesday night's differential backup WITH NORECOVERY", "Restore the later log backups, up to 10:30, WITH NORECOVERY", "Restore the 10:45 log backup WITH NORECOVERY and STOPAT at 10:41", "Bring the database online WITH RECOVERY"],
  None, "Point-in-time restore applies the full, the latest differential, then the log backups in sequence, and recovers last. 10:41 falls inside the 10:45 log backup, so STOPAT goes there, and no tail-log backup is needed.", case=True, source=PITRSQL, rev=2),

# ---------------- D1 deploy (3)
Q('deploy', 's', "You deploy a second managed instance and want provisioning to finish faster. The first instance is already running in a subnet with free addresses. Where should you deploy the new one?",
  ["In the same subnet as the first instance", "In a new subnet of a new virtual network", "In a subnet without any delegation set", "In the gateway subnet of the hub network"],
  "A", "Putting several instances in one subnet simplifies networking and reduces provisioning time.", source=MIOV,
  why=["Faster provisioning, simpler network.", "Needs new network setup.", "Managed Instance needs a delegated subnet.", "Not allowed for instances."]),
Q('deploy', 's', "An on-premises SQL Server 2014 instance has reached end of support, and the application can't be upgraded this year. How can you keep receiving security updates from Azure?",
  ["Enable Extended Security Updates through Azure Arc", "Migrate to an elastic pool in Azure SQL Database", "Install the SQL IaaS Agent extension on-premises", "Set the instance's compatibility level to 160"],
  "A", "SQL Server enabled by Azure Arc can provide Extended Security Updates for up to three years after end of support.", source=ARC,
  why=["Arc delivers ESUs, billed through Azure.", "A migration, which the app can't take now.", "The extension is for Azure VMs only.", "Compatibility level isn't an update channel."]),
Q('deploy', 's', "A vendor app needs SQL Server Reporting Services on the same server as its database and an agent installed in the OS. Which platform fits?",
  ["SQL Server on an Azure VM", "Azure SQL Managed Instance", "Azure SQL Database Hyperscale", "SQL database in Fabric"],
  "A", "Only a VM gives OS access and lets you run SSRS beside the database.", source=MIOV,
  why=["Full OS control.", "SSRS isn't hosted and there's no OS access.", "No OS access.", "No OS access."]),

# ---------------- D1 scale (2)
Q('scale', 's', "A development database is used a few hours a week at random times. You want compute billed only while it's in use. What should you choose?",
  ["Serverless with auto-pause", "Provisioned Business Critical", "An elastic pool with one database", "Hyperscale with named replicas"],
  "A", "Serverless bills compute per second and can pause when idle, leaving only storage charges.", source=SERVERLESS,
  why=["Pays only for use.", "Most expensive tier.", "Billed per hour of the pool.", "Billed for provisioned compute."]),
Q('scale', 's', "A sharded app stores many small tenants in one shard. One tenant grew large and needs its own database. Which tool moves its rows?",
  ["The split-merge tool", "Database copy with AS COPY OF", "Active geo-replication", "Transactional replication"],
  "A", "The elastic database split-merge tool moves data between shards, such as from a multitenant to a single-tenant database.", source=SHARD,
  why=["Moves tenant data between shards.", "Copies the whole database.", "Copies the whole database.", "Not the elastic scale tool."]),

# ---------------- D1 migrate (3)
Q('migrate', 's', "An SSMS assessment finds that a 300 GB database can move to SQL Managed Instance, but it doesn't give the database the plain status Ready. What should you do?",
  ["Review the listed issues first", "Choose a different Azure target", "Start the migration right away", "Run the assessment as sysadmin"],
  "A", "The status is then Ready with conditions. The report lists the issues, warnings and affected objects to review before the migration.", source=SSMSMIG,
  why=["Conditions to review first.", "The database can still move to this target once the findings are handled.", "The status isn't an approval; only Ready means that nothing is left to review.", "Missing rights would be an assessment error, not this status."]),
Q('migrate', 's', "You must migrate a SQL Server 2022 database to a Business Critical managed instance online, with only minutes of downtime. Which method should you use?",
  ["Managed Instance link", "Online migration with Azure DMS", "Failover group with the instance", "Log Replay Service, continuous"],
  "A", "The link is described as the only true online migration path to Business Critical.", source=MILINK,
  why=["Online path to Business Critical.", "Online to General Purpose; only the link is truly online to Business Critical.", "Connects two managed instances, not SQL Server and an instance.", "After the cutover, Business Critical first has to copy the data to three replicas."]),
Q('migrate', 's', "You moved a database to SQL Managed Instance with the link. Its users are all there, but an app that signs in with a user name and a password is refused. What did you miss?",
  ["Migrating the logins and mapping them to users", "Resetting the passwords of the database users", "Giving the users the CONNECT permission again", "Adding the master database to the link"],
  "A", "The link replicates user databases only; logins and other server objects must be moved separately.", source=MILINK,
  why=["Logins aren't replicated.", "These users have no password of their own; it belongs to the login.", "Permissions inside the database are replicated with it.", "The link can't replicate system databases."]),

# ---------------- D2 auth (3)
Q('auth', 's', "An app that uses a SQL login suddenly gets error 18456 on every logical server database. Entra users still connect. What change most likely caused it?",
  ["Entra-only authentication was enabled", "The Microsoft Entra admin was replaced", "The minimum TLS version was raised to 1.3", "Public network access was disabled"],
  "A", "Entra-only authentication blocks every SQL authentication login.", source=ENTRAONLY,
  why=["Blocks SQL logins only.", "Affects who manages the server with Entra, not SQL logins.", "Old clients would be refused, whatever login they use.", "Entra users would be cut off, too, and with another error."]),
Q('auth', 's', "External auditors need to read three views in a database and nothing else. What should you do?",
  ["Create a custom role, grant SELECT on the views", "Add the auditors to the db_datareader role", "Add the auditors to the db_owner role", "Grant the auditors VIEW DATABASE STATE"],
  "A", "A custom role with only the needed grants follows least privilege; fixed roles give more than necessary.", source=LOGINS,
  why=["Only the three views.", "Reads every table.", "Full control.", "DMV access, not the views."]),
Q('auth', 's', "A user is in the Sales role, which has GRANT SELECT on dbo.Orders, and in the Temp role, which has DENY SELECT on dbo.Orders. Can the user read dbo.Orders?",
  ["No, the DENY takes precedence", "Yes, the GRANT takes precedence", "Yes, if Sales was created first", "Only through ownership chaining"],
  "A", "Permissions from roles add up, but a DENY overrides a GRANT.", source=LOGINS,
  why=["DENY wins.", "GRANT doesn't override DENY.", "Creation order doesn't matter.", "Chaining doesn't apply to direct reads."]),

# ---------------- D2 protect (3)
Q('protect', 's', "Why should you avoid turning on Allow Azure services and resources to access this server?",
  ["It admits other tenants' Azure traffic", "It disables every server-level IP firewall rule", "It turns off TDE for the databases on the server", "It blocks all private endpoint connections"],
  "A", "The 0.0.0.0 rule allows connections from any Azure service, including other tenants' subscriptions.", source=FIREWALL,
  why=["Too broad an allowance.", "Other rules keep working.", "Unrelated to encryption.", "Private endpoints aren't affected."]),
Q('protect', 's', "A logical server has a private endpoint. Which server name should applications put in their connection strings?",
  ["myserver.database.windows.net", "myserver.privatelink.database.windows.net", "The private IP address of the endpoint", "myserver.secondary.database.windows.net"],
  "A", "Clients use the normal FQDN; DNS resolves it to the private IP. Logins to the privatelink name or IP fail.", source=PE,
  why=["Standard name, resolved privately.", "Fails by design.", "Fails by design.", "A failover group read-only listener form."]),
Q('protect', 's', "A team wants to encrypt one column with T-SQL functions and keys held in the database, and decrypt it in stored procedures. Which approach fits?",
  ["ENCRYPTBYKEY with a symmetric key", "Always Encrypted with deterministic keys", "TDE with a customer-managed key", "Dynamic data masking on the column"],
  "A", "Cell-level encryption with ENCRYPTBYKEY and DECRYPTBYKEY works inside T-SQL; the engine holds the keys.", source=CLE,
  why=["T-SQL encryption with engine-held keys.", "Server-side code can't decrypt.", "Encrypts files, not a column.", "Doesn't encrypt."]),

# ---------------- D2 comply (3)
Q('comply', 's', "With row-level security, users can insert rows for other tenants that they then can't see. How do you stop the inserts?",
  ["Add an AFTER INSERT block predicate", "Add a second filter predicate", "Grant the users UNMASK", "Turn on change tracking"],
  "A", "Filter predicates hide rows; block predicates stop writes that violate the predicate.", source=RLS,
  why=["Blocks non-compliant inserts.", "Filters reads only.", "Masking permission, unrelated.", "Tracks changes; blocks nothing."]),
Q('comply', 's', "Auditors want to query the audit records of an Azure SQL Database and get an alert after many failed logins. Where should auditing write?",
  ["A Log Analytics workspace", "An Azure Storage account", "An Event Hubs namespace", "An Azure Data Explorer cluster"],
  "A", "Auditing can write to Storage, Event Hubs or Log Analytics. Only a Log Analytics workspace gives you KQL queries and alert rules on the records.", source=AUDIT,
  why=["KQL and alerts.", "Cheap to keep and readable with T-SQL, but it raises no alerts on the records.", "Streams the records to another tool; it can't query them.", "Runs KQL queries, but auditing can't write to it."]),
Q('comply', 'yn', "You configure Data Discovery & Classification. For each statement, select Yes if it is true.",
  ["Each classification has a sensitivity label and an information type.", "Using the Microsoft Purview Information Protection policy turns off automatic recommendations.", "ADD SENSITIVITY CLASSIFICATION checks that the label exists in your policy."],
  "YYN", "Labels and information types are the two attributes; the Purview policy disables recommendations; T-SQL doesn't validate labels.", source=CLASSIFY,
  why=["Yes: two attributes.", "Yes: recommendations need the SQL policy.", "No: T-SQL doesn't check the policy."]),

# ---------------- D3 monitor (4)
Q('monitor', 's', "You move an on-premises SQL Server to Azure in May and must show afterwards that it isn't slower. Which period should you measure before the move?",
  ["A representative period that includes normal peaks", "A weekend without users, so that nothing interferes", "The busiest hour of the last year, such as Black Friday", "The first hours after a restart, with empty caches"],
  "A", "A baseline captures resource use and waits over normal cycles so you can compare after the move.", source=MIGMI,
  why=["Shows normal behaviour, peaks included.", "Misses the load that the server has to carry.", "Shows one extreme; you couldn't compare normal days with it.", "Caches are cold, so the numbers are worse than usual."]),
Q('monitor', 's', "You create an Extended Events session on Azure SQL Managed Instance for most scenarios. Which scope does Microsoft recommend?",
  ["ON SERVER", "ON DATABASE", "ON ENDPOINT", "ON ALL SERVER"],
  "A", "Managed Instance supports both scopes, and server-scoped sessions are recommended for most scenarios.", source=XE,
  why=["Recommended on Managed Instance.", "Supported but not the recommendation.", "Not an event session scope.", "Not valid syntax for sessions."]),
Q('monitor', 's', "You want the Page life expectancy counter of SQL Server on an Azure VM to arrive in a Log Analytics workspace. What should you configure?",
  ["A data collection rule for the Azure Monitor Agent", "A diagnostic setting on the virtual machine resource", "The SQL IaaS Agent extension on the virtual machine", "VM insights with its default performance collection"],
  "A", "Page life expectancy is a performance counter inside the guest. The Azure Monitor Agent sends the counters that a data collection rule lists to a Log Analytics workspace.", source="https://learn.microsoft.com/en-us/azure/azure-monitor/vm/data-collection-performance", rev=2,
  why=["The rule names the counter and the workspace; the agent sends it.", "Platform metrics don't include counters from inside the guest.", "Handles licensing, patching and backups; it doesn't send performance counters.", "Collects a fixed set of operating system counters such as CPU, memory and disk, with no SQL Server counters."]),
Q('monitor', 's', "Many requests in an Azure SQL Database wait with RESOURCE_SEMAPHORE. What does that indicate?",
  ["Queries are waiting for memory grants", "Queries are waiting on transaction log writes", "Sessions are blocked by row locks", "Pages are being read from data files"],
  "A", "RESOURCE_SEMAPHORE waits mean queries are queued for memory grants; look for large grants and their queries.", source=DMVMON,
  why=["Memory grant queue.", "That's WRITELOG.", "That's LCK_M waits.", "That's PAGEIOLATCH."]),

# ---------------- D3 query (4)
Q('query', 's', "Query Store captures thousands of ad hoc queries that run once, and it grows fast. Nobody has time to work out capture thresholds. Which capture mode should you set?",
  ["AUTO", "ALL", "NONE", "CUSTOM"],
  "A", "AUTO skips infrequent and trivial queries; ALL captures everything.", source=QSBP,
  why=["Skips noise.", "Captures every query.", "Stops capturing all new queries, the important ones, too.", "Can filter as well, but you would have to define the thresholds."]),
Q('query', 's', "You suspect several indexes on a busy table are never read but slow down inserts. Which view helps you confirm it?",
  ["sys.dm_db_index_usage_stats", "sys.dm_db_partition_stats", "sys.dm_db_index_physical_stats", "sys.dm_db_stats_properties"],
  "A", "Usage stats show seeks, scans, lookups and updates per index since the last restart.", source=IXGUIDE,
  why=["Reads versus writes per index.", "Row counts and space for each partition.", "Fragmentation and page density.", "When statistics were updated and how many rows changed since."]),
Q('query', 'm2', "Deadlocks happen between two procedures that update Orders and OrderLines. Which two changes reduce them? Each correct answer is a complete solution.",
  ["Access the tables in the same order in both procedures", "Keep the transactions as short as possible", "Retry the transaction in the app after error 1205", "Set DEADLOCK_PRIORITY LOW in one of the procedures", "Run both procedures at the SERIALIZABLE isolation level"],
  "AB", "Same access order and short transactions reduce lock cycles.", source=AZDL,
  why=["Prevents circular waits.", "Locks are held for less time.", "Good practice after a deadlock, but it prevents none.", "Decides which session is the victim; the deadlock still happens.", "Holds more locks for longer, which makes deadlocks more likely."]),
Q('query', 's', "A vendor query needs OPTION (MAXDOP 1), but you can't change the vendor's code. What should you use?",
  ["A Query Store hint", "A plan guide alert", "Automatic tuning", "A filtered index"],
  "A", "Query Store hints attach query hints to a query by query_id without changing code.", source=QSHINT,
  why=["Adds the hint without code changes.", "Not a real feature.", "Doesn't add MAXDOP hints.", "Doesn't control parallelism."]),

# ---------------- D3 tune (3)
Q('tune', 's', "On a SQL Server VM, an app sends thousands of queries with the values written into the text. Their plans fill 12 GB of cache and are never used again. Which server setting helps?",
  ["optimize for ad hoc workloads", "cost threshold for parallelism", "min memory per query", "query governor cost limit"],
  "A", "It stores a small stub on first execution and the full plan only when a query runs again.", source=VMPERF,
  why=["Stubs for single-use plans.", "Controls parallel plans.", "Sets the smallest memory grant for a running query.", "Refuses queries that are estimated to run too long."]),
Q('tune', 's', "You configure Resource Governor on the primary replica of an availability group. What happens on the secondary replicas?",
  ["Nothing; configure it on each replica", "It's copied with the next log block", "It's applied after the first failover", "It's read from the availability group"],
  "A", "Resource Governor settings don't propagate; configure every instance in the group.", source=RG,
  why=["Each instance needs its own setup.", "Not replicated.", "Not replicated.", "Not stored in the group."]),
Q('tune', 's', "A procedure's best plan depends on whether it's called for a small or a huge customer, and one cached plan hurts the other. Which IQP feature addresses this at compatibility level 160?",
  ["Parameter sensitive plan optimization", "Table variable deferred compilation", "Interleaved execution", "Batch mode adaptive joins"],
  "A", "PSP optimization keeps several plans for one parameterized query.", source=IQP,
  why=["Multiple plans per parameter range.", "Fixes table variable estimates.", "For multi-statement TVFs.", "Chooses join types at run time only."]),

# ---------------- D4 agent (3)
Q('agent', 's', "On a managed instance, a job fills a helper table in tempdb. After a failover the table is missing, and queries fail until someone starts the job by hand. Which schedule type should the job get?",
  ["When SQL Server Agent starts", "Start whenever the CPUs become idle", "Recurring, once every hour", "One time, after the next failover"],
  "A", "tempdb is created again and Agent starts again after each failover, so this schedule runs the job every time.", source=MIAGENT,
  why=["Runs on every Agent start.", "Not supported on Managed Instance.", "Queries could fail for up to an hour after each failover.", "A one-time schedule needs a date and time, and runs only once."]),
Q('agent', 's', "You need to see the outcome of every run of the NightlyBackups job with T-SQL. What should you run?",
  ["EXEC msdb.dbo.sp_help_jobhistory", "EXEC msdb.dbo.sp_add_jobserver", "SELECT * FROM sys.dm_exec_requests", "EXEC sp_who2 on the instance"],
  "A", "sp_help_jobhistory lists the history of a job's runs from msdb.", source=JOBHIST,
  why=["Returns job run history.", "Targets a job at a server.", "Running requests only.", "Current sessions only."]),
Q('agent', 's', "An application raises custom error 50010, but the SQL Agent alert for that error never fires. What is the likely reason?",
  ["It isn't written to the application log", "The alert has no response job attached to it", "The alert's operator has no pager address set", "The error's severity is below the value 19"],
  "A", "Agent alerts compare events in the Windows application log; errors not logged there can't fire alerts.", source=AGALERTS,
  why=["Agent reads the application log.", "A job response is optional.", "Pager isn't required.", "Any logged severity can alert."]),

# ---------------- D4 iac (2)
Q('iac', 's', "A Bicep file takes the SQL admin password as a parameter. How should you declare it so the value isn't logged or shown in deployment history?",
  ["Add the @secure() decorator", "Put it in a .bicepparam file", "Add the @sealed() decorator", "Use readEnvironmentVariable()"],
  "A", "@secure() keeps the parameter value out of logs and deployment history.", source=BICEP,
  why=["Hides the value.", "The file keeps the password as plain text.", "Makes Bicep stricter about the properties of an object type; it hides nothing.", "Puts the value into the compiled parameters; it doesn't hide it."]),
Q('iac', 's', "Microsoft Support asks for one value that identifies all the operations of a failed template deployment. What should you send?",
  ["The correlation ID", "The operation ID", "The template hash", "The deployment name"],
  "A", "Each deployment has a correlation ID that Support uses to trace its operations.", source=DEPHIST,
  why=["Identifies the deployment's operations.", "Each operation of the deployment has its own ID.", "Every deployment of the same template has the same hash.", "Names can be used again, so one may stand for several deployments."]),

# ---------------- D4 jobs (3)
Q('jobs', 's', "Which database can you use as the job database of an elastic job agent?",
  ["A new, empty Azure SQL Database at S1 or above", "A Hyperscale database already holding app data", "A serverless database with auto-pause enabled", "The master database of the target logical server"],
  "A", "The job database must be new and empty; Hyperscale and auto-pausing serverless aren't supported.", source=EJOBS,
  why=["Meets the requirements.", "Hyperscale isn't supported.", "Auto-pause isn't supported.", "Not allowed."]),
Q('jobs', 's', "In Azure Automation, you wrote a PowerShell script that runs T-SQL on a SQL Server. The firewall of that server blocks Azure datacenter IP ranges. What should you use?",
  ["A Hybrid Runbook Worker", "A system-assigned managed identity", "A private endpoint for the account", "A self-hosted integration runtime"],
  "A", "A Hybrid Runbook Worker runs in your network, and its IP can be allowed on the firewall.", source=AUTOSQL,
  why=["Runs where the server is reachable.", "Solves the sign-in, not the blocked network path.", "Lets your network reach the Automation account; runbooks still run in Azure.", "Gives Data Factory pipelines a way in; it doesn't run runbooks."]),
Q('jobs', 's', "Why must elastic job scripts be written so they can run more than once safely?",
  ["Failed steps are retried automatically", "Jobs always run twice on each target", "Target lists are cached for 24 hours", "Output tables are cleared on each run"],
  "A", "Elastic jobs retry failed steps a set number of times, so scripts must be idempotent.", source=EJOBS,
  why=["Retries rerun the script.", "They run once unless retried.", "Targets are enumerated at run time.", "Output isn't cleared."]),

# ---------------- D5 hadr (3)
Q('hadr', 's', "A business-critical Azure SQL Database needs an RTO of about a minute and an RPO of seconds if its region fails, with a stable connection string. What should you configure?",
  ["A failover group", "Geo-restore from GZRS", "Zone redundancy", "Active geo-replication"],
  "A", "Failover groups replicate asynchronously to another region and keep listener names, with fast failover.", source=FOGDB,
  why=["Cross-region, stable endpoint.", "Takes hours and gives the database a new server name.", "Only within a region.", "As fast, but the app has to connect to another server name after a failover."]),
Q('hadr', 's', "An on-premises SQL Server 2022 needs a DR copy in Azure that can fail back to on-premises after a disaster. Which option supports both directions?",
  ["Managed Instance link", "Geo-restore", "Active geo-replication", "BACPAC exports"],
  "A", "With SQL Server 2022 and 2025 the link supports failover and failback between SQL Server and Managed Instance.", source=MILINK,
  why=["Two-way DR with failback.", "Azure SQL only; no on-premises source.", "Azure SQL Database only.", "Offline copies only."]),
Q('hadr', 's', "Your DR drill runs on a SQL Database failover group whose databases use TDE with a customer-managed key. What must you confirm on the secondary server first?",
  ["It can reach the TDE key in Key Vault", "It has a server-level rule for 0.0.0.0", "It runs the Always-up-to-date policy", "It has Query Store in READ_ONLY mode"],
  "A", "Without access to the key, databases on the secondary would be inaccessible after failover.", source=TDEAZ,
  why=["Key access keeps databases online.", "Over-permissive, unrelated.", "A Managed Instance setting.", "Unrelated to failover."]),

# ---------------- D5 backup (3)
Q('backup', 's', "You change a database's backup storage redundancy from GRS to ZRS. Which backups use ZRS?",
  ["Only backups taken after the change", "All backups, including older ones", "Only long-term retention backups", "None until the server is restarted"],
  "A", "Redundancy changes apply to future backups and can take up to 48 hours.", source=BACKUPS,
  why=["Future backups only.", "Existing backups aren't moved.", "Not limited to LTR.", "No restart involved."]),
Q('backup', 's', "An LTR policy is W=0, M=0, Y=5, WeekOfYear=3. What does it keep?",
  ["The third full backup of each year for five years", "The first full backup of each year for five years", "The first three full backups of each year for five years", "The fifth full backup of each year for three years"],
  "A", "Y=5 with WeekOfYear=3 keeps the backup from the third week of each year for five years.", source=LTR,
  why=["Yearly backup from week 3.", "That would be WeekOfYear=1.", "WeekOfYear picks one week, so only one backup a year.", "Mixes up the two numbers: Y is how long, WeekOfYear is which one."]),
Q('backup', 'dd', "Complete the T-SQL to restore a backup from Blob Storage to a managed instance.\n```sql\nCREATE CREDENTIAL [https://bkp01.blob.core.windows.net/sales]\n  WITH IDENTITY = '{{1}}', SECRET = 'sv=2025-07-05&sr=c&sp=rl&sig=...';\nRESTORE DATABASE Sales FROM {{2}} = 'https://bkp01.blob.core.windows.net/sales/Sales.bak';\n```",
  [["SHARED ACCESS SIGNATURE", "MANAGED IDENTITY", "bkp01"], ["URL", "DISK", "DATABASE_SNAPSHOT"]],
  "AA", "The secret is a shared access signature (SAS) token, so the identity must be the fixed text SHARED ACCESS SIGNATURE; a managed identity has no secret. The restore reads FROM URL: managed instances can't restore from a disk, and a snapshot only reverts a database on SQL Server.", source=MIRESTORE),

# ---------------- D5 repl (2)
Q('repl', 's', "You create the secondary managed instance for a failover group, but the group can't be created because of a DNS mismatch. What did you miss?",
  ["Use the primary as DNS zone partner", "Give the secondary the same name as the primary instance", "Place the secondary in the same region as the primary", "Use a public endpoint on both instances"],
  "A", "Both instances must share a DNS zone, so create the secondary with DNSZonePartner set to the primary.", source=FOGMI,
  why=["Shared DNS zone is required.", "Names must be unique.", "The secondary must be in another region.", "Not related to the DNS zone."]),
Q('repl', 'm2', "Which two jobs run on a log shipping secondary server? Each correct answer is a complete solution.",
  ["The copy job", "The restore job", "The backup job", "The alert job", "The cleanup job of CDC"],
  "AB", "The secondary copies log backups and restores them; the backup job runs on the primary and the alert job on the monitor.", source=LOGSHIP,
  why=["Copies backups from the share.", "Restores them.", "Runs on the primary.", "Runs on the monitor server.", "Not part of log shipping."]),
]
