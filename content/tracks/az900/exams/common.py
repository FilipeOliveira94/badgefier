# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'cloud': 'Cloud computing and the shared responsibility model',
 'models': 'Public, private, hybrid and multicloud models',
 'consume': 'Consumption-based model, pricing models and serverless',
 'benefits': 'Benefits of cloud services',
 'types': 'IaaS, PaaS and SaaS',
 'arch': 'Regions, availability zones and region pairs',
 'hier': 'Resource groups, subscriptions and management groups',
 'compute': 'Azure compute and application hosting',
 'net': 'Azure networking',
 'storage': 'Azure Storage services, tiers and redundancy',
 'migrate': 'Moving files and migrating to Azure',
 'identity': 'Microsoft Entra ID, authentication and Azure RBAC',
 'security': 'Zero Trust, defense in depth and Defender for Cloud',
 'cost': 'Cost factors, pricing calculator, Cost Management and tags',
 'gov': 'Microsoft Purview, Azure Policy and resource locks',
 'tools': 'Management tools, Azure Arc, ARM and IaC',
 'monitor': 'Azure Advisor, Service Health and Azure Monitor',
}
DOMAIN = {'cloud': 1, 'models': 1, 'consume': 1, 'benefits': 1, 'types': 1,
          'arch': 2, 'hier': 2, 'compute': 2, 'net': 2, 'storage': 2, 'migrate': 2, 'identity': 2, 'security': 2,
          'cost': 3, 'gov': 3, 'tools': 3, 'monitor': 3}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
