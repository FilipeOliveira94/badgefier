---
id: azure-fund-compute-network
title: Azure compute and networking (Azure Fundamentals)
platform: azure
summary: Virtual machines, scale sets, availability sets, Azure Virtual Desktop, containers, Azure Functions and App Service; virtual networks, subnets, peering, Azure DNS, VPN Gateway, ExpressRoute, and public and private endpoints.
verified: 2026-12
---
Compute choices trade control for effort: VMs give the most control, containers sit in the middle, and App Service and Functions leave the platform to Azure.

## Virtual machines and what they need
tags: azure.compute
> - A VM is **IaaS**: full control of the OS, custom software and hosting configuration.
> - Use for dev and test, app hosting, extending a datacenter, disaster recovery and **lift-and-shift** migration.
> - Provisioning a VM means choosing a **size** (cores and RAM), **disks** (storage) and **networking** (virtual network, public IP address, ports), plus the OS image.
> - Size families include general purpose, compute optimized, memory optimized, storage optimized and GPU.

## Scale sets, availability sets and Azure Virtual Desktop
tags: azure.compute
> - **Virtual Machine Scale Sets**: a group of **identical, load-balanced VMs** that scale out or in automatically on demand or on a schedule (up to 1,000 instances). No extra charge beyond the VMs.
> - **Availability sets**: spread VMs across **fault domains** (shared power and network, up to 3) and **update domains** (rebooted together during maintenance, up to 20). No extra charge; two or more VMs in a set qualify for a 99.95% SLA.
> - Availability sets protect within a datacenter; **availability zones** protect against a whole-datacenter failure.
> - **Azure Virtual Desktop**: Windows desktops and apps hosted in Azure and reached from many devices; supports **multi-session** Windows; uses Microsoft Entra ID for access; apps and data stay in Azure instead of the local device.

## Containers
tags: azure.compute
> - Containers package an app and its dependencies; many containers share one host and you **don't manage a guest OS** per container. They start and restart quickly.
> - **Azure Container Instances (ACI)**: fastest, simplest way to run a container; PaaS, no VMs to manage.
> - **Azure Container Apps**: PaaS with built-in **load balancing and scaling**.
> - **Azure Kubernetes Service (AKS)**: **orchestration** for fleets of containers.
> - Containers suit **microservices**: each part (front end, back end, storage) scales and updates on its own.

## Azure Functions and serverless compute
tags: azure.compute
> - **Azure Functions** is **event-driven, serverless** compute: an event (HTTP request, timer, message) wakes the function.
> - Scales automatically; on serverless plans you pay only for the time your code runs.
> - Stateless by default; **Durable Functions** keep state between calls.
> - Best for short pieces of work that finish in seconds.

## Application hosting options
tags: azure.compute
> - **Virtual machines**: most control, most management effort.
> - **Containers**: isolate and manage parts of an app independently.
> - **Azure App Service**: PaaS for **web apps, REST APIs, background jobs (WebJobs) and mobile back ends**, on Windows or Linux, in .NET, Java, Node.js, PHP or Python, with autoscale, load balancing and deployment from GitHub or Azure DevOps.
> - Choose App Service for web-oriented apps when you don't want to manage servers.

## Virtual networks, subnets and peering
tags: azure.networking
> - An **Azure virtual network** lets Azure resources talk to each other, to the internet and to on-premises networks.
> - You define a **private IP address space** and divide it into **subnets**.
> - **Network security groups** allow or deny traffic by source, destination, port and protocol; **route tables** and **user-defined routes** control traffic paths.
> - **Virtual network peering** connects two virtual networks directly; traffic is private on the **Microsoft backbone**, and peered networks can be in **different regions**.
> - **Service endpoints** connect PaaS services such as storage accounts and SQL databases to a virtual network.

## Public and private endpoints
tags: azure.networking
> - A **public endpoint** has a **public IP address** reachable from anywhere on the internet.
> - A **private endpoint** is a network interface with a **private IP address from your virtual network** that connects privately to a service powered by **Azure Private Link**.
> - A private endpoint brings a PaaS service (for example a storage account) into your virtual network; to block public access you also disable it on the service.

## Azure DNS
tags: azure.networking
> - **Azure DNS** hosts DNS domains on Azure's global name servers using **anycast**, so the nearest server answers.
> - Manage records with the same credentials, tools and billing as other Azure resources; protected by Azure RBAC, activity logs and resource locks.
> - Supports **private DNS** domains inside virtual networks and **alias records** that follow an Azure resource's IP address.
> - You **cannot buy a domain name** in Azure DNS; buy it elsewhere and host it here.

## VPN Gateway and ExpressRoute
tags: azure.networking
> - **VPN Gateway** sends **encrypted** traffic over the **public internet**: **site-to-site** (office network to Azure), **point-to-site** (one device to Azure), **network-to-network** (VNet to VNet).
> - One VPN gateway per virtual network; deployed as **active/standby** by default, or **active/active**.
> - **ExpressRoute** is a **private connection through a connectivity provider** that **doesn't cross the public internet**: more reliable, faster, consistent latency.
> - ExpressRoute reaches Azure, Microsoft 365 and Dynamics 365; **Global Reach** links your on-premises sites through ExpressRoute circuits.
> - Even with ExpressRoute, DNS queries and certificate revocation checks still go over the internet. A VPN gateway can be a backup path for ExpressRoute.
