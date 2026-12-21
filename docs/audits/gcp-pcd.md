# Question audit: PCD (gcp-pcd)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://cloud.google.com/learn/certification/cloud-developer). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report gcp-pcd` after editing `gcp-pcd.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 7 | 39 | 4 | 0 | 1.94 | 2.14 | 2 | 5 |
| 2 | 50 | 18 | 28 | 4 | 0 | 1.72 | 2.08 | 5 | 10 |
| 3 | 50 | 21 | 24 | 5 | 0 | 1.68 | 2.10 | 2 | 12 |
| 4 | 50 | 28 | 18 | 4 | 0 | 1.52 | 1.98 | 4 | 15 |
| 5 | 50 | 28 | 21 | 1 | 0 | 1.46 | 1.94 | 8 | 20 |
| 6 | 50 | 37 | 13 | 0 | 0 | 1.26 | 1.80 | 11 | 19 |
| 7 | 50 | 36 | 14 | 0 | 0 | 1.28 | 1.86 | 10 | 32 |
| 8 | 50 | 32 | 18 | 0 | 0 | 1.36 | 1.86 | 8 | 31 |
| All | 400 | 207 | 175 | 18 | 0 | 1.53 | 1.97 | 50 | 144 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Designing highly scalable, secure, and reliable cloud-native applications | 128 | 1.77 | 2.34 | 5% |
| 2 Building and testing applications | 96 | 1.31 | 2.06 | 1% |
| 3 Configuring cloud-native applications for deployment | 96 | 1.51 | 2.15 | 5% |
| 4 Integrating applications with Google Cloud services | 80 | 1.43 | 2.20 | 6% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (86)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E1 #14 (e1q34) | A Pod depends on a cache that takes a minute to warm up after start. It should get no Serv | Same decision as E1 #8 (e1q50): a readiness probe gates Service traffic without restarting, liveness would restart. |
| E2 #2 (e2q26) | Integration tests in Cloud Build need Pub/Sub, but the build must not touch real topics. W | Same decision as E1 #43 (e1q16): use the Pub/Sub emulator so tests need no real topics; here it runs in a CI step. |
| E2 #8 (e2q17) | A Java app uses the Firestore server client library. Which setting makes it use a local em | Same fact as E1 #6 (e1q27): FIRESTORE_EMULATOR_HOST points the server client library at the emulator. |
| E2 #12 (e2q33) | An Eventarc trigger delivers Cloud Storage events to a Cloud Run service. The same event s | Same decision as E1 #39 (e1q42): at-least-once delivery means the receiver must be idempotent. |
| E3 #6 (e3q47) | A list call returns 100 items and a nextPageToken. What should the code do to read everyth | Same fact as E1 #28 (e1q44): follow the next page token until it is empty. |
| E3 #12 (e3q33) | Complete the command to send 25% of traffic to the revision tagged green and keep the rest | Same command as E1 #48 (e1q32): gcloud run services update-traffic with --to-tags. |
| E3 #17 (e3q45) | Calls to a Google API start failing with HTTP 429 during a nightly batch. What should the  | Same decision as E1 #1 (e1q43): retry a transient or 429 error with exponential backoff. Distractors A, C and D fall without product knowledge. |
| E3 #20 (e3q50) | Spans from service A and service B appear as two separate traces even though A calls B. Wh | Same decision as E1 #12 (e1q47): propagate trace context so spans join one trace. |
| E3 #21 (e3q3) | A login API on Cloud Run must count failed attempts per user across all instances and lock | Same decision as E1 #31 (e1q2): per-instance memory is not shared, so keep shared state in Memorystore. |
| E3 #27 (e3q30) | A secret is exposed to Cloud Run as an environment variable set to latest. A new version i | Same fact as E1 #26 (e1q9): env-var secrets resolve at instance start, volume mounts read the current version. |
| E3 #38 (e3q26) | Unit tests for a profile service write to the shared dev Firestore database, so they are s | Same decision as E1 #6 (e1q27): use the Firestore emulator so tests do not write to the shared database. |
| E3 #49 (e3q21) | A pipeline pushes the image with an explicit docker push step. The team finds no provenanc | Same fact as E1 #11 (e1q22): provenance is generated only for images listed under images. Distractors A, B and D (Maven only, Fridays, private pools) fall without product knowledge. |
| E3 #50 (e3q4) | A mobile client calls an API behind Apigee and starts receiving HTTP 429 responses after a | Same decision as E1 #1 (e1q43): on 429, back off and retry later. Distractors A and B fall without product knowledge. |
| E4 #7 (e4q35) | A Java app on GKE takes up to three minutes to start. Its liveness probe kills it before i | Same decision as E1 #40 (e1q31): a startup probe holds traffic or liveness checks until a slow-starting app is ready; here on GKE instead of Cloud Run. |
| E4 #11 (e4q44) | A Cloud Run service with request-based billing writes a Cloud SQL connection pool. Which b | Same fact as E3 #14 (e3q44): the Cloud SQL guide prefers instance-based billing for Cloud Run connection pools. |
| E4 #20 (e4q19) | A warning-level log entry for a failing Cloud Run revision shows an Investigate button in  | Same fact as E2 #49 (e2q50): Gemini Cloud Assist investigations start root-cause analysis; the Investigate button is only another entry point. |
| E4 #21 (e4q1) | A Cloud Run service writes to a Cloud SQL instance that can handle at most 400 connections | Same decision as E1 #2 (e1q40): cap Cloud Run max instances so pooled connections stay within the Cloud SQL limit. |
| E4 #26 (e4q31) | A team deploys a revision with the tag beta and no traffic. Where can testers reach it? | Same fact as E1 #22 (e1q26): a tagged no-traffic Cloud Run revision gets its own URL for testing. |
| E4 #34 (e4q13) | A Java service connects to Cloud SQL from Compute Engine. Which option does the Cloud SQL  | Same recommendation as E2 #5 (e2q42): use a Cloud SQL language connector for Java, Python or Go apps. |
| E4 #41 (e4q29) | Complete the trigger so the service runs when someone calls the Cloud Storage bucket delet | Same decision as E2 #7 (e2q29): an Eventarc trigger for API-call events uses the audit log written type with serviceName and methodName. |
| E4 #45 (e4q25) | Complete the build so the image is pushed and provenance is required. | Same fact as E1 #11 (e1q22): requestedVerifyOption VERIFIED with images enforces provenance. |
| E4 #46 (e4q20) | A platform team needs developer machines with approved tools, no local source code on lapt | Same decision as E1 #49 (e1q18): Cloud Workstations for managed, centrally configured development environments in a VPC. |
| E4 #50 (e4q40) | Pods call Secret Manager through Workload Identity Federation for GKE but get 403. The Kub | Same fix as E3 #36 (e3q35): grant the IAM role to the workload principal of the Kubernetes ServiceAccount. |
| E5 #1 (e5q36) | An API on GKE is limited by requests per second per Pod, not CPU. How should HPA scale it? | Same decision as E1 #45 (e1q36): scale an HPA on a workload metric (custom or external) instead of CPU. |
| E5 #11 (e5q40) | A team wants releases to GKE to shift 10%, then 50%, then 100% of traffic, with verificati | Same fact as E4 #44 (e4q27): a Cloud Deploy canary strategy shifts part of the traffic to the new version first. |
| E5 #13 (e5q10) | A developer tries to encrypt a 50 MB file by sending it to the Cloud KMS encrypt API and g | Same fact as E2 #34 (e2q10): Cloud KMS encrypt takes at most 64 KiB, so bulk data uses envelope encryption. |
| E5 #18 (e5q14) | An app uses Firebase Authentication and now needs SAML sign-in, MFA and an uptime SLA. Wha | Same decision as E2 #44 (e2q13): Identity Platform for end-user sign-in with SAML, MFA and tenants. |
| E5 #23 (e5q9) | A Cloud Run service reads an API key from a secret as an environment variable. Which versi | Same topic as E1 #26 (e1q9) and E3 #30 (e3q30): Cloud Run env-var secrets resolve once at instance start; here the answer is to pin a version. |
| E5 #26 (e5q45) | A team must call a Google API from a language for which no Cloud Client Library exists. Wh | Same fact as E2 #13 (e2q47): Cloud Client Libraries first, Google API Client Libraries where none exists. |
| E5 #30 (e5q29) | Complete the command to create an authenticated push subscription for a private Cloud Run  | Same fact as E1 #9 (e1q28): an authenticated push subscription needs a push auth service account with the invoker role. |
| E5 #39 (e5q48) | A Java service on GKE slowly runs out of memory over days. Which tool shows which code all | Same decision as E2 #50 (e2q49): Cloud Profiler finds the code that uses the resource in production; here heap instead of CPU. |
| E5 #44 (e5q28) | A pipeline deploys a new Cloud Run revision with --no-traffic --tag=candidate. What is the | Same fact as E1 #22 (e1q26): run smoke tests on the tagged no-traffic revision URL before shifting traffic. |
| E5 #46 (e5q20) | A developer wants to browse Kubernetes resources, stream Pod logs and edit Skaffold files  | Same decision as E2 #45 (e2q18): Cloud Code is the IDE extension for Kubernetes and Cloud Run development. |
| E6 #1 (e6q29) | Complete the deploy so the new revision gets a test URL and no user traffic. | Same fact as E1 #22 (e1q26): --no-traffic with --tag gives a Cloud Run revision its own test URL and no user traffic. |
| E6 #7 (e6q20) | A new developer wants AI help in the Google Cloud console to draft a deployment plan and e | Same decision as E2 #43 (e2q19): Gemini Cloud Assist is the AI help built into the console. |
| E6 #16 (e6q6) | A service publishes 800 KB events and wants Eventarc Standard to route them to Cloud Run.  | Same fact as E4 #35 (e4q6): Eventarc Standard events are limited to 512 KB. |
| E6 #19 (e6q50) | For each statement about Error Reporting, select Yes if it is true. | No scenario: Yes/No statements about Error Reporting. Statements 2 and 3 repeat the grouping facts of E3 #19 (e3q48) and statement 1 those of E1 #50 (e1q48). |
| E6 #25 (e6q13) | Many short-lived processes on one VM each open new connections through the Cloud SQL Auth  | Same decision as E1 #2 (e1q40): pool connections in the application so the database connection limit is not exceeded. |
| E6 #28 (e6q2) | A Cloud Run service must use a Memorystore instance that has only a private IP. What gives | Same decision as E1 #38 (e1q39): Direct VPC egress gives Cloud Run a path to a private-IP resource. |
| E6 #36 (e6q18) | A developer uses Cloud Code in VS Code. Which of these does it support for serverless work | No scenario: asks what Cloud Code supports for serverless work. Same fact as E2 #45 (e2q18): Cloud Code covers Cloud Run development. Distractors A, B and D say Only and fall without product knowledge. |
| E6 #40 (e6q44) | A Cloud Run worker reads files from Cloud Storage right after another service writes them. | Same fact as E2 #37 (e2q16) statement 1: new Cloud Storage objects are strongly consistent for reads and lists. |
| E6 #41 (e6q45) | A team is choosing how to call Google Cloud APIs from a high-volume service. Which two sta | No scenario: statements about Cloud Client Libraries. Same fact as E2 #13 (e2q47): they are the recommended libraries. |
| E7 #1 (e7q40) | A TCP service on GKE needs a stable external IP and passthrough load balancing. Which Serv | Same decision as E3 #34 (e3q38): a LoadBalancer Service gives a GKE workload an external passthrough TCP load balancer. |
| E7 #2 (e7q45) | Code calling Cloud Storage gets several kinds of errors. Which two HTTP statuses should it | No scenario: asks which HTTP statuses to retry. Same decision as E1 #1 (e1q43): retry 429 and 5xx with backoff. |
| E7 #5 (e7q6) | A publisher shouldn't know or care which services consume its events, and new consumers wi | Same decision as E1 #47 (e1q7): Pub/Sub topic and subscriptions decouple the publisher from its consumers. |
| E7 #6 (e7q19) | A regulated team needs every developer environment to use the same hardened image and run  | Same decision as E1 #49 (e1q18): Cloud Workstations for centrally configured development environments in a private network. |
| E7 #7 (e7q29) | A Pub/Sub push handler on Cloud Run finishes its work. Which response tells Pub/Sub the me | Same fact as E1 #16 (e1q29): only success codes acknowledge a Pub/Sub push message. |
| E7 #8 (e7q11) | Log exports in a bucket should move to a cheaper class after 90 days and be deleted after  | Same decision as E3 #33 (e3q11): an age-based lifecycle rule handles automatic class change or deletion. |
| E7 #12 (e7q17) | Tests run in one container and the Pub/Sub emulator in another, so env-init can't be used. | Same fact as E3 #28 (e3q19): the Pub/Sub emulator variables, such as PUBSUB_EMULATOR_HOST, point the client at the emulator. |
| E7 #14 (e7q48) | A service writes multi-line JSON objects to stdout on Cloud Run, and fields don't appear i | Same fact as E1 #34 (e1q46): Cloud Run parses single-line JSON on stdout into structured log fields. |
| E7 #19 (e7q27) | A pipeline should block deploys when an image has critical vulnerabilities, using the gclo | Same decision as E2 #40 (e2q27): On-Demand Scanning in the pipeline blocks images with critical vulnerabilities. |
| E7 #21 (e7q24) | A build step needs a database password. Which way does the build config reference recommen | Same decision as E2 #15 (e2q22): reference Secret Manager through availableSecrets rather than plain env values. |
| E7 #26 (e7q47) | A new service needs the Cloud Run Admin API in its project. Which command enables it? | Same fact as E1 #4 (e1q45): enable an API per project with gcloud services enable. |
| E7 #27 (e7q38) | A team grants a Google service account roles to a Kubernetes ServiceAccount's IAM principa | Same decision as E1 #17 (e1q37): Workload Identity Federation for GKE gives Pods their own IAM identity. |
| E7 #29 (e7q4) | A partner program sells API plans with 10,000 calls per developer app per month. Which Api | Same decision as E1 #24 (e1q4): the Apigee Quota policy enforces per-app call allowances. |
| E7 #36 (e7q32) | A team must choose between deploying code as a Cloud Run function or a Cloud Run service.  | No scenario: asks which statement about functions versus services is accurate. Same fact as E2 #11 (e2q34): functions are Cloud Run services built from function source. |
| E7 #38 (e7q20) | A team wants an assistant in the Google Cloud console to suggest cost and performance opti | Same decision as E2 #43 (e2q19): Gemini Cloud Assist is the AI help built into the console. |
| E7 #40 (e7q34) | An Eventarc trigger sends Cloud Storage finalized events to a private Cloud Run service. W | Same fact as E4 #1 (e4q34): an Eventarc trigger runs as a service account that needs run.invoker on the destination. |
| E7 #41 (e7q46) | A Cloud Storage batch returns HTTP 200. Some deletes in it may still have failed. What sho | Same fact as E2 #9 (e2q46) statement A: a batch returns 200 even when sub-requests failed, so check each part. |
| E7 #42 (e7q1) | Web Pods on GKE keep user sessions in memory, so users are logged out when a Pod is replac | Same decision as E1 #31 (e1q2): in-memory state is lost when an instance is replaced, so keep shared state outside it. |
| E7 #45 (e7q35) | A GKE app's memory use grows with load, and CPU stays flat. HPA should add Pods when memor | Same decision as E1 #45 (e1q36): scale an HPA on the metric that tracks the load. The key repeats the stem's memory, and A, B and C fall without product knowledge. |
| E7 #46 (e7q33) | After testing a tagged revision, a developer wants all traffic on it and the tag kept for  | Same fact as E1 #48 (e1q32): update-traffic with --to-tags moves traffic to a tagged revision. |
| E7 #49 (e7q39) | A readiness probe fails for a Pod. What happens to the Pod? | Same fact as E1 #8 (e1q50): a failing readiness probe stops Service traffic without a restart. |
| E7 #50 (e7q2) | A startup's Cloud Run API must never cost more than a fixed amount even under a traffic fl | Same decision as E4 #21 (e4q1): max instances caps Cloud Run scale-out, which bounds cost. |
| E8 #2 (e8q24) | Where do builds started by Cloud Run source deploys and buildpacks run? | Same fact as E1 #18 (e1q20): Cloud Run source deploys build through Cloud Build. |
| E8 #4 (e8q36) | An HPA targets a ReplicaSet instead of the Deployment. What does the GKE page advise? | No scenario: asks what the GKE page advises for an HPA targeting a ReplicaSet. Same fact as E2 #23 (e2q35): an HPA targets the Deployment. |
| E8 #10 (e8q37) | Pods in namespace team-a must not receive any traffic from namespace team-b. Which Network | Same fact as E4 #2 (e4q36): with Dataplane V2, NetworkPolicy uses podSelector or namespaceSelector because ipBlock does not match Pod traffic. |
| E8 #15 (e8q41) | A Cloud Run service must connect to Cloud SQL as its service account with IAM database aut | Same decision as E2 #5 (e2q42): use a Cloud SQL connector for IAM database authentication from Cloud Run. |
| E8 #16 (e8q44) | A Cloud Run app overwrites a Cloud Storage object, then another service reads it right awa | Same fact as E2 #37 (e2q16) statement 1: Cloud Storage read-after-write is strongly consistent. |
| E8 #19 (e8q40) | For each statement about Kubernetes probes, select Yes if it is true. | No scenario: Yes/No statements about probes. Same facts as E1 #8 (e1q50): liveness restarts, readiness only removes traffic. |
| E8 #20 (e8q45) | A script lists Compute Engine instances across many pages and is slow. Which practice also | Same fact as E2 #38 (e2q45): the fields parameter returns a partial response and cuts size. |
| E8 #27 (e8q38) | Pods use Workload Identity Federation for GKE. Which identity do Google APIs see? | Same fact as E1 #17 (e1q37): Workload Identity Federation for GKE gives each Kubernetes ServiceAccount its own IAM principal. |
| E8 #28 (e8q50) | During an incident, the team wants to see which function in a Python service burns most CP | Same decision as E2 #50 (e2q49): Cloud Profiler finds the hot functions in production. |
| E8 #32 (e8q34) | A Cloud Run service exposes a secret two ways: API_KEY as an env var pinned to version 3,  | Same facts as E1 #26 (e1q9): env-var secrets resolve at instance start and pinned versions stay, while volume mounts read the current version. |
| E8 #33 (e8q27) | A team deploys every merge to a staging Cloud Run service and needs checks of the live app | Same decision as E6 #9 (e6q26): a Cloud Deploy verify step checks the deployed app before promotion. |
| E8 #34 (e8q13) | A CI system on another cloud deploys to Google Cloud. Security forbids long-lived Google k | Same decision as E2 #29 (e2q14): Workload Identity Federation lets an external CI system deploy without long-lived keys. |
| E8 #35 (e8q3) | Users on three continents call one API. The team wants a single global IP that sends each  | Same decision as E2 #28 (e2q1): a global external Application Load Balancer fronts regional services and fails over to the nearest healthy region. |
| E8 #36 (e8q26) | A test suite must check that a Firestore query has its composite index before release. Whe | Same fact as E1 #19 (e1q17): the Firestore emulator does not track composite indexes, so test them against a real database. |
| E8 #39 (e8q43) | A Cloud Run service publishes order events. Downstream analytics must get every message in | Same decision as E1 #15 (e1q41): a BigQuery subscription loads messages with no subscriber code. |
| E8 #41 (e8q25) | Complete the build options so builds run on a larger worker and send logs only to Cloud Lo | Same facts as E4 #23 (e4q22) and E6 #34 (e6q21): options.machineType picks a larger worker and CLOUD_LOGGING_ONLY limits logs to Cloud Logging. |
| E8 #42 (e8q28) | A step in cloudbuild.yaml runs integration tests that exit with code 1. What happens to th | Same fact as E1 #32 (e1q25): a failing step fails the build and stops later steps unless allowFailure is set. |
| E8 #43 (e8q39) | A Deployment scales on Pub/Sub backlog with HPA, but nodes run out of room on GKE Standard | Same decision as E2 #41 (e2q37): HPA changes Pod count, the cluster autoscaler adds nodes. |
| E8 #44 (e8q47) | Older code calls Pub/Sub through a Google API Client Library and the team wants gRPC for t | Same fact as E2 #13 (e2q47): Cloud Client Libraries are recommended and can use gRPC, unlike the REST-only Google API Client Libraries. |
| E8 #46 (e8q19) | A developer wants to run Kubernetes YAML with editing help and create a GKE cluster from i | Same decision as E2 #45 (e2q18): Cloud Code is the IDE extension for Kubernetes and Cloud Run development. Cloud Code is the only IDE extension among the options. |
| E8 #47 (e8q23) | Ops wants a chat alert whenever a Cloud Deploy render or deploy step fails. What can feed  | Same fact as E6 #8 (e6q23): Cloud Deploy publishes Pub/Sub messages for approval and rollout events. |
| E8 #49 (e8q48) | A team wants one view of a slow checkout: the trace and the log lines written during it. W | Same decisions as E3 #20 (e3q50) and E2 #20 (e2q48): propagate trace context between services and write the trace field in JSON logs. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (13)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #4 (e1q45) | A first call to the Cloud Translation API in a new project fails with 'API has not been us | The error message names the fix (enable the API); the other options do not address a disabled service. |
| E1 #5 (e1q21) | Where does a Cloud Run source deploy store the image it builds? | No scenario: asks the name of the auto-created repository for source deploys, a fact that drives no decision. |
| E5 #2 (e5q37) | What is the Workload Identity pool for GKE workloads in project acme-prod? | No scenario: asks the format of the Workload Identity pool name, a string that drives no decision. |
| E5 #6 (e5q33) | Which statement about deploying a Cloud Run service with gcloud run deploy and neither --i | No scenario: asks what gcloud run deploy does with neither --image nor --source, a CLI default that drives no design decision. |
| E5 #31 (e5q18) | Which AI applications can be configured as MCP hosts for Google Cloud MCP servers, accordi | No scenario: asks which AI applications can be MCP hosts, a fact that drives no decision. Distractors A, C and D all say Only, which falls without product knowledge. |
| E6 #11 (e6q49) | What does a Gemini Cloud Assist investigation return when the root cause is uncertain? | No scenario: asks what an investigation returns when the cause is uncertain, a behaviour that drives no decision. Distractors B, C and D (automatic fix, guaranteed answer, paused job) fall without product knowledge. |
| E6 #23 (e6q14) | Which encryption does the AlloyDB Auth Proxy set up between the client and the instance? | No scenario: asks which encryption the AlloyDB Auth Proxy sets up, a protocol name that drives no decision; B, C and D fall without product knowledge. |
| E6 #30 (e6q30) | Do Cloud Run health check probes add cost? | No scenario: asks whether Cloud Run health probes add cost, a billing detail that drives no decision. |
| E6 #37 (e6q3) | A VM-based app must stay up if one zone fails. What is the basic design rule? | Foundational fact (spread instances across zones); distractors A, C and D fall without product knowledge. |
| E7 #25 (e7q9) | Artifact Analysis reports a package in an image as malicious. What severity is it given? | No scenario: asks the severity Artifact Analysis gives a malicious package, a label that drives no decision. |
| E7 #48 (e7q41) | Which languages have Cloud SQL language connectors that Cloud Run apps can use for public  | No scenario: asks which languages have Cloud SQL connectors, a list that drives no decision. Distractors B, C and D are not serious options. |
| E8 #6 (e8q18) | Where are Google Cloud MCP servers managed and discovered for a project? | No scenario: asks where Google Cloud MCP servers are managed (Agent Registry), a product name that drives no decision. |
| E8 #9 (e8q49) | Error groups appear under a region other than global. What decides the region? | No scenario: asks what decides the region of an Error Reporting group, a detail that drives no decision. |

