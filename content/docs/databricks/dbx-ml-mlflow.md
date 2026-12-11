---
id: dbx-ml-mlflow
title: MLflow tracking and the Unity Catalog model registry
platform: databricks
summary: Experiments and runs, manual logging, Databricks Autologging, finding the best run with the client API, comparing runs, MLflow 3 Logged Models, registering models in Unity Catalog, tags and champion/challenger aliases.
verified: 2026-12
---
MLflow on Databricks is managed: the tracking server lives in your workspace and the model registry lives in **Unity Catalog**. MLflow 3 (preinstalled from DBR 17.1 ML) makes models first-class **Logged Models**.

## Experiments and runs
tags: dbx.mlflow
> - A **run** records one execution of training code: **parameters**, **metrics**, **tags**, **artifacts** (files, plots, models) and the source notebook version.
> - **Notebook experiments** are the default for runs started in a notebook; **workspace experiments** (`mlflow.set_experiment("/Shared/...")`) accept runs from any notebook or API.
> - Manual logging: `mlflow.log_param`, `log_params`, `log_metric` (with `step` for curves), `log_metrics`, `log_artifact`, `set_tag`, and `mlflow.<flavor>.log_model`.

```python
with mlflow.start_run(run_name="rf-depth-8") as run:
    mlflow.log_params({"max_depth": 8, "n_estimators": 200})
    model.fit(X_train, y_train)
    mlflow.log_metric("rmse", rmse)
    mlflow.log_artifact("residuals.png")
    mlflow.sklearn.log_model(model, name="model", input_example=X_train[:5])
```

Parameters are written once per run; metrics can be logged many times (a history per key). Artifacts are files, so a plot or CSV goes through `log_artifact` (or `log_figure`), not `log_metric`.

## Databricks Autologging
tags: dbx.mlflow
> - On by default in interactive Python notebooks on classic clusters with DBR ML (it calls `mlflow.autolog()`); **not** automatic on **serverless**, where you call `mlflow.autolog()` yourself.
> - Captures parameters, metrics, model files and signatures for scikit-learn, Spark MLlib, XGBoost, LightGBM, PyTorch Lightning, TensorFlow/Keras and more.
> - Defaults: `log_models=True`, `log_model_signatures=True`, `log_input_examples=False`.
> - Turn off with `mlflow.autolog(disable=True)`; admins can disable it workspace-wide.
> - Runs only on the driver: code on workers must call `mlflow.autolog()` itself.

## Finding and comparing runs
tags: dbx.mlflow
> - `mlflow.search_runs(experiment_ids=[...], filter_string=..., order_by=["metrics.rmse ASC"])` returns a **pandas DataFrame**.
> - `MlflowClient().search_runs(...)` returns `Run` objects; take the first after ordering by the metric to get the best run.
> - In the UI, select two or more runs and click **Compare**: parameter and metric tables, **Show diff only**, and charts (parallel coordinates, scatter, contour).
> - UI search syntax: `metrics.r2 > 0.8`, `params.max_depth = "8"`, `tags.team = "risk"`.

```python
from mlflow import MlflowClient
best = MlflowClient().search_runs(experiment_ids=[exp_id],
        order_by=["metrics.val_auc DESC"], max_results=1)[0]
best.info.run_id, best.data.metrics["val_auc"]
```

When comparing two runs for production, compare the same metric on the same held-out data; also weigh latency, model size and how the metric varies across runs, not just the single best number. Deleted runs stay restorable for 30 days.

## MLflow 3 Logged Models
tags: dbx.mlflow
> - `log_model()` creates a **LoggedModel** with its own `model_id`, linked to parameters, metrics, code and the runs that produced or evaluated it.
> - Metrics can be logged against a model with `mlflow.log_metric(..., model_id=...)`; `mlflow.search_logged_models` filters and orders models by metric.
> - Each experiment has a **Models** tab; model metrics show up on the Unity Catalog model version page across workspaces.

## Registering models in Unity Catalog
tags: dbx.model-registry
> - Models get three-level names: `catalog.schema.model`. MLflow 3 uses the UC registry (`databricks-uc`) by default; older clients call `mlflow.set_registry_uri("databricks-uc")`.
> - Register with `mlflow.register_model("runs:/<run_id>/model", "cat.sch.model")` or `log_model(..., registered_model_name=...)`; `MlflowClient().create_model_version` is the lower-level API.
> - A **signature is required** for UC model versions: pass `input_example` or `signature=infer_signature(X, y)`; autologging adds one.
> - Privileges: `USE CATALOG`, `USE SCHEMA`, `CREATE MODEL` on the schema to create; **EXECUTE** on the model to load it.

Benefits over the legacy **workspace model registry**: one registry shared by every workspace on the metastore, centralized UC access control and audit, **lineage** to training tables and features, flexible **aliases** instead of four fixed stages, and environment separation by catalog. `MlflowClient().copy_model_version(src, dst)` promotes a version from a staging catalog to a prod catalog (deploy-models pattern).

## Aliases and tags
tags: dbx.model-registry
> - **Stages are not supported** in Unity Catalog: use **aliases** and **tags**.
> - An **alias** is a mutable pointer to exactly one version: `client.set_registered_model_alias(name, "Champion", version)`; load with `models:/cat.sch.model@Champion`; remove with `delete_registered_model_alias`.
> - Champion/challenger: validate the new version as `Challenger`, then move `Champion` to it; consumers using `@Champion` pick it up with no code change.
> - Tags: `set_model_version_tag` / `delete_model_version_tag` for a version, `set_registered_model_tag` / `delete_registered_model_tag` for the model; needs ownership or `APPLY TAG`.

`client.get_model_version_by_alias(name, "Champion")` returns the version behind an alias. A model can have up to 10 aliases. Tags are key-value labels for status or metadata (for example `validation_status=approved`); they don't change which version is served.
