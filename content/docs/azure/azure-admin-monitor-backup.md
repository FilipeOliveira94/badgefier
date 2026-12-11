---
id: azure-admin-monitor-backup
title: Azure Monitor, Network Watcher, Backup and Site Recovery (Azure Administrator)
platform: azure
summary: Metrics, activity log, diagnostic settings and Log Analytics queries, alert rules, action groups and alert processing rules, Insights and Network Watcher, Recovery Services and Backup vaults, backup policies, restores, Site Recovery failover and backup alerts and reports.
verified: 2026-12
---
Monitoring questions test where data lives and how long it stays; backup questions test which vault protects what and what each restore option does.

## Metrics, logs and diagnostic settings
tags: azure.admin-monitor
> - **Platform metrics** are collected automatically every minute and kept **93 days**; a metrics explorer chart shows up to 30 days at a time.
> - The **activity log** records control-plane operations (who created, changed, deleted or started what) per subscription and keeps them **90 days**.
> - **Resource logs** (data-plane detail, e.g. blob reads) are not collected until you add a **diagnostic setting**, which sends logs and metrics to a **Log Analytics workspace**, **storage account** or **event hub**.
> - Guest OS data (memory, event logs, syslog) needs the **Azure Monitor Agent** with a **data collection rule**; the Log Analytics agent was retired in August 2024.

Send the activity log to a Log Analytics workspace to keep it longer and query it with other logs. Diagnostic settings can be applied at scale with built-in Azure Policy definitions.

## Querying logs with KQL
tags: azure.admin-monitor
> - Log Analytics uses **Kusto Query Language**: start with a table, then pipe operators: `where`, `project`, `summarize ... by`, `extend`, `sort by`, `take`, `render`.
> - Time filters: `where TimeGenerated > ago(1h)`; group in time buckets with `summarize count() by bin(TimeGenerated, 5m)`.
> - Common tables: `AzureActivity` (activity log), `Heartbeat`, `Perf`, `Event`, `Syslog`, `InsightsMetrics`, `AzureDiagnostics` or resource-specific tables such as `StorageBlobLogs`.
> - A **log search alert** runs a saved query on a schedule and fires on the result count or a measured value.

Example: `Heartbeat | summarize LastSeen = max(TimeGenerated) by Computer | where LastSeen < ago(15m)` lists machines that stopped reporting.

## Alerts, action groups and alert processing rules
tags: azure.admin-monitor
> - **Alert rule types**: **metric** (threshold or dynamic thresholds on a metric), **log search** (KQL), **activity log** (e.g. a VM was deleted, Service Health, Resource Health).
> - An **action group** says who to notify and what to run: email, SMS, push, voice, Azure Function, Logic App, webhook, Automation runbook, ITSM. One action group can be reused by many rules.
> - **Alert processing rules** change fired alerts: **suppress notifications** during a maintenance window (one-time or recurring schedule) or **add action groups** at scale. Suppressed alerts are still recorded.
> - Alert **severity** runs from Sev 0 (critical) to Sev 4 (verbose).

Use an alert processing rule rather than disabling alert rules for planned maintenance. To be told when a VM is deleted, use an activity log alert on the delete operation.

## Insights and Network Watcher
tags: azure.admin-monitor
> - **VM insights**: onboards the Azure Monitor Agent with a predefined DCR and gives performance charts across VMs. The **Map** of processes and connections (Dependency agent) is deprecated, retires on 30 June 2028 and no longer onboards new VMs from the portal.
> - **Storage insights**: capacity, availability, transactions, latency and errors across storage accounts from platform metrics, no setup.
> - **Network insights**: health and topology of network resources; **Network Watcher** tools: IP flow verify, NSG diagnostics, next hop, effective security rules, connection troubleshoot, packet capture, VPN troubleshoot, **flow logs**, traffic analytics.
> - **Connection monitor** tests reachability and latency between endpoints continuously and can alert; **connection troubleshoot** is a one-off check.

Network Watcher is enabled automatically per region when you create a VNet. **NSG flow logs** retire on 30 September 2027 and can no longer be created; use **virtual network flow logs**.

## Vaults and backup policies
tags: azure.admin-backup
> - **Recovery Services vault**: Azure VMs, SQL Server and SAP HANA in VMs, **Azure Files**, on-premises with the MARS agent, Azure Backup Server and DPM. Also used by **Site Recovery**.
> - **Backup vault**: **Azure Disks**, **Azure Blobs**, Azure Database for PostgreSQL, AKS.
> - Create the vault in the **same region** as the resources it protects; set its **storage redundancy** (LRS, ZRS, GRS) **before** protecting the first item. **Cross Region Restore** needs a GRS vault.
> - A **backup policy** sets schedule and retention (daily, weekly, monthly, yearly). VM **Enhanced** policy: backups every 4 to 24 hours, 1 to 30 days of instant restore snapshots, required for Premium SSD v2 and Ultra disks; you can't go back to Standard.

**Soft delete** keeps deleted backup data for 14 more days at no cost (enhanced soft delete makes it configurable and can make it always-on). **Immutable vaults** and **multi-user authorization** guard against malicious deletion. A vault can be up to 500 per region per subscription.

## Backup and restore operations
tags: azure.admin-backup
> - Enable VM backup from the VM (**Backup** blade) or the vault; take an on-demand backup with **Backup now** and its own retention.
> - VM restore options: **create a new VM**, **restore disks** (then attach or build a VM from them), **replace existing** disks, or **file recovery** (mount a recovery point to copy files).
> - Azure Files restore: whole share or individual files and folders, to the original or an alternate location (the vaulted tier currently restores whole shares only).
> - Before deleting a VM's backups you must **stop protection**; choose to retain or delete existing data.

Instant restore uses snapshots kept close to the VM for fast restores; older points come from the vault tier.

## Site Recovery
tags: azure.admin-backup
> - Site Recovery **replicates** Azure VMs continuously to a **secondary region**; the Recovery Services vault for replication goes in any region **except the source** (usually the target region).
> - **Test failover** creates VMs in an isolated network to check your plan without touching production; clean it up afterwards.
> - **Failover** picks a recovery point: **Latest** (lowest RPO), **Latest processed** (lowest RTO), **Latest app-consistent**, or **Custom**; optionally shut down source VMs first.
> - After failover: **Commit** (removes other recovery points), **Re-protect** (replicate back to the primary), then **fail back** when ready.

**Recovery plans** group VMs and order their failover, with scripts or manual steps between groups.

## Backup alerts and reports
tags: azure.admin-backup, azure.admin-monitor
> - Azure Backup raises **built-in Azure Monitor alerts** (e.g. backup failure, security events such as deleting data); route them with **alert processing rules** and **action groups**.
> - **Backup reports** read vault data sent by **diagnostic settings** to a **Log Analytics workspace**; configure that first, then use the report workbooks for jobs, usage, policy and optimization.
> - **Backup jobs** and **Backup items** views show status per vault; Azure Advisor flags VMs that aren't backed up.
