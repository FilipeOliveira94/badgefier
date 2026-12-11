---
id: dbx-ml-evaluation
title: Evaluating and explaining ML models
platform: databricks
summary: Classification metrics (accuracy, precision, recall, F1, log loss, ROC AUC, PR AUC), regression metrics (RMSE, MAE, R-squared), choosing a metric, exponentiating log targets, SHAP values and feature importance.
verified: 2026-12
---
Evaluation questions give a business goal and ask which metric to optimise, or show a surprising number and ask what went wrong.

## Classification metrics
tags: ml-metrics
> - **Precision** = TP / (TP + FP): of the rows flagged positive, how many were right; optimise when **false positives** are costly.
> - **Recall** = TP / (TP + FN): of the real positives, how many were found; optimise when **false negatives** are costly (fraud, disease).
> - **F1**: harmonic mean of precision and recall; one number for imbalanced classes.
> - **Log loss**: scores predicted **probabilities**, punishing confident wrong answers; lower is better.
> - **ROC AUC**: ranking quality across all thresholds (0.5 = random, 1 = perfect); **PR AUC** is more informative when positives are rare.

Accuracy is only meaningful with balanced classes and equal error costs. AUC does not pick a threshold; precision, recall and F1 depend on the threshold you choose. Spark ML evaluators: `BinaryClassificationEvaluator` (`areaUnderROC`, `areaUnderPR`), `MulticlassClassificationEvaluator` (`f1`, `accuracy`, `logLoss`, ...).

## Regression metrics
tags: ml-metrics
> - **RMSE**: square root of mean squared error, in target units; penalises **large errors** heavily.
> - **MAE**: mean absolute error, in target units; less sensitive to outliers, easy to explain ("off by $12 on average").
> - **R²**: share of variance explained relative to predicting the mean; 1 is perfect, 0 equals the mean baseline, **negative** is worse than the mean.

`RegressionEvaluator(metricName="rmse"|"mae"|"r2")`. Lower is better for RMSE/MAE, higher for R² (Spark tuning knows each evaluator's direction).

## Choosing a metric
tags: ml-metrics
> - Start from the **business cost** of each error type, then pick the metric that reflects it.
> - Rare positives → recall, F1 or PR AUC, not accuracy.
> - Need calibrated probabilities (pricing, risk scores) → log loss.
> - Occasional huge errors unacceptable → RMSE; robust "typical error" → MAE; explain variance to stakeholders → R².

## Log-transformed targets
tags: ml-metrics, ml-prep
> - If the model was trained on `log(y)`, its predictions are in log units.
> - **Exponentiate** (`exp`, or `expm1` after `log1p`) predictions **before** computing RMSE/MAE against real values or reporting them.
> - An RMSE computed on log values is not in dollars or units and cannot be compared with a model trained on raw `y`.

## SHAP values
tags: ml-explain
> - **SHAP** (Shapley values) attributes each prediction to the features: the contributions plus the base value add up to that prediction.
> - **Local**: explain one prediction ("why was this loan declined?"); **global**: average absolute SHAP values rank features overall.
> - Model-agnostic (`KernelExplainer`) and fast tree-specific (`TreeExplainer`) explainers; computing SHAP on large data is expensive, so explain a sample.

SHAP plots (summary/beeswarm, waterfall, force) communicate results to stakeholders. Log them to MLflow as artifacts. AutoML notebooks include optional SHAP code (off by default because it is memory-heavy).

## Feature importance and selection
tags: ml-explain
> - Tree models expose **feature importance** (Spark ML `featureImportances`, scikit-learn `feature_importances_`): how much each feature reduced impurity.
> - Drop low-importance features to reduce complexity, training time and overfitting; retrain and confirm the validation metric holds.
> - Impurity-based importance can favour high-cardinality features and splits credit between correlated features; permutation importance or SHAP give a second view.
