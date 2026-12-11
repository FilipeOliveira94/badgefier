---
id: aws-ml-evaluation
title: Evaluating ML and generative AI models on AWS
platform: aws
summary: Classification, regression and NLP metrics, experiment tracking with MLflow, Bedrock evaluations, human review, explainability, baselines and shadow testing.
verified: 2026-12
---
Evaluate offline on held-out data first, then online against the production model. Record every run so results can be reproduced.

## Classification and regression metrics
tags: aws.ml-eval, ml-metrics
> - **Precision** = TP / (TP + FP): use when false positives are costly.
> - **Recall** = TP / (TP + FN): use when missed positives are costly (fraud, disease).
> - **F1** balances both; **AUC** is threshold-independent; **balanced accuracy** handles imbalance.
> - Regression: **RMSE** penalizes large errors, **MAE** is robust to outliers, **R2** is variance explained.

Accuracy misleads on imbalanced data: a model that predicts "no fraud" for every case scores 99% when 1% of cases are fraud. Choose the decision threshold from the precision-recall trade-off the business needs.

## NLP and generative metrics
tags: aws.ml-eval
> - **ROUGE**: n-gram overlap with a reference; common for summarization.
> - **BLEU**: n-gram precision against references; common for translation.
> - **BERTScore** and **semantic similarity**: compare meaning with embeddings, so paraphrases still score well.
> - **Exact match** and word-level F1 for question answering.

Reference-based metrics need ground truth answers. For open-ended output use **LLM-as-a-judge** or human ratings on criteria such as correctness, completeness, helpfulness and harmfulness.

## Experiments and reproducibility
tags: aws.ml-eval, aws.ml-mlops
> - **MLflow on SageMaker AI** (MLflow Apps or tracking servers) logs parameters, metrics, artifacts and GenAI traces.
> - Registered MLflow models can be registered automatically in **SageMaker Model Registry**.
> - Fix random seeds, version data and code, and log the container image for every run.
> - **Bedrock Prompt Management** versions prompts so prompt experiments are reproducible.

## Bedrock evaluations
tags: aws.ml-eval
> - **Automatic (programmatic)** jobs compute metrics on built-in or custom prompt datasets.
> - **Model-as-a-judge** (LLM-as-a-judge): a second model scores each response and explains the score.
> - **Human-based** jobs use your own reviewers to rate or compare responses.
> - **RAG evaluation** checks retrieval relevance and generated answer quality for a knowledge base or your own RAG system.

Evaluations work for base, customized and imported models, prompt routers and provisioned models. Use the same evaluation dataset for every candidate to compare fairly. The open-source `fmeval` library covers models hosted on SageMaker AI.

## Human evaluation
tags: aws.ml-eval
> - Use humans for subjective quality (tone, brand voice), high-risk domains and to calibrate an LLM judge.
> - Give reviewers a rubric and examples; collect several ratings per item.
> - **Human-in-the-loop** in production: route low-confidence predictions to a reviewer and feed corrections back into training data.

## Explainability and bias after training
tags: aws.ml-eval, ml-explain
> - **SHAP** values give each feature's contribution to one prediction (local) and on average (global).
> - **Partial dependence plots** show how predictions change as one feature varies.
> - Post-training bias metrics compare outcomes across groups (for example difference in positive proportions in predicted labels).
> - Clarify offered these jobs but is closed to new customers; use the `shap` library and scikit-learn, logged to MLflow.

## Baselines, convergence and shadow testing
tags: aws.ml-eval
> - Record a **baseline** of metrics and input statistics at training time; drift is measured against it.
> - Debug convergence with loss curves for training and validation; check learning rate, data scaling and label errors.
> - **Shadow tests** send a copy of live requests to a shadow variant; only the production variant's responses are returned.
> - Compare latency, errors and prediction differences before promoting the shadow variant.

Shadow tests are not available with serverless or asynchronous inference, multi-model or multi-container endpoints. SageMaker Debugger built-in rules (vanishing gradient, overfit, loss not decreasing) remain for existing customers only.
