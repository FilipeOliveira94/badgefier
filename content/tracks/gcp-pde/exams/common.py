# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'sec': 'Security, IAM, encryption and compliance by design',
 'rel': 'Reliability, data fidelity and validation',
 'port': 'Flexibility, portability and governance staging',
 'mig': 'Data migrations and transfer services',
 'plan': 'Planning pipelines: sources, sinks, networking',
 'batch': 'Building batch pipelines and choosing services',
 'stream': 'Pub/Sub and Dataflow streaming',
 'deploy': 'Deploying pipelines: orchestration, templates, CI/CD',
 'store': 'Choosing storage systems and lifecycle',
 'dw': 'BigQuery warehouse modeling and table design',
 'lake': 'Data lakes and data platform governance',
 'viz': 'BI performance and secure analyst access',
 'ml': 'BigQuery ML, generative AI and RAG data',
 'share': 'Sharing data: BigQuery sharing and views',
 'cost': 'Cost, editions, reservations and workload organization',
 'auto': 'Automation with Managed Airflow DAGs',
 'mon': 'Monitoring, troubleshooting and quotas',
 'fail': 'Failures, recovery and replication',
}
DOMAIN = {'sec': 1, 'rel': 1, 'port': 1, 'mig': 1,
          'plan': 2, 'batch': 2, 'stream': 2, 'deploy': 2,
          'store': 3, 'dw': 3, 'lake': 3,
          'viz': 4, 'ml': 4, 'share': 4,
          'cost': 5, 'auto': 5, 'mon': 5, 'fail': 5}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
