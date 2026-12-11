---
id: gcp-ace-setup
title: Setting up a Google Cloud environment
platform: gcp
summary: Resource hierarchy, organizations and standalone organizations, projects, APIs and quotas, Cloud Identity and Workforce Identity Federation, Cloud Asset Inventory, organization policies and billing accounts, budgets and exports.
verified: 2026-12
---
Most setup questions come down to **where** something is configured (organization, folder, project or billing account) and **which role** is needed to do it.

## Resource hierarchy
tags: gcp.resources
> - **Organization → folders → projects → resources.** IAM allow policies and organization policies set higher up are **inherited** by everything below.
> - **Folders** group projects by department, team or environment (for example `prod` and `dev`); folders can be nested.
> - A **project** is the unit for enabling APIs, quotas, billing link and most IAM grants. It has a changeable name, a permanent **project ID** and a **project number**.
> - Moving a project to another folder changes which inherited policies apply to it.

An organization normally comes from a **Cloud Identity** or Google Workspace account with a verified domain; the creator gets roles such as Organization Administrator. A **standalone organization** can be created without Cloud Identity or a custom domain (offered to new free trial sign-ups); it lets you add federated or multiple owners, and a Cloud Identity super admin with a verified domain can later claim it.

| Task | Where |
|---|---|
| Same rule for every project in the company | Organization |
| Different rules for prod and dev | Folders |
| Enable an API, request quota | Project |

Useful commands: `gcloud projects create`, `gcloud resource-manager folders create`, `gcloud projects move`, `gcloud config set project`.

## Organization policies
tags: gcp.resources, gcp.security
> - **Organization Policy** restricts *what configurations* are allowed, whatever IAM says; IAM decides *who* can act.
> - Common constraints: `compute.vmExternalIpAccess` (no external IPs), `iam.allowedPolicyMemberDomains` (domain-restricted sharing), `gcp.resourceLocations`, `compute.requireOsLogin`, `storage.publicAccessPrevention`, `iam.disableServiceAccountKeyCreation`, `compute.trustedImageProjects`.
> - Policies are inherited; a child can **inherit, merge or override** (list constraints), subject to what the parent allows.
> - Setting policies needs **Organization Policy Administrator** at the organization level.

Use **dry-run** policies to see what would be blocked before enforcing. Organizations created after May 2024 enforce several secure defaults (for example, no automatic Editor grant to default service accounts and no service account key creation).

## Projects, APIs and quotas
tags: gcp.resources
> - Enable services per project: `gcloud services enable compute.googleapis.com`; a disabled API returns "API has not been used or is disabled" errors.
> - **Quotas** cap usage per project (and per region); view them on **Quotas & System Limits** and request increases there, with the **Cloud Quotas API** or gcloud. The **quota adjuster** can watch usage and request increases for you.
> - Check what a zone offers before you build: `gcloud compute machine-types list --filter="zone:ZONE"` and `gcloud compute accelerator-types list`.
> - Turn on **Google Cloud Observability** (Monitoring and Logging) early; many services send metrics and logs automatically.

## Users, groups and federation
tags: gcp.resources, gcp.iam
> - **Cloud Identity** manages users and **groups**; grant IAM roles to groups, not individuals.
> - Automatic provisioning: sync from Active Directory with **Google Cloud Directory Sync**, or from Microsoft Entra ID / Okta with SCIM-style provisioning and SSO.
> - **Workforce Identity Federation** lets employees and partners from an external IdP (OIDC or SAML) use Google Cloud **without syncing accounts** into Cloud Identity. Workforce pools live at the **organization** level.
> - Workforce Identity Federation is for **people**; **Workload Identity Federation** is for **workloads** outside Google Cloud.

## Cloud Asset Inventory and Gemini Cloud Assist
tags: gcp.resources, gcp.monitoring
> - **Cloud Asset Inventory** lists resources and IAM policies across an organization, folder or project; search with `gcloud asset search-all-resources` and `search-all-iam-policies`.
> - It keeps **35 days** of change history and can **export** snapshots to BigQuery or Cloud Storage, or send change **feeds** to Pub/Sub.
> - **Gemini Cloud Assist** answers natural-language questions about your resources, helps write gcloud, kubectl and Terraform, suggests IAM roles and runs troubleshooting investigations from logs and metrics.

## Billing accounts and linking projects
tags: gcp.billing
> - A **Cloud Billing account** pays for one or more projects; a project is linked to **at most one** billing account.
> - Roles: **Billing Account Administrator** (manage the account), **Billing Account User** (link projects to it), **Billing Account Viewer**, **Billing Account Costs Manager** (budgets, exports), **Project Billing Manager** on the project.
> - To link a project you need **Billing Account User** on the account and **Project Billing Manager** (or Owner) on the project.
> - Disabling billing on a project **stops** its billable services.

Create separate billing accounts only when you need separate invoices or payment methods; otherwise use one account and break costs down by project and **labels**.

## Budgets and alerts
tags: gcp.billing
> - A standard **budget** sends **alerts**; it does **not stop** spending. Default thresholds are 50%, 90% and 100% of actual spend; add **forecasted** thresholds for early warning.
> - Scope a budget to the billing account, projects, folders, services or a label.
> - Alerts go by email to billing admins and users; add **Cloud Monitoring channels** or a **Pub/Sub topic** to act automatically (for example, a function that disables billing or scales down).
> - **Spend cap budgets** (one project and one supported service, such as Cloud Run or the Gemini API) pause usage of that service when the cap is reached.

## Billing export
tags: gcp.billing
> - Export Cloud Billing data to **BigQuery**: **standard usage cost**, **detailed usage cost** (resource-level, for example per VM) and **pricing** data.
> - Enable exports early: only multi-region datasets get a small backfill (from the start of the previous month).
> - Analyze with SQL or dashboards; filter by project, service, SKU and **labels**.
