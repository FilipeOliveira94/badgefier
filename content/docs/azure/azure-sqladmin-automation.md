---
id: azure-sqladmin-automation
title: Automating Azure SQL administration
platform: azure
summary: SQL Server Agent jobs, schedules, operators, alerts and Database Mail (including Managed Instance limits), deploying Azure SQL with ARM, Bicep, Azure PowerShell and the Azure CLI, deployment troubleshooting, elastic jobs, Azure Automation runbooks and Azure Monitor alerts.
verified: 2026-12
---
Automation questions ask which scheduler exists on each platform (SQL Agent on VMs and Managed Instance, elastic jobs for SQL Database, Azure Automation for anything with PowerShell) and how to deploy resources repeatably.

## SQL Server Agent jobs and schedules
tags: azure.sqladmin-agent
> - A **job** has **steps** (T-SQL, PowerShell, OS command, SSIS, replication), **schedules**, **alerts** and **notifications**; it's stored in `msdb`.
> - Schedules: **recurring**, **one time**, **when SQL Server Agent starts**, or **when CPUs become idle**; one schedule can be **shared** by several jobs (`sp_add_schedule` + `sp_attach_schedule`).
> - Steps have **retry attempts** and **on success / on failure** actions (go to next step, quit reporting success or failure).
> - Non-sysadmins need `SQLAgentUserRole`, `SQLAgentReaderRole` or `SQLAgentOperatorRole` in `msdb`; non-T-SQL steps run under a **proxy** on SQL Server.

```sql
EXEC msdb.dbo.sp_add_job @job_name = N'Nightly index maintenance';
EXEC msdb.dbo.sp_add_jobstep @job_name = N'Nightly index maintenance',
  @step_name = N'Reorganize', @subsystem = N'TSQL',
  @command = N'ALTER INDEX ALL ON dbo.Orders REORGANIZE;',
  @retry_attempts = 3, @retry_interval = 5;
EXEC msdb.dbo.sp_add_schedule @schedule_name = N'Daily 02:00',
  @freq_type = 4, @freq_interval = 1, @active_start_time = 020000;
EXEC msdb.dbo.sp_attach_schedule @job_name = N'Nightly index maintenance', @schedule_name = N'Daily 02:00';
EXEC msdb.dbo.sp_add_jobserver @job_name = N'Nightly index maintenance';
```

`sp_add_jobserver` targets the job at the local server; a job with no target server never runs.

## Alerts, operators and troubleshooting jobs
tags: azure.sqladmin-agent
> - **Operators** receive notifications by **email** (pager and net send are deprecated); email needs **Database Mail** configured and enabled for SQL Agent.
> - **Alerts** fire on a SQL Server **error number or severity**, a **performance condition** (counter threshold) or a **WMI event**; error alerts work because Agent reads the Windows application log.
> - A job's **Notifications** page emails an operator on success, failure or completion.
> - Troubleshoot with **View History** (Log File Viewer), `sp_help_jobhistory` or `msdb.dbo.sysjobhistory`; check the job owner, the step's database and proxy permissions.

**SQL Managed Instance**: SQL Agent is always running and its settings are read-only; Database Mail for Agent must use a profile named **`AzureManagedInstance_dbmail_profile`**; only email notifications (no pager, net send or Agent alerts); job history is fixed at 1,000 rows (100 per job); no proxies and no "CPU idle" schedules. Jobs can start when Agent starts, which happens after every failover.

## Deploying with ARM templates and Bicep
tags: azure.sqladmin-iac
> - Resource types: `Microsoft.Sql/servers`, `Microsoft.Sql/servers/databases`, `Microsoft.Sql/servers/elasticPools`, `Microsoft.Sql/managedInstances`, `Microsoft.SqlVirtualMachine/sqlVirtualMachines`.
> - In Bicep a database names its server with `parent:`; the SKU (`name`, `tier`, `capacity`) sets the service objective.
> - Mark passwords `@secure()` and pass them from Key Vault, or use Entra-only admins.
> - Deploy with `az deployment group create` or `New-AzResourceGroupDeployment`; **incremental** mode (default) leaves other resources alone, **complete** mode deletes resources not in the template and is no longer recommended; use a **deployment stack** to delete what leaves the file.

