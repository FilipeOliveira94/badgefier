# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'setup': 'Resource hierarchy, org policies, projects, quotas and identities',
 'bill': 'Billing accounts, budgets and exports',
 'gce': 'Compute choices, VMs, disks and managed instance groups',
 'cont': 'Deploying to GKE, Cloud Run and event-driven serverless',
 'data': 'Choosing and loading data and storage products',
 'net': 'VPCs, firewalls, connectivity and load balancers',
 'iac': 'Infrastructure as code and AI-assisted tooling',
 'opsvm': 'Operating VMs: SSH, snapshots, images and accelerators',
 'opsk8s': 'Operating GKE and Cloud Run: node pools, autoscaling, traffic',
 'opsdata': 'Managing storage and databases: lifecycle, backups, CMEK',
 'opsnet': 'Managing networks: subnets, IPs, routes, DNS, NAT, firewalls',
 'mon': 'Monitoring, logging and diagnostics',
 'iam': 'IAM policies, inheritance and roles',
 'sa': 'Service accounts, impersonation and federation',
}
DOMAIN = {'setup': 1, 'bill': 1,
          'gce': 2, 'cont': 2, 'data': 2, 'net': 2, 'iac': 2,
          'opsvm': 3, 'opsk8s': 3, 'opsdata': 3, 'opsnet': 3, 'mon': 3,
          'iam': 4, 'sa': 4}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
