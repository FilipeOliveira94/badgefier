---
id: azure-mlops-training
title: Training models in Azure Machine Learning
platform: azure
summary: MLflow experiment tracking, notebooks, command jobs, AutoML, sweep jobs for hyperparameter tuning, distributed GPU training, component pipelines, schedules and comparing jobs.
verified: 2026-12
---
Training questions follow the path from a notebook to a repeatable job: track everything with **MLflow**, let **AutoML** or a **sweep** search for a good model, scale out with **distributed training**, then wrap the steps in a **pipeline** that runs on a schedule.

## Experiment tracking with MLflow
tags: azure.ml-training
> - Azure Machine Learning workspaces are **MLflow-compatible tracking servers**. Inside a job the tracking URI is set for you.
> - Log with `mlflow.log_param`, `mlflow.log_metric`, `mlflow.log_artifact`, or call `mlflow.autolog()` for supported libraries.
> - From a local machine, install `azureml-mlflow` and set the tracking URI to the workspace's MLflow URI.
> - Experiments group runs; in Azure Machine Learning a **job** is an MLflow run.

```python
import mlflow
mlflow.autolog()
with mlflow.start_run():
    model.fit(X_train, y_train)
    mlflow.log_metric("val_auc", auc)
```

## Comparing jobs
tags: azure.ml-training
> - In the studio, select several jobs and choose **Compare** to chart metrics and parameters side by side.
> - With MLflow, `mlflow.search_runs(experiment_names=[...], order_by=["metrics.val_auc DESC"])` returns a pandas DataFrame you can filter and sort.
> - Log the **same metric names** in every run so comparisons line up.

## Notebooks and command jobs
tags: azure.ml-training
> - Use notebooks on a **compute instance** for exploration; move stable code into scripts for jobs.
> - A **command job** runs a script: `code`, `command`, `environment`, `compute`, `inputs` and `outputs`. Inputs are referenced as `${{inputs.name}}`.
> - Jobs snapshot the `code` folder, run in the chosen environment and store outputs and logs in the workspace.

```python
from azure.ai.ml import command, Input
job = command(code="./src", command="python train.py --data ${{inputs.data}}",
              inputs={"data": Input(type="uri_folder", path="azureml:sales:4")},
              environment="azureml:train-env:3", compute="cpu-cluster")
ml_client.jobs.create_or_update(job)
```

## Automated ML
tags: azure.ml-training
> - AutoML tries many algorithms and featurization steps and ranks them by a **primary metric**.
> - Tabular training data must be an **MLTable** data asset.
> - For imbalanced or small classification data prefer **AUC_weighted** over accuracy; regression metrics include **normalized_root_mean_squared_error** and **r2_score**.
> - `set_limits`: `timeout_minutes`, `trial_timeout_minutes`, `max_trials`, `max_concurrent_trials`, `enable_early_termination`.
> - `blocked_training_algorithms` / `allowed_training_algorithms` limit the search; featurization `auto` is the default and becomes part of the model.

Without validation settings AutoML picks for you: above 20,000 rows it holds out 10% for validation; at or below 20,000 rows it uses cross-validation (10 folds under 1,000 rows, 3 folds from 1,000 to 20,000).

## Hyperparameter tuning with sweep jobs
tags: azure.ml-training, ml-tuning
> - Sampling: **random** (discrete and continuous), **grid** (only `choice` values, exhaustive), **Bayesian** (uses previous results; give it at least 20 × the number of hyperparameters as total trials).
> - Early termination: **Bandit** (slack from the best run), **Median stopping** (worse than the median of running averages), **Truncation selection** (cancel the bottom X%).
> - `primary_metric` must match the exact name the script logs with MLflow; `goal` is `maximize` or `minimize`.
> - Limits: `max_total_trials`, `max_concurrent_trials`, `timeout`, `trial_timeout`.

```python
sweep_job = job_for_sweep.sweep(compute="gpu-cluster", sampling_algorithm="random",
                                primary_metric="val_auc", goal="maximize")
sweep_job.early_termination = BanditPolicy(slack_factor=0.1, evaluation_interval=1, delay_evaluation=5)
sweep_job.set_limits(max_total_trials=40, max_concurrent_trials=4)
```

A conservative policy is Median stopping with `evaluation_interval=1` and `delay_evaluation=5`. With no policy, every trial runs to the end.

## Distributed training
tags: azure.ml-training
> - Set `distribution` on a command job: **PyTorch** (`type: pytorch`), **MPI** (Horovod, DeepSpeed launch) or **TensorFlow**.
> - `instance_count` = number of nodes; `process_count_per_instance` = processes per node, usually one per GPU.
> - Azure Machine Learning sets the environment variables (rank, world size, master address) that the framework needs.
> - **DeepSpeed** and model sharding help when the model doesn't fit on one GPU; data parallelism helps when the data is large.

```yaml
distribution:
  type: pytorch
  process_count_per_instance: 4
resources:
  instance_count: 2
```

Use GPU VM sizes with fast interconnect (InfiniBand) for multi-node jobs, and checkpoint to job outputs so a preempted run can resume.

## Training pipelines and schedules
tags: azure.ml-training
> - A **pipeline job** chains components (prep, train, evaluate, register) by wiring outputs to inputs; independent steps run in parallel.
> - Steps whose code, inputs and settings didn't change can **reuse** previous outputs, which saves time and cost.
> - `settings.default_compute` sets compute for every step; a step can override it.
> - **Schedules** run a pipeline on a **cron** or **recurrence** trigger (`az ml schedule create`), for example nightly retraining.

Pipelines turn a notebook process into a repeatable, reviewable job that CI/CD can submit with `az ml job create --file pipeline.yml`.
