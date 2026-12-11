---
id: aws-ml-mlops
title: MLOps and CI/CD for ML and AI on AWS
platform: aws
summary: SageMaker Pipelines, Model Registry approvals, project templates with CodePipeline, deployment guardrails and rollback, retraining triggers, and versioning prompts, agents and fine-tuned models.
verified: 2026-12
---
Automate the path from data to endpoint, keep a human approval where risk is high, and make every deployment reversible.

## SageMaker Pipelines
tags: aws.ml-mlops
> - A pipeline is a DAG of steps: **Processing**, **Training**, **Tuning**, **Model** (create or register), **Transform**, **Condition**, **Fail**, **Lambda**, **Callback**, EMR, Notebook job and more.
> - A **Condition** step compares a metric from an evaluation report with a threshold and branches (register or fail).
> - **Callback** waits for an external system through SQS; **Lambda** runs light custom logic.
> - Pipelines can be started by **EventBridge** rules (schedule, new data in S3) or from CI/CD.

Pass data between steps through step properties and S3 outputs. Parameters make the same pipeline reusable for different datasets or instance types. Caching skips steps whose inputs have not changed.

## Model Registry and versions
tags: aws.ml-mlops
> - A **model package group** holds versions of one model; each version records the image, artifact, metrics and lineage.
> - Approval status: **PendingManualApproval**, **Approved**, **Rejected**.
> - Changing a version to Approved can start CI/CD deployment (for example through an EventBridge rule).
> - MLflow model registry entries can be registered automatically in SageMaker Model Registry.

Keep audit evidence with each version: training data location, code commit, evaluation report, approver.

## CI/CD with AWS developer tools
tags: aws.ml-mlops
> - **CodePipeline** orchestrates stages; **CodeBuild** runs builds and tests; **CodeDeploy** handles application deployments.
> - **CodeConnections** links pipelines to GitHub, GitLab or Bitbucket repositories.
> - SageMaker AI **project templates** create a model-build pipeline and a model-deploy pipeline with staging, a **manual approval**, then production.
> - Store infrastructure as CloudFormation or CDK in the same repository.

Typical failures: the pipeline role lacks permission to assume a role or use a connection, the build image lacks a dependency, or a test stage times out.

## Deployment strategies and rollback
tags: aws.ml-mlops
> - **Blue/green, all at once**: shift all traffic to the new fleet, keep the old fleet during a baking period.
> - **Canary**: send a small share first, then the rest if alarms stay quiet.
> - **Linear**: shift traffic in equal steps.
> - **Rolling**: replace capacity in batches without a full second fleet; useful for large GPU fleets.

Attach CloudWatch alarms (latency, 5xx errors, model metrics) to the deployment configuration: if one fires during the shift or baking period, SageMaker AI **rolls back automatically** to the old fleet.

## Automated testing in pipelines
tags: aws.ml-mlops
> - Unit tests for feature code; data validation tests before training.
> - Model tests: evaluation metrics above a threshold and no regression against the current production model.
> - Endpoint smoke tests in staging (latency, payload format) before production approval.
> - For GenAI: a fixed **prompt test set** scored automatically (and by an LLM judge) on every prompt, model or retrieval change.

## Retraining
tags: aws.ml-mlops
> - Triggers: a schedule, new labeled data, or a **drift or quality alarm**.
> - EventBridge starts the pipeline; the new model must beat the current one before registration.
> - Keep retraining data windows and features versioned for repeatability.
> - Shadow-test or canary the retrained model before full traffic.

## Prompts, agents and fine-tuned model versions
tags: aws.ml-mlops, aws.ml-agents
> - **Bedrock Prompt Management** stores prompts with variables and immutable **versions**; test them in the console against models.
> - Reference a prompt version (not the draft) from applications so a change is a deliberate deployment.
> - Version agent code and configuration and deploy to AgentCore Runtime from CI/CD, with test conversations as a gate.
> - Record each fine-tuned model with its base model, dataset version and evaluation results; switch traffic by updating configuration.

## Refreshing RAG data
tags: aws.ml-mlops, aws.ml-kb
> - Orchestrate document refresh: land files in S3 → run the knowledge base **ingestion job** → run retrieval tests.
> - Use EventBridge schedules or S3 events with Step Functions or Lambda.
> - Changing the embedding model or chunking means a new index and a full re-ingest; run it side by side, then switch.
> - Monitor ingestion failures (documents skipped for size or format).
