---
id: gcp-dev-deploy
title: Deploying applications to Cloud Run and GKE
platform: gcp
summary: Cloud Run deploys from source or image, revisions, tags and traffic splitting, event triggers and receivers, health checks; GKE Deployments, Services, probes, Horizontal Pod Autoscaler and Workload Identity Federation for GKE.
verified: 2026-12
---
Deployment questions check that you can ship a new version safely, wire events to a service and keep containers healthy and scaled.

## Deploying to Cloud Run
tags: gcp.dev-run
> - `gcloud run deploy SERVICE --source .` (build from source) or `--image REGION-docker.pkg.dev/PROJECT/REPO/IMAGE@sha256:...` (prebuilt).
> - Each deploy or config change creates an immutable **revision**. `--no-traffic --tag canary` gives the revision its own URL with no user traffic.
> - `gcloud run services update-traffic SERVICE --to-revisions=REV=10` (canary), `--to-tags`, `--to-latest`; roll back by sending 100% to a previous revision.
> - Configure with flags: `--service-account`, `--set-env-vars`, `--update-secrets`, `--concurrency`, `--min-instances`, `--max-instances`, `--cpu`, `--memory`, `--no-allow-unauthenticated`.

**Cloud Run functions** are Cloud Run services built from function source; they share revisions, traffic splitting and triggers.

## Triggers and event receivers
tags: gcp.dev-run, gcp.dev-events
> - **Pub/Sub push**: subscription pointed at the service URL, with `--push-auth-service-account` holding `roles/run.invoker`; return 2xx to ack.
> - **Eventarc trigger**: `gcloud eventarc triggers create NAME --destination-run-service=SERVICE --event-filters="type=google.cloud.storage.object.v1.finalized" --event-filters="bucket=BUCKET" --service-account=SA`.
> - Audit-log triggers use `type=google.cloud.audit.log.v1.written` plus `serviceName` and `methodName` filters.
> - Receivers must be **idempotent** and respond within the timeout; return an error status to get a retry.

## Cloud Run health checks
tags: gcp.dev-run
> - **Startup probe** (TCP, HTTP or gRPC): the container is shut down if it doesn't pass in `failureThreshold × periodSeconds`; liveness and readiness wait for it.
> - **Liveness probe** (HTTP or gRPC): on failure the container is killed and replaced.
> - **Readiness probe** (HTTP or gRPC): on failure Cloud Run stops sending new requests to that instance without restarting it.
> - With no probe configured, a default TCP startup probe checks the port.

## Deploying to GKE
tags: gcp.dev-gke
> - A **Deployment** runs stateless replicas and replaces Pods with a **rolling update** when the Pod template (for example the image) changes; `kubectl rollout undo` goes back.
> - A **Service** gives Pods a stable address: ClusterIP (internal), LoadBalancer (external passthrough), or an Ingress or **Gateway** for HTTP(S) routing.
> - Reference images by digest from Artifact Registry; nodes or Workload Identity need Artifact Registry Reader.
> - Pods call Google APIs through **Workload Identity Federation for GKE**: a Kubernetes ServiceAccount gets IAM roles, no keys.

## Kubernetes probes
tags: gcp.dev-gke
> - **Readiness probe**: the Pod receives Service traffic only while it passes; failure removes it from endpoints **without a restart**.
> - **Liveness probe**: failure makes the kubelet **restart** the container; use it for deadlocks, not for dependencies being down.
> - **Startup probe**: holds off liveness checks for slow-starting apps.
> - Probe types: HTTP GET (200 to 399 is healthy), TCP socket, exec command, gRPC. Set `initialDelaySeconds` or a startup probe so slow starts don't cause restart loops.

## Horizontal Pod Autoscaler
tags: gcp.dev-gke
> - HPA changes the **number of replicas** from CPU or memory (raw or **percent of requests**), **custom metrics** (requests per second per Pod) or **external metrics** (Pub/Sub backlog).
> - Utilization targets need **resource requests** on every container.
> - With several metrics, HPA uses the largest replica count; scale-down waits a stabilization window (300 seconds by default in GKE).
> - HPA doesn't add nodes (cluster autoscaler or Autopilot does) and shouldn't share a CPU or memory metric with VPA.
