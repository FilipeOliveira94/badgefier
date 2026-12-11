---
id: azure-admin-governance
title: Subscriptions, governance and cost (Azure Administrator)
platform: azure
summary: Management groups, subscriptions and resource groups, moving resources, Azure Policy effects and remediation, resource locks, tags, and cost control with budgets, alerts and Azure Advisor.
verified: 2026-12
---
Governance questions ask which tool enforces, which one only reports, and at which scope to apply it. Remember the hierarchy and that **Policy evaluates resource properties**, **RBAC controls who can act**, and **locks stop changes for everyone**.

## Management groups, subscriptions and resource groups
tags: azure.admin-gov
> - Hierarchy: **tenant root group > management groups > subscriptions > resource groups > resources**. Policy and RBAC assigned high up are inherited below.
> - Management groups: up to **six levels** of depth (not counting root and subscription level), **10,000** per directory, and each group or subscription has **one parent**.
> - The **root management group** has the tenant ID as its ID, can't be moved or deleted, and new subscriptions land there by default.
> - A resource belongs to exactly **one resource group**; a resource group lives in one subscription and has a region for its metadata, but can hold resources from any region.

Deleting a resource group deletes everything in it. Subscriptions are billing and quota boundaries; use separate subscriptions for environments or departments that need separate bills or limits, and group them under management groups to apply common policy.

## Moving resources
tags: azure.admin-gov
> - Resources can move to another **resource group** or **subscription** in the **same tenant**; the **resource ID changes**, the region does not.
> - Both resource groups are **locked** during the move (no create, update or delete), but running resources keep working.
> - Cross-subscription: dependent resources (a VM with its disks and NICs) must be in the same resource group and move together; the destination must have the **resource provider registered** and enough quota.
> - Moving to another **region** is a different job: **Azure Resource Mover** (or redeploy).

Read-only locks on the source or destination block the move. Role assignments on moved resources are not carried to another subscription; recreate them. You can validate a move first with the `validateMoveResources` action.

## Azure Policy
tags: azure.admin-gov
> - A **definition** describes a rule and an **effect**; an **initiative** (policy set) groups definitions; an **assignment** applies either to a scope, with optional **exclusions** and **exemptions**.
> - Effects: **Deny** (block non-compliant create or update), **Audit** (log as non-compliant), **Append** and **Modify** (change the request, e.g. add a tag), **AuditIfNotExists** and **DeployIfNotExists** (check or deploy a related resource), **DenyAction** (block delete), **Disabled**.
> - Existing non-compliant resources are only **reported**; to fix them run a **remediation task**, which works for **Modify** and **DeployIfNotExists** and uses the assignment's **managed identity**.
> - Policy evaluates resource properties; it doesn't grant or remove user permissions.

Common built-ins: **Allowed locations**, **Allowed virtual machine size SKUs**, **Require a tag and its value on resources**, **Inherit a tag from the resource group if missing**, and **Not allowed resource types**. A new assignment is evaluated within about 30 minutes; compliance then refreshes on a regular cycle or on demand.

## Resource locks
tags: azure.admin-gov
> - Two levels: **CanNotDelete** (portal: Delete; read and modify allowed, delete blocked) and **ReadOnly** (read only, like everyone having Reader).
> - Locks apply to **all users and roles**, including Owners, and are **inherited** by child resources; the most restrictive lock wins.
> - To create or delete locks you need `Microsoft.Authorization/locks/*`: **Owner** or **User Access Administrator**.
> - Locks protect the **control plane** only: a lock on a storage account doesn't stop someone from deleting blobs with data-plane access.

ReadOnly has side effects because some actions are POST calls: it blocks **listing storage account keys**, starting or restarting VMs in a locked resource group, and scaling an App Service plan. A delete lock on any resource in a resource group prevents deleting the whole group. Locks can be set on subscriptions, resource groups and resources, not on management groups.

## Tags
tags: azure.admin-gov
> - Tags are name/value pairs on resources, resource groups and subscriptions; up to **50** per item.
> - Resources **don't inherit** tags from their resource group or subscription; use Azure Policy (**Inherit a tag from the resource group**, **Add or replace a tag**) to apply them.
> - **Tag Contributor** can manage tags without access to the resource itself.
> - Tags appear in cost data, so they are the usual way to split costs by department or project.

Tag names are case-insensitive, values are case-sensitive. To enforce a tag on new resources use a policy with **Deny** (require) or **Modify** (add automatically); for existing resources run remediation.

## Cost management: budgets, alerts and Advisor
tags: azure.admin-cost
> - **Budgets** (Cost Management) at management group, subscription or resource group scope send alerts at thresholds of **actual** or **forecasted** cost; they **never stop resources** by themselves.
> - A budget alert can call an **action group** (subscription and resource group budgets), which can run automation such as a runbook, function or webhook to shut things down.
> - Budgets are evaluated about every **24 hours**; cost data can lag 8 to 24 hours.
> - **Azure Advisor** cost recommendations: resize or shut down underused VMs, buy **reservations** or **savings plans**, delete idle resources.

**Cost analysis** shows spend grouped by service, resource group, location or tag. **Cost alerts** include budget alerts, credit alerts and anomaly alerts. Owners and Contributors (or Cost Management Contributor) can create budgets; Readers can view them. Other levers: **Azure Hybrid Benefit**, auto-shutdown for dev VMs, and choosing smaller SKUs or cooler storage tiers.
