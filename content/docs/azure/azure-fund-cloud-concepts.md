---
id: azure-fund-cloud-concepts
title: Cloud concepts (Azure Fundamentals)
platform: azure
summary: What cloud computing is, the shared responsibility model, public, private, hybrid and multicloud, the consumption-based model, pricing models, serverless, cloud benefits and IaaS, PaaS and SaaS.
verified: 2026-12
---
The cloud concepts domain is vendor-neutral in spirit: it asks what the cloud is, who is responsible for what, how you pay and why organisations move. Azure examples make the ideas concrete.

## What cloud computing is
tags: azure.cloud-concepts
> - Cloud computing is the **delivery of computing services over the internet**: compute, storage, databases, networking, and higher-level services such as AI and IoT.
> - You **rent** capacity instead of building a datacenter, so you can grow quickly and shrink afterwards.
> - Global reach: place workloads near users and spread them across regions for resilience.

A traditional datacenter is limited by the hardware you bought. In the cloud, capacity for a seasonal launch can be added in minutes and released when the season ends, so spending follows real demand.

## The shared responsibility model
tags: azure.cloud-concepts
> - The **provider always** owns the physical datacenter, physical network and physical hosts (power, cooling, physical security).
> - The **customer always** owns their **data**, the **devices** allowed to connect, and the **accounts and identities** of people, services and devices.
> - Operating systems, network controls, applications and identity infrastructure **vary by service type**.
> - **IaaS** leaves the most to the customer; **PaaS** splits it; **SaaS** leaves the most with the provider.

| Responsibility | On-premises | IaaS | PaaS | SaaS |
| --- | --- | --- | --- | --- |
| Data, devices, accounts | Customer | Customer | Customer | Customer |
| Applications | Customer | Customer | Shared | Provider |
| Operating system | Customer | Customer | Provider | Provider |
| Physical hosts, network, datacenter | Customer | Provider | Provider | Provider |

Example: with SQL Server on a VM (IaaS) you patch the OS and database engine; with a managed cloud database (PaaS) the provider patches it, but the data you load is still yours to protect.

## Cloud models
tags: azure.cloud-models
> - **Public cloud**: run by a third-party provider, available to anyone; no capital spend to scale, quick provisioning, pay for what you use, less control over hardware.
> - **Private cloud**: used by **one organisation**, on-site or in a dedicated datacenter; full control, but you buy and maintain the hardware.
> - **Hybrid cloud**: public and private clouds connected; burst into public cloud for peaks, keep regulated workloads private.
> - **Multicloud**: **two or more public cloud providers**, each managed separately.
> - **Azure Arc** manages resources across all of these; **Azure VMware Solution** runs VMware workloads in Azure.

Typical use cases:

| Need | Model |
| --- | --- |
| A start-up wants to launch without buying servers | Public |
| Data must stay in hardware the organisation controls | Private |
| Keep a regulated database on-premises, burst web servers to the cloud | Hybrid |
| Use one provider's AI service and another's analytics, or move between providers | Multicloud |

## Consumption-based model and pricing models
tags: azure.pricing-models
> - **Consumption-based**: pay only for what you use; no upfront hardware, no idle capacity, add or release resources with demand.
> - **CapEx** = up-front spending on physical infrastructure; **OpEx** = spending on services over time. Cloud spending is **OpEx**.
> - **Pay-as-you-go**: no commitment, billed for what you use each billing cycle.
> - **Reservations**: commit to specific capacity for **1 or 3 years** for a discount; best for stable, predictable workloads.
> - **Azure savings plan for compute**: commit to an **hourly spend** for 1 or 3 years; discount applies across eligible compute services; more flexible than reservations.
> - **Spot VMs**: unused capacity at a low price that Azure can **evict**; only for interruptible work such as batch or test jobs.

Choosing a pricing model:

| Workload | Good fit |
| --- | --- |
| Short or unpredictable use, or a proof of concept | Pay-as-you-go |
| A database server running 24/7 on the same VM size for years | Reservation |
| Steady compute spend that moves between VMs, App Service and Functions | Savings plan for compute |
| Rendering or batch jobs that can restart | Spot |

## Serverless
tags: azure.pricing-models
> - **Serverless**: the provider runs and scales the servers; you deploy code or containers and **pay only when it runs**.
> - Event-driven: a trigger (HTTP request, timer, queue message) starts the work.
> - Azure examples: **Azure Functions** (code), **Azure Logic Apps** (low-code workflows with connectors), **Azure Container Apps** (serverless containers).
> - Serverless does not mean there are no servers; it means you don't manage them.

With Logic Apps and Functions, no consumption means no charge. Serverless fits spiky or occasional workloads; a constant heavy load is often cheaper on reserved capacity.

## Benefits: high availability and scalability
tags: azure.cloud-benefits
> - **High availability**: keep a service running despite disruptions; Azure states uptime guarantees in each service's **SLA**.
> - **Scalability**: adjust resources to meet demand, and pay less when demand drops.
> - **Vertical scaling** (scale up or down): more or less CPU and RAM on the same resource.
> - **Horizontal scaling** (scale out or in): more or fewer instances such as VMs or containers.

## Benefits: reliability and predictability
tags: azure.cloud-benefits
> - **Reliability**: the ability to **recover from failures and keep working**; a pillar of the Azure Well-Architected Framework.
> - **Performance predictability**: autoscaling, load balancing and high availability keep the user experience steady.
> - **Cost predictability**: track usage in real time, forecast spend, estimate with the pricing calculator.

Because Azure has regions worldwide, a workload can be designed to keep running, or fail over, when one location has a problem.

## Benefits: security, governance and manageability
tags: azure.cloud-benefits
> - **Governance**: templates and policies keep deployments within standards; cloud auditing flags non-compliant resources.
> - **Security**: IaaS gives maximum control (you patch the OS); PaaS and SaaS patch for you; providers absorb large **DDoS** attacks.
> - **Management of the cloud**: autoscale, deploy from templates, monitor health and replace failed resources, alert on metrics.
> - **Management in the cloud**: manage through the **portal, CLI, APIs or PowerShell**.

## Cloud service types: IaaS, PaaS and SaaS
tags: azure.service-types
> - **IaaS**: rent hardware (VMs, disks, networks); you manage the OS, patches, network configuration and software. Most control, most responsibility. Use for **lift-and-shift** and fast **dev/test** environments.
> - **PaaS**: the provider manages OS, middleware and runtime; you bring **code, data and access**. Use as a **development framework** and for **analytics or BI**.
> - **SaaS**: a finished application you use (email, productivity, finance); you manage **data, users and devices**. Least flexible, least effort.

| Example | Type |
| --- | --- |
| Azure Virtual Machines | IaaS |
| Azure App Service, Azure SQL Database, Azure Functions | PaaS |
| Microsoft 365, Outlook email | SaaS |
