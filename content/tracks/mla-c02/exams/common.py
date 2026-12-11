# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'ingest': 'Collecting and storing data, formats, streaming and vector stores',
 'feat': 'Transformation, feature engineering, Feature Store and GenAI data prep',
 'dq': 'Data quality, labeling, bias and class imbalance',
 'select': 'Choosing ML models, foundation models, AI services and RAG patterns',
 'train': 'Training, tuning and customizing models',
 'eval': 'Evaluating ML and GenAI models, experiments and explainability',
 'deploy': 'Inference options, FM hosting, agents and RAG configuration',
 'infra': 'Provisioning, containers, VPC endpoints, scaling and knowledge bases',
 'mlops': 'Pipelines, CI/CD, Model Registry, prompt and agent versions',
 'monitor': 'Monitoring models, drift, A/B tests, FMs and agents',
 'cost': 'Cost and performance optimization',
 'sec': 'Securing ML and AI workloads, endpoints and FMs',
}
DOMAIN = {'ingest': 1, 'feat': 1, 'dq': 1, 'select': 2, 'train': 2, 'eval': 2,
          'deploy': 3, 'infra': 3, 'mlops': 3, 'monitor': 4, 'cost': 4, 'sec': 4}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
