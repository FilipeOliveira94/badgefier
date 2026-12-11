# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'repr': 'Structured, semi-structured and unstructured data',
 'store': 'File formats and data stores',
 'work': 'Transactional and analytical workloads',
 'roles': 'Data roles and responsibilities',
 'rel': 'Relational concepts, normalization, SQL and objects',
 'azsql': 'Azure SQL family',
 'oss': 'Azure databases for PostgreSQL and MySQL',
 'stor': 'Azure Blob, Data Lake, Files and Table storage',
 'cosmos': 'Azure Cosmos DB use cases and APIs',
 'ingest': 'Data ingestion and processing',
 'astore': 'Analytical data stores',
 'svc': 'Microsoft Fabric and Azure Databricks',
 'rt': 'Batch, streaming and real-time services',
 'pbi': 'Power BI capabilities, models and visuals',
}
DOMAIN = {'repr': 1, 'store': 1, 'work': 1, 'roles': 1, 'rel': 2, 'azsql': 2, 'oss': 2,
          'stor': 3, 'cosmos': 3, 'ingest': 4, 'astore': 4, 'svc': 4, 'rt': 4, 'pbi': 4}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
