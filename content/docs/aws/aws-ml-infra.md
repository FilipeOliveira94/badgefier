---
id: aws-ml-infra
title: Provisioning ML and AI infrastructure on AWS
platform: aws
summary: Endpoint auto scaling and scale to zero, containers for training and inference, endpoints in VPCs, programmatic deployment, infrastructure as code and Bedrock knowledge base setup.
verified: 2026-12
---
Provision from code, size from measurements, and scale on a metric that tracks real load.

## Auto scaling endpoints
tags: aws.ml-infra
> - SageMaker AI endpoints scale with **Application Auto Scaling**; **target tracking** is recommended.
> - Common target metric: **`SageMakerVariantInvocationsPerInstance`** (invocations per instance per minute); for inference components, invocations per copy.
> - Concurrency-based or custom metrics (GPU utilization, queue backlog for async endpoints) suit long or uneven requests.
> - **Scheduled scaling** for known peaks; cooldowns (default 300 seconds) prevent flapping.

Find the target value with a load test (Inference Recommender or your own) at the latency you need. Asynchronous endpoints scale on the backlog per instance and can go to zero.

## Scaling to zero and GPU workloads
tags: aws.ml-infra
> - Real-time endpoints can scale to **zero instances only when they host inference components**, with `MinInstanceCount` 0.
> - Scaling out from zero needs a **step scaling** policy triggered by a CloudWatch alarm on **`NoCapacityInvocationFailures`**.
> - The first requests after zero fail or wait several minutes while instances start.
> - For GPU models, scale on concurrency or GPU memory rather than CPU, and keep model load time short (smaller artifacts, pre-downloaded weights).

## Containers for ML workloads
tags: aws.ml-infra
> - Use AWS **Deep Learning Containers** or SageMaker AI framework images when possible.
> - Build custom images only for special dependencies; store them in **Amazon ECR** and scan them with **Amazon Inspector**.
> - Inference containers answer `/invocations` and `/ping` on port 8080.
> - Large model inference containers (vLLM, TensorRT-LLM based) serve LLMs with batching and tensor parallelism.

Pin package versions and tag images immutably so a pipeline can redeploy the exact image.

## Endpoints in a VPC
tags: aws.ml-infra, aws.ml-security
> - Set **VpcConfig** (private subnets and security groups) on the model so the container runs inside your VPC.
> - Use an **S3 gateway endpoint** and interface endpoints so traffic does not need a NAT gateway or the internet.
> - Clients call the endpoint privately through the **`sagemaker.runtime` interface endpoint** (PrivateLink).
> - Use at least two subnets in different Availability Zones for resilience.

## Deploying programmatically
tags: aws.ml-infra
> - Low-level flow: **CreateModel** → **CreateEndpointConfig** (variants, instance type, count) → **CreateEndpoint**.
> - Update a live endpoint with **UpdateEndpoint** pointing to a new endpoint configuration; deployment guardrails control the traffic shift.
> - The SageMaker Python SDK, Boto3 and AWS CLI all call the same APIs.
> - Infrastructure as code: **AWS CDK** or **CloudFormation** stacks for endpoints, roles, buckets and pipelines; pass values between stacks with outputs and exports.

Orchestrate provisioning steps with Step Functions or SageMaker Pipelines, and send events through EventBridge so that one stack's completion starts the next step.

## On-demand versus provisioned capacity
tags: aws.ml-infra, aws.ml-cost
> - On-demand (pay per request or token) fits spiky or unknown traffic.
> - Provisioned capacity (instances, Bedrock Provisioned Throughput, Reserved tier) fits steady, high volume with latency guarantees.
> - Combine them: a provisioned baseline plus on-demand overflow.
> - Re-check utilization regularly; idle provisioned capacity is pure cost.

## Bedrock knowledge bases
tags: aws.ml-infra, aws.ml-kb
> - Create a knowledge base with an **embedding model**, a **vector store** and one or more **data sources** (S3, web crawler, Confluence, SharePoint, Salesforce, custom).
> - Configure **parsing** and **chunking** per data source; they cannot be changed later without a new data source.
> - Run an **ingestion job** (sync) after source documents change; only changed documents are processed.
> - The knowledge base service role needs read access to the source and write access to the vector store.

Schedule syncs with EventBridge or trigger them from S3 events through Lambda (`StartIngestionJob`) so answers stay current.

## Agent state and infrastructure
tags: aws.ml-infra, aws.ml-agents
> - Keep conversation and task state outside the compute: **AgentCore Memory**, DynamoDB or ElastiCache.
> - Use a **session ID** per conversation and an actor or user ID to isolate memories.
> - Deploy agent code to **AgentCore Runtime** (or containers on ECS, EKS or Lambda) from CI/CD.
> - Expose tools once through **AgentCore Gateway** so several agents reuse them.
