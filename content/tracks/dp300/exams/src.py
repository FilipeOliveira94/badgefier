# Shared source URLs for this track's exams (public Microsoft Learn pages, opened 2026-12).
L = "https://learn.microsoft.com/en-us/"
AZ = L + "azure/azure-sql/database/"
MI = L + "azure/azure-sql/managed-instance/"
VM = L + "azure/azure-sql/virtual-machines/windows/"
S = L + "sql/"
R = S + "relational-databases/"
V = "?view=sql-server-ver17"
AG = L + "ssms/agent/"

# Platform, scale and deployment
VCORE = AZ + "service-tiers-sql-database-vcore"
HYPER = AZ + "service-tier-hyperscale"
POOL = AZ + "elastic-pool-overview"
SHARD = AZ + "elastic-scale-introduction"
SCALE = AZ + "scale-resources"
SERVERLESS = AZ + "serverless-tier-overview"
READSCALE = AZ + "read-scale-out"
MIOV = MI + "sql-managed-instance-paas-overview"
VMPERF = VM + "performance-guidelines-best-practices-checklist"
IAAS = VM + "sql-server-iaas-agent-extension-automate-management"
AUTOPATCH = VM + "automated-patching"
ARC = S + "sql-server/azure-arc/overview"
FABSQL = L + "fabric/database/sql/overview"
COMPRESS = R + "data-compression/data-compression"
PART = R + "partitions/partitioned-tables-and-indexes" + V

# Migration
MIGMI = "https://learn.microsoft.com/data-migration/sql-server/managed-instance/guide"
MIGDB = "https://learn.microsoft.com/data-migration/sql-server/database/guide"
SSMSMIG = "https://learn.microsoft.com/ssms/migrate/migrate-sql-server-azure-sql"
MILINK = MI + "managed-instance-link-feature-overview"
LRS = MI + "log-replay-service-overview"
MICOPY = MI + "database-copy-move-how-to"
DBCOPY = AZ + "database-copy"

# Security
LOGINS = AZ + "logins-create-manage"
ENTRA = AZ + "authentication-aad-overview"
ENTRAONLY = AZ + "authentication-azure-ad-only-authentication"
CUSER = S + "t-sql/statements/create-user-transact-sql" + V
FIREWALL = AZ + "firewall-configure"
PE = AZ + "private-endpoint-overview"
VNETRULE = AZ + "vnet-service-endpoint-rule-overview"
TDEAZ = AZ + "transparent-data-encryption-tde-overview"
AE = R + "security/encryption/always-encrypted-database-engine" + V
AEENC = R + "security/encryption/always-encrypted-enclaves" + V
CLE = R + "security/encryption/encrypt-a-column-of-data" + V
CLASSIFY = AZ + "data-discovery-and-classification-overview"
DEFENDER = AZ + "azure-defender-for-sql"
LEDGERAZ = AZ + "ledger-overview"
CDC = R + "track-changes/about-change-data-capture-sql-server" + V
CT = R + "track-changes/about-change-tracking-sql-server" + V
DDMAZ = AZ + "dynamic-data-masking-overview"
RLS = R + "security/row-level-security" + V
AUDIT = AZ + "auditing-overview"

# Monitoring and query performance
DMVMON = AZ + "monitoring-with-dmvs"
AZMON = AZ + "monitoring-sql-database-azure-monitor"
WATCHER = L + "azure/azure-sql/database-watcher-overview"
XE = AZ + "xevent-db-diff-from-svr"
INSIGHTS = AZ + "intelligent-insights-overview"
QS = R + "performance/monitoring-performance-by-using-the-query-store" + V
QSBP = R + "performance/best-practice-with-the-query-store" + V
QSHINT = R + "performance/query-store-hints" + V
BLOCK = AZ + "understand-resolve-blocking"
AZDL = AZ + "analyze-prevent-deadlocks"
PLANS = R + "performance/execution-plans" + V
DMREQ = R + "system-dynamic-management-objects/sys-dm-exec-requests-transact-sql" + V
QPI = AZ + "query-performance-insight-use"

# Configuration for performance
REINDEX = R + "indexes/reorganize-and-rebuild-indexes"
STATS = R + "statistics/statistics"
CHECKDB = S + "t-sql/database-console-commands/dbcc-checkdb-transact-sql"
AUTOTUNE = AZ + "automatic-tuning-overview"
RG = R + "resource-governor/resource-governor"
IQP = R + "performance/intelligent-query-processing"
DBSCOPED = S + "t-sql/statements/alter-database-scoped-configuration-transact-sql" + V

# Automation
MIAGENT = MI + "job-automation-managed-instance"
CJOB = AG + "create-a-job"
SCHED = AG + "create-a-schedule"
OPERATOR = AG + "create-an-operator"
AGALERTS = AG + "alerts"
JOBHIST = AG + "view-the-job-history"
BICEP = AZ + "single-database-create-bicep-quickstart"
PSCREATE = AZ + "scripts/create-and-configure-database-powershell"
CLICREATE = AZ + "scripts/create-and-configure-database-cli"
WHATIF = L + "azure/azure-resource-manager/templates/deploy-what-if"
DEPHIST = L + "azure/azure-resource-manager/templates/deployment-history"
EJOBS = AZ + "elastic-jobs-overview"
EJOBSQL = AZ + "elastic-jobs-tsql-create-manage"
AUTOSQL = L + "azure/automation/manage-sql-server-in-automation"
AUTOMANAGE = AZ + "automation-manage"

# HA/DR
MIBC = MI + "business-continuity-high-availability-disaster-recover-hadr-overview"
HAZONE = AZ + "high-availability-sla-local-zone-redundancy"
BACKUPS = AZ + "automated-backups-overview"
RECOVER = AZ + "recovery-using-backups"
LTR = AZ + "long-term-retention-overview"
BKURL = R + "backup-restore/sql-server-backup-to-url"
MIRESTORE = MI + "restore-sample-database-quickstart"
GEOREP = AZ + "active-geo-replication-overview"
FOGDB = AZ + "auto-failover-group-sql-db"
FOGMI = MI + "failover-group-sql-mi"
AGVM = VM + "availability-group-overview"
FCIVM = VM + "failover-cluster-instance-overview"
LOGSHIP = S + "database-engine/log-shipping/about-log-shipping-sql-server"

# Added after the source review
IXGUIDE = R + "sql-server-index-design-guide" + V
PITRSQL = R + "backup-restore/restore-a-sql-server-database-to-a-point-in-time-full-recovery-model"
