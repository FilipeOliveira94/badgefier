---
id: gcp-cdl-operations
title: Scaling with Google Cloud operations (Cloud Digital Leader)
platform: gcp
summary: Cloud costs and financial governance (CapEx and OpEx, TCO, FinOps, resource hierarchy, quotas, budgets, billing reports, Spot VMs, Dynamic Workload Scheduler) and modern operations (observability, reliability, resilience, SLIs, SLOs and SLAs).
verified: 2026-12
---
This is the smallest exam section (about 10%). Expect questions on who controls cloud spend and how, and on reliability vocabulary.

## CapEx, OpEx and TCO
tags: gcp.cdl-cost
> - **CapEx (capital expenditure)**: large up-front purchases (servers, data centers), sized for peak demand.
> - **OpEx (operational expenditure)**: ongoing pay-as-you-go spending; the cloud shifts IT from CapEx to OpEx.
> - **TCO (total cost of ownership)**: all costs over time, including power, space, staff, maintenance and idle capacity, not just the purchase price.
> - Cloud lowers TCO when capacity follows demand, but spend becomes **variable**, so it needs active management.

## Cloud financial governance (FinOps)
tags: gcp.cdl-cost
> - **FinOps** brings finance, technology and business teams together so that **engineers own their cloud costs** and decisions balance speed, cost and quality.
> - Cost control needs **people** (clear owners, a central team), **process** (budgets, reviews, forecasting) and **technology** (billing reports, budgets, recommendations).
> - Google Cloud cost tools: Cloud Billing reports, budgets and alerts, billing export to BigQuery, recommendations, and Cost Anomaly Detection.

## Resource hierarchy
tags: gcp.cdl-cost, gcp.resources
> - **Organization node** (the company) → **folders** (departments, environments) → **projects** → **resources**.
> - Policies and access set at a higher level are **inherited** by everything below.
> - Benefits: **access control**, **inheritance and propagation** of policies, **security and compliance** by design, and **visibility and auditing** of costs per project or folder.

## Controlling consumption
tags: gcp.cdl-cost, gcp.billing
> - **Resource quota policies** cap how much of a resource a project can use, preventing runaway usage.
> - **Budget threshold rules** send alerts when spend reaches set percentages (actual or forecast); a budget **alerts, it does not stop spending** by itself.
> - **Cloud Billing reports** visualize spend by project, service, label and time, with forecasts.
> - **Spot VMs**: deep discounts for interruptible work. **Dynamic Workload Scheduler**: obtains GPUs and TPUs for AI jobs when capacity is available (flex-start) or for a reserved time window, so you pay only for what you run.
> - **Committed use discounts** lower prices for predictable, steady use.

## Observability tools
tags: gcp.cdl-ops, gcp.monitoring
> - **Google Cloud Observability** (formerly the operations suite) is the family of tools below.
> - **Cloud Monitoring**: metrics, dashboards, uptime checks and alerts.
> - **Cloud Logging**: collects, stores and searches logs.
> - **Cloud Trace**: shows **latency** of requests as they pass through services.
> - **Cloud Profiler**: shows which **code** uses the most CPU and memory.
> - **Error Reporting**: groups and counts application **errors and crashes**.

## Reliability and resilience
tags: gcp.cdl-ops, gcp.reliability
> - **Operational excellence**: running and improving workloads efficiently. **Reliability**: the system does what users expect, consistently. **High availability**: the system stays up despite failures.
> - Resilient design uses **redundancy** (several instances or zones), **replication** of data across zones or regions, **scalable infrastructure** and **backups** tested by restoring.
> - Disaster recovery targets: **RTO** (how fast to recover) and **RPO** (how much data loss is acceptable).
> - The four **golden signals** to watch: **latency**, **traffic**, **errors** and **saturation** (how full the system is).

## DevOps and SRE measures
tags: gcp.cdl-ops
> - **SLI (service level indicator)**: a measurement, for example the share of requests served successfully.
> - **SLO (service level objective)**: the target for an SLI, for example 99.9% over 30 days.
> - **SLA (service level agreement)**: a **contract** with customers that states consequences (such as credits) if a level is missed.
> - **Error budget** = 100% minus the SLO: the room for failure that teams can spend on releasing changes.
> - **SRE (site reliability engineering)** applies software engineering to operations; **DevOps** joins development and operations to ship small changes often. **Blameless postmortems** focus on fixing causes.
