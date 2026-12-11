---
id: azure-mlops-genai-quality
title: Evaluating and observing generative AI apps in Microsoft Foundry
platform: azure
summary: Test datasets and data mapping, quality, RAG, safety and agent evaluators, automated evaluation in CI/CD, red teaming, monitoring metrics and diagnostic logs, tracing with OpenTelemetry, continuous evaluation and cost tracking.
verified: 2026-12
---
Generative AI quality is measured with **evaluators** over a test dataset before release and on sampled production traffic after release. Observability adds **metrics**, **logs**, **traces** and **cost** so you can explain a slow, expensive or wrong answer.

## Test datasets and data mapping
tags: azure.genai-eval
> - Test data is usually **JSONL**: one row per test case with fields such as `query`, `context`, `response` and `ground_truth`.
> - **Data mapping** binds each evaluator input to a dataset field or to generated output, for example `"query": "{{item.query}}"`.
> - Evaluate an existing query-response dataset, or send queries to a **target** (model or agent) and score what it generates.
> - Include normal, edge and adversarial cases; keep the dataset versioned with the app so runs are comparable.

## Quality and RAG evaluators
tags: azure.genai-eval
> - **Coherence** and **fluency**: general quality of the text.
> - **Groundedness**: does the response stay within the supplied `context` (precision). **Relevance**: does the response answer the `query`.
> - **Retrieval**: are the retrieved chunks relevant to the query (no ground truth needed). **Response completeness**: does the response cover the `ground_truth` (recall).
> - **Similarity**, **F1**, **BLEU**, **ROUGE**, **METEOR** compare the response to a ground-truth answer.
> - AI-assisted evaluators need a **judge model deployment** (`deployment_name`); 1–5 scores **pass at 3 or higher** by default.

Groundedness Pro (preview) uses Azure AI Content Safety, returns pass or fail and needs no model deployment. Agent evaluators include **intent resolution**, **task adherence**, **task completion** and **tool call accuracy**.

## Risk and safety evaluations
tags: azure.genai-eval
> - Content harms: **hate and unfairness**, **sexual**, **violence**, **self-harm**; severity **0–7** (very low, low, medium, high), default threshold **3**.
> - Other risks: **protected material**, **indirect attack** (XPIA, injected instructions in retrieved content), **code vulnerability**, ungrounded attributes; these return pass or fail.
> - Safety evaluators run on Microsoft-hosted models: no `deployment_name`, but a **Foundry project** is required.
> - The **AI red teaming agent** (built on PyRIT) simulates attacks before deployment; pair it with human review.

Results are summarised as a **defect rate**: the share of rows that fail.

## Automated evaluation workflows
tags: azure.genai-eval
> - Run **cloud evaluations** from the SDK (`azure-ai-projects`): define evaluators and data mapping, start a run, read results in the project.
> - In GitHub, the `microsoft/ai-agent-evals` action scores agents on a dataset and compares each against a **baseline agent** with **statistical significance**.
> - Sign the workflow in with **OIDC** (`azure/login`, `id-token: write`); Azure DevOps has an equivalent extension.
> - Fail the pipeline when a quality or safety score drops below the gate you set.

Evaluation stages: compare base models, evaluate before production on your data, then monitor in production with continuous evaluation and scheduled evaluations.

## Monitoring metrics and logs
tags: azure.genai-observability
> - Azure Monitor metrics for deployments: **InputTokens**, **OutputTokens**, **TotalTokens**, **ModelRequests**, **ModelAvailabilityRate**, **TimeToResponse**, **NormalizedTimeBetweenTokens**, **ProvisionedUtilization**.
> - Split by **ModelDeploymentName**, model name or version; `StatusCode` is available on request and latency metrics.
> - **Diagnostic settings** send `RequestResponse`, `Trace` and `Audit` logs (and AllMetrics) to a **Log Analytics** workspace; data can take up to 15 minutes to appear.
> - Create **metric alerts** (for example utilization at 100% or availability dropping).

Viewing metrics needs **Monitoring Reader**; creating diagnostic settings needs **Monitoring Contributor**.

## Tracing and debugging
tags: azure.genai-observability
> - Foundry tracing uses **OpenTelemetry** GenAI conventions and stores traces in the **Application Insights** resource connected to the project.
> - Spans show the call tree: `invoke_agent`, `execute_tool` (with tool arguments and results), model calls, timing and token counts.
> - Viewing traces needs access to that Application Insights resource (Log Analytics reader).
> - Traces can contain user input and model output: **redact personal data**, never put secrets in prompts or span attributes, and restrict who can read sensitive content.

If no traces appear, check the Application Insights connection, your permissions and that the code is instrumented.

## Continuous evaluation in production
tags: azure.genai-observability
> - **Continuous evaluation** samples production runs (a sampling percentage and a maximum request rate) and scores them with chosen evaluators.
> - Requires Application Insights connected to the project; results land in Application Insights and the monitoring dashboard, linked to traces.
> - **Scheduled evaluations** rerun a fixed test dataset to spot drift after model or prompt changes.
> - Alerts fire when quality falls below a threshold or harmful content appears.

## Tracking and controlling cost
tags: azure.genai-observability
> - **Azure Cost Management** cost analysis filters by resource, meter and **tags**; model charges are tagged with project, deployment and agent.
> - **Budgets** alert but **don't block** requests. Foundry **cost controls** (preview) can alert or block; **AI gateway token limits** cap tokens per project on a deployment.
> - Token usage shows within minutes; cost appears **8–24 hours** later.
> - Lower cost per request with a smaller model, **prompt caching**, **batch** deployments, the **model router** or provisioned throughput for steady load.

Cost visibility comes from Azure roles such as **Cost Management Reader**; no Foundry role grants it.
