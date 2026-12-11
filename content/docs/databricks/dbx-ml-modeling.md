---
id: dbx-ml-modeling
title: Model development foundations and Spark ML pipelines
platform: databricks
summary: Choosing algorithms, deciding whether ML fits a problem, deep learning versus classical ML, class imbalance, bias-variance, estimators and transformers, Spark ML pipelines and the pandas API on Spark.
verified: 2026-12
---
Model development questions test judgement more than syntax: pick a sensible algorithm, recognise over- and underfitting, and assemble a training pipeline that applies the same steps at training and inference.

## Choosing an algorithm
tags: ml-algorithms
> - Match the **task**: numeric target → regression; category → classification; no label → clustering; future values over time → forecasting.
> - **Linear/logistic regression**: fast, interpretable baseline; needs scaled, encoded features; misses non-linear effects unless you engineer them.
> - **Tree ensembles** (random forest, gradient-boosted trees, XGBoost, LightGBM): strong default for **tabular** data, handle non-linearity and mixed feature types.
> - **k-means** groups unlabeled rows; **ALS** in Spark ML for collaborative filtering recommendations.

When interpretability is a requirement (credit decisions, regulated settings) prefer simpler or explainable models, or explain complex ones with SHAP.

## Is ML the right approach?
tags: ml-algorithms
> - Check **data availability**: enough labeled, representative, accessible history for the target.
> - Compare against a **baseline** (current rule, heuristic or simple model); ML must beat it by enough to matter.
> - Weigh **ROI**: business value of the improvement versus the cost to build, serve, monitor and retrain.
> - Fixed, well-understood logic is often better served by rules or SQL.

## Deep learning versus classical ML
tags: ml-algorithms
> - Deep learning needs **much more data** and **GPU** compute, trains longer and learns features from raw input.
> - Classical ML (trees, linear models) trains fast on CPUs, works on small-to-medium **tabular** data, relies on engineered features and is easier to explain.
> - Deep learning shines on **unstructured** data: images, audio, free text.

On Databricks, classical ML runs on CPU clusters with DBR ML; deep learning uses GPU instance types or serverless GPU (AI Runtime).

## Class imbalance
tags: ml-algorithms
> - **Accuracy misleads** when one class dominates (99% "no fraud" gives 99% accuracy with zero recall).
> - Fixes: **class weights** (Spark ML `weightCol`, scikit-learn `class_weight="balanced"`), **undersample** the majority, **oversample** the minority (for example SMOTE), or tune the decision **threshold**.
> - Resample **only the training split**; keep validation and test data at the real class ratio.
> - Evaluate with recall, precision, F1, PR AUC; use stratified splits.

## Bias-variance and model complexity
tags: ml-algorithms
> - **Underfitting (high bias)**: poor on both training and validation data → more features, less regularization, a more flexible model.
> - **Overfitting (high variance)**: great on training, much worse on validation → more data, more regularization, fewer features, shallower trees, early stopping.
> - Validation error falls then rises as complexity grows; pick the complexity at the minimum.

Suspiciously high validation scores usually mean **target leakage** (a feature that won't exist at prediction time).

## Estimators, transformers and pipelines
tags: ml-pipelines
> - A **Transformer** has `transform(df)` and returns a new DataFrame (for example `VectorAssembler`, a fitted model).
> - An **Estimator** has `fit(df)` and returns a **Model**, which is a Transformer (`LogisticRegression`, `StringIndexer`, `Imputer`, `StandardScaler`).
> - A **Pipeline** chains stages and is itself an Estimator; `pipeline.fit(train)` returns a **PipelineModel** (a Transformer) applied to test data.
> - Fitting the pipeline on training data only keeps statistics (means, vocabularies) from leaking from test data.

```python
from pyspark.ml import Pipeline
from pyspark.ml.feature import StringIndexer, OneHotEncoder, VectorAssembler
from pyspark.ml.regression import LinearRegression
idx = StringIndexer(inputCols=["city"], outputCols=["city_idx"], handleInvalid="keep")
ohe = OneHotEncoder(inputCols=["city_idx"], outputCols=["city_ohe"])
vec = VectorAssembler(inputCols=["city_ohe", "sqft"], outputCol="features")
lr = LinearRegression(featuresCol="features", labelCol="price")
model = Pipeline(stages=[idx, ohe, vec, lr]).fit(train_df)
preds = model.transform(test_df)
```

Spark ML models expect a single **vector** features column (built by `VectorAssembler`). Split with `df.randomSplit([0.8, 0.2], seed=42)` for reproducibility. The same stage instance cannot appear twice in one pipeline.

## pandas API on Spark and pandas UDFs
tags: ml-pipelines
> - `import pyspark.pandas as ps` gives pandas-like syntax that runs distributed on Spark; convert with `df.pandas_api()` and `psdf.to_spark()`.
> - `toPandas()` collects everything to the driver: only for data that fits in driver memory.
> - **pandas UDFs** (`@pandas_udf`) and `applyInPandas` run single-node Python code (for example scikit-learn) on batches across executors, such as one model per group.
