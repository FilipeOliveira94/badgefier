---
id: fabric-lifecycle
title: Lifecycle management: Git, deployment pipelines, database projects
platform: microsoft-fabric
summary: Source control of item definitions, promotion between stages, rules, autobinding, dacpac deployment.
verified: 2026-12
---
Git integration = **source control of item definitions**. Deployment pipelines = **promotion between stages** (Dev → Test → Prod). Neither moves data.

## Git integration
tags: fabric.lifecycle
> - Azure DevOps or GitHub; one branch/folder per workspace.
> - **Commit** = workspace → Git; **Update** = Git → workspace.
> - **Branch out to a new workspace** for isolated feature work.
> - Data, permissions and labels are never in Git.

| Topic | Facts |
| --- | --- |
| Providers | Azure DevOps, GitHub |
| Stored | Item definitions: notebook code, pipeline JSON, lakehouse metadata, warehouse as SQL project, reports, semantic models |
| Not stored | Data, permissions, sensitivity labels |
| Actions | Commit, Update, selective commit, undo, branch out |
| Conflicts | Resolve in Git (branch/PR) or keep one version in the workspace, then sync |

## Deployment pipelines
tags: fabric.lifecycle
> - 2–10 stages, one workspace each; assigning a workspace requires workspace **Admin**.
> - Compare stages, deploy all or **selected items**.
> - **Deployment rules** on the target stage: semantic model data source/parameters, notebook **default lakehouse**.
> - **Autobinding** binds to dependent items in the target stage; pipelines use **variable libraries**.

Deployment copies item definitions and metadata, never lakehouse or warehouse data.

## Database projects
tags: fabric.lifecycle, fabric.warehouse
> - SQL database project (`.sqlproj`) → build `.dacpac` → publish with **SqlPackage**.
> - The answer for "versioned schema, CI/CD, build validation" for warehouses and SQL databases.

Database projects can be built and published from Azure DevOps pipelines or GitHub Actions.
