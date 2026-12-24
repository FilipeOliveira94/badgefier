---
id: aws-cp-cloud-concepts
title: Cloud concepts for the AWS Cloud Practitioner
platform: aws
summary: Benefits of the AWS Cloud, cloud economics, the Well-Architected Framework, the Cloud Adoption Framework and migration strategies.
verified: 2026-12
---
Cloud computing is on-demand delivery of IT resources over the internet with pay-as-you-go pricing. The exam asks you to recognise the benefit, pillar, perspective or strategy that a short scenario describes.

## Benefits of the AWS Cloud
tags: aws-cp.concepts
> - The six advantages: trade **fixed expense for variable expense**, benefit from **massive economies of scale**, **stop guessing capacity**, increase **speed and agility**, stop spending money on running data centers, **go global in minutes**.
> - **Elasticity**: capacity grows and shrinks with demand automatically. **Scalability**: the system can handle more load by adding resources.
> - **High availability**: keep running when a component fails, usually by spreading across Availability Zones. **Agility**: new resources in minutes, so experiments are cheap.

| Advantage | What it means in a scenario |
| --- | --- |
| Variable expense | Pay only for what you use, no upfront data center purchase |
| Economies of scale | AWS aggregates usage from many customers, so prices are lower |
| Stop guessing capacity | Scale up or down in minutes instead of buying for the peak |
| Speed and agility | Resources are a click or an API call away |
| Stop running data centers | Staff work on the product, not racking servers |
| Go global in minutes | Deploy to Regions near users for lower latency |

**Deployment models**: *cloud* (all-in, everything runs in the cloud), *hybrid* (cloud connected to existing on-premises systems) and *on-premises* (private cloud, sometimes with cloud-like tools such as AWS Outposts in your own data center).

## Cloud economics
tags: aws-cp.economics, aws-cp.concepts
> - On-premises costs are mostly **fixed and upfront (CapEx)**: hardware, facilities, power, cooling, staff. Cloud costs are mostly **variable (OpEx)**.
> - **Rightsizing**: match instance type and size to the measured workload; turn off what is idle.
> - **Licensing**: **BYOL** reuses licenses you already own (often needs Dedicated Hosts for per-socket or per-core terms); **license-included** builds the license into the hourly price.
> - **Automation** (infrastructure as code, scheduled start and stop) cuts manual work and errors; **economies of scale** lower unit prices over time.

Total cost of ownership comparisons should include the hidden on-premises costs: real estate, power, cooling, hardware refresh, spare capacity bought for peaks, and the people who run it all. Tools such as **AWS Compute Optimizer** and the Cost Explorer rightsizing recommendations point to over-provisioned resources.

## The AWS Well-Architected Framework
tags: aws-cp.wellarch
> - Six pillars: **Operational Excellence**, **Security**, **Reliability**, **Performance Efficiency**, **Cost Optimization**, **Sustainability**.
> - The **AWS Well-Architected Tool** in the console reviews a workload against the pillars.
> - Match the scenario keyword to the pillar: recover from failure → Reliability; right resource type for the load → Performance Efficiency; avoid unneeded spend → Cost Optimization; reduce energy and resource use → Sustainability.

| Pillar | Focus | Typical design principle |
| --- | --- | --- |
| Operational Excellence | Run and monitor systems, improve processes | Safely automate where possible; make frequent, small, reversible changes |
| Security | Protect data, systems and assets | Apply security at all layers; maintain traceability; least privilege |
| Reliability | Recover from failures, meet demand | Automatically recover; scale horizontally; stop guessing capacity |
| Performance Efficiency | Use resources efficiently as demand changes | Deploy closer to customers; use managed services; experiment more often |
| Cost Optimization | Deliver value at the lowest price | Adopt a consumption model; measure business outcomes relative to costs |
| Sustainability | Minimise environmental impact | Maximise utilisation; keep only the data you need |

## The AWS Cloud Adoption Framework (AWS CAF)
tags: aws-cp.migration
> - Six perspectives: **Business**, **People**, **Governance** (business capabilities) and **Platform**, **Security**, **Operations** (technical capabilities).
> - Business outcomes the CAF targets: **reduced business risk**, **improved ESG performance**, **increased revenue**, **increased operational efficiency**.
> - Transformation phases: **Envision**, **Align**, **Launch**, **Scale**.

| Perspective | Concerned with | Typical stakeholders |
| --- | --- | --- |
| Business | Cloud investments support business goals | CEO, CFO, strategy owners |
| People | Culture, skills, organisational change | HR, staffing, leaders |
| Governance | Program management, risk, cost (FinOps) | CIO, program managers |
| Platform | Scalable hybrid cloud platform and architecture | CTO, architects, engineers |
| Security | Confidentiality, integrity, availability of data | CISO, security engineers |
| Operations | Delivering cloud services at agreed levels | IT operations, SRE |

## Migration strategies
tags: aws-cp.migration
> - The seven Rs: **Retire**, **Retain**, **Rehost** (lift and shift), **Relocate** (move a hypervisor estate such as VMware as is), **Repurchase** (move to SaaS), **Replatform** (lift, tinker and shift, for example to a managed database), **Refactor** (re-architect to cloud native).
> - Databases move with **AWS DMS** (keeps the source running and replicates changes) and **AWS SCT** (converts schema between engines).
> - Discovery and planning for new projects: **AWS Transform** (Migration Hub and Application Discovery Service are closed to new customers).

| Strategy | Example |
| --- | --- |
| Rehost | Copy servers to EC2 unchanged |
| Replatform | Move a self-managed database to Amazon RDS |
| Repurchase | Replace an on-premises CRM with a SaaS product |
| Refactor | Rewrite a monolith as Lambda functions and containers |
| Retire | Switch off an application nobody uses |
| Retain | Keep an application on premises for now |

Database replication (for example DMS ongoing replication) lets a migration cut over with minimal downtime.
