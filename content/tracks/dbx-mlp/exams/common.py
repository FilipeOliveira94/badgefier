# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'sparkml': 'Spark ML pipelines, tuning and batch or streaming scoring',
 'scale': 'Distributed training and tuning: pandas Function API, Ray, Optuna',
 'mlflow': 'Nested runs, programmatic logging and custom pyfunc models',
 'fs': 'Point-in-time lookups, feature pipelines, online and on-demand features',
 'life': 'Model lifecycle architecture and deployment jobs',
 'test': 'Unit and integration testing of ML code',
 'env': 'Environment architecture and bundles for ML assets',
 'retrain': 'Automated retraining and champion selection',
 'drift': 'Drift tests, data profiling, slices and custom metrics',
 'health': 'Monitoring pipelines, inference tables and endpoint health',
 'rollout': 'Blue-green, canary and Model Serving rollouts',
 'custom': 'Registering, deploying and querying custom pyfunc models',
}
DOMAIN = {'sparkml': 1, 'scale': 1, 'mlflow': 1, 'fs': 1,
          'life': 2, 'test': 2, 'env': 2, 'retrain': 2, 'drift': 2, 'health': 2,
          'rollout': 3, 'custom': 3}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
