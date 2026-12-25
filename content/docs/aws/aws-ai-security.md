---
id: aws-ai-security
title: Security, compliance and governance for AI on AWS
platform: aws
summary: Securing AI workloads (IAM, encryption, PrivateLink, Macie, shared responsibility, AgentCore Identity and Policy), grounding against hallucinations, data governance, AWS compliance services and the Generative AI Security Scoping Matrix.
verified: 2026-12
---
AI systems are protected with the same AWS controls as any workload, plus controls for prompts, model outputs and agent actions.

## Securing AI systems
tags: aws.ai-security
> - **Shared responsibility**: AWS secures the infrastructure and the managed service; you secure your data, access, prompts and application.
> - **IAM** roles and least-privilege policies control who can invoke models, read training data or manage resources.
> - **Encryption** in transit (TLS) and at rest (**AWS KMS** keys); **AWS PrivateLink** (VPC interface endpoints) keeps traffic to Amazon Bedrock off the public internet.
> - **Amazon Macie** finds sensitive data such as PII in Amazon S3 before it is used for training or RAG.

Amazon Bedrock runs models in AWS-operated deployment accounts; model providers have no access to customer prompts, completions or logs, and Bedrock does not share your content with model providers. The exception is a Bedrock gateway that routes a request to a **third-party endpoint**: that prompt and response leave AWS, under the other provider's terms. You control whether inference data is retained through the account or project **data retention** setting.

## Agent security on AWS
tags: aws.ai-security, aws.agentcore
> - **AgentCore Identity**: agents authenticate users and access tools on their behalf with existing identity providers and a secure token vault.
> - **Policy in AgentCore**: deterministic, deny-by-default rules on every tool call through Gateway, outside the agent's code.
> - Pair with **Bedrock Guardrails** for content safety and least-privilege tool permissions.

## Threats and controls for AI applications
tags: aws.ai-security
> - Threats: **prompt injection**, **data leakage**, **toxic** or harmful output, model and data **poisoning**, vulnerable dependencies.
> - Controls: input validation, **output filtering and validation**, threat detection, **vulnerability management** (Amazon Inspector), infrastructure protection, encryption, and **audit logging** of AI interactions.
> - **Model invocation logging** in Bedrock (opt-in) records prompts and responses to CloudWatch Logs or Amazon S3; **AWS CloudTrail** records API calls.

## Hallucinations and grounding
tags: aws.ai-security, rag
> - **RAG grounding**: answer only from retrieved sources and cite them.
> - **Contextual grounding checks** in Bedrock Guardrails score whether a response is supported by the source and relevant to the query.
> - **Output validation** (schemas, rules, Automated Reasoning checks) and **confidence scoring** decide when to route to a human.

## Data governance and lineage
tags: aws.ai-governance
> - **Source citation** and **data lineage** record where training and retrieval data came from; **data catalogs** (AWS Glue Data Catalog) make it discoverable.
> - Governance strategy covers **data lifecycle**, **logging**, **residency** (keep data in approved Regions), **monitoring**, **observation** and **retention**.
> - Secure data engineering: assess **data quality**, use **privacy-enhancing technologies** (masking, anonymisation), enforce **access control** (AWS Lake Formation), protect **integrity**.

SageMaker Model Cards document the data and evaluation behind each model for auditors.

## AWS compliance services
tags: aws.ai-governance
> - **AWS Artifact**: on-demand AWS compliance reports (SOC, ISO) and agreements.
> - **AWS Config**: records resource configurations and evaluates them against rules.
> - **Amazon Inspector**: scans workloads for software vulnerabilities.
> - **AWS CloudTrail**: audit trail of API activity. **AWS Trusted Advisor**: best-practice checks (cost, security, fault tolerance, performance, service limits).

## Governance processes and the Scoping Matrix
tags: aws.ai-governance
> - Governance protocols: written **policies**, a regular **review cadence**, review strategies (technical, legal, ethics), **transparency standards** and **team training**.
> - The **Generative AI Security Scoping Matrix** sorts use cases into five scopes by how much of the model you own.

| Scope | Example | You control |
| --- | --- | --- |
| 1 Consumer app | Staff use a public chat app | Usage policy only |
| 2 Enterprise app | SaaS app with built-in generative features | Contract terms, configuration |
| 3 Pre-trained models | Your app calls an FM through Amazon Bedrock | Application, prompts, RAG data |
| 4 Fine-tuned models | FM fine-tuned on your data | Plus training data and the custom model |
| 5 Self-trained models | Model trained from scratch | Everything, including the model |

The higher the scope, the more security responsibility you carry across governance and compliance, legal and privacy, risk management, controls and resilience.
