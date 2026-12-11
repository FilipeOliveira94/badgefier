---
id: dbx-mlp-scale
title: Spark ML and distributed training at scale on Databricks
platform: databricks
summary: When Spark ML beats a single-node model, pipelines with tuning and evaluators, batch and streaming scoring, pandas Function API for per-group models, scaling up or out, data and model parallelism, Ray on Databricks and distributed tuning with Optuna and Ray Tune.
verified: 2026-12
---
The professional exam assumes you can already build a model (see the associate docs on estimators, transformers and Optuna). Here the question is **how to make it scale**: which engine, which parallelism and which API keeps the job fast and cheap.

## Spark ML or a single-node model
tags: ml-pipelines, dbx.ml-scale
> - **Spark ML** (MLlib DataFrame API) trains **one model on data spread across the cluster**: pick it when the training set does not fit on one machine or the pipeline already lives in Spark.
> - A **single-node** library (scikit-learn, XGBoost, LightGBM) is usually faster and has more algorithms when the data fits in driver memory; scale it out with pandas UDFs or Ray only for **many independent** fits.
> - Inference does not have to match training: a single-node model can score billions of rows through `mlflow.pyfunc.spark_udf`, and a Spark ML `PipelineModel` is a poor fit for millisecond **real-time** requests because it needs a Spark session.
> - Spark ML on Standard compute uses `pyspark.ml.connect` (on by default from Databricks Runtime 17.0).

| Situation | Usual choice |
|---|---|
| 2 TB of clickstream, one global model | Spark ML estimator in a `Pipeline` |
| 5 GB table, best accuracy, gradient boosting | Single-node XGBoost or LightGBM on a large driver |
| 10,000 store-level forecasts | Single-node model per group with `applyInPandas` |
| Nightly scoring of 500 M rows with a scikit-learn model | `spark_udf` batch inference |
| 50 ms per request in a web app | Model Serving endpoint with a pyfunc model |

## Pipelines, tuning and evaluation in Spark ML
tags: ml-pipelines, ml-tuning
> - Put every fitted step (`StringIndexer`, `OneHotEncoder`, `VectorAssembler`, `StandardScaler`, the estimator) in one **`Pipeline`**, so the fitted `PipelineModel` replays the same steps at scoring time.
> - Tune with **`CrossValidator`** (k folds, more robust, k times the cost) or **`TrainValidationSplit`** (one split, cheaper) over a **`ParamGridBuilder`** grid.
> - Set **`parallelism`** on the tuner to fit several parameter combinations at once; it does not split one model.
> - Evaluators: `BinaryClassificationEvaluator` (`areaUnderROC`, `areaUnderPR`), `MulticlassClassificationEvaluator` (`f1`, `accuracy`, `weightedPrecision`), `RegressionEvaluator` (`rmse`, `mae`, `r2`).

Put the whole pipeline inside the tuner (the pipeline is the estimator) so that indexers and scalers are refitted on each training fold and no statistics leak from the validation fold. `StringIndexer(handleInvalid="keep")` stops scoring jobs from failing on categories never seen in training. With Databricks Autologging, a tuner fit logs one parent run with a **child run per parameter combination**.

## Batch and streaming scoring with Spark ML
tags: ml-pipelines, dbx.ml-scale
> - A fitted `PipelineModel.transform(df)` works on a **batch** DataFrame and on a **streaming** DataFrame from `readStream` without code changes.
> - Write streaming predictions with `writeStream` to a Delta table, with a **checkpoint location** and a trigger (`availableNow=True` for incremental batch runs).
> - Load the registered model with `mlflow.spark.load_model("models:/cat.sch.model@Champion")`, or wrap any MLflow model with `mlflow.pyfunc.spark_udf`.
> - Stateless transformers score each micro-batch independently; nothing is refitted on streaming data.

Choosing the inference mode: **batch** when consumers read a table on a schedule, **streaming** when new events must be scored within seconds to minutes, **real-time** (Model Serving) when a caller waits for one answer.

