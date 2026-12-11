# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'ws': 'Workspaces, datastores, compute and access',
 'assets': 'Data assets, environments, components and registries',
 'iac': 'GitHub Actions, Bicep, Git and network isolation',
 'train': 'MLflow tracking, AutoML, sweeps, distributed training and pipelines',
 'reg': 'Model registration, feature retrieval, Responsible AI and archiving',
 'deploy': 'Online and batch endpoints, troubleshooting and safe rollout',
 'mon': 'Model monitoring, drift and retraining triggers',
 'fdy': 'Foundry resources, projects, RBAC and networking',
 'models': 'Foundry model deployments, selection, versions and PTUs',
 'prompt': 'Prompt design, variants and version control',
 'geval': 'Generative AI evaluation datasets and evaluators',
 'obs': 'Generative AI monitoring, tracing and cost',
 'rag': 'RAG retrieval tuning, hybrid search and embeddings',
 'ft': 'Fine-tuning methods, synthetic data and deployment',
}
DOMAIN = {'ws': 1, 'assets': 1, 'iac': 1, 'train': 2, 'reg': 2, 'deploy': 2, 'mon': 2,
          'fdy': 3, 'models': 3, 'prompt': 3, 'geval': 4, 'obs': 4, 'rag': 5, 'ft': 5}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
