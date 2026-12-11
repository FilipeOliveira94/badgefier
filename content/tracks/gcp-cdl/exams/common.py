# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'xform': 'Cloud benefits, transformation drivers and Google Cloud differentiators',
 'concepts': 'Cloud models, networking basics, regions and shared responsibility',
 'dataval': 'Value of data, data types, supply chain and governance',
 'dataprod': 'Choosing data products, storage classes and database migration',
 'analytics': 'Looker, streaming analytics and data pipelines',
 'aifund': 'AI, ML, generative and agentic AI, data quality and responsible AI',
 'aiprod': 'Agent Platform, pre-trained APIs, AutoML, AI Hypercomputer and BigQuery ML',
 'migrate': 'Migration strategies and compute terms',
 'infra': 'Compute Engine, GKE, Cloud Run and hybrid or multicloud products',
 'api': 'APIs, monetization and Apigee',
 'secfund': 'Threats, security principles, encryption and identity',
 'secgoog': 'Google security products, secure infrastructure and trust',
 'cost': 'CapEx and OpEx, FinOps, resource hierarchy and consumption controls',
 'ops': 'Observability, reliability, resilience and SRE measures',
}
DOMAIN = {'xform': 1, 'concepts': 1,
          'dataval': 2, 'dataprod': 2, 'analytics': 2,
          'aifund': 3, 'aiprod': 3,
          'migrate': 4, 'infra': 4, 'api': 4,
          'secfund': 5, 'secgoog': 5,
          'cost': 6, 'ops': 6}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
