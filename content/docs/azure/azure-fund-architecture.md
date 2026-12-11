---
id: azure-fund-architecture
title: Azure core architecture (Azure Fundamentals)
platform: azure
summary: Datacenters, regions, availability zones, region pairs and sovereign regions; resources, resource groups, subscriptions, management groups and how they nest.
verified: 2026-12
---
Azure's architecture has a physical side (where hardware runs) and a management side (how you organise, bill and secure what you deploy).

## Datacenters and regions
tags: azure.regions
> - **Datacenter**: a building of racked servers with its own power, cooling and networking. You never pick a datacenter directly.
> - **Region**: a geographic area with **one or more datacenters** linked by a low-latency network. You choose a region for most resources.
> - Some services and VM sizes exist only in some regions; prices also vary by region.
> - Some services are **global** and need no region: **Microsoft Entra ID, Azure Traffic Manager, Azure DNS**.

## Availability zones
tags: azure.regions
> - An **availability zone** is one or more physically separate datacenters inside a region, with **independent power, cooling and networking**.
> - Zone-enabled regions have **at least three** zones, connected by private fibre. Not every region has zones.
> - **Zonal** services are pinned to one zone you choose (VMs, managed disks, IP addresses).
> - **Zone-redundant** services are replicated across zones by the platform (zone-redundant storage, SQL Database).
> - Running copies in several zones protects against a **datacenter** failure; it can add cost for duplicates and data transfer.

## Region pairs and sovereign regions
tags: azure.regions
> - Most regions are **paired** with another region in the **same geography**, usually **at least 300 miles** apart (for example West US with East US).
> - Pair benefits: **one region of each pair is restored first** after a broad outage; **planned updates roll out to one region of a pair at a time**; data stays in the geography (except Brazil South, whose pair is South Central US).
> - Not all services replicate automatically; for many you configure replication yourself.
> - Some newer regions (such as Italy North, Poland Central, Israel Central) **have no pair** and rely on availability zones and geo-redundant storage.
> - **Sovereign regions** are isolated instances of Azure: **Azure Government** for US agencies (screened US personnel), and **Azure in China**, operated by **21Vianet**.

## Resources and resource groups
tags: azure.hierarchy
> - A **resource** is anything you create: a VM, a virtual network, a database.
> - Every resource belongs to **exactly one resource group**; some resources can be moved between groups.
> - Resource groups **cannot be nested** and **cannot be renamed**.
> - Actions on a group apply to everything in it: **deleting the group deletes all its resources**; access granted on the group applies to all its resources.
> - Group resources that share a lifecycle (for example, a temporary dev environment) so they can be removed together.

## Subscriptions
tags: azure.hierarchy
> - You need a **subscription** to use Azure; an Azure account (an identity in Microsoft Entra ID) can have several.
> - A subscription is a **billing boundary** (separate invoices and reports) and an **access control boundary** (policies and access applied per subscription).
> - Common reasons for extra subscriptions: separate environments (dev, test, production), teams or workloads, and cost tracking.
> - The Azure free account gives free access to popular services for 12 months and a credit for the first 30 days; a credit card is used only to verify identity.

## Management groups and the hierarchy
tags: azure.hierarchy
> - **Management groups** sit **above subscriptions** and let you apply governance (Azure Policy, Azure RBAC) to many subscriptions at once.
> - Hierarchy: **tenant root group → management groups → subscriptions → resource groups → resources**. Settings **inherit downward**.
> - Management groups nest up to **six levels** below the root; a directory supports **10,000** management groups.
> - Each management group and subscription has **one parent**.
> - A policy set on a management group applies to every subscription below it and cannot be overridden by a subscription owner.
