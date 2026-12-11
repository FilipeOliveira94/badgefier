---
id: dbx-ml-data-prep
title: Exploring and preparing data for ML on Databricks
platform: databricks
summary: Summary statistics with summary() and dbutils.data.summarize, outlier removal by standard deviation or IQR, plots and feature comparisons, imputation, one-hot encoding and log transforms.
verified: 2026-12
---
The Data Processing domain is classic data science on Spark DataFrames: look at the data, clean it, and encode it so a model can learn from it.

## Summary statistics
tags: ml-eda
> - `df.describe()` gives count, mean, stddev, min, max; `df.summary()` adds the **25%, 50%, 75%** percentiles and lets you choose statistics (`df.summary("count", "10%", "90%")`).
> - `dbutils.data.summarize(df)` shows a visual profile (histograms, distinct counts, frequent values, percentiles); approximate by default, `precise=True` for exact counts.
> - Notebook result tables also offer a **Data Profile** view of the same statistics.

`summarize` scans the whole DataFrame, so it can be expensive on very large data; sample first if you only need a feel for the distribution.

## Outliers
tags: ml-eda
> - **Standard deviation rule**: keep rows within mean ± k·stddev (k usually 3); assumes roughly normal data and is itself pulled by extreme values.
> - **IQR rule**: IQR = Q3 − Q1; keep values in [Q1 − 1.5·IQR, Q3 + 1.5·IQR]; robust for skewed data.
> - Get quartiles with `df.approxQuantile("col", [0.25, 0.75], 0.01)` or `summary()`.

```python
q1, q3 = df.approxQuantile("price", [0.25, 0.75], 0.01)
iqr = q3 - q1
clean = df.filter((F.col("price") >= q1 - 1.5*iqr) & (F.col("price") <= q3 + 1.5*iqr))
```

Decide whether an outlier is an error (remove or fix) or a real rare event (keep, or use a robust model or metric).

## Visualising and comparing features
tags: ml-eda
> - One **continuous** feature: histogram or box plot; one **categorical** feature: bar chart of counts.
> - Two continuous: **scatter plot** and **correlation** (Pearson for linear, Spearman for monotonic or ranked).
> - Two categorical: **contingency table** / stacked bar and a **chi-squared** test of independence.
> - Continuous versus categorical: box plots per category.

`pyspark.ml.stat.Correlation.corr(df, "features", "spearman")` returns a correlation matrix; `ChiSquareTest.test(df, "features", "label")` needs categorical values. A correlation near zero does not rule out a non-linear relationship.

## Missing values and imputation
tags: ml-prep
> - **Mean**: fine for symmetric numeric data, pulled by outliers and skew.
> - **Median**: robust to outliers and skewed data (income, prices).
> - **Mode** (most frequent): for categorical data, or discrete numeric values.
> - Spark ML `Imputer(strategy="mean"|"median"|"mode")` works on **numeric** columns; nulls (and NaN by default) are treated as missing.
> - Fit imputers on **training data only**, then apply to validation and test data to avoid leakage.

Alternatives: drop rows (small, random missingness), add an `is_missing` indicator column, or `df.fillna({...})` for fixed values. Imputing a constant shrinks variance; heavy missingness may mean the feature is not worth keeping.

## One-hot encoding
tags: ml-prep
> - Turns a categorical column into binary indicator columns; in Spark ML first `StringIndexer` (strings → indices), then `OneHotEncoder`, then `VectorAssembler`.
> - Needed for **linear models**, logistic regression, neural networks and distance-based models (k-NN, k-means), which would otherwise read index numbers as ordered magnitudes.
> - Often **not needed or harmful** for **tree-based models** (they can split on indexed categories) and for **high-cardinality** columns (thousands of sparse columns).
> - `StringIndexer(handleInvalid="keep")` maps labels unseen at training time to an extra index instead of failing.

For high cardinality, consider target or frequency encoding, hashing (`FeatureHasher`) or grouping rare categories into "other". Ordinal data with a true order (small < medium < large) can keep an ordered integer code.

## Log transforms
tags: ml-prep
> - Use a log transform for **right-skewed**, positive values spanning orders of magnitude (prices, incomes, counts) or when effects are multiplicative.
> - `log1p(x)` handles zeros; log is undefined for negative values.
> - If you train on `log(y)`, **exponentiate** predictions (`exp`, or `expm1` after `log1p`) before computing RMSE/MAE in original units or showing them to users.

A log transform compresses large values, reduces the pull of outliers and can make relationships more linear. It is not needed for tree models' splits, but it can still help with a skewed target under squared-error loss.
