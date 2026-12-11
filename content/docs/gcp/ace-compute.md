---
id: gcp-ace-compute
title: Compute Engine for cloud engineers
platform: gcp
summary: Choosing a compute platform, creating VMs (machine types, Spot, availability policy, SSH and OS Login), disks and Hyperdisk, images and snapshots, managed instance groups and autoscaling, VM Manager, GPUs and TPUs.
verified: 2026-12
---
Compute Engine questions test the **right VM option for a constraint** (cost, availability, performance) and **how to operate fleets** with templates and managed instance groups.

## Choosing a compute platform
tags: gcp.compute, gcp.serverless
> - **Compute Engine**: full VMs, any OS, lift-and-shift, special licensing or kernel needs.
> - **GKE**: containers that need Kubernetes features (StatefulSets, operators, custom networking); **Autopilot** when you don't want to manage nodes.
> - **Cloud Run**: stateless containers, HTTP or jobs, scale to zero, pay per use. **Cloud Run functions**: single-purpose code triggered by HTTP or events.
> - **Agent Runtime** on Gemini Enterprise Agent Platform (formerly Vertex AI Agent Engine): managed runtime for deploying and scaling AI agents.

| Need | Pick |
|---|---|
| Legacy app needs a specific OS and full control | Compute Engine |
| Stateless web API, spiky traffic, no ops | Cloud Run |
| React to a new object in a bucket with a small piece of code | Cloud Run functions |
| Many microservices with Kubernetes tooling | GKE |

## Creating VMs: machine types, Spot and availability
tags: gcp.compute
> - Machine families: general purpose (E2, N2, N4, C4...), compute optimized, memory optimized, accelerator optimized (A and G series). **Custom machine types** set exact vCPU and memory on supported series (for example E2, N2, N4).
> - **Spot VMs**: deep discount, can be **preempted** at any time, no SLA, no live migration; termination action **STOP** (default) or **DELETE**. Use for fault-tolerant batch work.
> - **Availability policy**: `onHostMaintenance` = **MIGRATE** (live migrate, default for standard VMs) or **TERMINATE**; `automaticRestart` restarts the VM after a crash or host failure. VMs with GPUs can't live migrate.
> - A VM is **zonal**; check that the machine type or GPU exists in the zone first.

Typical command: `gcloud compute instances create web-1 --zone=us-central1-a --machine-type=e2-medium --image-family=debian-12 --image-project=debian-cloud`. Add `--provisioning-model=SPOT` for Spot.

## Connecting with SSH and OS Login
tags: gcp.compute, gcp.iam
> - Connect with **SSH in the console** or `gcloud compute ssh`; gcloud creates and pushes keys for you.
> - **OS Login** (metadata `enable-oslogin=TRUE`) ties Linux access to **IAM**: `roles/compute.osLogin` for user access, `roles/compute.osAdminLogin` for sudo. Can be required with the `compute.requireOsLogin` org policy and combined with 2-step verification.
> - Without OS Login, keys live in **project or instance metadata**; block project-wide keys per VM when needed.
> - VMs **without external IPs**: use **IAP TCP forwarding** (`gcloud compute ssh --tunnel-through-iap`), allow ingress from **35.235.240.0/20** on port 22 and grant **IAP-secured Tunnel User**.

## Disks: Persistent Disk, Hyperdisk and Local SSD
tags: gcp.compute, gcp.storage
> - **Persistent Disk**: network block storage; types standard (HDD), balanced and SSD. **Zonal** by default; a **regional** disk replicates synchronously to a second zone for failover.
> - **Hyperdisk** (Balanced, Balanced High Availability, Extreme, Throughput, ML): you **provision IOPS and throughput** separately from capacity; **Hyperdisk Balanced High Availability** replicates across two zones.
> - **Local SSD**: physically attached, very fast, **data is lost** when the VM stops or is deleted; use for scratch and cache.
> - Disks can be **resized up** while attached (then grow the file system); they can't shrink.

## Images and snapshots
tags: gcp.compute
> - **Snapshot**: point-in-time backup of one disk; **incremental**; restore by creating a new disk. Stored in a multi-region or region you pick. **Snapshot schedules** (resource policies attached to disks) automate them with retention.
> - **Custom image**: a boot disk you reuse to create many VMs; group versions in an **image family** so new VMs get the latest non-deprecated image; share across projects with IAM.
> - **Machine image**: captures a whole VM: config, metadata, permissions and **all disks**. Good for cloning or backing up an entire VM.
> - Delete old snapshots and images to save storage cost.

## Instance templates and managed instance groups
tags: gcp.compute
> - An **instance template** defines machine type, image, disks, network, metadata and service account. Templates are **immutable**: create a new one to change settings.
> - A **managed instance group (MIG)** creates identical VMs from a template and adds **autohealing** (with a health check), **autoscaling** and **rolling updates**.
> - **Regional MIG** spreads VMs across zones in a region (survives a zone outage); **zonal MIG** stays in one zone.
> - Rolling update: `gcloud compute instance-groups managed rolling-action start-update` with `--max-surge` and `--max-unavailable`; a **canary** uses a second template for a share of VMs.

Unmanaged instance groups only group existing, different VMs (for load balancing) and don't autoscale or autoheal.

## Autoscaling a MIG
tags: gcp.compute
> - Signals: **CPU utilization** (added by default), **load balancing serving capacity**, **Cloud Monitoring metrics** and **schedules**. With several signals, the largest recommended size wins.
> - **Initialization period** (default 60 s) ignores data from VMs still booting when scaling out.
> - Scale-in waits through a **stabilization period** (10 minutes) and can be slowed with **scale-in controls**.
> - **Predictive autoscaling** scales out ahead of daily or weekly patterns for slow-starting apps.
> - Autoscaling works only with **managed** instance groups.

Example: `gcloud compute instance-groups managed set-autoscaling web-mig --region=us-central1 --min-num-replicas=2 --max-num-replicas=10 --target-cpu-utilization=0.6`.

## VM Manager
tags: gcp.compute, gcp.monitoring
> - **VM Manager** manages OS fleets: **Patch** (on-demand and scheduled patch jobs, compliance), **OS policies** (install, remove and keep packages in a desired state) and **OS inventory**.
> - It uses the **OS Config agent** (preinstalled on most images) and the OS Config API; enable it for a project or per VM.
> - VMs without internet access need **Private Google Access** or another path to package repositories.

## GPUs and TPUs
tags: gcp.compute
> - **GPUs**: broad framework support, graphics, custom ops; use accelerator-optimized machine types (A and G series) or attach GPUs to N1. Host maintenance must be **TERMINATE**.
> - **TPUs**: Google-designed accelerators for **large matrix-heavy training and inference** with long runs and large batches (JAX, PyTorch, TensorFlow).
> - Accelerators are zonal and quota-limited; check availability and quota per region first.
