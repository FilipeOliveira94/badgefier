---
id: gcp-bigquery-analytics
title: BigQuery for analysis, BI, AI and sharing
platform: gcp
summary: Query optimization, materialized views, BI Engine, fine-grained security for consumers, BigQuery ML, generative AI and vector search, BigQuery sharing and clean rooms.
verified: 2026-12
---
Section 4 of the exam is about getting value out of stored data: fast dashboards, safe access for analysts, ML close to the data and sharing without copies.

## Query optimization
tags: gcp.bq-perf, sql
> - Read **only the columns you need**; `SELECT *` scans every column and `LIMIT` does **not** reduce bytes read on non-clustered tables.
> - Filter on **partition and cluster columns** early; filter and aggregate **before joins**.
> - Put the **largest table first** in joins; prefer INT64 join keys.
> - WITH clauses are for readability: a CTE may be evaluated more than once; use a temp table for reused results.

Other fixes for slow queries: window functions instead of self joins, batch DML instead of row-by-row updates, materialize large intermediate results, and check the **execution graph** for skewed stages or large shuffles. Use a **dry run** to see bytes before running.

## Materialized views
tags: gcp.bq-perf
> - Precomputed results refreshed **automatically and incrementally**; queries combine them with fresh base-table changes.
> - **Smart tuning** reroutes queries on base tables to an incremental materialized view.
> - Restricted SQL (limited aggregates and joins); you can't edit the query after creation.
> - `max_staleness` (30 minutes to 3 days) trades freshness for cost; `allow_non_incremental_definition` permits broader SQL with full refreshes.

Exam cue: "the same aggregation is run by many dashboards over a large, append-heavy table" → materialized view. "Precalculated fields" for BI can also live in a reporting table built by a scheduled query or Dataform.

## BI Engine and BI tools
tags: gcp.bq-perf
> - **BI Engine** is an in-memory cache that accelerates SQL from BI tools; reservations are sized in **GiB of memory** per project and region.
> - Works with **Looker**, **Data Studio** (formerly Looker Studio), Tableau, Power BI and JDBC/ODBC clients without changes.
> - Not part of the **Standard** edition; Enterprise and Enterprise Plus include it.

For dashboards over huge tables: aggregate into a smaller table or materialized view, partition and cluster on the dashboard filters, then add BI Engine. Looker adds a semantic model (LookML) so metrics are defined once.

## Fine-grained access for analysts
tags: gcp.security, gcp.bq-perf
> - **Column-level access**: policy tags in a taxonomy; readers need **Fine-Grained Reader** on the tag.
> - **Dynamic data masking**: a data policy on a policy tag; **Masked Reader** sees masked values (hash, nullify, default value, email mask, last four characters, custom routine).
> - **Row-level security**: `CREATE ROW ACCESS POLICY ... GRANT TO (...) FILTER USING (...)`; users in no policy see **no rows**.
> - **Authorized views** and **authorized datasets** let users query a view without access to the source tables.

To run a query a user needs **Job User** (or BigQuery User) on the project that runs the job plus **Data Viewer** on the data. Grant to groups, at the dataset level, not to individuals per table.

## BigQuery ML
tags: gcp.ml
> - `CREATE MODEL` in SQL: linear and logistic regression, k-means, matrix factorization, PCA, **ARIMA_PLUS** time series, boosted trees, DNN and AutoML.
> - **Remote models** call models hosted on Gemini Enterprise Agent Platform (formerly Vertex AI); **imported** models: ONNX, TensorFlow, XGBoost.
> - The **TRANSFORM** clause stores preprocessing in the model; `ML.EVALUATE` and `ML.PREDICT` reuse it automatically.
> - Feature functions include `ML.QUANTILE_BUCKETIZE`, `ML.FEATURE_CROSS` and scalers.

Use BigQuery ML when the data is in BigQuery, analysts know SQL and the model type is supported. Use Agent Platform for custom training, complex serving or MLOps pipelines.

## Generative AI, embeddings and vector search
tags: gcp.ml
> - **AI.GENERATE**, **AI.GENERATE_TEXT** and **AI.GENERATE_TABLE** run Gemini on table rows (classify, extract, summarize); managed functions **AI.IF**, **AI.CLASSIFY**, **AI.SCORE**.
> - **AI.GENERATE_EMBEDDING** creates a vector for each row of a table, **AI.EMBED** for a single value, from text or images. For new queries Google recommends AI.GENERATE_EMBEDDING over the older ML.GENERATE_EMBEDDING.
> - **VECTOR_SEARCH** finds nearest neighbours; a **vector index** (IVF or ScaNN-based) makes it approximate and fast.
> - **RAG** pattern: chunk documents, embed, store vectors in BigQuery, retrieve with vector search, pass the hits to Gemini.

Unstructured files in Cloud Storage are exposed to SQL through **object tables**. Preparing data for RAG means parsing (text extraction), chunking, cleaning and storing metadata (source, chunk id) next to each embedding. In streaming pipelines, Dataflow ML (`RunInference`, `MLTransform`) and Pub/Sub AI inference transforms enrich events.

## Sharing data
tags: gcp.sharing
> - **BigQuery sharing** (formerly Analytics Hub): publishers put **listings** in **exchanges**; subscribers get a read-only **linked dataset**, no copy.
> - Publishers pay for storage; **subscribers pay for their queries**. **Egress controls** can block copy and export.
> - **Data clean rooms** add **analysis rules** (for example aggregation threshold) so parties can join data without seeing raw rows.
> - Inside one organization, authorized views or datasets and IAM on datasets are usually enough.

Publish reports through Looker or Data Studio with viewer credentials, or share curated datasets. For partners in another organization, prefer BigQuery sharing over exporting files.
