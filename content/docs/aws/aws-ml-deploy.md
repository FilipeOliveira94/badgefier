---
id: aws-ml-deploy
title: Deploying ML models, foundation models and agents on AWS
platform: aws
summary: SageMaker AI inference options and advanced endpoints, Bedrock inference choices for foundation models, importing outside models, agents on AgentCore and RAG retrieval settings.
verified: 2026-12
---
Pick the inference option from the traffic pattern, payload size and latency target, then pick the cheapest hosting that meets them.

## SageMaker AI inference options
tags: aws.ml-deploy
> - **Real-time endpoint**: persistent instances, low latency, steady traffic; payloads up to 25 MB, 60 seconds per request.
> - **Serverless Inference**: scales to zero, pay per use, tolerates cold starts; up to 6 GB memory, **no GPUs**, no VPC configuration.
> - **Asynchronous Inference**: requests queued, payloads up to **1 GB**, up to **1 hour** processing, results in S3 with optional SNS notice, can scale to zero.
> - **Batch transform**: whole datasets offline, no persistent endpoint.

| Situation | Option |
| --- | --- |
| Chat or fraud check in the request path | Real-time endpoint |
| Internal tool used a few times an hour | Serverless Inference (provisioned concurrency to avoid cold starts) |
| Large videos or documents, minutes per request | Asynchronous Inference |
| Nightly scoring of millions of rows | Batch transform (or Bedrock batch inference for FMs) |

## Advanced endpoint options
tags: aws.ml-deploy
> - **Multi-model endpoint (MME)**: many models with the same framework share one container; models load from S3 on demand. Good for thousands of small, rarely used models.
> - **Multi-container endpoint**: different frameworks in separate containers on one endpoint, each invoked directly.
> - **Serial inference pipeline**: pre-processing, model and post-processing containers chained on the same instances.
> - **Inference components**: several models on one endpoint, each with its own CPU, GPU and memory allocation and its own scaling, including **scale to zero**.

Inference components are the usual way to pack several foundation models onto shared GPU instances. Multi-model endpoints are not supported by serverless inference or shadow tests.

## Foundation model deployment options
tags: aws.ml-deploy
> - **Bedrock on-demand**: pay per token, no infrastructure; choose a **service tier** (Standard, Priority, Flex) per request.
> - **Cross-Region inference profiles** route requests across Regions for higher throughput.
> - **Provisioned Throughput**: model units of dedicated capacity, no commitment or 1 or 6 months; required for some custom models.
> - **Bedrock batch inference** for large offline jobs from S3 at a lower price than on-demand.

SageMaker AI endpoints (JumpStart or your own container) give full control over instance type, container, scaling and networking for open-weight models. Choose Bedrock when you want serverless access to many models; choose SageMaker AI when you need a model or configuration Bedrock does not offer.

## Deploying models built outside AWS
tags: aws.ml-deploy
> - **SageMaker AI**: upload the artifact to S3 and serve it with a framework container or your own container image in ECR.
> - **Bedrock Custom Model Import**: import supported open architectures (Llama, Mistral, Qwen and others) in Hugging Face format with **safetensors** weights from S3.
> - Imported models are invoked with the normal Bedrock runtime APIs and billed on demand.
> - Custom Model Import does not support batch inference or embedding models.

## Agents on AWS
tags: aws.ml-deploy, aws.ml-agents
> - **Amazon Bedrock AgentCore** is the platform for building and running agents: **Runtime** (serverless, session isolation), **Memory** (short and long term), **Gateway** (turns APIs and Lambda functions into MCP tools), **Identity**, **Observability**, Code Interpreter, Browser and Policy.
> - Runtime supports the **MCP** and **A2A** protocols and any framework (Strands, LangGraph and others).
> - **Bedrock Agents Classic** is closed to new accounts since July 30, 2026; migrate to AgentCore.
> - Return of control and human approval steps keep a person in the loop for risky actions.

Give each agent tool a narrow scope and its own permissions, and log every tool call. Policy in AgentCore checks tool calls against Cedar rules before they run.

## RAG retrieval configuration
tags: aws.ml-deploy, aws.ml-kb
> - **Number of results**: more chunks add context but also tokens and noise.
> - **Search type**: semantic or **hybrid** (semantic plus keyword).
> - **Metadata filters** limit retrieval to the right tenant, product or date range.
> - **Reranking** reorders retrieved chunks with a reranker model; **query decomposition** splits complex questions.

`Retrieve` returns chunks for your own prompt; `RetrieveAndGenerate` also calls the model and returns an answer with citations.
