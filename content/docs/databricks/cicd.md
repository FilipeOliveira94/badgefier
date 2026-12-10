---
id: dbx-cicd
title: CI/CD on Databricks
platform: databricks
summary: Git folders, Declarative Automation Bundles (formerly Databricks Asset Bundles), targets, variables and overrides, and the Databricks CLI.
verified: 2026-12
---
Code lives in Git; **Git folders** let you work on it in the workspace; **bundles** describe jobs, pipelines and other resources as YAML so the same project deploys to dev, staging and prod.

## Git folders
tags: dbx.cicd
> - Clone a remote repo into the workspace; create and switch **branches**, **commit and push**, **pull**, resolve **merge conflicts**.
> - Pull requests and code review happen in the Git provider, not in Databricks.
> - Production jobs should run from a deployed bundle or a Git reference, not from someone's personal folder.

## Declarative Automation Bundles
tags: dbx.cicd
> - Formerly Databricks Asset Bundles; same `databricks bundle` commands and `databricks.yml`.
> - `databricks.yml` holds `bundle.name`, `resources` (jobs, pipelines, dashboards...), `variables` and `targets`.
> - **Targets** (dev, staging, prod) override settings per environment; `mode: development` prefixes resource names and pauses schedules, `mode: production` enforces safe defaults.
> - **Variables**: declare under `variables`, use `${var.name}`, set per target or with `--var`.

## Databricks CLI
tags: dbx.cicd
> - `databricks bundle init` (from a template), `validate`, `deploy -t <target>`, `run -t <target> <resource>`, `destroy`.
> - `validate` checks the configuration before deployment; run it in CI on every pull request.
> - Authenticate CI with a **service principal** (OAuth), not a personal token.

A typical pipeline: PR → `bundle validate` + tests → merge → `bundle deploy -t staging` → checks → `bundle deploy -t prod`.
