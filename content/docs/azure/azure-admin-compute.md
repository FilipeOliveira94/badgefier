---
id: azure-admin-compute
title: ARM templates, Bicep, VMs, containers and App Service (Azure Administrator)
platform: azure
summary: Reading and deploying ARM templates and Bicep files, VM sizes, disks, encryption at host, availability sets and zones, scale sets, moving VMs, Azure Container Registry, Container Instances, Container Apps, and App Service plans, slots, domains, TLS, backup and networking.
verified: 2026-12
---
The compute domain is the largest on AZ-104. Expect to read short template snippets, choose the right availability option for an SLA, and pick the App Service tier that unlocks a feature.

## ARM templates
tags: azure.admin-iac
> - JSON with `$schema`, `contentVersion`, `parameters`, `variables`, `functions`, `resources` and `outputs`; only `$schema`, `contentVersion` and `resources` are required.
> - Expressions sit in square brackets: `[parameters('name')]`, `[variables('x')]`, `[resourceGroup().location]`, `[resourceId('Microsoft.Network/virtualNetworks', 'vnet1')]`, `[concat(...)]`, `[uniqueString(resourceGroup().id)]`.
> - `dependsOn` sets deployment order; parameters can have `allowedValues`, `defaultValue`, `minLength`; `securestring` keeps secrets out of logs.
> - Deployment **modes**: **Incremental** (default; leaves resources not in the template alone) and **Complete** (deletes resources in the resource group that aren't in the template; no longer recommended).
> - A **deployment stack** tracks the resources a file deploys. Its **action on unmanage** decides what happens to resources that leave the file: `deleteResources`, `deleteAll` (resource groups too) or `detachAll` (they stay in Azure).

Deploy with `az deployment group create --resource-group rg1 --template-file azuredeploy.json --parameters @params.json` or `New-AzResourceGroupDeployment`. Use `az deployment sub create` (or `New-AzSubscriptionDeployment`) for subscription-scope templates such as resource groups and policy assignments. **What-if** (`az deployment group what-if`) previews changes without applying them.

## Bicep
tags: azure.admin-iac
> - Bicep is a simpler language that compiles to ARM JSON; same resource types and API versions, no state file.
> - Elements: `param` (with decorators such as `@allowed`, `@secure()`, `@minLength`), `var`, `resource symbolicName 'Type@apiVersion' = {...}`, `module`, `output`, `targetScope` (default `resourceGroup`).
> - Reference another resource by its **symbolic name** (`stg.id`, `stg.properties.primaryEndpoints`); Bicep adds the dependency automatically. Use `existing` to refer to a resource deployed elsewhere.
> - Convert: `az bicep decompile` (JSON to Bicep), `az bicep build` (Bicep to JSON); deploy `.bicep` files directly with `az deployment group create`.

String interpolation uses `'${prefix}${uniqueString(resourceGroup().id)}'`. Parameter files can be JSON or `.bicepparam`.

## Exporting templates
tags: azure.admin-iac
> - **Export template** on a resource group or resource creates a template from the current state (including manual changes); you can pick resources; up to **200** resources per resource group.
> - **Deployments** history lets you download the exact template that was deployed, with its parameters, but not later changes.
> - Exported templates often hard-code values and may lack secrets; review and parameterize them before reuse.

## Virtual machines: sizes, disks and encryption
tags: azure.admin-vm
> - **Resize** from the Size page or `az vm resize`; the VM restarts. If the new size isn't available on the current hardware cluster, **deallocate** first to see all sizes.
> - Disk types: **Ultra Disk**, **Premium SSD v2** (both: tune IOPS and throughput independently, can't be OS disks), **Premium SSD**, **Standard SSD**, **Standard HDD**. Change a disk's type or **expand** it (expanding the OS disk or shrinking needs care; shrinking is not supported).
> - The **temporary disk** (D: on Windows, `/dev/sdb` often on Linux) is lost on redeploy or deallocation; never store data there.
> - **Encryption at host** encrypts temp disks, caches and data flows end to end; register the `EncryptionAtHost` feature on the subscription, and **deallocate** an existing VM to enable it. Not allowed on VMs that ever used **Azure Disk Encryption**.

All managed disks have server-side encryption with platform-managed keys; use a **disk encryption set** for customer-managed keys. Azure Disk Encryption (BitLocker or DM-Crypt inside the guest) retires on **15 September 2028**; Microsoft recommends encryption at host for new VMs.

## Availability sets, zones and scale sets
tags: azure.admin-vm
> - **Availability set**: VMs spread across **fault domains** (up to 3: rack, power, network) and **update domains** (up to 20: planned maintenance); two or more VMs give a **99.95%** SLA. A VM can only join a set when it is created.
> - **Availability zones**: physically separate datacenters in a region; VMs in two or more zones give **99.99%**. A zonal VM can't be in an availability set.
> - **Virtual Machine Scale Sets**: **Flexible** orchestration (recommended; standard VMs, mixed sizes and Spot) or **Uniform** (identical instances); the mode can't be changed later.
> - **Autoscale** adds or removes instances on metric rules (scale out at CPU > 70%, scale in at < 30%) or schedules, between a minimum and maximum count; a **scale-in policy** decides which VMs go first.

Moving a VM to another resource group or subscription keeps it in the same region and its resource ID changes; moving it to another **region** uses **Azure Resource Mover** or Site Recovery. Use **Azure Bastion** or just-in-time access instead of public RDP/SSH.

## Containers: Container Registry, Container Instances and Container Apps
tags: azure.admin-containers
> - **Azure Container Registry** tiers: **Basic**, **Standard**, **Premium**; **geo-replication**, **private endpoints**, customer-managed keys and IP rules are **Premium-only**. You can change tiers without downtime.
> - Prefer Microsoft Entra identities (or managed identities with **AcrPull**) to the registry **admin user**.
> - **Container Instances (ACI)**: run a **container group** quickly with set CPU and memory, per-second billing; **restart policy** `Always` (default), `OnFailure` or `Never`. ACI has **no autoscale**: run more groups yourself.
> - **Container Apps**: serverless apps with revisions, ingress and **scale rules** (HTTP concurrency, TCP, CPU, memory, KEDA event sources); **min replicas 0** by default lets an app **scale to zero**; max 1,000 replicas.

For batch jobs that should run once and stop, set ACI's restart policy to `OnFailure` or `Never`. For a web API that must scale with traffic and drop to zero at night, use Container Apps with an HTTP rule. Container Apps run in an **environment** (shared VNet and logs), with Consumption or dedicated **workload profiles**.

## App Service plans and scaling
tags: azure.admin-appservice
> - An **App Service plan** defines region, OS, instance size and count; all apps in the plan share and **scale together**, and you pay per instance, not per app.
> - Tiers: **Free** and **Shared** (shared VMs, no scale-out), **Basic**, **Standard**, **Premium v3/v4** (dedicated), **Isolated v2** (App Service Environment).
> - **Scale up** = change tier or size; **scale out** = more instances, manually or with **autoscale** rules (Standard and above) or automatic scaling (Premium).
> - **Deployment slots** need **Standard** or higher (Standard: 5 slots); custom domains need a paid tier (not Free).

A read-only lock on the resource group blocks scaling the plan. Move noisy apps to their own plan; per-app scaling limits how many instances one app uses.

## Deployment slots
tags: azure.admin-appservice
> - A slot is a live app with its own hostname (`app-staging.azurewebsites.net`); deploy to staging, warm it up, then **swap** with production for near-zero downtime and instant rollback (swap back).
> - App settings and connection strings **swap** unless marked **Deployment slot setting** (sticky).
> - Custom domains, scale settings, managed identity, VNet integration and TLS settings stay with the slot.
> - **Swap with preview** applies the target's settings first so you can validate; **auto swap** swaps after each deployment; **traffic %** routes a share of users to a slot.

## Custom domains, certificates and TLS
tags: azure.admin-appservice
> - Subdomain (`www.contoso.com`): **CNAME** to `app.azurewebsites.net` plus **TXT** `asuid.www` with the verification ID.
> - Root domain (`contoso.com`): **A record** to the app's IP plus **TXT** `asuid` with the verification ID.
> - Certificates: free **App Service managed certificate** (Basic and up), App Service certificate, upload a PFX, or import from **Key Vault**. Bind with **SNI SSL** (many per IP) or **IP SSL** (dedicated IP, Standard and up).
> - **HTTPS Only** redirects HTTP to HTTPS (on by default); **minimum TLS version** defaults to **1.2**.

## App Service backup and networking
tags: azure.admin-appservice
> - **Automatic backups** (Basic and up): hourly, kept 30 days, no storage account, up to 30 GB, no databases.
> - **Custom backups**: your own schedule and retention into a **storage account** (SAS), up to 10 GB; restore to the same app, another app or a slot.
> - **Inbound**: **access restrictions** (allow/deny by IP, service tag or subnet), **private endpoints** (private IP), service endpoints.
> - **Outbound**: **VNet integration** (reach resources in a VNet in the same region, or other regions over peering), **Hybrid Connections** (one TCP host:port on-premises).

Back up a database with its own service (Azure SQL Database has automated backups and point-in-time restore): new custom backups can no longer include linked databases, and existing ones stop including them on 31 March 2028. Restore to a slot and swap to limit production downtime. VNet integration needs a dedicated, delegated subnet.
