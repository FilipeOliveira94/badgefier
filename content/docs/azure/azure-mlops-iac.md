---
id: azure-mlops-iac
title: Infrastructure as code, CI/CD and networking for Azure Machine Learning
platform: azure
summary: GitHub Actions with OpenID Connect, Bicep and Azure CLI deployments, Git tracking for jobs, and workspace network isolation with a managed virtual network and private endpoints.
verified: 2026-12
---
MLOps infrastructure is created and changed from code. Questions test how GitHub workflows sign in to Azure without secrets, how Bicep and the `az ml` CLI create workspaces and assets, how Git metadata reaches jobs, and how the **managed virtual network** limits traffic.

## GitHub Actions sign-in with OpenID Connect
tags: azure.ml-iac
> - Recommended: **OpenID Connect (OIDC)** with a **federated identity credential** on a Microsoft Entra app or a user-assigned managed identity. No client secret is stored in GitHub.
> - The workflow needs `permissions: id-token: write` and the `azure/login@v2` action with `client-id`, `tenant-id` and `subscription-id`.
> - Store those IDs as GitHub secrets (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`); use **environment** secrets for public repos.
> - A service principal **with a client secret** still works but is the less secure option.

```yaml
permissions:
  id-token: write
  contents: read
steps:
  - uses: azure/login@v2
    with:
      client-id: ${{ secrets.AZURE_CLIENT_ID }}
      tenant-id: ${{ secrets.AZURE_TENANT_ID }}
      subscription-id: ${{ secrets.AZURE_SUBSCRIPTION_ID }}
  - run: az ml job create --file pipeline.yml --resource-group rg-ml --workspace-name ws-dev
```

The federated credential trusts tokens for a specific repo and branch, environment or pull request, so a fork or another branch can't use it. Grant the identity only the roles the workflow needs (for example AzureML Data Scientist on the workspace).

## Bicep and Azure CLI
tags: azure.ml-iac
> - Bicep declares the workspace (`Microsoft.MachineLearningServices/workspaces`) and its dependencies; deploy with `az deployment group create --template-file main.bicep`.
> - The `az ml` CLI (v2) creates assets from YAML: `az ml workspace create --file`, `az ml compute create`, `az ml environment create`, `az ml job create`.
> - Deployments are **idempotent**: re-running the same template brings the resource group to the declared state.
> - Run the same templates from a GitHub Actions or Azure DevOps pipeline with different parameter files per environment.

Use Bicep for Azure resources (workspace, storage, key vault, network) and YAML plus `az ml` for workspace assets (compute, environments, components, jobs, endpoints).

## Source control for ML projects
tags: azure.ml-iac
> - Clone repos into a **compute instance** from its terminal (full Git client); use an SSH key or a personal access token.
> - When a job is submitted from a Git folder with the SDK or CLI, Azure Machine Learning records the **repository URI, branch, commit** and a **dirty** flag in the job properties.
> - Keep code, YAML definitions, environment files and Bicep in the repo; keep data and model files out of it.
> - Use feature branches and pull requests; let CI run tests and a training job before merging to `main`.

Because the commit hash is stored with the job, you can trace any registered model back to the exact code that trained it.

## Managed virtual network isolation
tags: azure.ml-iac
> - Modes: **Allow internet outbound**, **Allow only approved outbound** (data exfiltration protection) and Disabled.
> - Outbound rules: **private endpoint** (both modes), **service tag** and **FQDN** (approved-outbound only).
> - FQDN rules deploy an **Azure Firewall** (extra cost) and allow ports 80 and 443 only.
> - Once enabled you can't go back to Disabled, and approved-outbound can't be changed to internet outbound.
> - The managed network is created on first compute creation, or now with `az ml workspace provision-network` (add `--include-spark` for serverless Spark).

```yaml
managed_network:
  isolation_mode: allow_only_approved_outbound
  outbound_rules:
  - name: pypi
    type: fqdn
    destination: pypi.org
```

Inbound access is controlled separately: add a **private endpoint** to the workspace and disable public network access so the studio and APIs are reachable only from your network. Serverless and managed compute always run inside the managed network. Approving private endpoints to other resources needs the **Azure AI Enterprise Network Connection Approver** role (or a custom role). Model monitoring isn't supported with approved-outbound mode.

When the container registry is behind a private network, set an **image build compute** (`az ml workspace update --image-build-compute <cluster>`) because the registry can't build images itself.
