---
id: azure-mlops-workspace
title: Azure Machine Learning workspaces, compute and assets
platform: azure
summary: Workspace resources, datastores, compute instances, clusters and serverless compute, access roles, data assets, environments, components and registries for sharing assets across workspaces.
verified: 2026-12
---
An Azure Machine Learning **workspace** is the top-level resource for MLOps on Azure: it holds jobs, models, endpoints, data assets, environments and components, and it links to a storage account, a key vault, Application Insights and a container registry. Infrastructure questions are about picking the right compute, the right role and the right asset type, and about sharing assets with **registries**.

## Workspace and datastores
tags: azure.ml-workspace
> - A workspace depends on a **storage account** (default datastores), **Key Vault** (secrets), **Application Insights** (monitoring) and **Azure Container Registry** (environment images).
> - A **datastore** is a named reference to Azure storage (Blob, ADLS Gen2, Azure Files). It holds connection details, not a copy of the data.
> - Datastores use **credential-based** access (account key or SAS kept in Key Vault) or **identity-based** access (the user's or compute's Microsoft Entra identity).
> - Jobs reference files through a datastore URI: `azureml://datastores/<name>/paths/<path>`.

Create workspaces with the studio, the CLI (`az ml workspace create`), the Python SDK v2 (`MLClient`) or Bicep. Keep one workspace per environment (dev, test, prod) when you need separate permissions and networks, and use registries to move assets between them.

Identity-based access is the safer default: no secrets are stored, and access follows the RBAC roles on the storage account (for example **Storage Blob Data Reader**).

## Compute targets
tags: azure.ml-workspace
> - **Compute instance**: a single-user development VM for notebooks, VS Code and terminals. Enable **idle shutdown** to save cost.
> - **Compute cluster**: a multi-node pool for jobs. Set **min instances to 0** so it scales to zero when idle; `idle_time_before_scale_down` controls how long nodes stay after the last job.
> - **Serverless compute**: leave out `compute` in a job and Azure Machine Learning creates and removes the VMs for you. Pick size with `resources` (`instance_type`, `instance_count`) and cost tier with `queue_settings` (`job_tier: Spot` or `Standard`).
> - **Kubernetes compute**: attach an AKS or Arc-enabled cluster for training or inference on your own clusters.

| Need | Compute |
|---|---|
| Interactive notebook work by one person | Compute instance |
| Scheduled training jobs, sweeps, pipelines | Compute cluster or serverless |
| No cluster to manage, pay per job | Serverless compute |
| Cheapest, interruption tolerated | Low-priority cluster nodes or serverless `Spot` tier |

Serverless jobs run as the submitting user (`UserIdentityConfiguration`) or as the workspace's **user-assigned** managed identity; system-assigned identity isn't supported for serverless. In pipelines, set `settings.default_compute` to `serverless` (YAML: `azureml:serverless`).

## Access control and identities
tags: azure.ml-workspace
> - **AzureML Data Scientist**: everything in the workspace **except** creating or deleting compute and changing the workspace itself.
> - **AzureML Compute Operator**: create, manage and delete compute. Combine it with Data Scientist for self-service compute.
> - **Reader** views, **Contributor** creates and deploys, **Owner** also changes role assignments.
> - **AzureML Registry User**: read, write and delete assets in a registry, but not create or delete the registry itself.
> - New workspaces' system-assigned identity gets the least-privilege **Azure AI Administrator** role on the resource group (older ones had Contributor).

Use **managed identities** for compute and endpoints instead of keys. To attach a user-assigned identity to a compute cluster you need compute write permission plus **Managed Identity Operator** on the identity.

## Data assets
tags: azure.ml-assets
> - `uri_file`: one file. `uri_folder`: a folder. `mltable`: a table definition (schema, read transformations) used by **AutoML** and tabular jobs.
> - Data assets are **versioned**; reference them as `azureml:<name>:<version>` so a job always reads the same snapshot.
> - Job inputs can be **mounted** (read-only mount is the default for folders) or **downloaded** to local disk.

A data asset is a pointer with metadata, not a copy. Register one for each dataset that jobs share so lineage shows which version trained which model.

## Environments
tags: azure.ml-assets
> - An environment is the software for a job or deployment: a Docker image plus Python packages.
> - **Curated** environments are prebuilt and maintained by Microsoft (in the `azureml` registry). **Custom** environments come from a base image plus a **conda file**, or from a Docker build context.
> - Environments are versioned and immutable; a change creates a new version. The image is built once and cached in the workspace container registry.
> - Pin package versions in the conda file so builds are reproducible.

```yaml
$schema: https://azuremlschemas.azureedge.net/latest/environment.schema.json
name: train-env
image: mcr.microsoft.com/azureml/openmpi4.1.0-ubuntu22.04:latest
conda_file: conda.yml
```

## Components
tags: azure.ml-assets, azure.ml-training
> - A **component** is a self-contained, reusable step: code, command line, environment and typed **inputs and outputs**, defined in YAML or with the SDK.
> - Components are **versioned** and can be registered in a workspace or a registry, then reused across pipelines and teams.
> - Pipelines connect one component's output to the next component's input; Azure Machine Learning builds the dependency graph from those links.

```yaml
$schema: https://azuremlschemas.azureedge.net/latest/commandComponent.schema.json
type: command
name: prep_data
inputs:
  raw: {type: uri_folder}
outputs:
  clean: {type: uri_folder}
code: ./src
environment: azureml:train-env:3
command: python prep.py --raw ${{inputs.raw}} --out ${{outputs.clean}}
```

## Registries
tags: azure.ml-assets
> - A **registry** shares **models, components, environments and data** across many workspaces, regions and teams in the organisation.
> - Assets in a registry are replicated to the regions you list when you create it, so workspaces in those regions use them locally.
> - Reference a registry asset with `azureml://registries/<registry>/models/<name>/versions/<v>` (same pattern for components and environments).
> - Typical MLOps use: train in a dev workspace, register the model in a shared registry, deploy the same version from the test and prod workspaces.

Registries remove the need to copy files between workspaces and keep one versioned source of truth with lineage back to the training job.
