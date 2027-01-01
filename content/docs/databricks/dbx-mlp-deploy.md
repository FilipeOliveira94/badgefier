---
id: dbx-mlp-deploy
title: Rollout strategies and custom model serving on Databricks
platform: databricks
summary: Blue-green, canary and shadow deployments, rolling out a new model version with Model Serving traffic splits, registering custom pyfunc models with artifacts in Unity Catalog, and deploying and querying them through the UI, REST API and MLflow Deployments SDK.
verified: 2026-12
---
## Deployment strategies
tags: dbx.ml-rollout
> - **Blue-green**: run the new version (green) next to the current one (blue), then switch traffic; rollback is switching back. Costs double capacity during the switch.
> - **Canary**: send a **small share** of live traffic (5 to 10%) to the new version, watch errors, latency and quality, then raise the share step by step.
> - **Shadow (mirroring)**: copy live requests to the new version but **return only the old version's answers**; tests real load with no user impact, but gives no online business metric.
> - **A/B test**: split users between versions long enough to compare a business metric with statistical confidence.

For high-traffic applications, canary and gradual rollouts limit the blast radius of a bad model; a straight replacement exposes every user at once. Whatever the strategy, keep the old version deployable until the new one is proven.

## Rollout with Model Serving
tags: dbx.ml-rollout, dbx.model-serving
> - Serve both versions as **served entities** on one endpoint and set **`traffic_config.routes`** (`served_entity_name`, `traffic_percentage`, whole numbers that **sum to 100**).
> - Move traffic with `PUT /api/2.0/serving-endpoints/{name}/config` or **Edit** on the endpoint page: 100/0 → 90/10 → 50/50 → 0/100; updates are **zero-downtime** (old configuration keeps serving until the new one is ready).
> - Inference tables log each request with its destination, so quality per version can be compared.
> - Call one version directly at `/serving-endpoints/{endpoint}/served-models/{served_model}/invocations` for smoke tests (ignores the split).

Do not delete and recreate an endpoint to change the model: that causes downtime and changes nothing that an update cannot. Rollback is another config update. An MLflow 3 deployment job can automate "evaluate → approve → update endpoint".

## Registering custom pyfunc models in Unity Catalog
tags: dbx.custom-model, dbx.model-serving
> - Log a `PythonModel` subclass with `mlflow.pyfunc.log_model(...)`, passing **`artifacts`** (files such as a tokenizer, encoder or lookup CSV), **`code_paths`** (local modules), dependencies and a **signature**.
> - Set `mlflow.set_registry_uri("databricks-uc")` (default in recent MLflow on Databricks) and register with a three-level name `catalog.schema.model`.
> - Every new registration creates a **new version**; point the **Champion** alias at the one to serve.
> - Grants: `EXECUTE` on the model to load it, `USE CATALOG` and `USE SCHEMA` on its parents.

## Deploying custom models
tags: dbx.custom-model, dbx.model-serving
> - Three ways: **Serving UI** (Create serving endpoint), **REST API** (`POST /api/2.0/serving-endpoints` with `served_entities`), **MLflow Deployments SDK** (`get_deploy_client("databricks").create_endpoint(name, config)`). The Databricks SDK (`WorkspaceClient().serving_endpoints.create`) and bundles also work.
> - Each served entity sets `entity_name`, `entity_version`, `workload_size` (Small, Medium, Large) or a concurrency range, `workload_type` (CPU or a GPU type) and `scale_to_zero_enabled`.
> - A change to an endpoint can take **10 to 25 minutes** to deploy, depending on what changed; CPU builds time out after 30 minutes.
> - **Scale to zero** saves cost but adds a cold start of seconds to minutes; avoid it for latency-sensitive production traffic.

```python
from mlflow.deployments import get_deploy_client
client = get_deploy_client("databricks")
client.create_endpoint(
    name="fraud-scorer",
    config={"served_entities": [{"entity_name": "ml.fraud.scorer", "entity_version": "4",
                                 "workload_size": "Small", "scale_to_zero_enabled": False}]})
```

## Querying custom models
tags: dbx.custom-model, dbx.model-serving
> - REST: `POST https://<workspace>/serving-endpoints/<name>/invocations` with a bearer token (OAuth service principal for production).
> - Body formats for tabular models: **`dataframe_split`** (columns plus data, recommended), **`dataframe_records`** (list of row objects), **`instances`** or **`inputs`** for tensors; extra `params` reach `predict` if the signature declares them.
> - SDK: `client.predict(endpoint="fraud-scorer", inputs={"dataframe_records": [...]})`.
> - SQL: `ai_query("fraud-scorer", named_struct(...))` scores table rows from a query.

Errors to recognise: 400 for a request that does not match the signature, 404 for a wrong endpoint or served-model name, 429 when the endpoint is over its rate or concurrency limit, 503 or a slow first call while scaling from zero.
