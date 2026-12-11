---
id: dbx-mlp-features
title: Feature Store at scale - point-in-time joins, feature pipelines and online serving
platform: databricks
summary: Point-in-time correct lookups with time series feature tables, automated and streaming feature pipelines with FeatureEngineeringClient, the Lakebase online feature store and legacy online tables, on-demand features and Feature Serving endpoints.
verified: 2026-12
---
Builds on the associate doc on feature tables (primary keys, `create_training_set`, `score_batch`). Professional questions are about **leakage**, **automation** and **consistency between training and serving**.

## Point-in-time correct lookups
tags: dbx.feature-store
> - Mark the timestamp key as a **time series column**: `PRIMARY KEY (customer_id, ts TIMESERIES)` in SQL or `timeseries_columns=["ts"]` in `fe.create_table`.
> - In `FeatureLookup`, set **`timestamp_lookup_key`** to the label DataFrame's event-time column: each row gets the **latest feature value at or before** that time, so future values never leak into training.
> - **`lookback_window`** (a `timedelta`) ignores values older than the window; it applies to training and batch scoring only. Online lookups always return the latest value.
> - Key columns that are not `TIMESERIES` give **exact-match** joins with no as-of logic; `DATE` or `TIMESTAMP` key columns must be declared `TIMESERIES` (store a plain date key as `STRING` instead).

Rules worth remembering: one timestamp key per table, of type `TIMESTAMP` or `DATE`; no match yields `null`; time series tables need every feature column on each write. `score_batch` on a model trained this way needs a timestamp column with the same name and type as the training `timestamp_lookup_key`. Point-in-time lookups have nothing to do with Delta time travel.

## Automated feature pipelines
tags: dbx.feature-store
> - Compute features in a notebook or Python file and write them with **`fe.write_table(name, df, mode="merge")`**; schedule it as a **Lakeflow Jobs** task (for example daily before training).
> - Any **streaming table or materialized view** in Unity Catalog **with a primary key** can be a feature table, so Lakeflow Spark Declarative Pipelines can own feature computation.
> - For daily feature history, use a composite key that includes the date (or a time series key) and liquid clustering.
> - Keep one pipeline per feature table owner; models reference tables by name, so a refreshed table needs no model change.

Typical MLOps layout: a feature job writes tables, the training job reads them through `create_training_set`, the inference job calls `score_batch`. All three are jobs in the same bundle, deployed per environment.

## Streaming feature ingestion
tags: dbx.feature-store
> - Pass a **streaming DataFrame** to `fe.write_table`: it returns a `StreamingQuery` and upserts each micro-batch into the feature table by primary key.
> - Use streaming for features that must stay fresh within minutes (session counts, recent transactions); batch is enough for slowly changing aggregates.
> - Windowed aggregates (`window("ts", "10 minutes")`) with a watermark keep state bounded.
> - Publish the table to the online store in **CONTINUOUS** mode so serving sees new values with low delay.

## Online Feature Store
tags: dbx.feature-store
> - The current online store is the **Databricks Online Feature Store**, powered by **Lakebase**: `fe.create_online_store(name=..., capacity="CU_1"...)`, then `fe.publish_table(online_store=..., source_table_name=..., online_table_name=...)`.
> - Publish modes: **TRIGGERED** (default, incremental on demand or schedule), **CONTINUOUS** (streaming sync), **SNAPSHOT** (full copy). TRIGGERED and CONTINUOUS need **change data feed** on the source table.
> - The source needs a primary key with non-null columns.
> - **Online tables (legacy)**, created with the Databricks SDK or UI, are deprecated: new ones can no longer be created, and existing ones should be migrated to the Online Feature Store.

The exam guide still words this as "configure online tables for low-latency access using the Databricks SDK": the idea is the same (a read-optimised copy of a Delta feature table kept in sync for millisecond key lookups). Do not delete and recreate an online table that a live endpoint uses: endpoints resolve tables at build time.

## On-demand features and Feature Serving
tags: dbx.feature-store
> - **On-demand features** are computed at request time by a **Python UDF in Unity Catalog**, referenced with `FeatureFunction(udf_name=..., input_bindings={...}, output_name=...)` in the same `feature_lookups` list as `FeatureLookup`.
> - Log the model with **`fe.log_model`**: `score_batch` and Model Serving then run the same UDF, so training and serving compute the feature identically.
> - **Feature Serving endpoints** serve feature values (no model) from a **`FeatureSpec`** (`fe.create_feature_spec(name, features=[...])`) to apps or agents; the tables must be published to an online store.
> - Query with `dataframe_records` holding the lookup keys plus any request-time inputs.

When the features feed a model, Databricks recommends serving the model itself (Model Serving looks up and computes features automatically) rather than a separate Feature Serving endpoint. Changing a spec means a new spec name and an endpoint update. Lookup misses give `None` in batch and `NaN` online, so UDFs must handle both.
