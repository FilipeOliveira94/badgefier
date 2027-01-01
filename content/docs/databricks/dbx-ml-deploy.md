---
id: dbx-ml-deploy
title: Deploying and monitoring models on Databricks
platform: databricks
summary: Batch, streaming and real-time inference, pandas and spark_udf batch scoring, streaming inference in Lakeflow pipelines, Model Serving custom models, querying endpoints, traffic splitting, data profiling for drift and custom metrics.
verified: 2026-12
---
Deployment questions are about picking the serving pattern that meets a latency and cost need, then wiring it up with MLflow models from Unity Catalog. Monitoring questions are about **data profiling** (formerly Lakehouse Monitoring) on inference tables.

## Batch, streaming or real-time
tags: dbx.model-serving
> - **Batch**: score a table on a schedule (nightly churn scores); highest throughput, lowest cost, results are as fresh as the last run.
> - **Streaming**: score new rows continuously as they arrive (Structured Streaming or a Lakeflow pipeline); latency of seconds to minutes.
> - **Real-time**: a **Model Serving** REST endpoint answers individual requests in milliseconds; costs most per prediction, needed for interactive apps.
> - Most use cases are batch; choose real-time only when a caller waits for the answer.

## Batch inference with pandas and Spark
tags: dbx.model-serving
> - Small data: `model = mlflow.pyfunc.load_model("models:/cat.sch.model@Champion")` then `model.predict(pdf)` on a **pandas** DataFrame (for example from `toPandas()`).
> - Large data: `mlflow.pyfunc.spark_udf(spark, model_uri, env_manager="virtualenv")` wraps the model as a Spark UDF scored in parallel on executors; add a column with `withColumn`.
> - Loading by **alias** means a new Champion is picked up by the next run with no code change.
> - Feature-store models: `fe.score_batch(model_uri, df)` looks features up automatically.

```python
predict = mlflow.pyfunc.spark_udf(spark, "models:/ml.churn.model@Champion")
scored = df.withColumn("prediction", predict(*feature_cols))
scored.write.mode("overwrite").saveAsTable("ml.churn.scores")
```

`ai_query` in SQL can also call a serving endpoint for each row of a table.

## Streaming inference with Lakeflow pipelines
tags: dbx.model-serving
> - Wrap the registered model with `mlflow.pyfunc.spark_udf` and apply it inside a **streaming table** definition in a **Lakeflow Spark Declarative Pipeline** (formerly Delta Live Tables).
> - The pipeline reads new rows incrementally (Auto Loader or a streaming source), adds the prediction column and writes to a streaming table; checkpoints are managed for you.
> - The same UDF works in a plain Structured Streaming job (`readStream` → `withColumn` → `writeStream`).

Pipelines add expectations (data quality rules) on the scored output and handle retries; trigger them continuously or on a schedule.

## Model Serving endpoints
tags: dbx.model-serving
> - Serve **custom models** (any MLflow model, including `pyfunc` with custom code) registered in Unity Catalog as REST endpoints on serverless CPU or GPU.
> - Create with the Serving UI, REST API or MLflow Deployments SDK; endpoints scale with traffic and can **scale to zero** after 30 idle minutes (cold start; not for latency-critical production).
> - Custom code: subclass `mlflow.pyfunc.PythonModel`, implement `predict`, add dependencies with `pip_requirements` and local modules with `code_paths`.
> - Query: POST to `/serving-endpoints/<name>/invocations` with `dataframe_split` (recommended), `dataframe_records`, `instances` or `inputs`; the response holds `predictions`.

```python
from mlflow.deployments import get_deploy_client
client = get_deploy_client("databricks")
client.predict(endpoint="churn-endpoint",
               inputs={"dataframe_split": {"columns": ["tenure", "plan"], "data": [[12, "pro"]]}})
```

Models trained with feature tables look up features from the **online store** at request time, so callers send only keys. Use OAuth service principals for production callers.

## Traffic splitting
tags: dbx.model-serving
> - One endpoint can host several **served entities** (models or versions) with a `traffic_config` of **routes**; `traffic_percentage` values are whole numbers that must **sum to 100**.
> - Use it for **A/B tests** and gradual rollouts (90/10 champion/challenger), then shift to 100/0.
> - Query one served entity directly at `/serving-endpoints/<endpoint>/served-models/<name>/invocations` (ignores the split).
> - Update the split with `PUT /api/2.0/serving-endpoints/<name>/config` or **Edit** on the endpoint page in the UI; updates are zero-downtime.

Custom models, external models and provisioned-throughput foundation models cannot share one endpoint. Inference tables log requests and responses to Unity Catalog for comparison.

## Data profiling and drift
tags: dbx.ml-monitoring
> - **Data profiling** (formerly Lakehouse Monitoring) computes statistics on a Unity Catalog table over time and builds a dashboard.
> - Profile types: **Snapshot** (whole table each refresh, up to 4 TB), **Time series** (windows on a timestamp), **Inference** (model request logs: inputs, prediction, optional label, model id).
> - Output tables: `<table>_profile_metrics` (summary and model-quality metrics) and `<table>_drift_metrics` (changes between windows).
> - Drift is computed against the previous window (**CONSECUTIVE**) and against a **baseline** table if you provide one (**BASELINE**).

Drift types to recognise:

| Drift | What changes | How you see it |
|---|---|---|
| Feature (data) drift | Input distributions | Drift statistics on input columns |
| Prediction drift | Distribution of model outputs | Drift statistics on the prediction column |
| Label / concept drift | Relationship between inputs and target | Model-quality metrics fall once labels arrive |

Statistics in the drift table: numeric columns use **KS test**, **Wasserstein distance** and **PSI**; categorical columns use **chi-squared**, **total variation**, **L-infinity** and **Jensen-Shannon** distance. PSI below 0.1 means no significant change; 0.2 or more is significant. For inference profiles with labels, the profile table includes accuracy, F1, ROC AUC, log loss, RMSE, MAE, R² and fairness metrics. Use SQL alerts on these tables to trigger retraining.

## Custom metrics
tags: dbx.ml-monitoring
> - **Aggregate**: computed from columns of the profiled table (stored in the profile metrics table).
> - **Derived**: computed from earlier aggregate metrics without rescanning the table (profile metrics table).
> - **Drift**: compares an aggregate or derived metric between windows or against the baseline (drift metrics table).
> - Defined with type, name, `input_columns` (`[":table"]` for several columns), a SQL `definition` template and `output_data_type`.

Templates: `{{input_column}}`, `{{prediction_col}}`, `{{label_col}}`, and `{{current_df}}` / `{{base_df}}` in drift metrics. Example: a weighted error that penalises mistakes on high-value customers (aggregate), its square root (derived), and its change from the baseline (drift).
