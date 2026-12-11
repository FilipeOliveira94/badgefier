---
id: aws-ai-responsible
title: Responsible AI on AWS
platform: aws
summary: Dimensions of responsible AI, dataset quality, bias and variance effects, legal risks of generative AI, Amazon Bedrock Guardrails, and transparent, explainable models with SageMaker Model Cards.
verified: 2026-12
---
Responsible AI means building systems that are fair, safe, truthful and accountable, and being able to show it.

## Dimensions of responsible AI
tags: responsible-ai
> - **Fairness** and **bias**: outcomes should not disadvantage groups. **Inclusivity**: works for diverse users.
> - **Robustness**: reliable under unexpected or adversarial input. **Safety**: avoids harmful output. **Veracity**: truthful, accurate output.
> - Also: **explainability**, **privacy and security**, **controllability**, **governance**, **transparency**.

Responsible model selection also weighs **environmental impact**: a smaller or more efficient model, or reusing a pre-trained model instead of training from scratch, uses less energy.

## Datasets and bias
tags: responsible-ai
> - Good datasets are **diverse**, **inclusive**, **balanced** and from **curated** sources, with accurate labels.
> - **Under-represented groups** lead to higher error rates for those groups.
> - Detect bias with **subgroup analysis** (metrics per group), **label quality** checks and **human audits**; monitor in production.

Common bias sources: sampling bias (data not representative), historical bias (past decisions baked in), measurement and label bias. High variance (overfitting) hurts generalisation; high bias (underfitting) gives inaccurate results for everyone.

## Legal and business risks of generative AI
tags: responsible-ai
> - **Intellectual property** infringement claims over training data or generated content.
> - **Biased outputs**, **hallucinations**, harm to end users, and **loss of customer trust**.

Mitigate with human review for high-impact uses, clear disclosure that content is AI-generated, grounding with RAG, guardrails, and documented model and data provenance.

## Amazon Bedrock Guardrails
tags: aws.guardrails, responsible-ai
> - **Content filters**: hate, insults, sexual, violence, misconduct, plus **prompt attack** (jailbreak and injection) detection, with adjustable strength.
> - **Denied topics** (block subjects you define), **word filters** (exact words and profanity), **sensitive information filters** (detect PII; **block** or **mask**).
> - **Contextual grounding checks** flag answers not supported by the source or irrelevant to the query; **Automated Reasoning checks** validate answers against rules you define.

Guardrails apply to user input and model output, and can be used with Bedrock models, agents and knowledge bases. They are configured policies, not model training.

## Transparent and explainable models
tags: ai.explain
> - **Transparent** models (linear models, small decision trees) show how they decide; large neural networks and FMs are **black boxes** that need explanation methods.
> - Explainability tools: feature attribution such as **SHAP**, partial dependence, model documentation, and evaluation reports.
> - Tradeoff: simpler interpretable models may be less accurate; more capable models are harder to explain.

Open source models with published weights, training data and licences add transparency. **Amazon Bedrock Evaluations** reports give documented evidence of model behaviour.

## SageMaker Model Cards and human-centred design
tags: ai.explain, aws.ai-governance
> - **SageMaker Model Cards** record a model's **intended uses**, **risk rating**, training details, evaluation results, ethical considerations and caveats; export to PDF; every edit creates a new version.
> - **Human-centred design** for explainable AI: show users why a decision was made, let them give **feedback**, and keep humans in control of high-impact decisions.

Model cards support audits and help reviewers decide whether a model may be deployed for a given use.
