---
id: gcp-ace-operations
title: Monitoring, logging and operations for cloud engineers
platform: gcp
summary: Cloud Monitoring alerts, uptime checks and custom metrics; Cloud Logging buckets, Log Router sinks, Observability Analytics and audit logs; VPC Flow Logs and firewall logs; Ops Agent and Managed Service for Prometheus; diagnostics, Personalized Service Health, Active Assist, Cloud Hub and Gemini Cloud Assist.
verified: 2026-12
---
Operations questions ask **which tool shows the problem** and **where data goes**: metrics to Cloud Monitoring, logs to Cloud Logging buckets, exports through sinks.

## Alerting and uptime checks
tags: gcp.monitoring
> - An **alerting policy** has **conditions** (metric threshold, metric absence, PromQL, or log-based), **notification channels** (email, SMS, Slack, PagerDuty, Pub/Sub, webhooks) and optional **documentation**.
> - **Uptime checks** probe HTTP, HTTPS or TCP endpoints from several regions; private uptime checks reach internal resources. Alert on failures.
> - A **metrics scope** lets one **scoping project** chart and alert on metrics from many projects.
> - Dashboards: predefined per service plus custom dashboards.

## Custom and log-based metrics
tags: gcp.monitoring
> - **User-defined (custom) metrics** start with `custom.googleapis.com/`; write them with **OpenTelemetry** (recommended) or the Cloud Monitoring API.
> - **Log-based metrics**: **counter** (count matching entries, for example errors) or **distribution** (values extracted from logs, for example latency). Usable in charts and alerts.
> - Prometheus metrics from apps go through **Managed Service for Prometheus**.

## Cloud Logging: buckets, sinks and the Log Router
tags: gcp.logging, gcp.monitoring
> - Every project has two buckets: **_Required** (Admin Activity and System Event audit logs, **400 days**, can't change) and **_Default** (everything else, **30 days**, configurable 1–3650 days).
> - The **Log Router** sends entries through **sinks**: destinations are a **log bucket**, **BigQuery**, **Cloud Storage**, **Pub/Sub** (third-party or on-premises tools) or another project.
> - **Exclusion filters** drop noisy logs to save cost (excluded logs aren't stored); the `_Required` sink can't be changed.
> - **Aggregated sinks** at the organization or folder level (include children) centralize logs from many projects.
> - The sink's **writer identity** (a service account) needs write access on the destination.

## Viewing and analyzing logs
tags: gcp.logging
> - **Logs Explorer**: filter with the Logging query language (resource type, severity, log name, labels, text), open an entry to see its full JSON payload.
> - **Observability Analytics** (formerly Log Analytics): upgrade a log bucket to query logs with **SQL** and optionally link a BigQuery dataset.
> - `gcloud logging read 'severity>=ERROR AND resource.type="gce_instance"' --limit=20`.

## Audit logs, flow logs and firewall logs
tags: gcp.logging, gcp.security
> - **Cloud Audit Logs**: **Admin Activity** and **System Event** (always on), **Data Access** (off by default except BigQuery; enable per service in the IAM audit config), **Policy Denied**.
> - **VPC Flow Logs**: sampled connection records; enable on a **subnet** (or VPC network, VLAN attachment, VPN tunnel, organization). For troubleshooting and security analysis.
> - **Firewall Rules Logging**: enable per rule to see which connections the rule allowed or denied.

## Agents and Managed Prometheus
tags: gcp.monitoring
> - **Ops Agent** on Compute Engine collects **logs** (Fluent Bit) and **metrics** (OpenTelemetry), including **memory and disk usage**, which the hypervisor can't see. Install on fleets with **agent policies**.
> - **Google Cloud Managed Service for Prometheus**: managed collection on GKE (recommended), PromQL in Cloud Monitoring, Grafana compatible, **24 months** retention.

## Diagnostics and service health
tags: gcp.monitoring
> - **Cloud Trace**: request latency across services (spans). **Cloud Profiler**: continuous CPU and heap profiling in production. **Error Reporting** groups application errors.
> - **Query Insights** (Cloud SQL, AlloyDB): which queries and users drive load; **index advisor** suggests indexes.
> - **Personalized Service Health**: Google Cloud incidents that affect **your** projects, with alerts and an API; broader than checking the public status page.

## Optimization: Active Assist, Cloud Hub and Gemini Cloud Assist
tags: gcp.monitoring, gcp.cost
> - **Active Assist** recommenders: idle VMs, VM rightsizing, idle disks and IP addresses, IAM role recommendations, committed use discounts.
> - **Cloud Hub**: one place per project or App Hub application for deployments, health (alerts, incidents), maintenance, optimization (cost, low utilization), quotas and support cases.
> - **Gemini Cloud Assist**: natural-language help in the console; **investigations** look at logs, metrics and config changes to find a root cause, and it can analyze costs.
