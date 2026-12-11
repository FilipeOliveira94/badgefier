---
id: gcp-dev-security
title: Securing cloud-native applications
platform: gcp
summary: Retention and lifecycle policies, IAP, Web Security Scanner, Artifact Analysis, Secret Manager with Cloud Run, rotation, Cloud KMS envelope encryption, Binary Authorization; ADC, service-to-service ID tokens, database auth proxies, Identity Platform and private service-to-service networking.
verified: 2026-12
---
Developer security questions ask where secrets live, which identity the code runs as, how one service proves who it is to another, and how only trusted images reach production.

## Retention and data lifecycle
tags: gcp.dev-security
> - **Object Lifecycle Management** deletes objects or changes their storage class by age, version count or other conditions.
> - A **retention policy** blocks deleting or replacing objects until they reach a minimum age; **locking** it (Bucket Lock) makes it permanent, which suits regulatory WORM needs.
> - **Object holds** (event-based or temporary) stop deletion of single objects until released.

## Finding and fixing vulnerabilities
tags: gcp.dev-security
> - **Artifact Analysis** scans images pushed to Artifact Registry (OS and language packages) once per digest, then keeps results current with **continuous analysis** for images pulled in the last 30 days. **On-Demand Scanning** scans images from a CI pipeline and can fail the build on severity.
> - **Web Security Scanner** (Security Command Center) crawls public web apps on App Engine, GKE and Compute Engine for XSS, mixed content, outdated libraries and missing security headers; run custom scans against a **test** environment.
> - **Security Command Center** gathers findings; fix by rebuilding on a patched base image and redeploying.
> - **Identity-Aware Proxy** puts sign-in and IAM checks in front of App Engine, Cloud Run and load-balanced apps; users need **IAP-secured Web App User**.

## Secrets and keys
tags: gcp.dev-security
> - Store credentials in **Secret Manager**, never in images, source or plain environment values. The runtime identity needs **Secret Manager Secret Accessor**.
> - Cloud Run can expose a secret as a **mounted volume** (reads the current version each time, good for rotation) or an **environment variable** (read once at instance start; pin a version number).
> - `gcloud run deploy ... --update-secrets=DB_PASS=db-pass:3` or `/secrets/api.key=api-key:latest`.
> - **Rotation**: set `rotation_period` and `next_rotation_time`; Secret Manager publishes a `SECRET_ROTATE` message to Pub/Sub and **your** subscriber creates the new version.

**Envelope encryption** with Cloud KMS: generate a data encryption key (DEK) locally for each write, encrypt the data with it, have a Cloud KMS key encryption key (KEK) wrap the DEK and store only the wrapped DEK next to the data. Cloud KMS encrypt calls accept at most 64 KiB, so bulk data never goes through KMS directly. **CMEK** lets Google services encrypt your data with your Cloud KMS key.

## Binary Authorization and supply chain
tags: gcp.dev-security, gcp.dev-cicd
> - **Binary Authorization** enforces a deploy-time **policy** on GKE and Cloud Run: images must carry **attestations** from trusted **attestors** (or match allowlists), otherwise the deploy is blocked and logged.
> - Cloud Build creates **build provenance** (SLSA level 3) for images listed under `images`; Binary Authorization can check it.
> - Deploy by **digest** (`image@sha256:...`), not by mutable tag, so the attested image is the one that runs.
> - Continuous validation (preview) checks running Pods against the policy.

## Application Default Credentials and service identity
tags: gcp.dev-auth
> - Client libraries find credentials through **ADC**: (1) `GOOGLE_APPLICATION_CREDENTIALS` file, (2) the file from `gcloud auth application-default login`, (3) the **attached service account** from the metadata server.
> - On Google Cloud, attach a **user-managed service account per service** with only the roles it needs; don't use the Compute Engine default account.
> - Locally, use `gcloud auth application-default login`, optionally with `--impersonate-service-account`, instead of key files.
> - Outside Google Cloud, use **Workload Identity Federation** config files instead of service account keys. On GKE, **Workload Identity Federation for GKE** maps a Kubernetes ServiceAccount to IAM.

**OAuth 2.0 access tokens** call Google APIs; **ID tokens** (signed JWTs with an `aud` claim) prove identity to your own services. Use **Identity Platform** (customer identity: email, social, SAML and OIDC sign-in, MFA, multi-tenancy, blocking functions) for your app's end users.

## Service-to-service authentication
tags: gcp.dev-auth
> - Deploy the receiving Cloud Run service with `--no-allow-unauthenticated` and grant the caller's service account **roles/run.invoker** on it.
> - The caller fetches a Google-signed **ID token** whose **audience** is the receiving service URL (or a custom audience) from the metadata server or a client library, and sends `Authorization: Bearer TOKEN`.
> - Tokens last about one hour; cache and refresh them before `exp`.
> - Outside Google Cloud, use Workload Identity Federation and `generateIdToken`.

## Database auth proxies and connectors
tags: gcp.dev-auth, gcp.dev-data-access
> - **Cloud SQL Auth Proxy** and the **Cloud SQL language connectors** authorize with IAM (**Cloud SQL Client** role), encrypt with TLS 1.3 and need no authorized networks or certificate handling.
> - **AlloyDB Auth Proxy** does the same for AlloyDB (role **AlloyDB Client**), with mutual TLS.
> - **IAM database authentication** logs in with the service account instead of a password; use a connector or the proxy to get automatic token handling.
> - On GKE, run the proxy as a **sidecar** in the Pod (or let the Cloud SQL Proxy Operator add it).

## Private networking between services
tags: gcp.dev-auth
> - **Direct VPC egress** lets Cloud Run send traffic into a VPC without a connector (`--network`, `--subnet`, `--vpc-egress=private-ranges-only` or `all-traffic`).
> - Set Cloud Run **ingress** to `internal` so only VPC and internal load balancer traffic reaches a backend service.
> - **Kubernetes NetworkPolicy** (enforced by GKE Dataplane V2) restricts which Pods may talk to which; by default all Pods can reach each other.
> - **Cloud Service Mesh** adds automatic **mTLS**, traffic policies and service metrics between services; **Private Service Connect** reaches Google APIs or published services through internal IPs.