## Low-context stems (50)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #5 (e1q21) | Where does a Cloud Run source deploy store the image it builds? | No scenario: asks the name of the auto-created repository for source deploys, a fact that drives no decision. |
| E1 #20 (e1q49) | For each statement about Application Default Credentials, select Yes if it is true. | No scenario: statements about ADC lookup order and sources. Acceptable recall because the order decides which identity code runs as. |
| E2 #4 (e2q20) | Which statement about the Pub/Sub emulator is true? | No scenario: asks which statement about the Pub/Sub emulator is true. Acceptable recall because emulator limits shape what tests can check. |
| E2 #9 (e2q46) | A job updates metadata on 5,000 Cloud Storage objects with the JSON API. Which two stateme | No scenario deciding the answer: statements about batch limits and per-call results. Acceptable recall because the 100-call limit and per-call checking shape batch code. |
| E2 #11 (e2q34) | A Cloud Run function and a Cloud Run service need the same traffic splitting and revision  | No scenario: asks what is true about Cloud Run functions versus services. Acceptable recall because it decides which platform features apply. |
| E2 #26 (e2q23) | In Cloud Deploy, what is created when a release is deployed to a target? | No scenario: asks what a Cloud Deploy release creates on a target. Acceptable recall because rollout is the unit that approvals and rollbacks act on. |
| E2 #37 (e2q16) | For each statement about Cloud Storage consistency, select Yes if it is true. | No scenario: Yes/No statements about Cloud Storage consistency. Acceptable recall because consistency behaviour drives design. |
| E3 #13 (e3q32) | A Cloud Run service has no probes configured. Which check does Cloud Run run by default fo | No scenario: asks which probe Cloud Run runs by default. Acceptable recall because the default decides what a service must configure itself. |
| E3 #31 (e3q25) | For each statement about Cloud Build configuration, select Yes if it is true. | No scenario: Yes/No statements about Cloud Build defaults. Acceptable recall because defaults decide pipeline behaviour. |
| E4 #1 (e4q34) | Which identity does an Eventarc trigger use to invoke a private Cloud Run destination? | No scenario: asks which identity an Eventarc trigger uses to invoke a private Cloud Run service. Acceptable recall because the trigger identity decides which role to grant. |
| E4 #14 (e4q5) | API Gateway fronts a Cloud Run backend. Which authentication methods can the API config re | No scenario: asks which authentication methods API Gateway can require. Acceptable recall because the supported methods decide whether the gateway fits. |
| E4 #15 (e4q3) | For each statement about Cloud Run session affinity, select Yes if it is true. | No scenario: Yes/No statements about Cloud Run session affinity. Acceptable recall because affinity limits shape state design. |
| E4 #16 (e4q23) | Cloud Deploy renders manifests and runs deployments. Which tool does it use for this, and  | No scenario: asks which tool and file Cloud Deploy needs. Acceptable recall because the Skaffold requirement shapes every Cloud Deploy setup. |
| E5 #2 (e5q37) | What is the Workload Identity pool for GKE workloads in project acme-prod? | No scenario: asks the format of the Workload Identity pool name, a string that drives no decision. |
| E5 #6 (e5q33) | Which statement about deploying a Cloud Run service with gcloud run deploy and neither --i | No scenario: asks what gcloud run deploy does with neither --image nor --source, a CLI default that drives no design decision. |
| E5 #8 (e5q47) | Which two are retry anti-patterns according to the Cloud Storage retry guide? Each correct | No scenario: asks which two practices the Cloud Storage retry guide calls anti-patterns. Acceptable recall because it sets retry design rules. |
| E5 #19 (e5q39) | A liveness probe uses an HTTP GET on /healthz. Which response codes count as healthy? | No scenario: asks which HTTP codes count as healthy for a probe. Acceptable recall because the range decides what a health endpoint may return. |
| E5 #28 (e5q25) | For each statement about Artifact Registry, select Yes if it is true. | No scenario: Yes/No statements about Artifact Registry. Acceptable recall because they describe what the service stores and how access is scoped. |
| E5 #31 (e5q18) | Which AI applications can be configured as MCP hosts for Google Cloud MCP servers, accordi | No scenario: asks which AI applications can be MCP hosts, a fact that drives no decision. Distractors A, C and D all say Only, which falls without product knowledge. |
| E5 #43 (e5q31) | What are the default settings of the startup probe that Cloud Run adds to a new service wi | No scenario: asks the default startup-probe settings Cloud Run adds. Acceptable recall because defaults decide when to configure a probe. Same fact family as E3 #13 (e3q32). |
| E5 #49 (e5q17) | When starting the Pub/Sub emulator, which project ID must be used? | No scenario: asks which project ID the Pub/Sub emulator needs. Acceptable recall because it decides how local tests are set up. |
| E6 #3 (e6q47) | A Node.js app relies on the Cloud Storage client's built-in retries. What does the retry g | No scenario: asks the Node.js default retry cap in the Cloud Storage retry guide. Acceptable recall because it decides whether to add retries of your own. |
| E6 #10 (e6q5) | Which spec format does API Gateway use to define an API? | No scenario: asks which spec format API Gateway uses. Acceptable recall because the format decides how the API is authored. |
| E6 #11 (e6q49) | What does a Gemini Cloud Assist investigation return when the root cause is uncertain? | No scenario: asks what an investigation returns when the cause is uncertain, a behaviour that drives no decision. Distractors B, C and D (automatic fix, guaranteed answer, paused job) fall without product knowledge. |
| E6 #19 (e6q50) | For each statement about Error Reporting, select Yes if it is true. | No scenario: Yes/No statements about Error Reporting. Statements 2 and 3 repeat the grouping facts of E3 #19 (e3q48) and statement 1 those of E1 #50 (e1q48). |
| E6 #23 (e6q14) | Which encryption does the AlloyDB Auth Proxy set up between the client and the instance? | No scenario: asks which encryption the AlloyDB Auth Proxy sets up, a protocol name that drives no decision; B, C and D fall without product knowledge. |
| E6 #30 (e6q30) | Do Cloud Run health check probes add cost? | No scenario: asks whether Cloud Run health probes add cost, a billing detail that drives no decision. |
| E6 #32 (e6q10) | Web Security Scanner managed scans run on a public app. Which statement about them is true | No scenario: asks which statement about Web Security Scanner managed scans is true. Acceptable recall because the managed-scan limits decide when a custom scan is needed. |
| E6 #36 (e6q18) | A developer uses Cloud Code in VS Code. Which of these does it support for serverless work | No scenario: asks what Cloud Code supports for serverless work. Same fact as E2 #45 (e2q18): Cloud Code covers Cloud Run development. Distractors A, B and D say Only and fall without product knowledge. |
| E6 #41 (e6q45) | A team is choosing how to call Google Cloud APIs from a high-volume service. Which two sta | No scenario: statements about Cloud Client Libraries. Same fact as E2 #13 (e2q47): they are the recommended libraries. |
| E6 #43 (e6q31) | Which destination can Eventarc Advanced deliver to that Eventarc Standard can't? | No scenario: asks which destination only Eventarc Advanced supports. Acceptable recall because destination support decides which tier fits. |
| E6 #50 (e6q40) | An Autopilot cluster runs a NetworkPolicy. Which dataplane enforces it by default? | No scenario: asks which dataplane enforces NetworkPolicy by default on Autopilot. Acceptable recall because it decides which policy features apply. |
| E7 #2 (e7q45) | Code calling Cloud Storage gets several kinds of errors. Which two HTTP statuses should it | No scenario: asks which HTTP statuses to retry. Same decision as E1 #1 (e1q43): retry 429 and 5xx with backoff. |
| E7 #15 (e7q10) | With envelope encryption, how often should an app generate a new data encryption key? | No scenario: asks how often to generate a data encryption key. Acceptable recall because it is the envelope-encryption practice. |
| E7 #22 (e7q31) | A Cloud Run readiness probe has failed and the instance was taken out of traffic. When doe | No scenario: asks the default successThreshold for a Cloud Run readiness probe. Acceptable recall because it decides how quickly an instance rejoins traffic. |
| E7 #23 (e7q15) | A Spanner query runs outside a transaction without options. What kind of read is it? | No scenario: asks which read type Spanner uses by default. Acceptable recall because the default decides when to ask for a stale read. |
| E7 #25 (e7q9) | Artifact Analysis reports a package in an image as malicious. What severity is it given? | No scenario: asks the severity Artifact Analysis gives a malicious package, a label that drives no decision. |
| E7 #30 (e7q14) | How does the Cloud SQL Auth Proxy handle the certificates it uses to reach the instance? | No scenario: asks how the Cloud SQL Auth Proxy handles its certificates. Acceptable recall because it explains why no certificate management is needed. |
| E7 #31 (e7q25) | For each statement about Cloud Run source deploys, select Yes if it is true. | No scenario: Yes/No statements about Cloud Run source deploys. Acceptable recall because they describe how builds and builders behave. |
| E7 #36 (e7q32) | A team must choose between deploying code as a Cloud Run function or a Cloud Run service.  | No scenario: asks which statement about functions versus services is accurate. Same fact as E2 #11 (e2q34): functions are Cloud Run services built from function source. |
| E7 #47 (e7q22) | Who creates a release in Cloud Deploy, in the usual flow? | No scenario: asks who creates a Cloud Deploy release. Acceptable recall because it fixes where CI hands off to delivery. |
| E7 #48 (e7q41) | Which languages have Cloud SQL language connectors that Cloud Run apps can use for public  | No scenario: asks which languages have Cloud SQL connectors, a list that drives no decision. Distractors B, C and D are not serious options. |
| E8 #4 (e8q36) | An HPA targets a ReplicaSet instead of the Deployment. What does the GKE page advise? | No scenario: asks what the GKE page advises for an HPA targeting a ReplicaSet. Same fact as E2 #23 (e2q35): an HPA targets the Deployment. |
| E8 #5 (e8q31) | Which statement about Cloud Run liveness probes is true? | No scenario: asks which statement about Cloud Run liveness probes is true. Acceptable recall because probe types shape health checks. |
| E8 #6 (e8q18) | Where are Google Cloud MCP servers managed and discovered for a project? | No scenario: asks where Google Cloud MCP servers are managed (Agent Registry), a product name that drives no decision. |
| E8 #9 (e8q49) | Error groups appear under a region other than global. What decides the region? | No scenario: asks what decides the region of an Error Reporting group, a detail that drives no decision. |
| E8 #17 (e8q46) | Which statement about the gcloud CLI's own retries is true? | No scenario: asks what the gcloud CLI does on retries. Acceptable recall because the backoff behaviour tells you whether scripts need their own retries. |
| E8 #19 (e8q40) | For each statement about Kubernetes probes, select Yes if it is true. | No scenario: Yes/No statements about probes. Same facts as E1 #8 (e1q50): liveness restarts, readiness only removes traffic. |
| E8 #38 (e8q21) | A team uses gcloud beta run deploy --no-build to skip Cloud Build. What else must the comm | No scenario: asks what else gcloud run deploy --no-build requires. Acceptable recall because the flag is documented as a preview with that requirement. |
| E8 #45 (e8q9) | A Binary Authorization policy requires a 'qa-passed' attestation. What does an attestation | No scenario: asks what a Binary Authorization attestation records. Acceptable recall because it defines what the policy checks. |

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (23)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #1 (e1q43) | A script calling the Cloud Storage JSON API gets HTTP 503 now and then. How should it retr | Distractors A, C and D (tight loop, never retry, one retry) fall without product knowledge. |
| E2 #32 (e2q28) | Tests pass alone but fail randomly when run together in CI. They share one Firestore emula | Distractors B, C and D (retries, weekend CI, production database) fall without product knowledge. |
| E2 #50 (e2q49) | A Go service on GKE uses more CPU than expected in production, but load tests don't reprod | Only Cloud Profiler profiles CPU by function; A, B and D (errors, uptime, latency spans) fall without product knowledge. |
| E3 #17 (e3q45) | Calls to a Google API start failing with HTTP 429 during a nightly batch. What should the  | Same decision as E1 #1 (e1q43): retry a transient or 429 error with exponential backoff. Distractors A, C and D fall without product knowledge. |
| E3 #44 (e3q27) | A build runs unit tests, builds an image, deploys a tagged no-traffic revision and runs sm | Distractors A, B and C (ignore the failure, delete the service, send all traffic to broken code) fall without product knowledge. |
| E3 #49 (e3q21) | A pipeline pushes the image with an explicit docker push step. The team finds no provenanc | Same fact as E1 #11 (e1q22): provenance is generated only for images listed under images. Distractors A, B and D (Maven only, Fridays, private pools) fall without product knowledge. |
| E3 #50 (e3q4) | A mobile client calls an API behind Apigee and starts receiving HTTP 429 responses after a | Same decision as E1 #1 (e1q43): on 429, back off and retry later. Distractors A and B fall without product knowledge. |
| E4 #5 (e4q4) | Internal microservices exchange large volumes of small messages and need low latency and b | Distractors A, B and C (REST, GraphQL over HTTP/1, SOAP) fall on the stem's bidirectional-streaming cue without Google Cloud knowledge, and gRPC is the only streaming style. |
| E5 #4 (e5q5) | A company moves an API's backend from Cloud Run functions to a Cloud Run service. Clients  | Distractors A and C (caching all responses, copying function code) fall without product knowledge; D echoes the stem's URL requirement. |
| E5 #31 (e5q18) | Which AI applications can be configured as MCP hosts for Google Cloud MCP servers, accordi | No scenario: asks which AI applications can be MCP hosts, a fact that drives no decision. Distractors A, C and D all say Only, which falls without product knowledge. |
| E5 #34 (e5q42) | A new service streams rows into BigQuery with the Storage Write API. Which protocol does G | Distractors C and D (SOAP, FTP) are not serious options. |
| E6 #4 (e6q19) | Security wants a record of which AI agent tool calls hit Google Cloud MCP servers. Which s | Distractors B, C and D (image scanning, job scheduler, profiler) fall without product knowledge; only Audit Logs record API activity. |
| E6 #11 (e6q49) | What does a Gemini Cloud Assist investigation return when the root cause is uncertain? | No scenario: asks what an investigation returns when the cause is uncertain, a behaviour that drives no decision. Distractors B, C and D (automatic fix, guaranteed answer, paused job) fall without product knowledge. |
| E6 #36 (e6q18) | A developer uses Cloud Code in VS Code. Which of these does it support for serverless work | No scenario: asks what Cloud Code supports for serverless work. Same fact as E2 #45 (e2q18): Cloud Code covers Cloud Run development. Distractors A, B and D say Only and fall without product knowledge. |
| E6 #37 (e6q3) | A VM-based app must stay up if one zone fails. What is the basic design rule? | Foundational fact (spread instances across zones); distractors A, C and D fall without product knowledge. |
| E7 #32 (e7q18) | An API developer wants to build and debug Apigee proxies from the IDE. Which tool lists Ap | Cloud Code is the only IDE tool among the options; B, C and D fall without product knowledge. |
| E7 #33 (e7q5) | Product managers want latency, traffic and error data for an API served through API Gatewa | Distractors A, B and C (nothing without OpenTelemetry, only billing, only backend logs) fall without product knowledge. |
| E7 #45 (e7q35) | A GKE app's memory use grows with load, and CPU stays flat. HPA should add Pods when memor | Same decision as E1 #45 (e1q36): scale an HPA on the metric that tracks the load. The key repeats the stem's memory, and A, B and C fall without product knowledge. |
| E7 #48 (e7q41) | Which languages have Cloud SQL language connectors that Cloud Run apps can use for public  | No scenario: asks which languages have Cloud SQL connectors, a list that drives no decision. Distractors B, C and D are not serious options. |
| E8 #18 (e8q33) | A deploy fails because the source has no Dockerfile and buildpacks can't detect the langua | Distractors B, C and D (min instances, affinity, --no-traffic) fall without product knowledge once the stem names the missing Dockerfile. |
| E8 #29 (e8q10) | An app behind IAP should only be reachable from company-managed devices. Which IAP capabil | Distractors B and D (uniform bucket access, signed URLs) are Cloud Storage features and A is not an IAP feature, so they fall without product knowledge. |
| E8 #40 (e8q14) | Ten Cloud Run services all call each other. Which identity setup does the Cloud Run auth g | Distractors A, B and D (shared Editor account, default compute account, no identity) fall without product knowledge. |
| E8 #46 (e8q19) | A developer wants to run Kubernetes YAML with editing help and create a GKE cluster from i | Same decision as E2 #45 (e2q18): Cloud Code is the IDE extension for Kubernetes and Cloud Run development. Cloud Code is the only IDE extension among the options. |

## Other notes (0)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).


## Near-duplicate check (6 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E2Q50 (e2q49) ~ E5Q39 (e5q48) | 0.02 | 1.00 |
| E1Q49 (e1q18) ~ E2Q45 (e2q18) | 0.00 | 0.60 |
| E2Q50 (e2q49) ~ E8Q28 (e8q50) | 0.00 | 0.60 |
| E3Q41 (e3q7) ~ E4Q35 (e4q6) | 0.00 | 0.60 |
| E5Q39 (e5q48) ~ E8Q28 (e8q50) | 0.00 | 0.60 |
| E7Q50 (e7q2) ~ E8Q14 (e8q2) | 0.03 | 0.60 |
