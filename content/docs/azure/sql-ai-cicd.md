---
id: sql-ai-cicd
title: CI/CD for databases with SQL database projects
platform: azure
summary: SDK-style SQL projects (Microsoft.Build.Sql), building and validating a dacpac, reference data in post-deployment scripts, testing, source control and branching, secrets, schema drift, publishing with SqlPackage and pipeline controls.
verified: 2026-12
---
A **SQL database project** is the declarative source of truth for one database: one `.sql` file per object plus a `.sqlproj`. The build output is a **`.dacpac`**; deployment compares it with the target and applies only the differences.

## SQL projects and the dacpac
tags: azure.sql-ai-cicd, fabric.lifecycle
> - **SDK-style** projects use the **Microsoft.Build.Sql** SDK: cross-platform `dotnet build`, default globbing of `.sql` files, NuGet **package references** for database references; recommended for new work and used by the VS Code extension and Fabric.
> - The build **validates** references (a view can't reference a missing column) against the project's **target platform** (for example SQL Server 2025, Azure SQL Database or SQL database in Fabric) and can run **code analysis** rules.
> - Create a project from an existing database (VS Code, SSMS, Visual Studio or `sqlpackage /Action:Extract`), then commit it to Git.
> - **Database references** (another project, a dacpac or a package) let objects reference other databases or shared schemas.

One dacpac can be deployed to many databases; build once and promote the same artifact through environments.

## Reference data and deployment scripts
tags: azure.sql-ai-cicd, fabric.lifecycle
> - A project has at most **one pre-deployment** and **one post-deployment** script; include more files with SQLCMD **`:r .\file.sql`**.
> - Both run on **every** deployment, so they must be **idempotent**: seed lookup tables with `MERGE` or `IF NOT EXISTS` instead of plain `INSERT`.
> - The deployment plan is computed **before** the pre-deployment script runs.
> - **SQLCMD variables** (`$(EnvironmentName)`) are set at publish time with `/v:` or in a **publish profile**, so one project serves several environments.

## Testing
tags: azure.sql-ai-cicd
> - **Build** is the first test: it fails on broken references and syntax.
> - **Unit tests** check one object (procedure, function, trigger) against known inputs; SQL Server unit tests in Visual Studio use pre-test, test and post-test scripts with **test conditions** (row count, scalar value, empty result set).
> - **Integration tests** deploy the dacpac to a disposable database (a container or a test Azure SQL database) and run end-to-end scenarios.
> - Run tests on every **pull request** so failures block the merge.

## Source control and branching
tags: azure.sql-ai-cicd, fabric.lifecycle
> - Work in **feature branches**, merge through **pull requests**; one object per file keeps diffs and conflicts small.
> - Resolve conflicts in the `.sql` files, then rebuild to prove the model is still valid.
> - **SQL database in Fabric** Git integration stores the database as a SQL project: **Commit** writes live objects to the repo, **Update** builds the project and publishes it to the database.
> - Don't commit secrets: connection strings and passwords belong in pipeline secrets or Key Vault.

## Secrets and authentication in pipelines
tags: azure.sql-ai-cicd
> - Store secrets in **GitHub Actions secrets**, Azure DevOps **secret variables** or variable groups linked to **Azure Key Vault**.
> - Prefer **Microsoft Entra** authentication for deployment: a **service principal** or **workload identity federation** (no stored password) or a managed identity on a self-hosted agent.
> - Service connections and environments in Azure DevOps can be protected with approvals and restricted to specific pipelines.
> - Pass per-environment values as SQLCMD variables, not hard-coded in scripts.

## Schema drift and deployment
tags: azure.sql-ai-cicd
> - **Schema drift**: the target database was changed outside the pipeline. Detect it with **schema compare** (project or dacpac vs database) or SqlPackage **`DriftReport`** for a registered database.
> - **`DeployReport`** (XML) and **`Script`** (T-SQL) show what a publish **would** change, for review before approval.
> - **`Publish`** applies the changes; `BlockOnPossibleDataLoss` (default **True**) stops a deployment that would drop data, `DropObjectsNotInSource` (default False) removes extra objects.
> - Tasks: `azure/sql-action` in GitHub Actions; `SqlAzureDacpacDeployment@1` (Windows agents) or SqlPackage in Azure Pipelines.

## Pipeline controls
tags: azure.sql-ai-cicd
> - **Branch policies / protection rules**: require pull requests, minimum reviewers, a successful **build validation** and linked work items before merging to `main`.
> - **CODEOWNERS** (GitHub) or automatically included reviewers (Azure DevOps) route changes under `/Database/` to the database team.
> - **Triggers**: CI on pull requests and pushes, often with **path filters** so only database changes run the database pipeline.
> - **Environments** with **approvals and checks** (required reviewers, business hours, wait timers) gate production deployments.
