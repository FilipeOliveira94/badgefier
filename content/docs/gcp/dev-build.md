---
id: gcp-dev-build
title: Developer environment, builds, tests and delivery
platform: gcp
summary: Local emulators, Cloud Code, Cloud Shell, Cloud Workstations, Gemini Cloud Assist and MCP servers; Cloud Build config, buildpacks and source deploys, Artifact Registry, build provenance; unit and integration tests in Cloud Build; Cloud Deploy pipelines.
verified: 2026-12
---
Building and testing questions ask how a developer works locally without touching production, how source becomes a trusted image and where tests run in the pipeline.

## Local development and emulators
tags: gcp.dev-tools, gcp.dev-testing
> - `gcloud beta emulators pubsub start` and `gcloud emulators firestore start` run local emulators; point client libraries at them with `PUBSUB_EMULATOR_HOST` or `FIRESTORE_EMULATOR_HOST` (`$(gcloud beta emulators pubsub env-init)`).
> - Emulators need no real project or credentials and keep data **in memory**; they don't enforce IAM or every production limit (the Firestore emulator doesn't track composite indexes).
> - Unit tests should use emulators or fakes; run a final check against a real test project.

## Developer tools and AI assistance
tags: gcp.dev-tools
> - **Cloud Code**: IDE extensions for VS Code and IntelliJ (and Cloud Shell Editor) to run and debug Kubernetes and Cloud Run apps, edit Skaffold and YAML, and browse Secret Manager and Cloud Storage.
> - **Cloud Shell**: browser terminal with gcloud, kubectl and an editor, already authenticated. **Cloud Workstations**: managed, policy-controlled dev environments in your VPC.
> - **Gemini Cloud Assist**: AI help in the console to design, deploy, troubleshoot and optimize; **investigations** (now limited to Premium Support customers) run root-cause analysis over logs, metrics and config.
> - **Google Cloud MCP servers**: remote, Google-hosted MCP endpoints that let AI coding assistants and agents call Google Cloud services, governed by **IAM** allow and deny policies and optionally screened by **Model Armor**.

Use AI coding assistants to draft unit tests and boilerplate, then review the output: tests must assert real behaviour and run in CI like any other code.

## Cloud Build configuration
tags: gcp.dev-cicd
> - `cloudbuild.yaml` lists **steps**; each step runs a builder image (`name`) with `args`, `entrypoint`, `env`, `dir` and an `id`. Steps run in order unless `waitFor` says otherwise.
> - `images:` pushes images to Artifact Registry at the end of the build (and enables provenance); `artifacts:` uploads other outputs.
> - `substitutions` (`_ENV`, plus built-ins such as `$PROJECT_ID` and `$SHORT_SHA`), build `timeout` (default 60 minutes), `options.machineType`, `options.logging`.
> - Secrets: `availableSecrets.secretManager` with `secretEnv` in the step.
> - **Triggers** start builds on pushes or pull requests in a connected repository.

## Buildpacks, source deploys and Artifact Registry
tags: gcp.dev-cicd
> - `gcloud run deploy SERVICE --source .` uploads source; Cloud Build uses the **Dockerfile** if there is one, otherwise **Google Cloud buildpacks** detect the language and build the image.
> - Source-deploy images go to the Artifact Registry repository **cloud-run-source-deploy** in the region; the deployer needs Cloud Run Source Developer and Service Account User.
> - **Artifact Registry** stores Docker images, Helm charts and language packages; **remote** repositories cache upstream sources, **virtual** repositories present several repos as one; IAM per repository.
> - Optional **automatic base image updates** on Cloud Run patch the OS and runtime without a rebuild.

## Build provenance
tags: gcp.dev-cicd, gcp.dev-security
> - Cloud Build generates **SLSA level 3 provenance** for images listed in `images:` (not for a manual `docker push` step) and for language packages uploaded to Artifact Registry.
> - `options: requestedVerifyOption: VERIFIED` makes the build fail if provenance can't be generated.
> - View it with `gcloud artifacts docker images describe IMAGE@DIGEST --show-provenance`; Binary Authorization can verify it.

## Testing in the pipeline
tags: gcp.dev-testing
> - Run **unit tests** as an early build step (for example `name: python`, `entrypoint: pytest`); a failing step stops the build before an image is pushed.
> - Run **integration tests** in Cloud Build against emulators or dependency containers started in earlier steps, or against a deployed revision with a **tag URL** that takes no user traffic.
> - Use `--no-traffic --tag` on Cloud Run to test a new revision, then shift traffic only if tests pass.
> - Keep tests deterministic: no shared state between tests, fixed test data, fakes for slow or paid APIs.

## Cloud Deploy
tags: gcp.dev-cicd
> - A **delivery pipeline** defines the promotion order of **targets** (for example dev, staging, prod) on GKE, Cloud Run, GKE attached clusters or custom targets.
> - CI creates a **release** (rendered manifests for every target, using **Skaffold**); deploying a release to a target is a **rollout**; **promotion** moves it to the next target.
> - `requireApproval` on a target holds rollouts for approval; **rollback** redeploys the last good release; **canary** strategies shift traffic in steps.
