# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'ingest': 'Data ingestion (streams, CDC, SaaS, files)',
 'xform': 'Transformation (Glue, EMR, Lambda, Athena)',
 'orch': 'Pipeline orchestration (Step Functions, MWAA, EventBridge)',
 'prog': 'Programming concepts (SQL, IaC, CI/CD)',
 'store': 'Choosing a data store',
 'catalog': 'Data cataloging (Glue Data Catalog, crawlers)',
 'lifecycle': 'Data lifecycle (S3 classes, retention, TTL)',
 'model': 'Data models and schema design (Redshift, partitioning)',
 'ops': 'Automating data processing',
 'analyze': 'Analyzing data (Athena, Redshift, QuickSight)',
 'monitor': 'Monitoring and logging (CloudWatch, CloudTrail)',
 'quality': 'Data quality',
 'authn': 'Authentication (IAM roles, secrets)',
 'authz': 'Authorization (IAM policies, Lake Formation)',
 'encrypt': 'Encryption and masking',
 'audit': 'Audit, privacy and governance',
}
DOMAIN = {'ingest': 1, 'xform': 1, 'orch': 1, 'prog': 1, 'store': 2, 'catalog': 2, 'lifecycle': 2, 'model': 2,
          'ops': 3, 'analyze': 3, 'monitor': 3, 'quality': 3, 'authn': 4, 'authz': 4, 'encrypt': 4, 'audit': 4}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
