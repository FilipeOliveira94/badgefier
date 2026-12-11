# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'detect': 'Monitoring, alerting and security findings',
 'logging': 'Logging design, Security Lake and log analysis',
 'logfix': 'Troubleshooting monitoring and logging',
 'irplan': 'Incident response plans, readiness and automation',
 'irresp': 'Responding to events: evidence, containment, root cause',
 'edge': 'Edge protection: WAF, Shield, CloudFront',
 'compute': 'Compute hardening, patching, access and GenAI guardrails',
 'network': 'Network controls, segmentation and private access',
 'authn': 'Authentication and temporary credentials',
 'authz': 'Authorization, policy evaluation and Access Analyzer',
 'transit': 'Data in transit',
 'rest': 'Data at rest, integrity and backups',
 'secrets': 'Keys, secrets, certificates and masking',
 'org': 'Organizations, organisation policies and Control Tower',
 'deploy': 'Consistent deployment, IaC and resource sharing',
 'comply': 'Compliance evaluation and audit evidence',
}
DOMAIN = {'detect': 1, 'logging': 1, 'logfix': 1, 'irplan': 2, 'irresp': 2, 'edge': 3, 'compute': 3, 'network': 3,
          'authn': 4, 'authz': 4, 'transit': 5, 'rest': 5, 'secrets': 5, 'org': 6, 'deploy': 6, 'comply': 6}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
