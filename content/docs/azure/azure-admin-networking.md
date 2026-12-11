---
id: azure-admin-networking
title: Virtual networks, secure access, DNS and load balancing (Azure Administrator)
platform: azure
summary: VNets and subnets, peering, public IPs, user-defined routes, connectivity troubleshooting, NSGs and ASGs, Azure Bastion, service endpoints, private endpoints, Azure DNS public and private zones, and Azure Load Balancer.
verified: 2026-12
---
Networking questions are usually "why can't A reach B" or "which feature gives private access". Work through them in order: address space and peering, routes, NSG rules, then name resolution.

## Virtual networks and subnets
tags: azure.admin-vnet
> - A **VNet** has one or more address spaces (private ranges such as 10.0.0.0/16); **subnets** carve it up. A VNet lives in one region and one subscription.
> - Azure **reserves five addresses** in every subnet (network, gateway, two for DNS, broadcast): a /29 has 3 usable addresses.
> - Some services need a **dedicated subnet** with a fixed name: `GatewaySubnet` (VPN/ExpressRoute), `AzureBastionSubnet` (/26 or larger), `AzureFirewallSubnet`.
> - VMs get **private IPs** dynamically by default; set a NIC's IP to **static** to keep it. Plan address spaces so they **don't overlap** with peered VNets or on-premises.

## Virtual network peering
tags: azure.admin-vnet
> - Peering connects two VNets over the Microsoft backbone, in the same region or across regions (**global peering**); address spaces must **not overlap**.
> - It must exist on **both sides** to be **Connected**; status **Initiated** means only one side was created.
> - Peering is **not transitive**: A-B and B-C doesn't let A reach C. Peer A and C directly, or route through an NVA or gateway in the hub (with **allow forwarded traffic** and UDRs).
> - **Gateway transit**: the hub allows it, and the spoke enables **use remote gateways**, so spokes share the hub's VPN gateway.

**Network Contributor** is the built-in role for creating peerings. Peered VNets can be in different subscriptions or tenants.

## Public IP addresses
tags: azure.admin-vnet
> - **Standard** SKU: **static** allocation only, zone-redundant in zonal regions, **secure by default** (inbound closed until an NSG allows it).
> - **Basic** public IPs were **retired on 30 September 2025**; upgrade any that remain.
> - A static IP keeps its address until you delete the resource; you can't choose the specific address.
> - Public IP prefixes give a contiguous block of addresses.

