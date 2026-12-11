# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'deploy': 'Choosing and deploying Azure SQL offerings, Azure Arc, SQL database in Fabric and patching',
 'scale': 'Configuring tiers, pools, Hyperscale, VMs, partitioning, sharding and compression',
 'migrate': 'Migration strategies, tools, copy and move, and troubleshooting',
 'auth': 'Microsoft Entra and SQL authentication, principals, permissions and least privilege',
 'protect': 'TDE, Always Encrypted, object encryption, firewall rules and private access',
 'comply': 'Classification, auditing, change tracking, masking, ledger, RLS and Defender for SQL',
 'monitor': 'Baselines, metrics, DMVs, database watcher, Extended Events and alerts',
 'query': 'Query Store, blocking, DMVs, indexes, plans and Intelligent Insights',
 'tune': 'Index and statistics maintenance, integrity checks, automatic tuning, Resource Governor, scoped configuration, scaling and IQP',
 'agent': 'SQL Server Agent jobs, schedules, alerts and notifications',
 'iac': 'Deploying with ARM, Bicep, Azure PowerShell and Azure CLI',
 'jobs': 'Elastic jobs, Azure Automation and alerts on database tasks',
 'hadr': 'HA/DR strategy by RPO and RTO, zone redundancy and DR testing',
 'backup': 'Automated and native backups, point-in-time restore and long-term retention',
 'repl': 'Active geo-replication, failover groups, availability groups, FCIs and log shipping',
}
DOMAIN = {'deploy': 1, 'scale': 1, 'migrate': 1, 'auth': 2, 'protect': 2, 'comply': 2,
          'monitor': 3, 'query': 3, 'tune': 3, 'agent': 4, 'iac': 4, 'jobs': 4,
          'hadr': 5, 'backup': 5, 'repl': 5}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
