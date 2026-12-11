# kinds: 's' single, 'm2'/'m3' choose two/three, 'yn' yes/no per statement, 'order', 'dd' (see CLAUDE.md)
TOPICS = {
 'plat': 'ML runtime, compute and MLOps strategy',
 'fs': 'Feature Store in Unity Catalog',
 'track': 'MLflow tracking, autologging and run comparison',
 'reg': 'Unity Catalog model registry, tags and aliases',
 'eda': 'Summary statistics, outliers and feature comparison',
 'prep': 'Imputation, one-hot encoding and log transforms',
 'algo': 'Algorithm choice, imbalance and bias-variance',
 'pipe': 'Estimators, transformers and Spark ML pipelines',
 'tune': 'Hyperparameter tuning, Optuna and cross-validation',
 'eval': 'Metrics, SHAP and feature importance',
 'serve': 'Batch, streaming and real-time model serving',
 'mon': 'Data profiling, drift and custom metrics',
}
DOMAIN = {'plat': 1, 'fs': 1, 'track': 1, 'reg': 1, 'eda': 2, 'prep': 2,
          'algo': 3, 'pipe': 3, 'tune': 3, 'eval': 3, 'serve': 4, 'mon': 4}


def Q(t, kind, stem, opts, ans, expl, case=False, source=None, why=None, rev=1, id=None):
    """source: URL of the public page the question is written from (allowed domains: content/source-domains.json).
    rev: bump when the correct answer or the meaning changes (wording fixes keep it).
    id: leave empty; the build assigns e<exam>q<n> by position (append-only). Set it only for shared questions.
    why: optional list, one short rationale per option, in the order written; shown in review."""
    return dict(t=t, kind=kind, stem=stem.strip(), opts=opts, ans=ans, expl=expl, case=case, source=source, why=why, rev=rev, id=id)