```bicep
resource sqlServer 'Microsoft.Sql/servers@2022-05-01-preview' = {
  name: serverName
  location: location
  properties: { administratorLogin: adminLogin, administratorLoginPassword: adminPassword }
}
resource db 'Microsoft.Sql/servers/databases@2022-05-01-preview' = {
  parent: sqlServer
  name: 'SalesDb'
  location: location
  sku: { name: 'GP_Gen5', tier: 'GeneralPurpose', family: 'Gen5', capacity: 2 }
}
```

## Deploying with Azure PowerShell and the Azure CLI
tags: azure.sqladmin-iac
> - PowerShell (Az.Sql): `New-AzSqlServer`, `New-AzSqlServerFirewallRule`, `New-AzSqlDatabase`, `Set-AzSqlDatabase` (scale), `New-AzSqlElasticPool`, `New-AzSqlInstance`.
> - CLI: `az sql server create`, `az sql server firewall-rule create`, `az sql db create --edition GeneralPurpose --family Gen5 --capacity 2`, `az sql db update`, `az sql mi create`, `az sql vm create`.
> - Run them in **Azure Cloud Shell**, a pipeline (with a service principal or managed identity) or an Automation runbook.
> - Scripts are imperative: make them **idempotent** (check whether a resource exists) if they may run twice.

## Monitoring and troubleshooting deployments
tags: azure.sqladmin-iac
> - **what-if** (`az deployment group what-if`, `New-AzResourceGroupDeployment -WhatIf`) previews Create, Modify, Delete and NoChange before deploying; `--confirm-with-what-if` prompts before applying.
> - The resource group's **Deployments** page shows each deployment, its **correlation ID** and **operation details** with the error message.
> - A resource group holds at most **800** deployments in history, a hard limit; above **700** the oldest are deleted automatically.
> - Typical failures: name already taken (server names are global), quota or region capacity, invalid SKU for the region, missing permissions, policy denial.

## Elastic jobs
tags: azure.sqladmin-jobs
> - The scheduler for **Azure SQL Database** (no SQL Agent there): an **elastic job agent** plus a **job database** (new, empty, S1 or higher recommended; not Hyperscale or auto-pausing serverless).
> - **Target groups** list servers, elastic pools or databases, with **Include** and **Exclude** members; servers and pools are enumerated at run time.
> - Steps are T-SQL only and are **retried**, so scripts must be **idempotent**; output can go to a table.
> - Authenticate with a **user-assigned managed identity** (recommended) or database scoped credentials; private endpoints reach servers with public access denied.

```sql
-- run in the job database
EXEC jobs.sp_add_target_group N'AllTenants';
EXEC jobs.sp_add_target_group_member N'AllTenants',
  @target_type = N'SqlServer', @server_name = N'tenants.database.windows.net';
EXEC jobs.sp_add_job @job_name = N'Stats', @schedule_interval_type = N'Days', @schedule_interval_count = 1;
EXEC jobs.sp_add_jobstep @job_name = N'Stats', @command = N'EXEC sp_updatestats;', @target_group_name = N'AllTenants';
EXEC jobs.sp_start_job N'Stats';
```

Times are UTC. History is in `jobs.job_executions` (purged after 45 days). The agent tiers JA100 to JA800 set how many targets run at once. The **Failed Elastic jobs** metric drives Azure Monitor alerts.

## Azure Automation runbooks
tags: azure.sqladmin-jobs
> - **Runbooks** (PowerShell or Python) run on a schedule, on demand or from a webhook; they can call Az cmdlets (scale, pause, export) and run T-SQL with `Invoke-Sqlcmd`.
> - Authenticate with the Automation account's **managed identity** (Run As accounts are retired): create a database user `FROM EXTERNAL PROVIDER` for it and get a token with `Get-AzAccessToken`.
> - A **Hybrid Runbook Worker** runs inside your network, for servers behind a firewall or on-premises.
> - Use runbooks for Azure-level tasks (scale a database at 18:00); use elastic jobs for T-SQL across many databases.

## Alerts and notifications in Azure
tags: azure.sqladmin-jobs, azure.sqladmin-monitor
> - **Metric alerts** on CPU, DTU, log I/O percentage, storage or deadlocks; **log search alerts** on Log Analytics data (for example failed jobs or audit events).
> - An **action group** sends email, SMS, push or calls a webhook, Logic App, Function or runbook.
> - Typical rule: average CPU percentage greater than 80% over 15 minutes.
> - Alert on deadlocks only if the application doesn't expect and retry them: otherwise the alert is noise.
