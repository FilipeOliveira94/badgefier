---
id: gcp-ace-tooling
title: gcloud, infrastructure as code and AI-assisted tooling
platform: gcp
summary: gcloud CLI configurations and Cloud Shell, Terraform and Infrastructure Manager, Config Connector, Helm, Fabric FAST landing zones, Application Design Center and Gemini Cloud Assist.
verified: 2026-12
---
Tooling questions test the **right tool for repeatable deployments** and basic **gcloud** usage.

## gcloud CLI and Cloud Shell
tags: gcp.iac
> - `gcloud init` sets up auth and a default configuration; `gcloud auth login` (your user) vs `gcloud auth application-default login` (credentials for local code using client libraries).
> - **Named configurations** switch between accounts and projects: `gcloud config configurations create dev`, `... activate prod`; `gcloud config set project`, `compute/region`, `compute/zone`.
> - Command groups: `gcloud compute`, `gcloud container`, `gcloud run`, `gcloud storage`, `gcloud iam`, `gcloud logging`; `bq` for BigQuery; `kubectl` for Kubernetes.
> - **Cloud Shell**: browser terminal with gcloud, kubectl, Terraform and an editor preinstalled, already authenticated, with a small persistent home directory.

## Terraform and Infrastructure Manager
tags: gcp.iac
> - **Terraform**: declarative HCL; `terraform init`, `plan` (preview), `apply`, `destroy`. Keep **state** in a **Cloud Storage backend** for teams (with versioning).
> - **Infrastructure Manager**: Google-managed Terraform runs (on Cloud Build). Create **deployments** from a Git repo or bucket, see **revisions**, **preview** changes; state and logs are stored for you. `gcloud infra-manager deployments apply`.
> - Infrastructure Manager runs with a **service account** you specify, which needs the roles to create the resources.
> - **Cloud Foundation Fabric / FAST**: Google's open-source Terraform modules and a **landing zone** reference design (organization bootstrap, folders, networking, security, project factory).

## Kubernetes-native tooling
tags: gcp.iac, gcp.containers
> - **Config Connector**: manage Google Cloud resources (buckets, Pub/Sub topics, SQL instances) as **Kubernetes custom resources**; a controller keeps the cloud in sync with the manifests. Install as a GKE add-on or use **Config Controller**.
> - **Helm**: package manager for Kubernetes; **charts** with values files, `helm install` / `helm upgrade` / `helm rollback`.
> - `kubectl apply -f` for plain manifests; Kustomize for overlays.

## AI-assisted planning and implementation
tags: gcp.iac
> - **Application Design Center**: platform teams publish **templates** in **catalogs**; developers deploy approved designs in **spaces**; Gemini can draft an architecture from a description. Deployed apps appear as **App Hub** applications.
> - **Gemini Cloud Assist**: generates and explains gcloud, kubectl and Terraform, designs architectures and troubleshoots.
> - Always review generated code and IAM changes before applying them.
