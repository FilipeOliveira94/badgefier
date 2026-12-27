---
id: aws-ml-cost
title: Cost and performance optimization for ML and AI on AWS
platform: aws
summary: Choosing instance families, Inference Recommender, Spot training and SageMaker AI Savings Plans, Bedrock pricing levers (batch, tiers, caching, distillation), cost tracking and token costs.
verified: 2026-12
---
Measure first, then right-size, then commit. For generative AI the biggest lever is usually tokens: model choice, prompt length and caching.

## Choosing instance families
tags: aws.ml-cost
> - **CPU** instances (ml.c, ml.m) suit classical models such as XGBoost and small neural networks.
> - **GPU** instances (ml.g for inference and light training, ml.p for large training) suit deep learning and LLMs.
> - **AWS Inferentia** (ml.inf2) lowers inference cost per prediction; **AWS Trainium** (ml.trn1) lowers training cost; both use the Neuron SDK.
> - Memory-optimized instances (ml.r) for large in-memory feature sets.

**SageMaker Inference Recommender** load-tests a model on candidate instance types and reports cost per inference, latency and throughput; use it before choosing an endpoint configuration. AWS Compute Optimizer and Trusted Advisor flag over-provisioned resources.

## Purchasing options
tags: aws.ml-cost
> - **Managed Spot Training**: up to 90% off training; needs checkpointing for long jobs.
> - **SageMaker AI Savings Plans**: up to 64% off in exchange for a $ per hour commitment; apply across instance families, sizes, Regions and components (notebooks, training, inference).
> - On-Demand for short or unpredictable work.
> - Serverless and asynchronous endpoints that scale to zero avoid paying for idle capacity.

## Bedrock pricing levers
tags: aws.ml-cost
> - **Batch inference**: about **50% lower** price than on-demand for supported models; results land in S3.
> - **Service tiers**: **Flex** is discounted for latency-tolerant work, **Priority** costs more for fastest responses, **Reserved** is a fixed tokens-per-minute commitment.
> - **Prompt caching**: reuse a long static prefix (system prompt, document); cache reads are billed at a lower rate and lower latency.
> - **Model distillation** or a smaller model for simple tasks; route only hard requests to the large model.

Provisioned Throughput is billed per hour per model unit whether used or not; it pays off only with steady high usage or when required for a custom model.

## Tracking and controlling cost
tags: aws.ml-cost
> - **AWS Budgets** alerts (and budget actions) when actual or forecast spend passes a threshold.
> - **Cost Explorer** analyzes spend by service, tag, account and usage type.
> - **Cost allocation tags** must be activated in Billing before they appear. A management account can request a **backfill** for up to 12 past months, but only usage that already had the tag gets it.
> - Bedrock **application inference profiles** carry tags so model usage is attributed per team or application.

Tag SageMaker AI jobs, endpoints and domains by project. Delete idle endpoints and stop notebook spaces; endpoints bill per instance hour even with no traffic.

## GenAI cost patterns
tags: aws.ml-cost, aws.ml-monitor
> - Track **input and output tokens** per request and per user; output tokens usually cost more.
> - Shorten prompts, trim retrieved context to the most relevant chunks, and set `max_tokens`.
> - Embedding cost grows with corpus size and re-embedding; embed incrementally.
> - Vector storage cost grows with dimensions and vector count: smaller dimensions or **S3 Vectors** for rarely queried data.

Agents multiply cost: every reasoning step is a model call. Cap steps per session and monitor tokens per session.

## Performance troubleshooting tools
tags: aws.ml-cost, aws.ml-monitor
> - **CloudWatch** metrics, logs and dashboards for endpoints, jobs and Bedrock.
> - **AWS X-Ray** and OpenTelemetry traces show where time is spent across services.
> - **AgentCore Observability** traces agent steps, tool calls and model calls.
> - Separate model latency from overhead latency before resizing instances.
