---
id: aws-ml-data-quality
title: Data quality, labeling and bias for ML on AWS
platform: aws
summary: Glue Data Quality and DataBrew rules, labeling options, pre-training bias metrics, class imbalance and data cleaning.
verified: 2026-12
---
Bad data beats good algorithms. Validate data before training, label it consistently, measure bias across groups and fix class imbalance on the training split only.

## Validating data quality
tags: aws.ml-dataquality, aws.quality
> - **AWS Glue Data Quality**: rules written in **DQDL**, rule recommendations, a data quality score, ML anomaly detection, runs on Data Catalog tables or inside Glue ETL jobs.
> - In ETL jobs it can identify the **failing records** so you can quarantine them before they load.
> - **Glue DataBrew**: data profiles and data quality rulesets for no-code users.
> - Publish results to CloudWatch and EventBridge to stop a pipeline on failure.

Typical rules: completeness of required columns, uniqueness of IDs, allowed value ranges, row counts compared with recent runs (dynamic rules such as `RowCount > avg(last(10))`).

## Labeling and annotation
tags: aws.ml-dataquality
> - Use clear labeling instructions and **gold examples**; measure agreement between labelers.
> - Send each item to several labelers and consolidate answers for hard tasks.
> - Active learning labels the confident items automatically and sends the rest to humans.
> - **SageMaker Ground Truth** and **Amazon A2I** are no longer open to new customers (maintenance since 2026); existing users keep them.

New teams typically build labeling with a custom review UI, an LLM pre-label step followed by human review, or a vendor workforce. Bedrock model evaluation jobs can also use human workers for rating generated text.

## Bias in training data
tags: aws.ml-dataquality
> - **Class imbalance (CI)**: one facet (group) has far fewer records than another.
> - **Difference in proportions of labels (DPL)**: positive outcomes are more common for one facet than another in the labels.
> - Other pre-training metrics: KL and JS divergence of label distributions, conditional demographic disparity.
> - SageMaker Clarify computed these but is closed to new customers; compute the same formulas with pandas and scikit-learn, and SHAP with the `shap` library.

Mitigations: collect more data for under-represented facets, stratified splits, re-sampling or re-weighting, and removing proxy features. Shuffle before splitting so that time or source order does not put one group only in test data (unless the split must be time-based).

## Class imbalance
tags: aws.ml-dataquality, ml-algorithms
> - **Random oversampling** duplicates minority records; **undersampling** drops majority records.
> - **SMOTE** creates synthetic minority records by interpolating between neighbours.
> - Re-weight classes in the loss (for XGBoost, `scale_pos_weight`).
> - Evaluate with **precision, recall, F1, PR curves or balanced accuracy**, not plain accuracy.

Apply re-sampling to the training split only; the validation and test sets must keep the real distribution. For images, augment the minority class (flips, crops, colour changes); for text, paraphrase or back-translate.

## Cleaning data
tags: aws.ml-dataquality, ml-prep
> - **Outliers**: detect with IQR, z-scores or Random Cut Forest; cap, transform or remove after checking they are errors.
> - **Missing values**: impute with median, mode or a model; add an "is missing" indicator when missingness carries signal.
> - **Deduplicate** records before splitting, or the same record can appear in train and test.
> - Fix types and units (dates, currencies) and standardize categories ("NY", "New York").
