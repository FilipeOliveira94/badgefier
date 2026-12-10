# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'code': 'Python projects, dependencies, UDFs and tests',
 'pipe': 'Lakeflow pipelines, AUTO CDC and dataset choice',
 'stream': 'Stateful Structured Streaming',
 'orch': 'Lakeflow Jobs authoring and compute choice',
 'acq': 'Ingestion from buses, storage and databases (CDC)',
 'share': 'OpenSharing, Clean Rooms and Lakehouse Federation',
 'manip': 'Windows, joins, VARIANT and AI functions',
 'dq': 'Data quality expectations and quarantine',
 'mon': 'System tables, event logs, alerts and job monitoring',
 'layout': 'Managed tables, clustering and deletion vectors',
 'tune': 'Query profiles, caching and change data feed',
 'acl': 'Least privilege and ABAC policies',
 'privacy': 'PII protection, anonymization and erasure',
 'gov': 'Tags, comments and permission inheritance',
 'debug': 'Diagnosing failures and repairing runs',
 'deploy': 'Bundles and Git-based CI/CD',
 'model': 'Layouts, dimensional models and metric views',
}
DOMAIN = {'code': 1, 'pipe': 1, 'stream': 1, 'orch': 1, 'acq': 2, 'share': 2, 'manip': 3, 'dq': 3, 'mon': 4,
          'layout': 5, 'tune': 5, 'acl': 6, 'privacy': 6, 'gov': 7, 'debug': 8, 'deploy': 8, 'model': 9}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
