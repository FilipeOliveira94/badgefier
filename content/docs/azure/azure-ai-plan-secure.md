---
id: azure-ai-plan-secure
title: Planning, connecting and operating AI apps in Microsoft Foundry
platform: azure
summary: Choosing models and Foundry services, connecting an app to a Foundry project with keyless auth, agent environment setup, CI/CD, quotas and rate limits, and monitoring search and ingestion health.
verified: 2026-12
---
An AI app or agent on Azure is built in a **Microsoft Foundry** project. Planning means picking the right model and service for each task, then wiring the app to the project securely and keeping it inside its quota. Foundry resources, projects, roles, deployment types and private networking are covered in [GenAIOps infrastructure in Microsoft Foundry](#doc-azure-mlops-foundry); this page covers what an app developer adds on top.

## Choosing a model for each task
tags: azure.ai-plan
> - **LLMs** (large chat models) for open-ended reasoning and generation; **small language models** for cheap, fast, narrow tasks; **reasoning models** for multistep problems (they spend extra reasoning tokens).
> - **Multimodal models** accept images (and some audio) with text; **image** models (`gpt-image` series) generate pictures. The video model, Sora 2, was retired in 2026.
> - **Foundry Tools** (Azure Speech, Language, Translator, Vision, Document Intelligence, Content Understanding, Content Safety) give task-specific APIs with fixed output shapes.
> - Use the **model router** when request difficulty varies and you want one deployment to pick a model per request.

Start with the smallest model that passes your evaluations. Check the model catalog and leaderboards for quality, cost, latency and safety, then confirm on your own data. A task that a deterministic function can do should not use a model at all.

## Choosing Foundry services for grounding, search and agents
tags: azure.ai-plan
> - **Grounding on your own documents**: Azure AI Search (the engine under **Foundry IQ**) with hybrid or vector search; **file search** for a small set of uploaded files attached to an agent.
> - **Grounding on the public web**: the **web search** tool; domain-restricted search needs **Grounding with Bing Custom Search**.
> - **Agent workflows**: **Foundry Agent Service** prompt agents for configuration-only agents; **hosted agents** or **Microsoft Agent Framework** for code-first orchestration.
> - **Multimodal processing**: multimodal chat models for reasoning over images; **Content Understanding** for repeatable extraction from documents, images, audio and video.

| Need | Service |
|---|---|
| Permission-aware retrieval across many enterprise sources | Foundry IQ knowledge base |
| Exact field values from invoices at scale | Content Understanding or Document Intelligence prebuilt model |
| Spoken conversation with an agent | Voice Live |
| Translate product text with tone control | Azure Translator in Foundry Tools |

## Retrieval, memory and knowledge for agents
tags: azure.ai-plan, azure.ai-agents
> - **Short-term memory** = the current conversation (Responses API conversation or `previous_response_id`).
> - **Long-term memory** = Foundry **memory** (preview): user profile, chat summary and procedural memories kept in a **memory store** across sessions.
> - **Knowledge** = retrieval tools: file search (vector store), Foundry IQ (knowledge base), SharePoint, Fabric data agent, web search.
> - **Tools** = function calling, OpenAPI, MCP, code interpreter, A2A; a **toolbox** exposes a curated set through one MCP endpoint.

Pick retrieval by source: indexed enterprise content goes through Azure AI Search or Foundry IQ; ad hoc user uploads go through file search.

## Connecting an app to a Foundry project
tags: azure.ai-setup, azure.ai-genapps
> - Project endpoint: `https://<resource>.services.ai.azure.com/api/projects/<project>`; use it with the Foundry SDK (`azure-ai-projects` 2.x) for agents, evaluations and connections.
> - OpenAI-compatible endpoint: `https://<resource>.openai.azure.com/openai/v1/` for Responses, chat completions and embeddings.
> - **Keyless**: `DefaultAzureCredential`; with the OpenAI SDK pass `get_bearer_token_provider(credential, "https://ai.azure.com/.default")` as the key.
> - `project.get_openai_client()` returns an OpenAI client already pointed at the project.
> - Developers need **Foundry User** on the project (formerly Azure AI User).

```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
project = AIProjectClient(endpoint=PROJECT_ENDPOINT, credential=DefaultAzureCredential())
openai = project.get_openai_client()
```

Use a managed identity for apps running in Azure and keep API keys, if you must use them, in Key Vault.

## Agent environment setup
tags: azure.ai-setup
> - **Basic setup**: Microsoft-managed storage and search hold files, conversations and vector stores.
> - **Standard setup**: your own **Azure Storage** (files), **Azure AI Search** (vector stores) and **Azure Cosmos DB for NoSQL** (conversations and agent metadata), for data sovereignty and isolation.
> - Cosmos DB needs at least **3000 RU/s** in total for the agent containers.
> - The project managed identity needs data roles on these resources; capability settings can't be changed on an existing project (recreate it).
> - Private MCP servers and private networking for agents require standard setup with your own virtual network.

## CI/CD for Foundry projects
tags: azure.ai-setup
> - Deploy Foundry resources, projects and model deployments with **Bicep** (`Microsoft.CognitiveServices/accounts` and `accounts/projects`) and parameter files per environment.
> - Keep agent definitions, prompts and evaluation datasets in Git; create agent versions from the pipeline with the SDK.
> - Sign pipelines in with **OIDC** (workload identity federation), never a stored client secret.
> - Gate releases with an evaluation step such as the `microsoft/ai-agent-evals` GitHub Action.

Agent versions are snapshotted when created, so a pipeline can compare and roll back.

## Quotas, rate limits and 429 errors
tags: azure.ai-ops
> - Quota is **tokens per minute (TPM)** per subscription, region, model and deployment type; each deployment takes a share and gets a proportional **RPM**. The ratio varies by model: 6 RPM per 1,000 TPM for older chat models, only 1 for many newer ones.
> - RPM is enforced over short windows (1 or 10 seconds), so bursts can throttle below the minute total.
> - A throttled call gets **HTTP 429** with `retry-after-ms`; retry with backoff and jitter; failed calls still count.
> - Fix sustained 429s with more TPM, more deployments or regions, smaller prompts and outputs, **batch** for offline work, or **provisioned** throughput.
> - Request more quota in the portal (**Quota Request Operator** role); changes take up to 15 minutes.

Token limits count actual input and output tokens. Response headers such as `x-ratelimit-remaining-tokens` show headroom.

## Monitoring ingestion and search health
tags: azure.ai-ops, azure.ai-search-ingest
> - **Indexer status** (portal or `search.status` REST) shows up to **50** recent runs with items processed, items failed, errors and warnings.
> - A run is **Failed** when errors exceed **Max failed items**; below it, the run succeeds with document errors.
> - Azure Monitor metrics: **Search Latency**, **Throttled search queries percentage**, **Document processed count**, **Skill execution invocation count** (split by indexer).
> - Resource logs are kept only after you add a **diagnostic setting** (for example to Log Analytics).

Relevance quality is measured separately with retrieval evaluators (see [Evaluating and observing generative AI apps](#doc-azure-mlops-genai-quality)).
