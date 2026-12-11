---
id: azure-fund-management
title: Azure management and governance (Azure Fundamentals)
platform: azure
summary: Cost factors, the pricing calculator, Microsoft Cost Management and tags; Microsoft Purview, Azure Policy and resource locks; the portal, Cloud Shell, CLI and PowerShell, Azure Arc, Resource Manager and infrastructure as code; Azure Advisor, Service Health and Azure Monitor.
verified: 2026-12
---
Management and governance is about keeping spending, compliance and operations under control once resources are running.

## Factors that affect cost
tags: azure.cost-management
> - **Resource type** and its settings (VM size, licence, disks; storage tier and redundancy).
> - **Consumption**: pay-as-you-go versus reservations, savings plans and Spot.
> - **Maintenance**: deleted VMs can leave disks, IPs and network interfaces still billing; clean up unused resources.
> - **Geography**: prices differ by **region**; outbound data transfer is priced by **billing zone**.
> - **Network traffic**: some **inbound** (ingress) data is free; **outbound** (egress) is charged.
> - **Subscription type** (free and trial allowances) and **Azure Marketplace** third-party solutions, billed by the vendor's terms.

## Pricing calculator
tags: azure.cost-management
> - The **pricing calculator** estimates the cost of resources you plan to deploy: compute, storage (type, tier, redundancy) and networking, by region and tier.
> - It is **estimate only**: nothing is provisioned and nothing is charged.
> - Use it to compare regions and tiers before deployment and as a budget baseline. The former **TCO calculator has been retired**.

## Microsoft Cost Management
tags: azure.cost-management
> - **Cost analysis**: explore spending by subscription, resource group, service, region or tag, and see trends over time.
> - **Budgets**: a spending limit for a scope; alerts fire at thresholds and can trigger **automation** (for example, stop non-production VMs).
> - **Cost alerts** in one place: **budget alerts**, **credit alerts** (Enterprise Agreement prepayment at 90% and 100%) and **department spending quota alerts**.
> - A budget alerts; it does **not** stop spending by itself unless you add automation.

## Tags
tags: azure.cost-management
> - A **tag** is a **name/value pair** of metadata on a resource, resource group or subscription (for example `CostCenter = 1234`, `Environment = Prod`).
> - Uses: **cost reporting** and chargeback, resource management, operations (criticality), security classification, compliance and automation.
> - Resources **don't inherit tags** from their resource group or subscription; use **Azure Policy** to require or add tags.
> - Add tags in the portal, PowerShell, CLI, ARM templates or the REST API.

## Microsoft Purview
tags: azure.governance
> - **Microsoft Purview** is a family of **data governance, risk and compliance** solutions with a single view of data across **on-premises, multicloud and SaaS**.
> - **Unified data governance**: a **data map** with **automated discovery**, **sensitive data classification** and **end-to-end lineage** (Azure, SQL, Hive, Amazon S3 and more).
> - **Risk and compliance**: protect sensitive data in Microsoft 365 (Teams, OneDrive, Exchange) and manage regulatory requirements.

## Azure Policy
tags: azure.governance
> - **Azure Policy** creates, assigns and manages rules for resource **configuration**: allowed regions, allowed VM sizes, required tags.
> - It **evaluates** existing resources and reports non-compliance, can **deny** non-compliant new resources, and can **remediate** some (for example, add a missing tag).
> - An **initiative** groups related policy definitions toward one goal.
> - Assign at management group, subscription, resource group or resource scope; assignments **inherit** downward; exemptions are possible.
> - Policy controls **what** can be deployed; RBAC controls **who** can act.

## Resource locks
tags: azure.governance
> - A **resource lock** prevents accidental deletion or change, **even for users with Owner rights**.
> - **Delete** (CanNotDelete): read and modify allowed, **delete blocked**.
> - **ReadOnly**: read only; **update and delete blocked** (like limiting everyone to Reader).
> - Apply to a resource, resource group or subscription; locks **inherit** to resources below.
> - To make the blocked change, first **remove the lock**, then act.

## Tools for managing Azure
tags: azure.mgmt-tools
> - **Azure portal**: web-based graphical console with dashboards; present in every Azure datacenter and updated without downtime.
> - **Azure Cloud Shell**: browser-based shell with **Bash (Azure CLI)** or **PowerShell**, already signed in with your credentials, nothing to install.
> - **Azure PowerShell**: cmdlets that call the Azure REST API; runs on Windows, Linux and macOS.
> - **Azure CLI**: the same capabilities with Bash-style commands (`az ...`); cross-platform. Choose by the syntax you know.
> - Script commands to make tasks **repeatable and automatable**.

## Azure Arc
tags: azure.mgmt-tools
> - **Azure Arc** extends Azure Resource Manager to resources **outside Azure**: on-premises and other clouds.
> - Manages **servers, Kubernetes clusters, Azure data services and SQL Server** (and VMs) as if they ran in Azure.
> - Apply the same governance, policy, inventory and monitoring across hybrid and multicloud estates from one place.

## Azure Resource Manager and infrastructure as code
tags: azure.mgmt-tools
> - **Azure Resource Manager (ARM)** is the deployment and management service: **every** request from the portal, CLI, PowerShell, APIs or SDKs goes through it, where it is authenticated and authorised.
> - ARM lets you deploy, manage and monitor resources **as a group**, define **dependencies**, apply **RBAC**, and **tag** resources.
> - **Infrastructure as code (IaC)**: describe infrastructure in code and deploy it the same way each time.
> - **ARM templates**: **declarative JSON** describing the end state; validated before deployment; resources created in the right order, in parallel where possible; reusable and modular.
> - **Bicep**: a simpler declarative language that deploys through ARM; **idempotent** deployments.

## Azure Advisor
tags: azure.monitoring
> - **Azure Advisor** reviews your resources and gives **personalised recommendations** in five categories: **Reliability, Security, Performance, Operational Excellence, Cost**.
> - Each recommendation has an action you can take now, postpone or dismiss; the dashboard filters by subscription, resource group or service.

## Azure Service Health
tags: azure.monitoring
> - **Azure Status**: global view of Azure health across all services and regions.
> - **Service Health**: outages, **planned maintenance** and advisories for the **services and regions you use**; set alerts.
> - **Resource Health**: health of **one specific resource** (for example a VM) and whether a problem is on Azure's side.

## Azure Monitor
tags: azure.monitoring
> - **Azure Monitor** collects, analyses and acts on **metrics and logs** from Azure, on-premises and multicloud resources and apps.
> - **Log Analytics**: write and run **queries** on collected log data.
> - **Alerts**: an alert rule (metric or log condition) plus an **action group** (who to notify, what to run).
> - **Application Insights**: monitors web app **performance and usage** (requests, response times, failures, dependencies, page loads); add an SDK or enable an agent; **availability tests** send synthetic requests.
