---
id: azure-mlops-lifecycle
title: Registering, deploying and monitoring models in Azure Machine Learning
platform: azure
summary: MLflow model registration, versions and archiving, feature retrieval specifications, the Responsible AI dashboard, managed online and batch endpoints, troubleshooting, safe rollout with traffic and mirroring, model monitoring signals and retraining triggers.
verified: 2026-12
---
After training, a model is **registered**, checked with **Responsible AI** tools, **deployed** to an online or batch endpoint, rolled out safely, and **monitored** for drift so retraining can start when quality drops.

## Registering MLflow models
tags: azure.ml-registry
> - Register from the default artifact location with `runs:/<run-id>/model` or `azureml://jobs/<job>/outputs/artifacts/paths/model/`, and from a named output with `azureml://jobs/<job>/outputs/<output-name>/paths/model/`.
> - Model types: `mlflow_model` (MLmodel file, dependencies included), `custom_model`, `triton_model`.
> - **MLflow models deploy without a scoring script or environment** (no-code deployment) to online and batch endpoints.
> - Each registration creates a **version**; models are immutable except **description and tags**.

```bash
az ml model create --name churn --version 3 --type mlflow_model \
  --path azureml://jobs/$JOB/outputs/artifacts/paths/model/
```

Registering with the `runs:` URI keeps lineage from the model back to the job, its code commit and its data.

## Model lifecycle and archiving
tags: azure.ml-registry
> - Use **tags** (for example `stage=prod`) and descriptions to mark status; create a new version for any other change.
> - `az ml model archive --name <m> --version <v>` hides a version from default list results; archived models **can still be referenced and used**.
> - Archiving without `--version` archives every version; a new version created under an archived model is archived too.
> - Promote across environments by sharing the version to a **registry** rather than retraining in each workspace.

## Feature retrieval specification
tags: azure.ml-registry
> - With the **managed feature store**, a **feature retrieval specification** lists the features a model uses (from one or more feature sets and stores).
> - The file is `feature_retrieval_spec.yaml` and must sit in the **root of the model folder**; its name can't change.
> - Packaging it with the model gives **lineage** from model to feature sets and lets scoring code look up the **same features** used in training.
> - Offline (training and batch): `get_offline_features()` performs a **point-in-time join** on the observation timestamp. Online: the scoring script resolves the spec and reads from the **online store**.

## Responsible AI dashboard
tags: azure.ml-registry, ml-explain
> - Components: **error analysis** (where errors cluster), **fairness** (Fairlearn, groups by sensitive feature), **interpretability** (global and local importance), **counterfactual what-if** (DiCE: smallest change that flips a prediction), **causal analysis** (EconML: effect of a treatment), **data analysis**.
> - Works for tabular regression and classification; MLflow models must be **scikit-learn** flavour with `predict` / `predict_proba`. AutoML MLflow models aren't supported.
> - Export a **Responsible AI scorecard** (PDF) to share results with compliance and business reviewers.

Typical flow: **identify** (error analysis, fairness), **diagnose** (interpretability, data analysis), **mitigate** (rebalance data, retrain, Fairlearn mitigations), then re-run the dashboard on the new version.

## Online and batch endpoints
tags: azure.ml-deploy
> - **Managed online endpoint**: real-time REST scoring on Microsoft-managed VMs; **Kubernetes online endpoint** runs on your AKS or Arc cluster.
> - An endpoint has one or more **deployments** (model + environment + code + instance type + count) and a **traffic** split.
> - **Batch endpoint**: asynchronous scoring of files or folders as a job on a compute cluster; returns a job, not a response.
> - Online auth modes: `key` and `aml_token` (no RBAC role needed to invoke) and `aad_token` (Microsoft Entra, needs the score action; managed endpoints only).
> - Custom models need a scoring script with `init()` (load model once) and `run()` (score a request).

Batch deployment settings: `mini_batch_size` (files per `run()` call, default 10), `max_concurrency_per_instance`, `instance_count`, `output_action` (`append_row` writes `predictions.csv`, or `summary_only`), `error_threshold` (`-1` ignores file failures) and `retry_settings` (default 3 retries, 30 s timeout per mini-batch). A batch endpoint can also deploy a **pipeline component** for multi-step scoring.

## Testing and troubleshooting endpoints
tags: azure.ml-deploy
> - Deploy with `--local` to test the container in local **Docker** before using cloud quota.
> - `az ml online-deployment get-logs` shows the inference server log; add `--container storage-initializer` when the model or code download fails.
> - **ImageBuildFailure**: environment build problem (dependencies, registry access). **OutOfQuota**: not enough VM, disk or endpoint quota. **ResourceNotReady**: the container starts but `score.py` crashes in `init()` or probes fail.
> - Scoring errors: **408** request exceeded `request_timeout_ms`; **424** the model container returned an error; **429** too many pending requests.
> - Debug `score.py` locally with the **Azure ML inference HTTP server** (`azureml-inference-server-http`).

## Safe rollout: traffic and mirroring
tags: azure.ml-deploy
> - **Blue/green**: add a `green` deployment with **0% traffic**, test it by calling it directly, then shift traffic (`blue=90 green=10`, then `blue=0 green=100`).
> - Traffic percentages must add up to **100** (or 0 to disable).
> - Call one deployment directly with `--deployment-name` or the header `azureml-model-deployment: green`.
> - **Mirror traffic** copies a share of live requests to a deployment for shadow testing; its responses aren't returned to clients. Maximum **50%**, one mirrored deployment per endpoint.
> - **Rollback** = set traffic back to the old deployment; keep it until the new one is proven.

```bash
az ml online-endpoint update -n churn-ep --mirror-traffic "green=10"
az ml online-endpoint update -n churn-ep --traffic "blue=90 green=10"
```

Run at least three instances per deployment for high availability; Azure Machine Learning reserves about 20% extra quota for upgrades.

## Model monitoring signals
tags: azure.ml-monitoring
> - **Data drift** (inputs vs training or recent production data) and **prediction drift** (outputs vs validation or recent production data): Jensen-Shannon distance, PSI, normalized Wasserstein, Kolmogorov-Smirnov, Pearson's chi-squared.
> - **Data quality**: null value rate, data type error rate, out-of-bounds rate.
> - **Feature attribution drift** (preview) **requires training data**; **model performance** (preview) **requires ground truth** labels.
> - Online endpoints in Azure Machine Learning collect production inputs and outputs (model **data collector**); for batch endpoints or models hosted elsewhere you collect production data yourself.
> - Monitors run on a **schedule**; choose daily only when traffic is high enough to fill a daily window.

Defaults: the production window equals the monitoring frequency; the reference window is the whole reference dataset. Set a threshold per metric; a breach raises an alert.

## Alerts and retraining triggers
tags: azure.ml-monitoring
> - Monitoring alerts are sent by **email** and published to **Azure Event Grid**.
> - Event Grid also publishes workspace events such as **ModelRegistered**, **ModelDeployed**, **RunCompleted** and **RunStatusChanged**.
> - Subscribe a Logic App, Azure Function or webhook (for example a GitHub workflow dispatch) to start a **retraining pipeline** or a deployment.
> - Scheduled pipelines handle time-based retraining; event-driven triggers handle drift- or registration-based retraining.

Keep a human approval step (environment protection rule or pull request) before a retrained model replaces production traffic.