## pandas Function API for per-group models
tags: dbx.ml-scale, ml-pipelines
> - `df.groupBy("store_id").applyInPandas(train_fn, schema=...)` sends **each group** as a pandas DataFrame to a Python function on an executor: one model per group, trained in parallel.
> - `mapInPandas` transforms an iterator of pandas batches (good for batch scoring with a model loaded once per batch).
> - `groupBy(...).cogroup(...).applyInPandas` pairs groups from two DataFrames that share a key.
> - The **whole group is loaded into memory**; skewed groups can run out of memory, and `maxRecordsPerBatch` does not apply to groups.

```python
def train_store(pdf):
    model = Prophet().fit(pdf[["ds", "y"]])
    # log to MLflow or save the model, then return metrics as a DataFrame
    return pd.DataFrame({"store_id": [pdf.store_id.iloc[0]], "mape": [score(model, pdf)]})

results = sales.groupBy("store_id").applyInPandas(train_store, schema="store_id int, mape double")
```

pandas UDFs (Series to Series) return one value per row; pandas Function APIs return a whole DataFrame per group or batch, of any length. For inference per group, load each group's model inside the function (for example by a model URI stored in a column).

## Scaling up or out
tags: dbx.ml-scale
> - **Vertical** (scale up): a bigger driver or a GPU node; simplest, no code change, limited by the largest instance. Databricks recommends single-machine training when it fits.
> - **Horizontal** (scale out): more workers; needed when data or compute exceeds one machine, at the price of communication overhead and more complex code.
> - **Data parallelism**: every worker holds a full copy of the model and trains on a different shard of data; gradients are averaged (PyTorch DDP through **TorchDistributor**).
> - **Model parallelism**: the model itself is split across devices because it does not fit in one GPU's memory (pipeline or tensor parallelism, sharding with **DeepSpeed** or FSDP).

TorchDistributor launches PyTorch training as Spark jobs; the DeepSpeed distributor builds on it for memory-bound models. Both, and Ray, are included in Databricks Runtime ML. Training many small models is neither: it is **task parallelism** (one independent fit per task) and fits `applyInPandas`, Ray tasks or a tuner's `parallelism`.

## Ray on Databricks
tags: dbx.ml-scale
> - **Spark** is built for **data parallelism** (same operation on many rows: ETL, joins, feature engineering, Spark ML).
> - **Ray** is built for **task parallelism** (many independent Python tasks: hyperparameter search, reinforcement learning, simulation, many-model forecasting, deep learning training).
> - Start Ray on a Databricks cluster with `ray.util.spark.setup_ray_cluster(min_worker_nodes=..., max_worker_nodes=...)`; leave some nodes for Spark if both run at once.
> - Pass data with `ray.data.from_spark(df)`; save models to MLflow and outputs to Unity Catalog tables.

A common pattern is Spark for input and output, Ray for the compute-heavy step. Put heavy ETL in its own job task with compute sized for it. Log to MLflow from the **driver** where you can: logging from inside remote Ray tasks needs Databricks credentials passed to the workers.

## Distributed hyperparameter tuning
tags: ml-tuning, dbx.ml-scale
> - **Optuna** on Databricks: `MlflowStorage` stores the study in the MLflow tracking server (batched writes avoid API throttling) and `MlflowSparkStudy` runs trials in parallel on Spark executors (`n_jobs` concurrent trials).
> - `MlflowSparkStudy` defaults to the **TPE** sampler and the **median pruner**, which stops weak trials early.
> - **Ray Tune** runs trials as Ray tasks; for MLflow, the driver opens a **parent run** and each trial receives the parent run ID, sets the Databricks credentials and experiment, and logs with `nested=True` as a **child run**.
> - Parallel trials finish faster, but adaptive search learns from finished trials: too much parallelism makes TPE behave more like random search.

Pick the tuner by where the model runs: a single-node model with many trials fits Optuna on Spark or Ray Tune; a Spark ML model is tuned with `CrossValidator` (each fit is already distributed, so trial parallelism is low).
