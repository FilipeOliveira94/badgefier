# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'plat': 'Platform components and compute choice',
 'ingest': 'Auto Loader and COPY INTO',
 'connect': 'Lakeflow Connect, JDBC/REST and semi-structured data',
 'xform': 'Cleaning, joins, deduplication and aggregation',
 'gold': 'Pipelines, gold objects and data quality',
 'jobs': 'Lakeflow Jobs: tasks, control flow and triggers',
 'cicd': 'Git folders, bundles and the CLI',
 'perf': 'Spark UI, clustering and troubleshooting',
 'uc': 'Unity Catalog tables and privileges',
 'fgac': 'Row filters, column masks and ABAC',
}
DOMAIN = {'plat': 1, 'ingest': 2, 'connect': 2, 'xform': 3, 'gold': 3, 'jobs': 4, 'cicd': 5, 'perf': 6, 'uc': 7, 'fgac': 7}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
