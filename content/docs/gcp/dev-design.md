---
id: gcp-dev-design
title: Designing cloud-native apps and APIs on Google Cloud
platform: gcp
summary: Choosing Cloud Run, GKE or Compute Engine for code, regional design and failover, session affinity, caching with Memorystore, concurrency and cost; REST and gRPC APIs, API Gateway and Apigee rate limiting.
verified: 2026-12
---
Developer design questions ask which platform runs your code with the least work, how the app stays fast and available across zones and regions, and how its APIs are exposed, secured and limited.

## Choosing where code runs
tags: gcp.dev-design
> - **Cloud Run**: stateless containers or source code, scales to zero, pay per use; default choice for HTTP services, event handlers and jobs.
> - **GKE** (Autopilot first): when you need Kubernetes APIs, sidecars, operators, StatefulSets or fine control of networking and scheduling.
> - **Compute Engine**: when you need a full VM, a custom OS, licensed software or long-lived stateful processes.
> - Design services to be **stateless**; keep state in a database, cache or bucket so any instance can serve any request.

| Need | Usually |
|---|---|
| HTTP API with spiky traffic, no ops | Cloud Run service |
| Batch task that runs to completion | Cloud Run job |
| Many microservices that need Kubernetes features | GKE Autopilot |
| Custom kernel, GPU drivers or OS agents | Compute Engine or GKE Standard |

Containers make the same image run on Cloud Run and GKE. Refactoring a monolith usually starts by splitting out stateless pieces that can scale on their own.

## Regions, zones and failover
tags: gcp.dev-design, gcp.reliability
> - A **zone** is one failure domain; a **region** is a group of zones. Put users and their data in the same region to cut latency.
> - **Zonal** resources fail with their zone; **regional** resources (Cloud Run services, regional GKE clusters, Cloud SQL HA, regional buckets) survive a zone outage.
> - **Cloud SQL HA** keeps a standby in a second zone with synchronous replication and fails over automatically; cross-region **read replicas** are asynchronous.
> - For a region outage, deploy to two or more regions behind a **global external Application Load Balancer** with serverless NEGs or instance groups.

Replication choices decide recovery: synchronous replication (Cloud SQL HA, Spanner, regional Cloud Storage) loses no committed data in a zone failure; asynchronous replicas can lag.

## Load balancing, session affinity and caching
tags: gcp.dev-design
> - Use a **load balancer** when traffic must spread across instances, zones or regions, terminate TLS or reach several backends under one IP.
> - Cloud Run **session affinity** (`--session-affinity`) sends a client's requests to the same instance with a cookie, **best effort only**: never store must-keep state in instance memory.
> - **Memorystore** (Redis or Valkey) is a managed in-memory cache for sessions, hot reads and rate counters; reach it over the VPC (Direct VPC egress from Cloud Run).
> - Cache-aside: read the cache, on a miss read the database and write the value back with a TTL.

Cloud Run's affinity cookie lives for 30 days but breaks when an instance stops or is at its concurrency or CPU limit. Don't enable load balancer affinity on a serverless NEG; use Cloud Run's own setting.

## Resource requirements and cost
tags: gcp.dev-design, gcp.cost
> - Cloud Run: set **CPU and memory** per instance, **concurrency** (requests per instance, default 80), **min instances** (fewer cold starts, idle cost) and **max instances** (protects downstream systems and budget).
> - **Request-based billing** charges only while requests run; **instance-based billing** suits background work and connection pools.
> - GKE: set **resource requests** that match real use; Autopilot bills by requests.
> - Higher concurrency per instance usually means fewer instances and lower cost, if the code is thread-safe.

## REST and gRPC APIs
tags: gcp.dev-api
> - **REST** (JSON over HTTP) is simple for browsers and partners; **gRPC** (protocol buffers over HTTP/2) is compact and fast for service-to-service calls and supports **streaming**.
> - On Cloud Run, configure **HTTP/2 end to end** for gRPC streaming; the server listens on the `PORT` variable and clients connect on 443.
> - Version APIs with the **major version in the path** (`/v1/`, `/v2/`) and keep old versions until clients move.

## API Gateway and Apigee
tags: gcp.dev-api
> - **API Gateway**: managed gateway for serverless backends (Cloud Run, Cloud Run functions, App Engine); define the API in an **OpenAPI** spec (2.0, 3.0.x or 3.1.x), create an **API config**, deploy it to a **gateway**; API keys and Google ID tokens for auth.
> - **Apigee**: full API management: **API proxies** with policies, **API products** and developer apps with keys, OAuth, analytics, developer portals and monetization.
> - Apigee **SpikeArrest** smooths short bursts across all callers (per second or minute) to protect backends; **Quota** counts calls per app or developer over hours, days or months. Both return **HTTP 429** when exceeded.
> - Put SpikeArrest at the start of the request PreFlow, before Quota.

Choose API Gateway for a light front door to serverless code; choose Apigee when you need products, plans, partner onboarding and per-consumer quotas.
