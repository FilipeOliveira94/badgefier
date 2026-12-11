# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'value': 'Benefits of the AWS Cloud and deployment models',
 'econ': 'Cloud economics, licensing and rightsizing',
 'waf': 'Well-Architected Framework pillars',
 'migrate': 'Cloud Adoption Framework and migration strategies',
 'shared': 'Shared responsibility model',
 'iam': 'IAM, root user, Identity Center and credentials',
 'secsvc': 'Security services, encryption and compliance resources',
 'govern': 'Governance, logging and monitoring',
 'infra': 'Ways to use AWS and global infrastructure',
 'compute': 'Compute, containers, serverless and scaling',
 'db': 'Database services and database migration',
 'net': 'Networking and connectivity',
 'storage': 'Storage services and S3 classes',
 'aiml': 'AI/ML and analytics services',
 'other': 'Integration, business, developer, end-user and IoT services',
 'pricing': 'Pricing models and data transfer',
 'billing': 'Billing, budgets and cost tools',
 'support': 'Support plans, resources, partners and Marketplace',
}
DOMAIN = {'value': 1, 'econ': 1, 'waf': 1, 'migrate': 1,
          'shared': 2, 'iam': 2, 'secsvc': 2, 'govern': 2,
          'infra': 3, 'compute': 3, 'db': 3, 'net': 3, 'storage': 3, 'aiml': 3, 'other': 3,
          'pricing': 4, 'billing': 4, 'support': 4}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
