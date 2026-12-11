---
id: aws-ai-services
title: AWS AI services and SageMaker AI
platform: aws
summary: Pre-trained AWS AI services (Comprehend, Transcribe, Translate, Polly, Lex, Rekognition, Textract, Personalize), SageMaker AI features by lifecycle stage, and 2026 availability changes.
verified: 2026-12
---
AWS offers three layers: ready-made **AI services** called through an API, **Amazon Bedrock** for foundation models and agents, and **Amazon SageMaker AI** to build, train and deploy your own models.

## Pre-trained AI services
tags: aws.ai-services
> - Call an API, no ML expertise or training needed; pay per use.
> - Match the **input type** and the **output** in the scenario to the service.

| Service | Input to output | Typical scenario |
| --- | --- | --- |
| Amazon Comprehend | Text to insights | Sentiment, entities, key phrases, PII detection, topic modelling |
| Amazon Transcribe | Speech to text | Call transcripts, subtitles, call analytics |
| Amazon Translate | Text to text in another language | Localising product pages or chat |
| Amazon Polly | Text to speech | Voice for an app, audio articles |
| Amazon Lex | Text or voice to conversational bot | Chatbots and IVR with intents and slots |
| Amazon Rekognition | Images and video to labels | Object and face detection, content moderation |
| Amazon Textract | Documents to text and structure | Forms, tables and key-value pairs from scanned PDFs |
| Amazon Personalize | Interactions to recommendations | "Customers also bought", personalised ranking |

Combine them in pipelines, for example Transcribe a call, Comprehend the sentiment, Translate the summary. **Amazon Nova** is Amazon's own family of foundation models, used through Amazon Bedrock. **AWS Transform** is an agentic service for modernising code and workloads (for example .NET or mainframe migrations).

## Amazon SageMaker AI features
tags: aws.sagemaker
> - **SageMaker AI** covers the full ML lifecycle when you need control over training and deployment.
> - **JumpStart**: hub of pre-trained and foundation models to evaluate, fine-tune and deploy.
> - **Canvas**: no-code ML for business analysts. **Data Wrangler**: low-code data preparation. **Feature Store**: shared, reusable features.
> - **Pipelines**: automated ML workflows (CI/CD for ML). **Model Registry**: versioned, approved models. **Model Cards**: governance documentation.

| Lifecycle stage | AWS service or feature |
| --- | --- |
| Data preparation | SageMaker Data Wrangler, AWS Glue, AWS Glue DataBrew |
| Feature management | SageMaker Feature Store |
| Training and tuning | SageMaker AI training jobs, automatic model tuning |
| Pre-trained models | SageMaker JumpStart, Amazon Bedrock |
| Workflow automation | SageMaker Pipelines |
| Versioning and approval | SageMaker Model Registry |
| Deployment | SageMaker AI endpoints (real-time, serverless, asynchronous), batch transform |
| Documentation | SageMaker Model Cards |

Amazon Bedrock suits teams that want pre-trained models, prompting and RAG through an API; SageMaker AI suits teams that need custom training, full control of infrastructure and the complete ML lifecycle.

## Availability changes in 2026
tags: aws.sagemaker, aws.ai-services
> - Since **July 30, 2026** these are closed to new customers (existing customers keep using them): SageMaker **Clarify**, **Model Monitor**, **Ground Truth**, **Augmented AI (A2I)**, Debugger; **Amazon Kendra**; **Amazon Q Business**; **Amazon Bedrock Agents** (now "Agents Classic").
> - Amazon Q Developer IDE plugins reach end of support on April 30, 2027; **Kiro** is the replacement.

AWS's suggested replacements: compute bias metrics and SHAP explanations yourself (the same methods Clarify used) inside SageMaker Pipelines with MLflow; use **Amazon Bedrock Evaluations** and **Amazon Bedrock Guardrails** for foundation models; build new agents with **Strands Agents** and **Amazon Bedrock AgentCore**. Older study material still names the retired features, so read scenario answers with that in mind.
