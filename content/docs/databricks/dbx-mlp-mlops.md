---
id: dbx-mlp-mlops
title: MLOps on Databricks - lifecycle architecture, environments, testing and retraining
platform: databricks
summary: Components of a model lifecycle pipeline, mapping Databricks features to each stage, deployment jobs, dev staging and prod environments, ML resources in Declarative Automation Bundles and MLOps Stacks, unit and integration tests for ML code, and automated retraining with champion selection.
verified: 2026-12
---
The associate doc introduces the MLOps workflow and "deploy code versus deploy models". This doc goes one level down: what each pipeline does, which Databricks feature serves it, how environments are laid out and how a retrained model replaces the champion safely.

## Lifecycle architecture components
tags: dbx.mlops
> - **Code** moves dev → staging → prod through Git (dev branch, pull request to main, release branch); **models** are trained, validated and promoted inside prod.
> - Production pipelines: **feature computation**, **training**, **validation**, **deployment** (champion versus challenger), **inference** (batch, streaming or serving) and **monitoring**, each a job or pipeline.
> - Validation checks format and metadata, performance on **slices**, and compliance tags; a passing version gets the **Challenger** alias, a winning one becomes **Champion**.
> - Inference code loads `models:/cat.sch.model@Champion`, so promotion needs no code change.

## Mapping Databricks features to lifecycle stages
tags: dbx.mlops
> - Features and data: **Delta tables, pipelines and Feature Store tables**; experiments: **MLflow runs**; registry: **Unity Catalog models**.
> - Validation and approval: **`mlflow.models.evaluate`** and **deployment jobs**; orchestration: **Lakeflow Jobs**.
> - Serving: **Model Serving** or batch jobs; monitoring: **inference tables, data profiling and SQL alerts**.

| Stage | Databricks feature |
|---|---|
| Data and features | Delta tables, Lakeflow Spark Declarative Pipelines, Feature Store tables in Unity Catalog |
| Experimentation | Notebooks, MLflow experiments and runs, AutoML, Optuna |
| Registry and governance | Models in Unity Catalog: versions, aliases, tags, lineage, grants |
| Validation and approval | `mlflow.models.evaluate`, MLflow 3 deployment jobs |
| Orchestration | Lakeflow Jobs (schedules, file arrival and table update triggers) |
| Deployment | Model Serving, `spark_udf` batch jobs, Declarative Automation Bundles |
| Monitoring | Inference tables, data profiling, SQL alerts, endpoint metrics |

## Deployment jobs
tags: dbx.mlops, dbx.model-registry
> - An **MLflow 3 deployment job** is a Lakeflow job linked to a Unity Catalog registered model; it **runs automatically when a new model version is created**.
> - Usual tasks: **evaluation** (`mlflow.models.evaluate`), **approval**, **deployment** to a serving endpoint.
> - The job needs **job-level parameters** `model_name` and `model_version`.
> - An approval task (name starting with "approval") passes when a UC tag with the task's name is set to `Approved`, for example with the **Approve** button; reviewers need `APPLY TAG` on the model and `CAN MANAGE RUN` on the job.

The first run fails at approval until someone approves, so disable retries on that task, and keep max concurrent runs at 1. The job runs as the model owner: use a service principal with minimal rights.

## Environment architectures
tags: dbx.mlops, dbx.ml-env
> - Separate **dev, staging and prod** with a **catalog per environment** (`dev`, `staging`, `prod`) in one metastore; larger organisations also use a **workspace per environment**.
> - Data scientists: read-write in dev, ideally **read-only on prod** data; ML engineers or service principals own prod.
> - Staging mirrors prod closely (may use a data subset) and is where **integration tests** and test serving endpoints run.
> - Unity Catalog models and feature tables are visible to every workspace on the metastore, so promotion across workspaces needs no export.

Promotion options: **deploy code** (retrain in each environment; recommended when prod data is restricted) or **deploy models** (train once, copy the version with `copy_model_version` to the prod catalog; fits expensive one-off training).

## ML resources in Declarative Automation Bundles
tags: dbx.ml-env, dbx.cicd
> - A bundle (`databricks.yml`) declares code plus **resources**: `jobs`, `pipelines`, **`experiments`**, **`registered_models`**, **`model_serving_endpoints`** and data profiling monitors, with **targets** (`dev`, `staging`, `prod`) that override catalogs, hosts and compute.
> - `databricks bundle validate`, `bundle deploy -t <target>`, `bundle run -t <target> <job>`, `bundle destroy`.
> - **MLOps Stacks** (`databricks bundle init mlops-stacks`) generates a production-ready project: ML code, ML resources as a bundle, and CI/CD workflows.
> - Use variables (`${var.catalog}`) and target overrides instead of copying YAML per environment; CI deploys with a service principal.

```yaml
resources:
  registered_models:
    churn_model:
      catalog_name: ${var.catalog}
      schema_name: ml
      name: churn_model
  experiments:
    churn_experiment:
      name: /Shared/${bundle.target}-churn
  model_serving_endpoints:
    churn_endpoint:
      name: ${bundle.target}-churn
      config:
        served_entities:
          - entity_name: ${var.catalog}.ml.churn_model
            entity_version: "3"
            workload_size: Small
            scale_to_zero_enabled: false
```

## Testing ML code
tags: dbx.testing, dbx.mlops
> - Databricks recommends keeping functions and their **pytest** tests in **Python files** in a Git folder, imported by notebooks; this works in notebooks, jobs and CI. Functions in one notebook with tests in another (`%run`) is the fallback; tests in the same notebook are hardest to reuse.
> - **Unit tests** check one function on small fake data (feature function output, schema, null handling); run them on every pull request.
> - **Integration tests** run the whole chain in **staging**: feature pipeline → training → evaluation → registration → deployment → a test inference request, then check outputs.
> - In a notebook: `pytest.main([".", "-v", "-p", "no:cacheprovider"])` and assert the return code is 0 so the job fails on a failing test.

| Environment | What runs |
|---|---|
| Dev | Unit tests locally or in the IDE, quick experiments |
| Staging (CI) | Unit tests on each PR; integration tests of all pipelines with staging data and endpoints |
| Prod | No tests of code; model validation checks before promotion and monitoring afterwards |

## Automated retraining
tags: dbx.ml-retrain, dbx.mlops
> - **Scheduled** retraining (a Lakeflow job on a cron) is the recommended starting point.
> - **Triggered** retraining: a **SQL alert** on the drift or profile metrics table (or on a quality metric) notifies a **webhook** or starts the training job; table update triggers can also run jobs when new labelled data lands.
> - Retraining reruns the same validated training code on fresh data; persistent drift that retraining does not fix sends the problem back to data scientists.
> - Guard against noise: require drift above a threshold for more than one window, or a minimum number of new labels, before retraining.

## Selecting the best model during retraining
tags: dbx.ml-retrain, dbx.mlops
> - Compare the new **Challenger** to the current **Champion** on the **same recent held-out data** and the same metric; promote only if it is better by a set margin and passes slice and fairness checks.
> - Find candidates with `search_runs(order_by=["metrics.val_auc DESC"])` within the retraining run's experiment, or let a deployment job evaluate each new version.
> - Online comparison (A/B or gradual rollout on Model Serving) confirms the offline result on live traffic.
> - Keep the previous Champion version registered so rollback is a one-line alias change.
