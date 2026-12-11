---
id: gcp-ace-networking
title: VPC networking for cloud engineers
platform: gcp
summary: VPC modes and subnets, Shared VPC and peering, VPC firewall rules and Cloud NGFW policies with secure tags, routes, static IPs, Cloud NAT, Cloud DNS, Private Google Access, hybrid connectivity, load balancer choice and Network Service Tiers.
verified: 2026-12
---
A **VPC network is global**; **subnets are regional**. Most networking questions ask which object to configure (subnet, firewall rule, route, NAT gateway, load balancer) and with which scope.

## VPC networks and subnets
tags: gcp.networking
> - **Auto mode**: one subnet per region from `10.128.0.0/9` (/20 each), created automatically. **Custom mode**: you create only the subnets you need; recommended for production. Auto can be converted to custom, not back.
> - Subnet **primary IPv4 range can be expanded** (`gcloud compute networks subnets expand-ip-range --prefix-length=...`) but **not shrunk**.
> - **Secondary ranges** are used for alias IPs (GKE Pods and Services).
> - **Private Google Access** is a **subnet** setting that lets VMs with only internal IPs reach Google APIs.

Create: `gcloud compute networks create prod-vpc --subnet-mode=custom` then `gcloud compute networks subnets create web --network=prod-vpc --region=europe-west1 --range=10.10.0.0/24`.

## Shared VPC and VPC Network Peering
tags: gcp.networking
> - **Shared VPC**: a **host project** owns the network; **service projects** create resources in its subnets. Granted by a **Shared VPC Admin**; developers get **Compute Network User** on the host project or on specific subnets. A service project attaches to one host.
> - **VPC Network Peering** connects two VPCs (same or different orgs) with internal IPs. **Not transitive**, ranges **can't overlap**, both sides must create the peering, firewall rules are **not** shared.
> - Use Shared VPC for central network control inside one organization; peering to connect separately administered networks.

## VPC firewall rules
tags: gcp.networking
> - Stateful rules with **direction**, **priority** (0–65535, lower wins, default 1000), **action** allow/deny, **targets** and **source/destination**.
> - **Implied rules**: deny all ingress, allow all egress (lowest priority). The `default` network adds rules such as `default-allow-ssh`, `default-allow-rdp`, `default-allow-icmp`, `default-allow-internal`.
> - Targets: all instances, **network tags** or **service accounts** (you can't mix tags and service accounts in one rule). Service accounts are harder to change than tags, so they're safer for security boundaries.
> - At equal priority, **deny beats allow**.

Example: `gcloud compute firewall-rules create allow-web --network=prod-vpc --allow=tcp:443 --target-tags=web --source-ranges=0.0.0.0/0`.

## Cloud NGFW firewall policies and secure tags
tags: gcp.networking, gcp.security
> - **Cloud Next Generation Firewall (Cloud NGFW)** includes VPC firewall rules and **firewall policies**: **hierarchical** (organization or folder), **global network** and **regional network** policies.
> - Hierarchical policies are evaluated first; a rule can **allow**, **deny** or **goto_next** (hand off to the next level).
> - **Secure tags** (Resource Manager tags with purpose `GCE_FIREWALL`) are **IAM-controlled** and work in firewall **policies**; **network tags** have no access control and work only in VPC firewall rules.
> - Tiers: Essentials, Standard (FQDN, geolocation, threat intelligence objects) and Enterprise (intrusion prevention).
> - **Firewall Rules Logging** records allowed or denied connections per rule.

## Routes, static IPs and Cloud DNS
tags: gcp.networking
> - **Custom static routes** send a destination range to a next hop (VM, internal passthrough Network Load Balancer, VPN tunnel, internet gateway); scope them with **network tags**; lower priority value wins. Dynamic routes come from **Cloud Router** (BGP).
> - **Reserve static IPs**: external regional (VMs, regional LBs) or global (global LBs); you can **promote an ephemeral** IP to static. Reserved but unused addresses are charged. Internal IPs can also be reserved.
> - **Cloud DNS**: **public zones** (internet) and **private zones** (visible to authorized VPC networks), plus forwarding and peering zones and DNSSEC.

## Cloud NAT
tags: gcp.networking
> - **Public NAT** gives VMs and GKE nodes **without external IPs** outbound internet access; no inbound connections.
> - **Regional**, configured on a **Cloud Router**; choose which subnets it serves.
> - NAT IPs can be **automatic** or **manual** (fixed addresses that a partner can allowlist).
> - **Private NAT** translates between private networks, for example overlapping ranges.

## Hybrid connectivity
tags: gcp.networking
> - **HA VPN**: IPsec over the internet, two interfaces and **99.99% SLA** with dynamic routing (BGP on **Cloud Router**); each tunnel carries a few Gbps. Classic VPN is legacy (99.9%).
> - **Dedicated Interconnect**: your own physical links at a colocation facility (10 or 100 Gbps circuits). **Partner Interconnect**: through a service provider, smaller capacities. **Cross-Cloud Interconnect**: to another cloud.
> - Interconnect traffic is not encrypted by default; add MACsec or HA VPN over Interconnect.

| Need | Pick |
|---|---|
| Quick encrypted link, modest bandwidth | HA VPN |
| Tens of Gbps, own equipment in a colocation site | Dedicated Interconnect |
| Private link, no presence in a colocation site | Partner Interconnect |

## Choosing a load balancer
tags: gcp.networking
> - **Application Load Balancer** (HTTP/HTTPS, layer 7, proxy): URL maps, host and path routing, TLS termination, Cloud CDN and Cloud Armor. Global external for worldwide users with one anycast IP.
> - **Proxy Network Load Balancer**: TCP (optional TLS offload) through proxies.
> - **Passthrough Network Load Balancer**: TCP, **UDP** and other protocols, regional, **preserves client source IP**; backends see the original packets.
> - **Internal** variants serve clients inside the VPC (or connected networks) on an internal IP.

| Need | Pick |
|---|---|
| Global HTTPS site with path-based routing | Global external Application LB |
| UDP game servers in one region | External passthrough Network LB |
| Private HTTP microservices inside the VPC | Internal Application LB |
| Internal TCP database tier | Internal passthrough Network LB |

## Network Service Tiers
tags: gcp.networking, gcp.cost
> - **Premium Tier** (default): traffic rides Google's global backbone; required for **global** external load balancers.
> - **Standard Tier**: traffic uses the public internet closer to the region; cheaper, **regional** only.
> - Set per project default or per resource (IP address, forwarding rule).
