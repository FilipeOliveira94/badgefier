---
id: azure-mlops-foundry
title: GenAIOps infrastructure in Microsoft Foundry
platform: azure
summary: Foundry resources and projects, Foundry RBAC roles and managed identities, private networking, Bicep deployment, model deployment types, serverless API versus managed compute, model selection, version upgrade policies, provisioned throughput and prompt versioning.
verified: 2026-12
---
**Microsoft Foundry** (formerly Azure AI Foundry) is where generative AI apps and agents are built and run on Azure. A **Foundry resource** (`Microsoft.CognitiveServices/accounts`) is the top-level security, networking and billing boundary; **projects** (`accounts/projects`) are child resources where teams build. Hub-based projects belong to the classic experience.

## Foundry resources and projects
tags: azure.foundry-platform
> - Foundry resource = admin, security and monitoring boundary; project = workspace for a team's agents, evaluations, datasets and connections.
> - Deploy both with Bicep: `Microsoft.CognitiveServices/accounts` and `Microsoft.CognitiveServices/accounts/projects`, then `az deployment group create --template-file main.bicep`.
> - Model deployments are child resources of the Foundry resource and are shared by its projects.
> - Use one resource per environment (dev, test, prod) and parameter files per environment in CI/CD.

## Foundry roles and managed identities
tags: azure.foundry-platform
> - **Foundry User**: build and develop in projects and call agents. Give developers Foundry User on the **project** plus **Reader** on the resource.
> - **Foundry Agent Consumer**: only call agent endpoints.
> - **Foundry Project Manager**: build, publish agents, and assign Foundry User.
> - **Foundry Account Owner**: create resources and projects and manage model deployments, but not build. **Foundry Owner**: all of it.
> - The **project's managed identity** needs Foundry User on the resource; the portal assigns it automatically, SDK and CLI deployments don't.
> - Grant the Foundry identity access to data (for example **Storage Blob Data Reader**) instead of storing keys.

Don't use the Azure AI Developer role for Foundry projects: it applies to Azure Machine Learning workspaces and hubs. Quota visibility needs **Cognitive Services Usages Reader** at subscription scope.

## Private networking for Foundry
tags: azure.foundry-platform
> - Create a **private endpoint** to the Foundry resource (target sub-resource `account`) in your virtual network; the private DNS zone makes the same hostname resolve to the private IP.
> - Set **public network access** to Disabled (or Selected networks). Reach the portal and APIs through VPN, ExpressRoute or a Bastion jump box.
> - A private endpoint created by someone without rights on the resource stays **Pending** until the owner approves it.
> - Agents can use **network injection**: a delegated subnet (`Microsoft.App/environments`, /27 or larger) for agent egress; it can't be added or changed later without redeploying.
> - Trusted services (Azure AI Search, Azure Machine Learning) can reach a restricted resource with managed identity.

Removing a private endpoint doesn't reopen public access; you must change the firewall setting back to All networks.

## Deployment types
tags: azure.foundry-models
> - **Global Standard**: pay per token, processed in any region, highest default quota. **Data Zone Standard**: stays in a data zone (US, EU or APAC). **Standard**: stays in the Azure geography.
> - **Provisioned** (Global, Data Zone, Regional): reserved **PTUs**, billed hourly, predictable latency.
> - **Global Batch** and **Data Zone Batch**: asynchronous jobs at **50% less** than Global Standard, 24-hour target, separate quota.
> - **Developer**: only for evaluating **fine-tuned** models; no SLA, deleted after 24 hours.

| Requirement | Deployment type |
|---|---|
| Lowest friction, variable traffic | Global Standard |
| EU data must stay in the EU | Data Zone Standard or Data Zone Provisioned |
| Steady high volume, latency-sensitive | Provisioned |
| Nightly summarisation of millions of documents | Global Batch |

## Serverless API and managed compute
tags: azure.foundry-models
> - **Serverless API** (preferred): Microsoft-hosted, billed per token or by PTU; covers Foundry Models sold by Azure (all Azure OpenAI models) and selected partner models. Content filtering is built in.
> - **Managed compute**: dedicated GPUs that Foundry manages, billed **per hour** per accelerator; for open-source, Hugging Face and custom models. No built-in content filtering.
> - Managed compute quota is per accelerator SKU and region, separate from VM quota.

## Choosing a model
tags: azure.foundry-models
> - **Model leaderboards** compare catalog models on **quality** (quality index), **safety** (attack success rate, lower is better), **performance** (latency, throughput, time to first token) and **cost**.
> - **Scenario leaderboards** rank models for tasks such as reasoning, coding, math or groundedness.
> - Leaderboards use public datasets: confirm the shortlist with **evaluations on your own data**.
> - Prefer the smallest model that meets the quality bar; latency and cost often matter more than a small quality gain.

## Model versions and upgrade policies
tags: azure.foundry-models
> - Standard deployments have a **version upgrade policy**: **opt out** of automatic upgrades (pin), **upgrade once a new default version is available**, or **upgrade when the current version expires**.
> - Opted-out deployments **stop working at retirement**; plan the upgrade before the retirement date.
> - Test a new version in a **separate deployment**, evaluate it, then switch traffic or update the production deployment.
> - Retirements are announced by email, Azure Service Health and the retirement tables.

## Provisioned throughput
tags: azure.foundry-models
> - A **PTU** is model-independent capacity; quota is per subscription, region and deployment type. Billing is **hourly** from creation to deletion, whatever the token usage.
> - **Azure Reservations** (monthly or yearly) discount the hourly rate but **don't guarantee capacity**: create the deployment first, then buy the reservation.
> - When utilization reaches 100% the deployment returns **HTTP 429**. Watch the **ProvisionedUtilization** metric.
> - **Spillover** sends overflow to a standard deployment in the same resource (deployment setting or `x-ms-spillover-deployment` header).
> - Provisioned suits predictable, latency-sensitive production; standard suits development and spiky or low volume.

## Prompt design and versioning
tags: azure.foundry-prompts
> - Write a clear **system message** (role, task, rules, output format), add **few-shot examples**, ground the model with retrieved context and ask for structured output when code consumes it.
> - Keep prompts as **files in Git** (templates, system messages, agent instructions) and change them through pull requests, like code.
> - Create **variants** of a prompt and score every variant on the **same test dataset with the same evaluators**; promote the winner.
> - **Prompt flow is retiring** (unavailable from April 20, 2027) and isn't recommended for new work; migrate flows to the code-first **Microsoft Agent Framework**.

Tie each prompt version to an evaluation run so a regression can be traced to the commit that changed the prompt. Load the active variant from configuration rather than copying code per variant.
