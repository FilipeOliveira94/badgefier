---
id: aws-ml-monitoring
title: Monitoring ML models, foundation models and agents on AWS
platform: aws
summary: Data capture and drift detection, the Model Monitor availability change and its replacements, A/B testing with production variants, CloudWatch metrics for endpoints and Bedrock, and generative AI and agent observability.
verified: 2026-12
---
Watch three layers: the infrastructure (latency, errors, utilization), the data (drift against a baseline) and the outcomes (model quality once labels arrive).

## Drift types
tags: aws.ml-monitor
> - **Data drift**: input feature distributions move away from the training baseline (for example PSI or KS tests).
> - **Concept drift**: the relationship between inputs and the label changes, so quality drops even with similar inputs.
> - **Model quality drift**: accuracy, F1 or RMSE fall once ground truth labels arrive.
> - **Bias drift** and **feature attribution drift**: fairness metrics or feature importance change over time.

Ground truth often arrives late (days for loan defaults). Join it to captured predictions by an **inference ID** and compute quality on the delayed window.

## Data capture and Model Monitor
tags: aws.ml-monitor
> - **Data capture** stores endpoint requests and responses (or batch transform inputs and outputs) in S3 asynchronously.
> - **SageMaker Model Monitor** compares captured data with a **baseline** (`statistics.json`, `constraints.json`) on a schedule: data quality, model quality, bias drift, feature attribution drift.
> - Model Monitor is **no longer open to new customers** (2026); existing users can keep it.
> - Recommended replacement: open-source SageMaker AI monitoring solutions (**Evidently AI** plus **MLflow Apps**), Athena, EventBridge and Lambda, alerts through SNS, dashboards in **QuickSight**, and CloudWatch metrics with anomaly detection.

Model Monitor did not support multi-model endpoints and needed baseline column names that are Spark-compatible (lowercase, underscores).

## Monitoring workflows for errors
tags: aws.ml-monitor
> - Pipeline step failures and job state changes emit **EventBridge** events; route them to SNS or a ticketing system.
> - Glue Data Quality results flag bad batches before inference.
> - CloudWatch Logs Insights queries find error patterns in container logs.
> - Alarm on empty or unusually small batch outputs, not only on failures.

## A/B testing with production variants
tags: aws.ml-monitor
> - One endpoint can host several **production variants** with **traffic weights** (for example 90 and 10).
> - Callers can force a variant with the **`TargetVariant`** header for targeted tests.
> - CloudWatch metrics are reported per variant, so latency and errors can be compared.
> - Business metrics (conversion, approvals) need the variant name logged with each prediction.

A/B tests return the challenger's answers to real users; shadow tests do not. Use shadow first when a wrong answer is costly.

## CloudWatch metrics for endpoints
tags: aws.ml-monitor
> - Invocation metrics: `Invocations`, `ModelLatency`, `OverheadLatency`, `Invocation4XXErrors`, `Invocation5XXErrors`.
> - Instance metrics: CPU, memory, GPU utilization and GPU memory, disk.
> - `OverheadLatency` on serverless endpoints reveals cold starts.
> - Dashboards combine these with business KPIs; anomaly detection alarms catch unusual patterns without fixed thresholds.

## Monitoring foundation models in Bedrock
tags: aws.ml-monitor
> - Runtime metrics in CloudWatch (`AWS/Bedrock`): `Invocations`, `InvocationLatency`, `TimeToFirstToken`, `InvocationThrottles`, client and server errors, `InputTokenCount`, `OutputTokenCount`, cache read and write tokens.
> - **Model invocation logging** sends full requests and responses to CloudWatch Logs or S3 (off by default).
> - **CloudWatch generative AI observability** dashboards show latency percentiles, token usage, errors, throttles and end-to-end traces for models, knowledge bases, guardrails and agents.
> - Run **Bedrock evaluations** periodically on sampled production prompts to track quality.

Rising `InvocationThrottles` means quota limits: use cross-Region inference, a different service tier, Provisioned Throughput or client retries with backoff.

## Monitoring agents
tags: aws.ml-monitor, aws.ml-agents
> - **AgentCore Observability** emits OpenTelemetry-compatible traces and spans for each session: model calls, tool calls, memory and gateway.
> - Watch for **tool failures**, timeouts, loops (too many steps), **truncated streaming** responses and coordination failures between agents.
> - Track tokens and latency per session to spot runaway agents.
> - Alarm on error rates and step counts; evaluate sessions automatically with AgentCore Evaluations.

## Monitoring RAG quality
tags: aws.ml-monitor, aws.ml-kb
> - Log retrieved chunk IDs with each answer to trace bad answers to bad retrieval.
> - Measure **retrieval relevance** and **faithfulness** (is the answer grounded in the chunks) with RAG evaluations.
> - Contextual grounding checks in Guardrails block answers not supported by the sources.
> - A sudden drop in relevance often follows a failed or partial knowledge base sync.
