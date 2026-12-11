---
id: dbx-ml-tuning
title: Hyperparameter tuning and cross-validation on Databricks
platform: databricks
summary: Grid, random and Bayesian search, Optuna with MlflowSparkStudy, parallel tuning of single-node models, Spark ML CrossValidator and counting trained models.
verified: 2026-12
---
Tuning questions ask which search method fits a budget, how to spread trials across a cluster and how many models a grid search with cross-validation trains.

## Search methods
tags: ml-tuning
> - **Grid search**: every combination of listed values; exhaustive but cost grows multiplicatively with each parameter.
> - **Random search**: samples combinations; usually finds good regions faster than grid when only a few parameters matter; supports continuous ranges.
> - **Bayesian search** (for example Optuna's default **TPE** sampler): uses results of earlier trials to choose the next ones; fewest trials for a given quality, but trials are less independent.

Hyperparameters (tree depth, learning rate, regularization) are set before training; parameters (weights, splits) are learned. Use log-scale ranges for values spanning orders of magnitude (`trial.suggest_float("lr", 1e-4, 1e-1, log=True)`).

## Optuna on Databricks
tags: ml-tuning
> - Define `objective(trial)` with `trial.suggest_int`, `suggest_float`, `suggest_categorical`; return the metric to minimize or maximize.
> - **Distributed**: `MlflowSparkStudy` (from `mlflow.pyspark.optuna.study`) runs trials on Spark **executors**; `MlflowStorage` keeps the study state in the MLflow tracking server.
> - `study.optimize(objective, n_trials=..., n_jobs=...)`: `n_jobs` sets how many trials run in parallel.
> - Defaults: `TPESampler`; `MedianPruner` stops unpromising trials early.
> - **Hyperopt** is no longer maintained and is not in DBR ML after 16.4 LTS; use **Optuna** or **Ray Tune**.

This is how you parallelize **single-node** libraries (scikit-learn, XGBoost) for tuning: each trial trains a full single-node model on one executor, many trials at a time. More parallel trials finish sooner, but adaptive (Bayesian) samplers learn less from each batch, so very high parallelism can need more trials overall.

## Cross-validation
tags: ml-tuning
> - **k-fold CV** trains k models per parameter combination, each validated on a different fold, and averages the metric: more reliable estimate, k times the cost.
> - A single **train-validation split** is cheaper but noisier, especially on small data.
> - Spark ML: `CrossValidator(estimator, estimatorParamMaps, evaluator, numFolds, parallelism)`; `TrainValidationSplit(trainRatio=...)` evaluates each combination once.
> - **Models trained = combinations × folds**, plus **one** final refit of the best combination on all training data.

Example: `ParamGridBuilder` with 3 values of `maxDepth` and 4 of `numTrees` = 12 combinations; with `numFolds=5` CrossValidator trains 60 models, then 1 more on the full training set (61). Keep a separate **test set** untouched by tuning for the final estimate. `parallelism` evaluates several combinations at once (up to about 10 is enough for most clusters).
