---
id: gcp-cdl-ai
title: Innovating with Google Cloud AI (Cloud Digital Leader)
platform: gcp
summary: AI, machine learning, generative and agentic AI concepts, data quality dimensions, responsible and explainable AI, and how to choose between pre-trained APIs, Gemini models, AutoML, custom models, AI Hypercomputer and BigQuery ML.
verified: 2026-12
---
The exam frames AI as a business choice: how fast you need a result, how much effort and expertise you have, and whether the model must set you apart from competitors.

## AI, ML, generative and agentic AI
tags: gcp.cdl-ai
> - **Artificial intelligence (AI)**: the broad field of machines doing tasks that need human-like intelligence.
> - **Machine learning (ML)**: a subset of AI where systems **learn patterns from data** instead of following hand-written rules.
> - **Generative AI**: models that **create new content** (text, images, code, audio) from prompts; built on large **foundation models** such as Gemini.
> - **Agentic AI**: AI **agents** that reason, plan and take actions with tools to reach a goal, with limited human supervision.
> - **Data analytics and BI** describe what happened; ML **predicts or decides** at scale.

Agentic AI is reshaping productivity (drafting and summarizing), customer support (agents that resolve requests), sales, product innovation, operations and research.

## What ML is good at
tags: gcp.cdl-ai
> - **Replacing rule-based systems** that became too complex to maintain (spam, fraud).
> - **Finding insights in large datasets**, structured and unstructured, that people cannot review by hand.
> - **Scaling decisions**: making millions of personalized predictions (recommendations, demand forecasts).
> - ML needs **examples (data)**; if there is no data or the rule is simple and fixed, ML is not the answer.

## Data quality for AI
tags: gcp.cdl-ai
> - A model is only as good as its data: poor data leads to wrong or biased predictions.
> - **Completeness**: no missing values. **Uniqueness**: no duplicates. **Timeliness**: data is current enough.
> - **Validity**: values follow the expected format and rules. **Accuracy**: values reflect reality. **Consistency**: the same fact agrees across systems.

| Problem | Dimension |
|---|---|
| Half the rows have no postcode | Completeness |
| The same customer appears three times | Uniqueness |
| Prices are from last year | Timeliness |
| Birth date field holds "N/A" | Validity |
| Store recorded the wrong sale amount | Accuracy |
| CRM and billing show different addresses | Consistency |

## Responsible and explainable AI
tags: gcp.cdl-ai
> - **Responsible AI**: design and use AI so that it is fair, safe, private, accountable and beneficial; Google publishes **AI Principles** that guide its work.
> - **Explainable AI**: being able to show **why** a model produced a result (which inputs mattered), which builds trust and helps meet regulation.
> - Risks of ignoring it: biased outcomes, legal exposure and lost customer trust.

Bias often enters through unrepresentative training data, so data quality and responsible AI are linked.

## Choosing an AI approach
tags: gcp.cdl-ai
> - Weigh **speed to implement**, **development effort**, **differentiation** and **required expertise**, plus **choice and flexibility** of models.
> - **Pre-trained APIs and foundation models**: fastest, least effort, little ML skill; least differentiation.
> - **AutoML**: train a custom model on **your own labeled data** with little ML code.
> - **Custom models** (your own code and frameworks on Gemini Enterprise Agent Platform): most effort and expertise, most differentiation and control.

| Situation | Approach |
|---|---|
| Translate support tickets next week | Pre-trained API |
| Classify product photos into your own categories, no data scientists | AutoML |
| A proprietary risk model is the company's competitive edge | Custom model |
| Analysts who know SQL want a churn forecast | BigQuery ML |

## Gemini Enterprise Agent Platform
tags: gcp.cdl-ai, gcp.ml
> - **Gemini Enterprise Agent Platform** (formerly Vertex AI) is Google Cloud's unified platform to **build, scale, govern and optimize models and agents**.
> - **Model Garden** gives access to Google's Gemini models plus third-party and open models.
> - **Agent Studio** is a low-code visual canvas for designing agents; the **Agent Development Kit (ADK)** is a code framework; agents run on a managed **Agent Runtime**.
> - **AutoML on Agent Platform** trains models on your own data; custom training covers full-code models.

## Pre-trained APIs
tags: gcp.cdl-ai
> - **Vision API**: labels, text (OCR), objects, logos and faces in images.
> - **Cloud Translation API**: translate text between languages.
> - **Speech-to-Text API**: transcribe audio; **Text-to-Speech** produces natural speech.
> - **Natural Language API**: sentiment, entities and categories in text.
> - **Gemini** models (through the Agent Platform API) handle many tasks in one model: summarize, answer, generate, reason over images and documents.

## AI Hypercomputer and TPUs
tags: gcp.cdl-ai
> - **AI Hypercomputer** = Google Cloud's integrated AI infrastructure: **performance-optimized hardware** (GPUs and **TPUs**), **open software** (PyTorch, JAX, TensorFlow, GKE) and **flexible consumption** (Spot VMs, reservations, Dynamic Workload Scheduler) to control cost.
> - **TPUs (Tensor Processing Units)** are Google's custom chips designed for ML training and inference.
> - **TensorFlow** and **JAX** are open-source ML frameworks.

## BigQuery ML
tags: gcp.cdl-ai, gcp.ml
> - **BigQuery ML** lets people **create and run ML models using standard SQL** where the data already lives.
> - No data movement and no new language: analysts can forecast, classify or cluster with skills they have.
> - It can also call Gemini models from SQL for generative tasks on BigQuery data.
