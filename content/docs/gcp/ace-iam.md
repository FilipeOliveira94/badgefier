---
id: gcp-ace-iam
title: IAM and service accounts for cloud engineers
platform: gcp
summary: Allow policies and inheritance, basic, predefined and custom roles, deny policies and conditions; service accounts, service agents, attaching and impersonating, short-lived credentials, keys and Workload Identity Federation.
verified: 2026-12
---
IAM questions test **least privilege**: the smallest role, granted to a **group** or **service account**, at the **lowest level** of the hierarchy that works.

## Allow policies and inheritance
tags: gcp.iam
> - An **allow policy** binds **principals** (users, groups, service accounts, domains, federated identities) to **roles** on a resource.
> - Policies are **inherited** down the hierarchy and are **additive**: a grant on a folder applies to every project inside; a lower level can't remove an inherited grant.
> - The effective policy is the union of the resource's policy and all its ancestors'.
> - View: `gcloud projects get-iam-policy PROJECT`; grant: `gcloud projects add-iam-policy-binding PROJECT --member=group:ops@example.com --role=roles/compute.instanceAdmin.v1`.

**IAM Conditions** limit a binding by attributes such as resource name, tags or time (for example, access until a date). **Deny policies** are checked **before** allow policies and block permissions even when a role grants them; use them as guardrails at the organization or folder level.

## Role types
tags: gcp.iam
> - **Basic roles**: legacy **Owner, Editor, Viewer** and the newer **Admin, Writer, Reader** (which support IAM Conditions). Very broad; avoid in production.
> - **Predefined roles**: maintained by Google per service (for example `roles/storage.objectViewer`, `roles/compute.networkAdmin`). First choice.
> - **Custom roles**: your own list of permissions when no predefined role is narrow enough. Created at the **organization or project** level (**not folders**); you maintain them when services add permissions.
> - Create with `gcloud iam roles create ROLE_ID --project=P --file=role.yaml` (or `--organization`); needs **Role Administrator** or **Organization Role Administrator**.

Use the **IAM recommender** (Active Assist) to find and remove permissions a principal hasn't used.

## Service accounts
tags: gcp.service-accounts
> - A **service account** is an identity for workloads; it is both a **principal** (gets roles) and a **resource** (others get roles on it).
> - Kinds: **user-managed** (you create them, one per app), **default** (for example the Compute Engine default `PROJECT_NUMBER-compute@developer.gserviceaccount.com`) and **service agents** (Google-managed, used by services to act on your resources).
> - Create: `gcloud iam service-accounts create app-sa`; grant it only the roles the app needs.
> - Don't use the default Compute Engine service account for apps; organizations created after May 2024 no longer give it **Editor** automatically.

## Attaching service accounts to resources
tags: gcp.service-accounts
> - To attach a service account to a VM, Cloud Run service, function or GKE node pool, the deployer needs **Service Account User** (`roles/iam.serviceAccountUser`) on that service account.
> - Code on the resource gets tokens from the **metadata server**: no keys needed.
> - For VMs, set the **cloud-platform access scope** and control access with IAM roles; changing a VM's service account requires stopping the VM.
> - Grant roles **on the service account** itself to control who can use or manage it.

## Impersonation and short-lived credentials
tags: gcp.service-accounts
> - **Impersonation**: a user or workload acts as a service account with **Service Account Token Creator** (`roles/iam.serviceAccountTokenCreator`) on it. gcloud: `--impersonate-service-account=SA_EMAIL`.
> - **Short-lived credentials** (Service Account Credentials API): OAuth 2.0 access tokens, OpenID Connect ID tokens, signed JWTs. Default lifetime **1 hour**; up to 12 hours if allowed by the `iam.allowServiceAccountCredentialLifetimeExtension` constraint.
> - Prefer impersonation over downloading keys: nothing to leak or rotate, and audit logs show who impersonated.

## Service account keys
tags: gcp.service-accounts, gcp.security
> - **Keys** are long-lived secrets; avoid them. Many organizations block creation with `iam.disableServiceAccountKeyCreation` (enforced by default in new organizations).
> - If a key is unavoidable: store it in Secret Manager, rotate it, set expiry, and monitor key usage.
> - A leaked key: **disable or delete** the key, then check audit logs for its use.

## Workload Identity Federation
tags: gcp.service-accounts, gcp.iam
> - Lets workloads outside Google Cloud (AWS, Azure, **GitHub Actions** and other **OIDC** or **SAML** providers) get short-lived Google credentials **without keys**.
> - Configure a **workload identity pool** and **provider**, map attributes (and restrict with an **attribute condition**, for example the repository).
> - Grant roles directly to the federated principal, or let it **impersonate** a service account.
> - On GKE, use **Workload Identity Federation for GKE** instead.
