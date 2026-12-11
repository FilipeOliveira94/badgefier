# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'size': 'Capacity planning and sizing',
 'ha': 'HA and DR design, maintenance windows',
 'conn': 'Connectivity, encryption, pooling and auditing',
 'choose': 'Choosing database solutions, vectors and generative AI',
 'access': 'IAM, database users and authentication',
 'mon': 'Monitoring, troubleshooting and alerts',
 'backup': 'Backup, recovery, RTO and RPO',
 'perf': 'Cost and performance optimization',
 'auto': 'Automating maintenance, exports and upgrades',
 'mig': 'Migration strategies and Database Migration Service',
 'conv': 'Heterogeneous conversion and migration tools',
 'fallback': 'Validation, cutover, reverse replication and fallback',
 'deploy': 'Provisioning and automated deployment',
 'replica': 'Read replicas and multi-region replication',
 'drtest': 'Testing and monitoring HA and DR',
}
DOMAIN = {'size': 1, 'ha': 1, 'conn': 1, 'choose': 1,
          'access': 2, 'mon': 2, 'backup': 2, 'perf': 2, 'auto': 2,
          'mig': 3, 'conv': 3, 'fallback': 3,
          'deploy': 4, 'replica': 4, 'drtest': 4}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
