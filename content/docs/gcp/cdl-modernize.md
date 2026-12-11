---
id: gcp-cdl-modernize
title: Modernizing infrastructure and applications (Cloud Digital Leader)
platform: gcp
summary: Migration strategies, compute terms, Compute Engine, containers and GKE, serverless with Cloud Run, products for hybrid and multicloud, and the business value of APIs and Apigee.
verified: 2026-12
---
Each application can take a different path to the cloud. Exam scenarios give the constraint (no time, no source code, needs to scale, must run on-premises too) and expect the matching path or product.

## Migration strategies
tags: gcp.cdl-modernize
> - **Workload**: an application or job, with its data and dependencies, that you plan to move. **Discovery and assessment** inventories workloads and their dependencies first.
> - **Retire**: switch off what is no longer needed. **Retain**: keep it where it is for now.
> - **Rehost (lift and shift)**: move as-is to VMs; fastest, fewest changes, least cloud benefit.
> - **Replatform**: move with some changes, such as containers or a managed database. The exam guide calls it **move and improve**; Google's migration pages also say **lift and optimize** (and use "move and improve" for refactor).
> - **Refactor**: change the code to use cloud-native services. **Reimagine** (rebuild or re-architect): redesign or rewrite the application for the cloud.

| Situation | Path |
|---|---|
| Data center lease ends in three months | Rehost |
| Keep the app but stop managing its database server | Replatform |
| Old reporting tool nobody uses | Retire |
| Mainframe system with strict certification, not ready to move | Retain |
| Monolith must scale per feature and release daily | Refactor or reimagine |

Google's migration guidance runs in phases: **assess, plan, deploy, optimize**.

## Compute terms
tags: gcp.cdl-modernize
> - **Virtual machine (VM)**: software emulation of a whole computer, with its own operating system.
> - **Container**: packages an app with its dependencies; shares the host OS kernel, so it is **lighter and starts faster** than a VM and runs the same everywhere.
> - **Microservices**: an app split into small independent services that can be released and scaled separately.
> - **Kubernetes**: open-source system that **orchestrates containers** (deploy, scale, heal).
> - **Serverless**: run code without managing servers; scales automatically, often **to zero**, pay per use.
> - **Spot VMs**: spare capacity at a large discount that can be **reclaimed at any time**; good for fault-tolerant batch work.
> - **Autoscaling** adds or removes instances with demand; **load balancing** spreads traffic across them.
> - **Managed service**: the provider runs operations (patching, scaling, backups) for you.

## Compute Engine
tags: gcp.cdl-modernize
> - **Compute Engine** = VMs on Google's infrastructure: IaaS with full control over OS and software.
> - Best for **rehosting** existing or specialized legacy apps, licensed software, or workloads that need a particular OS or configuration.
> - Pay per second of use; choose machine sizes, GPUs, Spot VMs and committed-use pricing.

## Modern application development
tags: gcp.cdl-modernize
> - **Microservices** let teams deploy features independently and scale only the busy parts.
> - **Managed services** shorten delivery: no servers to patch, faster releases.
> - Benefits: **cost optimization**, **scalability and resilience**, **operational efficiency** and faster time to market.

## GKE and containers
tags: gcp.cdl-modernize, gcp.containers
> - **Google Kubernetes Engine (GKE)** = managed Kubernetes for running containers at scale; Google manages the control plane, and **Autopilot** mode manages nodes too.
> - Containers make apps **portable** across environments and **consistent** from laptop to production.
> - GKE suits many containerized services, teams that want Kubernetes features, and portability across clouds.

## Serverless with Cloud Run
tags: gcp.cdl-modernize, gcp.serverless
> - **Cloud Run** runs containers serverlessly: automatic scaling (to zero when idle), pay only while handling requests, no clusters to manage.
> - **Cloud Run functions** (formerly Cloud Functions) run single-purpose code in response to **events** (a file upload, a message).
> - Serverless benefits: **no infrastructure management**, automatic scale, **pay per use**, developers focus on code.

| Need | Choice |
|---|---|
| Full control of OS, legacy software | Compute Engine |
| Many containerized microservices, Kubernetes skills | GKE |
| Containerized web app or API, spiky traffic, minimal ops | Cloud Run |
| Small piece of code triggered by an event | Cloud Run functions |

## Hybrid and multicloud products
tags: gcp.cdl-modernize
> - **GKE fleets** group Kubernetes clusters, including clusters outside Google Cloud, so they can be managed and configured together. GKE Enterprise is no longer a separate edition: since September 2025 its features are part of GKE, which is a single offering (the exam guide still says Anthos).
> - **BigQuery Omni** runs BigQuery analytics on data stored in **other clouds** without moving it.
> - **AlloyDB Omni** is the downloadable edition of AlloyDB that runs **anywhere**: on-premises, other clouds, laptops.
> - **Looker** connects to many databases and clouds; **Cloud SQL** offers standard engines that also run elsewhere.

Organizations choose hybrid or multicloud for regulation and data residency, to keep latency-sensitive systems on-premises, to use the best service from each provider, or to reduce dependence on one vendor.

## APIs and Apigee
tags: gcp.cdl-api
> - An **API (application programming interface)** is a defined way for software to request data or actions from other software, without knowing its internals.
> - APIs let legacy systems be reused by new apps and let partners build on your services: new **channels and revenue**.
> - Organizations can **monetize** public APIs: charge per call or by subscription plan.
> - **Apigee API Management**: design, secure (keys, OAuth, quotas), publish (developer portal), analyze and monetize APIs from one platform.

A retailer can expose its inventory as an API so delivery partners integrate without custom projects; Apigee tracks usage and bills partners by plan.
