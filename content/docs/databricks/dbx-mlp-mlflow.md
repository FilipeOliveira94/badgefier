---
id: dbx-mlp-mlflow
title: Advanced MLflow on Databricks - nested runs, programmatic logging and custom pyfunc models
platform: databricks
summary: Parent and child runs for tuning and multi-model experiments, logging metrics, params, tags and artifacts with the client API, custom pyfunc models with artifacts and feature logic, signatures and code_paths.
verified: 2026-12
---
The associate docs cover runs, autologging and the Unity Catalog registry. At professional level you organise **complex experiments** (many related runs), log things autologging does not, and wrap **custom logic** around a model so the same code runs in training, batch and serving.

## Nested runs
tags: dbx.mlflow
> - Open a **parent run**, then start runs inside it with `mlflow.start_run(nested=True)`: each becomes a **child** linked by the `mlflow.parentRunId` tag and is grouped under the parent in the UI.
> - Typical uses: one child per hyperparameter trial, per fold, per model family or per group (store, region) under one parent that holds the summary and the best result.
> - Spark ML tuners and Optuna or Ray Tune trials logged this way can be compared side by side and filtered with `tags.mlflow.parentRunId = '<id>'` in `search_runs`.
> - Runs in other processes (Ray tasks, Spark executors) attach to a parent only if they receive its **run ID** and Databricks credentials; otherwise log from the driver.

```python
with mlflow.start_run(run_name="model-family-sweep") as parent:
    for algo in ["rf", "gbt", "lr"]:
        with mlflow.start_run(run_name=algo, nested=True):
            mlflow.log_param("algo", algo)
            mlflow.log_metric("val_auc", fit_and_score(algo))
    mlflow.log_metric("best_val_auc", best)
```

## Programmatic logging
tags: dbx.mlflow
> - **Fluent API** (`mlflow.log_metric`, `log_params`, `log_dict`, `log_figure`, `log_table`, `log_text`) logs to the active run.
> - **`MlflowClient`** logs to any run by ID (`client.log_metric(run_id, key, value, step=...)`, `client.log_batch(...)`, `client.set_tag(...)`), useful from orchestration code or to add results after a run ended.
> - Use `step` for per-epoch curves; `log_batch` or `log_metrics` reduce API calls when logging many values.
> - Custom metrics computed by hand (business cost, lift at top decile) are logged like any metric; `mlflow.models.evaluate` can take extra custom metrics too.

Log datasets with `mlflow.log_input` to record what a model was trained on. Artifacts larger than a few MB (predictions, reports) go to the run's artifact store or to a Unity Catalog **volume**, with the path logged.

## Custom pyfunc models
tags: dbx.mlflow, dbx.custom-model
> - Subclass **`mlflow.pyfunc.PythonModel`**: `load_context(self, context)` runs **once at load** (read files from `context.artifacts`), `predict(self, context, model_input)` runs **per request or batch**.
> - Pass files with `artifacts={"encoder": "/path/encoder.pkl"}` at log time; MLflow copies them into the model and resolves local paths at load time.
> - Put **real-time feature engineering** (parsing, derived ratios, lookups in a small dictionary) in `predict` so training, batch scoring and serving apply the **same code**.
> - Declare dependencies (`pip_requirements` or `extra_pip_requirements`) and local modules (`code_paths`); a **signature** is required to register in Unity Catalog.

```python
class ChurnWithFeatures(mlflow.pyfunc.PythonModel):
    def load_context(self, context):
        self.model = joblib.load(context.artifacts["model"])
    def predict(self, context, model_input):
        X = model_input.assign(spend_per_visit=model_input.spend / model_input.visits.clip(lower=1))
        return self.model.predict_proba(X[FEATURES])[:, 1]

mlflow.pyfunc.log_model(name="model", python_model=ChurnWithFeatures(),
                        artifacts={"model": "model.joblib"}, signature=sig,
                        registered_model_name="ml.churn.churn_model")
```

Pre-processing that needs **fresh data from other tables** at request time belongs in the feature store (online lookups or on-demand feature functions) rather than in `predict`.

## Signatures, input examples and environments
tags: dbx.mlflow, dbx.custom-model
> - `infer_signature(X_sample, model.predict(X_sample))` records input and output schemas; Unity Catalog rejects models without one.
> - An `input_example` documents the request format and lets MLflow validate the model can be loaded and served.
> - Built-in flavors capture their dependencies; custom pyfunc code must list them.
> - Test the logged model locally (`mlflow.pyfunc.load_model(uri).predict(example)`) before deploying: missing packages are the most common cause of failed endpoint builds.
