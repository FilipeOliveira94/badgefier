---
id: aws-ml-security
title: Securing ML and AI workloads on AWS
platform: aws
summary: Execution roles and least privilege, credentials for foundation models, encryption, network isolation and private endpoints, auditing, image scanning and Bedrock Guardrails.
verified: 2026-12
---
Every SageMaker AI job, endpoint and Bedrock feature acts through an IAM role. Keep those roles narrow, keep traffic private, encrypt with your own keys, and log every call.

## Roles and least privilege
tags: aws.ml-security, aws.security
> - Each training job, pipeline and endpoint runs with a **SageMaker AI execution role**; grant it only the buckets, keys and ECR repositories it needs.
> - Separate roles for data scientists (experiment) and pipelines (deploy to production).
> - Use **IAM condition keys** to enforce rules, for example deny `CreateTrainingJob` unless a VPC config or a KMS key is set.
> - Restrict Bedrock access by model ARN in `bedrock:InvokeModel` policies; explicit Deny always wins.

Applications get temporary credentials from roles, never long-lived access keys in code. Service Control Policies in AWS Organizations set guardrails for whole accounts.

## Credentials for foundation models
tags: aws.ml-security
> - Default: **IAM credentials** (SigV4 signed requests) from a role.
> - **Short-term Bedrock API keys**: inherit the generating principal's permissions, valid up to 12 hours or the session length, one Region.
> - **Long-term Bedrock API keys**: tied to an IAM user created for you; AWS recommends them only for exploration.
> - Store any key in **Secrets Manager**, rotate it, and prefer short-term credentials in production.

## Encryption
tags: aws.ml-security
> - Pass a **KMS key** for ML storage volumes and S3 outputs of training, processing, transform jobs and endpoints.
> - Without a key, SageMaker AI uses a transient key for storage volumes; outputs use the default S3 KMS key.
> - **Inter-container traffic encryption** protects data between nodes in distributed training (slower, extra cost).
> - Bedrock encrypts customization jobs, custom models and knowledge bases with AWS owned or customer managed keys.

Instance types with local NVMe storage encrypt that storage in hardware and do not accept a KMS key for it.

## Network isolation and private access
tags: aws.ml-security
> - Run jobs and endpoints in **private subnets** with security groups (`VpcConfig`).
> - **Network isolation** blocks all outbound calls from the container; SageMaker AI still downloads input and uploads output using the execution role.
> - **Interface VPC endpoints** (PrivateLink) for SageMaker AI API, runtime, Bedrock runtime and Feature Store keep calls off the internet.
> - Security groups for distributed training must allow traffic between the job's own nodes.

## Auditing and compliance
tags: aws.ml-security
> - **CloudTrail** records control-plane API calls (CreateEndpoint, UpdateModelPackage, InvokeModel management events).
> - **AWS Config** rules check resource settings (for example endpoints using KMS, notebooks without direct internet).
> - Bedrock **model invocation logging** keeps prompts and responses for audit; protect the log bucket, since it holds sensitive text.
> - Model Registry approvals and lineage give an audit trail of what was deployed and who approved it.

## Securing pipelines and images
tags: aws.ml-security
> - **Amazon Inspector** scans ECR images for OS and language package vulnerabilities, on push and continuously.
> - Scan code and dependencies in CodeBuild; fail the build on critical findings.
> - Use separate accounts for development, staging and production; promote artifacts, not credentials.
> - Sign and pin images; restrict who can push to production repositories.

## Bedrock Guardrails and responsible AI
tags: aws.ml-security
> - **Content filters**: hate, insults, sexual, violence, misconduct and **prompt attacks** (jailbreaks, prompt injection) with adjustable strength.
> - **Denied topics**, **word filters**, **sensitive information filters** (block or mask PII, custom regex).
> - **Contextual grounding checks** catch answers not grounded in the source or irrelevant to the query.
> - **Automated Reasoning checks** validate responses against logical rules you define.

Guardrails apply to inputs and outputs, work with any model through the `ApplyGuardrail` API, and can be enforced on agent tools through AgentCore Gateway. Pair them with human review for high-risk decisions and document intended use and limits of each model.

## Common security issues
tags: aws.ml-security
> - `AccessDenied` on a training job: the execution role cannot read the S3 prefix or use the KMS key (check the key policy too).
> - Job in a VPC cannot reach S3: missing S3 gateway endpoint or route.
> - Endpoint reachable from the internet path: add a VPC endpoint and an endpoint policy, restrict with `aws:SourceVpce`.
> - Prompt injection through retrieved documents: filter inputs, isolate instructions, and limit tool permissions.
