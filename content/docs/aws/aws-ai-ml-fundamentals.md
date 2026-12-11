---
id: aws-ai-ml-fundamentals
title: AI and ML fundamentals (AWS AI Practitioner)
platform: aws
summary: AI, ML, deep learning, generative and agentic AI; learning types, data types, inference options, model fit, metrics and the ML lifecycle with MLOps.
verified: 2026-12
---
Foundational vocabulary for AI on AWS. Most exam items here are "which term or technique fits this scenario" questions, so learn the distinctions rather than the maths.

## AI, ML, deep learning, generative AI and agentic AI
tags: ai.concepts
> - **AI** is the broad field; **ML** learns patterns from data instead of hand-written rules; **deep learning** is ML with multi-layer **neural networks**.
> - **Generative AI** creates new content (text, images, code) with large pre-trained **foundation models**; an **LLM** is a foundation model for language.
> - **Agentic AI** uses a model to plan and take actions with tools toward a goal, with limited human input per step.
> - **Training** fits a model to data; **inference** uses the trained model to make predictions on new data.

| Term | Meaning |
| --- | --- |
| Model | The learned function produced by training an algorithm on data |
| Algorithm | The procedure used to learn the model (for example, linear regression, XGBoost) |
| Neural network | Layers of connected nodes whose weights are learned; deep networks have many layers |
| Computer vision | Models that interpret images and video (classification, detection, OCR) |
| NLP | Models that interpret or produce human language (sentiment, entities, translation) |
| Bias (fairness) | Systematic unfair outcomes for some groups, often inherited from data |
| Fit | How well a model captures the real pattern without memorising noise |

Generative AI and agentic AI are subsets that build on deep learning: every LLM is a deep learning model, but most ML models (for example, a fraud classifier) are not generative.

## Types of learning
tags: ai.concepts
> - **Supervised**: labeled examples (input plus known answer); used for classification and regression.
> - **Unsupervised**: no labels; finds structure such as **clusters**, anomalies or associations.
> - **Reinforcement learning**: an agent learns by trial and error from **rewards** in an environment.
> - Self-supervised pre-training (predicting the next token) is how foundation models learn from unlabeled text.

Semi-supervised learning mixes a few labels with many unlabeled examples. Reinforcement learning from human feedback (RLHF) uses human preference rankings as the reward signal to align a language model with what people consider helpful and safe.

## Types of data
tags: ai.concepts
> - **Labeled** data has the target value; **unlabeled** data does not.
> - **Structured** (tabular rows and columns) versus **unstructured** (text, images, audio, video).
> - **Time-series** data is ordered by time; order matters for forecasting and splitting.

Tabular data suits classical ML (tree models, regression). Images, audio and free text usually need deep learning or a pre-trained model. For time series, split training and test data by time, never randomly, to avoid leaking the future into training.

## Inference options
tags: ai.inference
> - **Real-time**: persistent endpoint, low latency, sustained traffic.
> - **Serverless**: no instances to manage, pay per use, suits intermittent traffic (cold starts possible).
> - **Asynchronous**: queues requests with large payloads (up to 1 GB) and long processing (up to 1 hour); can scale to zero.
> - **Batch** (batch transform): offline scoring of a whole dataset, no persistent endpoint.

These are the four SageMaker AI inference options. In Amazon Bedrock the same ideas appear as on-demand invocation (real-time, serverless, pay per token) and **batch inference** (lower price, results written to Amazon S3, no latency guarantee).

## When AI/ML fits and which technique to use
tags: ai.usecases
> - ML adds value for **scale**, **automation** and **assisting human decisions** when patterns are too complex for rules.
> - ML is a poor fit when a **deterministic, exact outcome** is required, when rules already work, when data is missing, or when cost exceeds benefit.
> - **Regression** predicts a number; **classification** predicts a category; **clustering** groups unlabeled items.

| Need | Technique |
| --- | --- |
| Predict next month's sales value | Regression or forecasting |
| Flag a transaction as fraud or not | Binary classification |
| Group customers with no predefined segments | Clustering |
| Suggest products to a user | Recommendation |
| Detect unusual sensor readings | Anomaly detection |

Prefer a traditional ML model over a foundation model when the task is narrow and tabular, when **explainability** is a regulatory requirement, or when latency and cost must be very low. Prefer a foundation model for open-ended language, summarisation, content generation or many tasks with one model.

## Model fit, bias and variance
tags: ai.concepts, responsible-ai
> - **Overfitting**: great on training data, poor on new data (high **variance**); fix with more data, regularisation, simpler model, early stopping.
> - **Underfitting**: poor on both (high **bias**); fix with more features, a more complex model or longer training.
> - A model that overfits to one group's data can perform badly for under-represented groups.

Compare training and validation metrics: a large gap means overfitting; both bad means underfitting.

## Model and business metrics
tags: ai.metrics
> - **Accuracy**: share of correct predictions; misleading with imbalanced classes.
> - **Precision**: of predicted positives, how many were right (cost of false alarms). **Recall**: of actual positives, how many were found (cost of misses).
> - **F1**: harmonic mean of precision and recall. **AUC**: ranking quality across thresholds. Regression: **RMSE**, **MAE**, **R squared**.
> - Business metrics: **ROI**, cost per user, development cost, customer feedback, conversion.

Pick recall when missing a positive is costly (disease screening, fraud). Pick precision when false alarms are costly (blocking a legitimate payment). A technically accurate model still fails if it doesn't move a business metric.

## ML lifecycle and MLOps
tags: ai.lifecycle
> - Lifecycle: **business goal**, **problem framing**, **data collection and preparation**, **feature engineering**, **training and tuning**, **evaluation**, **deployment**, **monitoring**, retraining.
> - **MLOps** applies DevOps ideas: experiment tracking, **repeatable pipelines**, versioned data and models, automated deployment, **model monitoring** and **retraining**.
> - Monitor for **data drift** and model quality decay; retrain on fresh data.

Model sources: use a **pre-trained open model** (for example from SageMaker JumpStart), call a **managed API** (Amazon Bedrock), or **train a custom model** (SageMaker AI). Production options: a managed API service (no infrastructure, pay per use) or a self-hosted endpoint (more control, you manage capacity). MLOps reduces technical debt by replacing one-off notebooks with tested, automated pipelines.
