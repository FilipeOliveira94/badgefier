# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'entra': 'Microsoft Entra users, groups, licenses, guests and SSPR',
 'rbac': 'Azure RBAC roles, scopes and access',
 'gov': 'Policy, locks, tags, resource groups, subscriptions and management groups',
 'cost': 'Budgets, cost alerts and Azure Advisor',
 'stacc': 'Storage firewalls, keys, SAS and Azure Files identity access',
 'stor': 'Storage accounts, redundancy, encryption, replication and AzCopy',
 'blob': 'Blob containers, tiers, lifecycle, soft delete, versioning and file shares',
 'iac': 'ARM templates and Bicep',
 'vm': 'Virtual machines, disks, availability and scale sets',
 'ctr': 'Container Registry, Container Instances and Container Apps',
 'app': 'App Service plans, slots, domains, TLS, backup and networking',
 'vnet': 'VNets, peering, public IPs, routes and troubleshooting',
 'netsec': 'NSGs, ASGs, Bastion, service and private endpoints',
 'dnslb': 'Azure DNS and Azure Load Balancer',
 'mon': 'Azure Monitor metrics, logs, alerts, Insights and Network Watcher',
 'bkp': 'Azure Backup and Site Recovery',
}
DOMAIN = {'entra': 1, 'rbac': 1, 'gov': 1, 'cost': 1, 'stacc': 2, 'stor': 2, 'blob': 2,
          'iac': 3, 'vm': 3, 'ctr': 3, 'app': 3, 'vnet': 4, 'netsec': 4, 'dnslb': 4, 'mon': 5, 'bkp': 5}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
