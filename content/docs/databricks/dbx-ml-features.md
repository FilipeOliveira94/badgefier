---
id: dbx-ml-features
title: Feature engineering and the Feature Store in Unity Catalog
platform: databricks
summary: Feature tables in Unity Catalog, FeatureEngineeringClient create/write, training sets with FeatureLookup, packaging features with models, score_batch and the Lakebase-powered online feature store.
verified: 2026-12
---
In Unity Catalog workspaces the feature store is simply **Unity Catalog**: a feature table is a governed Delta table with a primary key. The legacy **Workspace Feature Store** is deprecated.

## Feature tables in Unity Catalog
tags: dbx.feature-store
> - **Any Delta table with a primary key constraint** can be a feature table; primary key columns must be `NOT NULL`.
> - Client: `from databricks.feature_engineering import FeatureEngineeringClient` (preinstalled from DBR 13.3 LTS ML).
> - `fe.create_table(name="cat.schema.tbl", primary_keys=[...], df=..., timeseries_columns=...)` creates the table and optionally writes `df`.
> - `fe.write_table(name=..., df=..., mode="merge")` upserts by primary key; rows not in the input stay unchanged.
> - Benefits of UC (account-level) feature tables: one copy shared by **every workspace** attached to the metastore, UC privileges, **lineage** from tables to models and endpoints, discovery in Catalog Explorer.

```python
from databricks.feature_engineering import FeatureEngineeringClient
fe = FeatureEngineeringClient()
fe.create_table(name="ml.features.customer", primary_keys=["customer_id"],
                df=features_df, description="Customer aggregates")
fe.write_table(name="ml.features.customer", df=new_rows, mode="merge")
```

In SQL you can add `CONSTRAINT pk PRIMARY KEY (customer_id)` to a table; adding the `TIMESERIES` keyword to a timestamp key column makes it a time series feature table. Only the table owner can declare primary keys. `fe.drop_table` drops the feature table and its Delta table; online copies must be removed separately.

## Training with features
tags: dbx.feature-store
> - `FeatureLookup(table_name=..., lookup_key=..., feature_names=[...])` says which features to join on which key.
> - `fe.create_training_set(df=labels_df, feature_lookups=[...], label="churned", exclude_columns=[...])` builds the set; `.load_df()` returns a Spark DataFrame.
> - **Point-in-time** correctness: time series feature tables plus `timestamp_lookup_key` join the latest feature value known at each label's timestamp (no leakage).
> - `fe.log_model(model=..., artifact_path=..., flavor=mlflow.sklearn, training_set=ts, registered_model_name=...)` packages **feature metadata** with the model.

Train on the DataFrame returned by `load_df()` as is: transformations applied afterwards are not replayed at inference. Use `rename_outputs`/`output_name` when two tables have a feature with the same name.

## Scoring with features
tags: dbx.feature-store
> - `fe.score_batch(model_uri="models:/cat.schema.model@Champion", df=keys_df)` needs **only the lookup keys**: features are fetched from the feature tables automatically.
> - A column in `df` with a feature's name overrides the looked-up value.
> - Features not in feature tables (raw request fields) must be supplied in `df`.
> - Models served on Model Serving look up features from the **online store** automatically.

## Online and offline feature tables
tags: dbx.feature-store
> - **Offline** feature tables: Delta tables in UC, the source of truth for training and batch scoring.
> - **Online** store (Databricks **Online Feature Store**, powered by **Lakebase**): low-latency key lookups for real-time serving.
> - `fe.create_online_store(name=..., capacity="CU_2")`, then `fe.publish_table(...)` syncs an offline table.
> - Publish modes: **TRIGGERED** (default, incremental on demand or schedule), **CONTINUOUS** (streaming), **SNAPSHOT** (full copy); TRIGGERED and CONTINUOUS need **change data feed**.

| | Offline | Online |
|---|---|---|
| Storage | Delta table in Unity Catalog | Lakebase (managed Postgres) |
| Used for | Training, batch inference, discovery | Real-time model and feature serving |
| Access pattern | Large scans and joins | Millisecond lookups by primary key |
| Time series tables | Full history | Latest value per key |

**Feature Serving endpoints** serve features (and on-demand `FeatureFunction` results) directly to applications.
