---
id: dbx-ml-platform
title: Databricks ML runtime, compute and MLOps strategy
platform: databricks
summary: Databricks Runtime for Machine Learning, compute and access modes for ML, the dev/staging/prod MLOps workflow, champion/challenger promotion and deploy-code versus deploy-models.
verified: 2026-12
---
The ML Associate exam opens with platform questions: which compute to pick for ML work, what the ML runtime gives you, and how Databricks recommends moving models and code from development to production.

## Databricks Runtime for Machine Learning
tags: dbx.ml-platform
> - **Databricks Runtime ML** preinstalls common ML and deep learning libraries (scikit-learn, XGBoost, LightGBM, PyTorch, TensorFlow, MLflow, the Feature Engineering client), tested together, so you skip library setup.
> - Select the **Machine learning** checkbox when creating compute; it sets **Dedicated** access mode, which ML runtime needs to read Unity Catalog data.
> - For GPU work pick a GPU worker type; for custom deep learning Databricks now points to **AI Runtime** (serverless GPU compute).
> - **Photon** speeds up Spark SQL and DataFrame feature engineering, not pandas UDFs or pure Python training (XGBoost, PyTorch).

Why use the ML runtime: consistent, compatible library versions; GPU drivers on GPU instance types; MLflow and Databricks Autologging ready to use; the Feature Engineering client (`databricks-feature-engineering`) built in from 13.3 LTS ML.

Recent changes to know:

| Change | What it means |
|---|---|
| Hyperopt not included after **16.4 LTS ML** | Use **Optuna** or **Ray Tune** for tuning |
| AutoML not a built-in library from **18.0 ML** | Install it yourself on newer runtimes, or train baselines in code |
| MLflow 3 preinstalled from **17.1 ML** | Logged Models, Unity Catalog as default registry |

Single-node compute is fine for scikit-learn on data that fits in memory; multi-node clusters help when you distribute work with Spark (Spark ML, `spark_udf` inference, parallel tuning trials).

## Libraries and environments
tags: dbx.ml-platform
> - Notebook-scoped libraries: `%pip install` affects only the current notebook session; restart Python after installing.
> - Compute-scoped libraries apply to every notebook attached to the cluster.
> - Logged MLflow models record `requirements.txt` and `conda.yaml` so serving and batch jobs rebuild the same environment.

Prefer notebook-scoped `%pip` for experiments so different notebooks on one cluster don't conflict.

## MLOps workflow on Databricks
tags: dbx.mlops
> - Separate **development, staging and production** environments, usually as separate Unity Catalog catalogs (`dev`, `staging`, `prod`).
> - Keep pipeline code in **Git**; promote **code** through review and CI tests, not ad hoc notebooks.
> - Production retraining registers the model in the prod catalog; validation passes it the **Challenger** alias; if it beats **Champion** it takes that alias.
> - Inference jobs load `models:/<catalog>.<schema>.<model>@Champion`, so changing the alias deploys a new version with no code change.
> - Monitor with **data profiling**; start with scheduled retraining, add triggered retraining on drift.

Stages of the recommended workflow:

1. **Development**: exploration and training in the dev catalog (ideally read-only access to prod data), runs tracked in MLflow, models registered in dev, code committed to a branch.
2. **Staging (CI)**: a pull request runs unit tests; integration tests run every pipeline (features, training, inference, monitoring) on a small data subset.
3. **Production**: ML engineers own it; training, validation, deployment, inference and monitoring run as Lakeflow Jobs.

Validation results can be recorded with **model version tags** (for example `validation_status = passed`). **Deployment jobs** (MLflow 3) run evaluation, a human approval gate and deployment automatically for each new model version; they are Lakeflow Jobs.

## Deploy code or deploy models
tags: dbx.mlops
> - **Deploy code** (recommended in most cases): the training code moves dev → staging → prod and the model is trained in each environment, so production data never has to leave production.
> - **Deploy models**: train once in development, then promote the artifact; fits when training is **very expensive or hard to reproduce** (large deep learning models) and the team is small with a simple setup.
> - Deploy-models breaks when developers cannot read production data, and makes automated retraining awkward.

| Factor | Points to deploy code | Points to deploy models |
|---|---|---|
| Training cost | Cheap or moderate | Very expensive, rarely retrained |
| Data access | Prod data restricted to prod | Dev can read the needed data |
| Organisation | Separate ML engineering team, CI/CD | One workspace, small team, no CI/CD |
| Retraining | Automated and frequent | Rare |

A hybrid exists: deploy code to staging, train there on full data, then promote the model to production.
