---
id: gcp-ace-containers
title: GKE, Cloud Run and event-driven serverless
platform: gcp
summary: GKE Autopilot and Standard, regional clusters and private nodes, kubectl access, node pools and autoscaling, Kubernetes resources, Artifact Registry, Workload Identity Federation for GKE; Cloud Run revisions, traffic splitting and autoscaling; Cloud Run functions and Eventarc; Agent Runtime and developer environments.
verified: 2026-12
---
Container questions test the **mode of operation** (who manages nodes), **how scaling works at each layer** and **how to roll out new versions safely**.

## GKE cluster types
tags: gcp.containers
> - **Autopilot**: Google manages nodes, scaling and security hardening; you pay for **Pod resource requests**; always in a release channel. Default choice for most workloads.
> - **Standard**: you manage **node pools** (machine types, autoscaling, upgrades) and pay per node.
> - **Regional** cluster: control plane and nodes replicated across zones (higher availability; node count is **per zone**). **Zonal**: one control plane in one zone.
> - **Private nodes**: nodes get only internal IPs; they reach the internet through **Cloud NAT**. Control plane access through the **DNS-based endpoint** or IP endpoints with **authorized networks**.

Create: `gcloud container clusters create-auto my-cluster --location=us-central1` (Autopilot) or `gcloud container clusters create ... --num-nodes=1 --location=us-central1` (Standard, regional).

## kubectl access and Kubernetes resources
tags: gcp.containers
> - Install kubectl with `gcloud components install kubectl` (or a package manager); it needs **gke-gcloud-auth-plugin**.
> - Get credentials: `gcloud container clusters get-credentials CLUSTER --location=LOCATION`.
> - **Deployment** (stateless replicas, rolling updates), **StatefulSet** (stable names and per-Pod persistent volumes), **DaemonSet** (one Pod per node), **Job/CronJob**.
> - **Service** types: ClusterIP (internal), NodePort, **LoadBalancer** (creates a passthrough Network Load Balancer); **Ingress/Gateway** creates an Application Load Balancer.

Inventory: `kubectl get nodes`, `kubectl get pods -A`, `kubectl get services`, `kubectl describe pod`.

## Node pools and cluster autoscaling
tags: gcp.containers
> - A **node pool** is a group of nodes with the same configuration; add pools for different machine types, GPUs or Spot VMs (`gcloud container node-pools create`).
> - **Cluster autoscaler** (Standard) adds or removes nodes based on **Pending Pods and resource requests**, within per-zone or total min/max limits.
> - **Node auto-provisioning** creates new node pools to fit workloads. Autopilot does all of this automatically.
> - Resize or delete a pool with `node-pools update` / `node-pools delete`; nodes are drained first.

## Pod autoscaling and Autopilot requests
tags: gcp.containers
> - **HorizontalPodAutoscaler**: changes the **number of Pods** based on CPU, memory, custom or external metrics.
> - **VerticalPodAutoscaler**: recommends or sets **CPU and memory requests** per Pod (modes Off, Initial, Auto, Recreate, InPlaceOrRecreate). Don't combine with HPA on the same CPU or memory metric.
> - Autopilot bills and schedules by **requests**; if you omit them, Autopilot applies defaults. Set requests that match real use to control cost.

## Artifact Registry and workload identity on GKE
tags: gcp.containers, gcp.service-accounts
> - Nodes pull images with the **node service account**; it needs **Artifact Registry Reader** (`roles/artifactregistry.reader`) on the repository, also across projects.
> - **Workload Identity Federation for GKE** gives each Kubernetes ServiceAccount its own IAM identity (pool `PROJECT_ID.svc.id.goog`), so Pods call Google APIs **without keys** and without using the node's service account.
> - Grant roles to the `principal://.../subject/ns/NAMESPACE/sa/KSA` identifier, or link the KSA to an IAM service account for impersonation.

## Cloud Run services and revisions
tags: gcp.serverless
> - Each deploy creates an immutable **revision**; `gcloud run deploy SERVICE --image=IMAGE` (or `--source .`).
> - Deploy without traffic: `--no-traffic`; add `--tag green` to get a test URL for that revision.
> - Split traffic: `gcloud run services update-traffic SERVICE --to-revisions=REV=10` (canary), `--to-tags`, or `--to-latest` to send all traffic to the newest revision. Roll back by routing 100% to an older revision.
> - Cloud Run **jobs** run tasks to completion (batch) instead of serving requests.

## Cloud Run scaling and billing
tags: gcp.serverless
> - Scales on **requests in flight (concurrency)** and CPU; **scales to zero** when idle.
> - **Minimum instances** keep warm instances (fewer cold starts, idle cost); **maximum instances** cap scale (protects a database or budget).
> - **Concurrency** sets how many requests one instance handles at once; set **1** for code that can't handle parallel requests.
> - **Request-based billing** (default) charges while handling requests; **instance-based billing** (formerly CPU always allocated) suits background work after the response.
> - Reach VPC resources with **Direct VPC egress**.

## Cloud Run functions and Eventarc
tags: gcp.serverless
> - **Cloud Run functions** (formerly Cloud Functions) are deployed as Cloud Run services built from source.
> - Triggers: **HTTP**, **Pub/Sub** messages, **Cloud Storage** object events (finalize, delete...), and many more through **Eventarc**, including Cloud Audit Logs events.
> - **Eventarc** routes events from Google sources, audit logs and third parties to Cloud Run, Cloud Run functions, GKE services and Workflows.
> - Traffic splitting works the same way as for Cloud Run services.

## Agents, notebooks and developer environments
tags: gcp.serverless, gcp.containers
> - **Agent Runtime** (Gemini Enterprise Agent Platform, formerly Vertex AI Agent Engine): fully managed deploy and scale for agents built with frameworks such as ADK or LangGraph.
> - **Agent Platform Workbench** (formerly Vertex AI Workbench) and **BigQuery notebooks** host Jupyter-style notebooks.
> - **Cloud Workstations**: managed, secure developer environments defined by **configurations** in a **workstation cluster**; access by browser IDE, local IDE or SSH.