## Routing and user-defined routes
tags: azure.admin-vnet
> - Every subnet gets **system routes** (VNet, peering, 0.0.0.0/0 to Internet). **Route tables** with **user-defined routes** override them.
> - Next hop types: **Virtual appliance** (an NVA's IP, e.g. a firewall), **Virtual network gateway**, **Virtual network**, **Internet**, **None** (drop).
> - Route selection: **longest prefix match** first; on equal prefixes, UDR beats BGP beats system routes.
> - A subnet has **zero or one** route table; one route table can serve many subnets. Up to 400 routes per table.

To force internet traffic through a firewall: route table with `0.0.0.0/0` next hop Virtual appliance to the firewall's private IP, associated with the workload subnets (not with GatewaySubnet). The NVA's NIC needs **IP forwarding** enabled.

## Troubleshooting connectivity
tags: azure.admin-vnet, azure.admin-monitor
> - **IP flow verify**: is a packet to or from a VM allowed or denied, and by which NSG rule.
> - **Next hop**: which route and next hop type a VM uses for a destination (catches UDRs sending traffic to the wrong place).
> - **Effective security rules** and **effective routes** on a NIC show the combined result of all NSGs and route tables.
> - **Connection troubleshoot**: a one-off test from a VM to a host and port, showing the hop where it fails.

Common causes: overlapping address space (peering won't create), peering only on one side, an NSG deny with a lower priority number, a UDR to a stopped NVA, or DNS resolving the public instead of the private IP.

## Network security groups and application security groups
tags: azure.admin-netsec
> - An **NSG** holds allow or deny rules on source, source port, destination, destination port and protocol, evaluated by **priority** (100 to 4096, **lower number first**); the first match wins.
> - Default rules (65000+) allow VNet traffic and Azure Load Balancer probes in, deny other inbound, and allow outbound to the internet.
> - An NSG can be on a **subnet** and on a **NIC**: inbound traffic is checked by the subnet NSG then the NIC NSG, outbound the other way; **both must allow** it.
> - **Application security groups** group NICs by role (web, app, db) so rules can say "from asg-web to asg-db on 1433" instead of listing IPs; all NICs in an ASG must be in the **same VNet**.

NSGs are stateful: return traffic for an allowed flow is allowed automatically. Use **service tags** (`Internet`, `VirtualNetwork`, `AzureLoadBalancer`, `Storage`, `Sql`) instead of IP ranges for Azure services.

## Azure Bastion
tags: azure.admin-netsec
> - Bastion gives RDP and SSH to VMs from the portal over TLS 443; VMs need **no public IP**.
> - Dedicated SKUs need a subnet named **AzureBastionSubnet**, **/26 or larger**. The **Developer** SKU is free, has no subnet, one connection at a time.
> - **Standard** adds native client (Azure CLI), IP-based connection, shareable links and host scaling; **Premium** adds session recording and private-only deployment.
> - You can upgrade a SKU but not downgrade. Basic and higher can reach VMs in **peered** VNets.

## Service endpoints and private endpoints
tags: azure.admin-netsec
> - **Service endpoint**: enabled on a **subnet** for a service (e.g. `Microsoft.Storage`, `Microsoft.Sql`); traffic goes over the backbone with the subnet's identity, and the service firewall can then allow that subnet. The service keeps its **public IP**.
> - **Private endpoint**: a NIC with a **private IP** from your subnet mapped to **one resource** (and sub-resource such as blob or file); reachable from peered VNets and on-premises over VPN or ExpressRoute.
> - Private endpoints need DNS: a **private DNS zone** such as `privatelink.blob.core.windows.net` linked to the VNet, so the normal name resolves to the private IP.
> - A private endpoint doesn't block public access by itself: also disable public network access or set firewall rules on the service.

Choose service endpoints for a simple, free way to lock a PaaS firewall to subnets in the same VNet; choose private endpoints when on-premises clients need private access, or to avoid any public exposure.

## Azure DNS
tags: azure.admin-dns-lb
> - **Public DNS zones** host a domain's records on Azure name servers; **delegate** the domain by setting the **NS** records at the registrar (or parent zone) to the four Azure name servers.
> - Record types: A, AAAA, CNAME, MX, TXT, NS, SOA, SRV, CAA, PTR; **alias records** point an A/AAAA/CNAME at an Azure resource (public IP, Front Door, Traffic Manager) and follow its changes, including at the zone apex.
> - **Private DNS zones** resolve names inside VNets; a **virtual network link** lets a VNet query the zone; with **autoregistration** VMs' records are created automatically.
> - A VNet can autoregister in only **one** private zone but can resolve from many; a zone can be linked to many VNets.

By default VMs use Azure-provided DNS (168.63.129.16). A child zone (e.g. `partners.contoso.com`) is delegated by adding NS records in the parent zone.

## Azure Load Balancer
tags: azure.admin-dns-lb
> - Layer 4 (TCP/UDP) load balancer: **public** (public frontend IP) or **internal** (private frontend IP); **Standard** SKU (Basic retired September 2025).
> - Parts: **frontend IP**, **backend pool** (NICs or IPs in one VNet), **health probe** (TCP, HTTP, HTTPS), **load-balancing rule** (frontend port to backend port), **inbound NAT rule** (one port to one VM), **outbound rule** (SNAT).
> - Distribution is a 5-tuple hash by default; **session persistence** can be Client IP or Client IP and protocol.
> - Standard LB is **secure by default**: backends need an NSG that allows the client traffic.

Troubleshooting: an instance gets no traffic when its **health probe fails** (app not listening, wrong path or port, guest firewall, or an NSG blocking the probe source **168.63.129.16**, the `AzureLoadBalancer` tag). Use the **Health Probe Status** and **Data Path Availability** metrics. For HTTP routing by path or a web application firewall use Application Gateway or Front Door instead.
