# Question audit: ACE (gcp-ace)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://cloud.google.com/learn/certification/cloud-engineer). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report gcp-ace` after editing `gcp-ace.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 2 | 46 | 2 | 0 | 2.00 | 2.06 | 2 | 3 |
| 2 | 50 | 7 | 40 | 3 | 0 | 1.92 | 2.20 | 1 | 2 |
| 3 | 50 | 12 | 36 | 2 | 0 | 1.80 | 2.22 | 3 | 9 |
| 4 | 50 | 17 | 32 | 1 | 0 | 1.68 | 2.08 | 3 | 15 |
| 5 | 50 | 21 | 27 | 2 | 0 | 1.62 | 1.96 | 7 | 14 |
| 6 | 50 | 28 | 21 | 1 | 0 | 1.46 | 2.08 | 2 | 15 |
| 7 | 50 | 27 | 23 | 0 | 0 | 1.46 | 1.92 | 10 | 28 |
| 8 | 50 | 26 | 24 | 0 | 0 | 1.48 | 1.92 | 7 | 25 |
| All | 400 | 140 | 249 | 11 | 0 | 1.68 | 2.06 | 35 | 111 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Setting up a cloud solution environment | 80 | 1.68 | 1.90 | 1% |
| 2 Planning and implementing a cloud solution | 120 | 1.70 | 2.87 | 2% |
| 3 Ensuring the successful operation of a cloud solution | 120 | 1.69 | 2.80 | 2% |
| 4 Configuring access and security | 80 | 1.62 | 2.08 | 6% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (1)

More than one option is defensible, or the stem leaves out a deciding fact.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #20 (e3q50) | Org policy blocks service account key creation, but an on-premises script must call Google | B (an approved, documented key exception) is also defensible: the stem says there is no external identity provider, and a user who impersonates the SA cannot run an unattended on-premises script. The explanation itself calls the exception a last resort, with no criterion in the stem ruling it out. |

## Duplicates (59)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E3 #9 (e3q49) | Which kind of service account does Google create and manage so a service such as Cloud Bui | No scenario: asks which account type Google manages for services. Same fact as statement 2 of E1 #8 (e1q50). |
| E3 #46 (e3q42) | A user has Viewer on the organization and Storage Admin on project p1. What can the user d | Same decision as E1 #1 (e1q43): allow grants are additive, so a grant at one level works without matching grants at another. |
| E4 #4 (e4q10) | A project must move from the old billing account to a new one. Which access do you need? | Same decision as E1 #47 (e1q7): Billing Account User plus Project Billing Manager to link a project to a billing account. |
| E4 #10 (e4q47) | An app on AWS EC2 must write to a Cloud Storage bucket without Google service account keys | Same decision as E1 #20 (e1q49): an external workload gets keyless access through Workload Identity Federation, not Workforce. |
| E4 #11 (e4q44) | An on-call group needs Compute Admin only between 18:00 and 08:00. What can enforce this i | Same decision as E1 #4 (e1q45): a time-limited grant is an IAM Condition on the binding. |
| E4 #18 (e4q32) | A Cloud Run function serves HTTP. You deployed a new version and want 20% of traffic on it | Same decision as E1 #16 (e1q29): deploy a revision with no traffic, then split a percentage with update-traffic. |
| E4 #19 (e4q16) | GKE nodes must have only internal IPs, yet Pods need to download packages from the interne | Same decision as E1 #17 (e1q37): private VMs or nodes get outbound internet through Cloud NAT. |
| E4 #24 (e4q15) | An app must process each message published to a Pub/Sub topic with a small function and no | A, B and C all need servers or a poller, against the stem's 'no servers', and the key echoes 'Pub/Sub'. Same decision as E1 #43 (e1q16): a Cloud Run function with a trigger instead of polling. |
| E4 #38 (e4q43) | A role granted on the organization should not apply in the Sandbox folder. Can you remove  | Same fact as E1 #28 (e1q44): an inherited allow grant cannot be removed lower down. |
| E5 #8 (e5q47) | Ravi must deploy VMs that run as batch-sa@ but must never get tokens for it from his lapto | Same decision as E1 #12 (e1q47): Service Account User (actAs) lets someone attach a service account, while Token Creator does not. |
| E5 #12 (e5q44) | A deny policy blocks project deletion for everyone, but the security team's break-glass gr | Same decision as E2 #38 (e2q45): a deny policy with an exception principal for the break-glass group. |
| E5 #25 (e5q49) | A batch tool needs a service account access token valid for 8 hours. By default, tokens la | Same fact as statement 3 of E1 #8 (e1q50): the 1-hour token lifetime can be extended to 12 hours by an organization policy. |
| E5 #26 (e5q45) | For each statement about IAM inheritance, select Yes if it is true. | No scenario: statements about IAM inheritance. Statement 1 repeats E1 #15 (e1q41): a grant on a parent applies to its projects. |
| E5 #50 (e5q50) | Which two are good practices for service accounts? Each correct answer is a complete solut | No scenario: asks for good practices. A, C and E (Editor, one shared account, keys in images) are not serious options. B repeats E3 #35 (e3q46) and D repeats E1 #50 (e1q48). |
| E6 #7 (e6q20) | A file server in your data center holds 30 TB that must sync to Cloud Storage every night  | Same decision as E1 #5 (e1q21): Storage Transfer Service for a large, scheduled, recurring copy, against custom code, an appliance or a manual copy. |
| E6 #14 (e6q32) | Developers push new images to Artifact Registry. GKE should run them without anyone copyin | Same fact as E1 #48 (e1q32): GKE nodes pull from Artifact Registry with the node service account, which needs Artifact Registry Reader. |
| E6 #26 (e6q9) | A lab project must stop costing money automatically once its budget is exceeded, and it ru | Same decision as E2 #48 (e2q7): connect the budget to Pub/Sub so code can act on it. |
| E6 #32 (e6q10) | Where should you create the BigQuery dataset for billing export if you want the initial ba | Same fact as E3 #30 (e3q9): only multi-region datasets get the billing export backfill from the start of the previous month. |
| E6 #34 (e6q21) | An app needs a relational database. Which two requirements point to Spanner rather than Cl | Same decision as E2 #45 (e2q18): Spanner for horizontal scale and global strongly consistent writes, against Cloud SQL. |
| E6 #36 (e6q18) | A global gaming leaderboard needs sub-millisecond reads of frequently changing scores, bac | Same decision as E1 #36 (e1q19): Memorystore as a managed in-memory cache. |
| E6 #38 (e6q27) | Before a risky OS upgrade, you want a backup of the whole VM, including its config and all | Same fact as E1 #9 (e1q28): a machine image captures the VM configuration and all its disks. |
| E6 #41 (e6q45) | A security review asks which principals hold permissions they never use in a project. Whic | Same decision as E2 #30 (e2q44): the IAM recommender finds unused permissions from usage. |
| E6 #43 (e6q31) | You want to move traffic to a tagged Cloud Run revision named blue in steps of 25%. What s | Same decision as E1 #16 (e1q29): update-traffic sets the percentage of traffic per revision. |
| E7 #2 (e7q45) | For each statement about deny policies, select Yes if it is true. | No scenario: statements about deny policies. Statement 1 repeats an option of E1 #28 (e1q44) and statement 3 repeats E4 #9 (e4q45). |
| E7 #5 (e7q6) | A team wants both monitoring dashboards and logs working for a new project from day one, u | Same fact as E1 #38 (e1q39): VM memory metrics come from the Ops Agent. |
| E7 #10 (e7q7) | Which statement about Cloud Billing accounts and projects is true? | No scenario: statements about billing accounts and projects. Same fact as E6 #20 (e6q7): a project has at most one billing account. |
| E7 #11 (e7q50) | An engineer needs to run gcloud commands as deploy-sa@ for a one-time fix, without a key.  | Same decision as E1 #50 (e1q48): impersonate a service account without a key with Token Creator and the gcloud flag. |
| E7 #12 (e7q17) | Which two workloads fit Cloud Run better than GKE? Each correct answer is a complete solut | No scenario: asks which workloads fit Cloud Run. B repeats E2 #17 (e2q15) and E must be read with E3 #37 (e3q15): the same two decisions. |
| E7 #13 (e7q49) | Which statement about service agents is true? | No scenario: asks which statement about service agents is true. Same fact as E3 #9 (e3q49): Google manages service agents. |
| E7 #15 (e7q10) | A developer project uses the Gemini API heavily. You want usage of that API paused in that | Same decision as E2 #21 (e2q8): a spend cap budget pauses a supported service in one project. |
| E7 #17 (e7q13) | Which statement about instance templates is true? | No scenario: asks which statement about instance templates is true. Same fact as E2 #44 (e2q13): templates are immutable. |
| E7 #19 (e7q27) | Snapshots of production disks are created daily. Old ones pile up and cost money. How shou | Same decision as E1 #6 (e1q27): a snapshot schedule with a retention period. |
| E7 #22 (e7q31) | A Cloud Run service sometimes has a sudden burst of thousands of requests. Instances scale | Same decision as E3 #13 (e3q32): cap Cloud Run max instances to protect a backend. |
| E7 #24 (e7q21) | A team needs managed PostgreSQL with automatic storage growth for a regional line-of-busin | Same decision as E4 #17 (e4q18): Cloud SQL as managed relational database for a regional app. |
| E7 #25 (e7q9) | Finance wants a dashboard of daily costs by project and service built on SQL. What should  | Same decision as E1 #33 (e1q10): export billing data to BigQuery to query costs with SQL. |
| E7 #30 (e7q14) | A legacy app needs exactly 3 vCPUs and 20 GB of memory on general-purpose hardware. What s | Same decision as E1 #29 (e1q14): a custom machine type for an exact vCPU and memory need. |
| E7 #32 (e7q18) | A product catalog for a mobile app needs flexible JSON-like documents, offline sync and no | Same decision as E1 #49 (e1q18): Firestore for a serverless document database for mobile apps. |
| E7 #33 (e7q5) | Auditors ask for a list of every Compute Engine VM across all projects, with their machine | Same decision as E1 #21 (e1q6): use Cloud Asset Inventory for an organization-wide resource list. |
| E7 #34 (e7q3) | A new project will use Compute Engine, GKE and Cloud Run. What must happen before resource | Same decision as E1 #37 (e1q3): enable the product APIs in the project first. |
| E7 #41 (e7q46) | A Compute Engine VM needs to call the Cloud Translation API. What is the recommended crede | Same decision as E1 #34 (e1q46): use the VM's attached service account instead of keys or tokens. |
| E7 #42 (e7q1) | A company has three business units, each with prod and non-prod environments, and wants po | Same decision as E1 #7 (e1q1): folders per environment so policies are inherited by projects. |
| E7 #48 (e7q41) | An admin wants to grant Compute Network Admin to the network team on a folder. What happen | Same fact as E1 #15 (e1q41): a role granted on a folder is inherited by its projects. |
| E8 #1 (e8q6) | A new standalone project needs two things before engineers can create Compute Engine VMs.  | Same decision as E1 #37 (e1q3): enable the product API in the project; the other half is the billing link. |
| E8 #4 (e8q36) | Which statement about expanding a subnet's primary IPv4 range is true? | No scenario: asks which statement about expanding a subnet is true. Same fact as E1 #45 (e1q36): a primary range can be expanded but not shrunk. |
| E8 #7 (e8q1) | A university wants each research lab to have its own projects, while central IT sets secur | Same decision as E1 #7 (e1q1): set the rules on the organization so every project inherits them. |
| E8 #8 (e8q35) | A bucket of medical images must be encrypted with a key the hospital controls and can disa | Option E repeats E2 #23 (e2q35): the Storage service agent needs Encrypter/Decrypter on the key. |
| E8 #11 (e8q11) | A web app on VMs must keep running during a zone outage, and you don't want to manage VMs  | Same decision as E1 #35 (e1q12): a regional MIG for survival of a zone outage. |
| E8 #20 (e8q45) | A user has Owner on a project, and an organization deny policy denies resourcemanager.proj | Same fact as E1 #28 (e1q44): a deny policy is checked first and overrides an allow grant. |
| E8 #22 (e8q4) | Contractors from a partner company use Okta and need temporary console access to one proje | Same decision as E1 #3 (e1q5): Workforce Identity Federation for people from an external identity provider with no accounts to sync. |
| E8 #23 (e8q22) | An existing project uses the auto mode default network, but you now need control over each | Same decision as E1 #11 (e1q22): a custom mode VPC when you must control subnet ranges. |
| E8 #25 (e8q32) | A team wants to deploy an agent to Agent Runtime on Gemini Enterprise Agent Platform. What | Same fact as E3 #32 (e3q17): Agent Runtime hosts, scales and operates the agent. |
| E8 #28 (e8q50) | A Pod needs to call Cloud Storage. Which is the recommended setup on GKE? | Same decision as E2 #20 (e2q48): Workload Identity Federation for GKE gives each Pod its own keyless identity. |
| E8 #29 (e8q10) | A team lead must link new projects to the billing account but should not see or change bud | Same decision as E1 #47 (e1q7): Billing Account User is the role for linking projects to a billing account. |
| E8 #33 (e8q27) | You need a weekly snapshot of a VM's disks every Sunday at 02:00 and must keep 8 weeks. Wh | Same decision as E1 #6 (e1q27): a snapshot schedule with a retention period. |
| E8 #38 (e8q21) | Which database keeps strong consistency while serving writes from multiple regions, for a  | Same decision as E2 #45 (e2q18): Spanner for strong consistency across regions. |
| E8 #40 (e8q14) | For each statement about Compute Engine options, select Yes if it is true. | No scenario: statements about Compute Engine options. Statement 1 repeats E1 #30 (e1q11) and statement 3 repeats E1 #29 (e1q14). |
| E8 #41 (e8q25) | Which statement about Infrastructure Manager is true? | No scenario: asks which statement about Infrastructure Manager is true. Same fact as E1 #32 (e1q25): it runs Terraform as a managed service with revisions. |
| E8 #45 (e8q9) | Which data does the detailed usage cost export add compared to the standard export? | Same fact as E1 #33 (e1q10): the detailed usage cost export carries resource-level rows. |
| E8 #46 (e8q19) | Several VMs need a shared Linux file system for a content management app, with NFS and min | Same decision as E1 #18 (e1q20): Filestore for a shared NFS file system. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (7)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E2 #32 (e2q28) | You need a list of all running VMs in a project with their zones and internal IPs from the | Foundational command: 'gcloud compute instances list' for listing VMs. A, B and D list other things (feeds, zones, disks) and C echoes the stem's 'running VMs'. |
| E4 #3 (e4q9) | Billing data is exported to BigQuery. You want the top 10 SKUs by cost last month. What sh | Common sense answers it: query the exported table grouped by SKU. B, C and D are not serious options (C names a non-existent export), and the key echoes 'export' and 'top 10 by cost'. |
| E5 #45 (e5q43) | Who automatically gets the Owner role when a new project is created? | No scenario: asks who gets Owner on a new project; common sense points to the creator and the distractors are not serious. |
| E6 #13 (e6q28) | In the console, you need to find all VMs with the label env=prod that are currently runnin | Common sense answers it: filter the VM list by label. A, B and D are not serious options and the key echoes 'label'. |
| E6 #48 (e6q43) | Which basic role is the newer equivalent of the legacy Owner role and supports IAM Conditi | No scenario: asks which newer basic role matches Owner. A naming fact that drives no decision. |
| E8 #15 (e8q41) | Which principal identifier grants a role to the Google group dev-team@example.com? | No scenario: asks which prefix identifies a group; common sense points to 'group:' and the other prefixes name other principal types. |
| E8 #31 (e8q29) | You want to list the nodes, Pods and Services in a GKE cluster to check its inventory. Whi | Common sense answers it: kubectl lists nodes, Pods and Services. The other options are CLIs of other products and the key echoes the Kubernetes terms of the stem. |

## Low-context stems (35)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #8 (e1q50) | For each statement about service accounts, select Yes if it is true. | No scenario: statements about what a service account is and who manages service agents. |
| E1 #28 (e1q44) | Which two statements about IAM policies are true? Each correct answer is a complete soluti | No scenario: asks which IAM policy statements are true; acceptable recall because deny order and inheritance drive grant decisions. |
| E2 #49 (e2q50) | For each statement about attaching service accounts, select Yes if it is true. | No scenario: statements about attaching service accounts to a VM. |
| E3 #5 (e3q36) | Two VPC firewall rules match the same ingress traffic, both with priority 1000: one allows | No scenario: asks what happens when an allow and a deny rule share a priority; acceptable recall because rule precedence decides how firewall rules are written. |
| E3 #9 (e3q49) | Which kind of service account does Google create and manage so a service such as Cloud Bui | No scenario: asks which account type Google manages for services. Same fact as statement 2 of E1 #8 (e1q50). |
| E3 #17 (e3q45) | For each statement about IAM roles, select Yes if it is true. | No scenario: statements about IAM role types; acceptable recall because predefined and custom role maintenance drives role choice. |
| E4 #9 (e4q45) | Who can create IAM deny policies on an organization? | No scenario: asks who can create deny policies. The key is the only option that is not a role, and it repeats the stem's 'deny'. |
| E4 #22 (e4q17) | Which statement correctly compares deploying to Cloud Run and to GKE Standard? | No scenario: compares Cloud Run and GKE Standard in general terms; acceptable recall because the choice of compute platform is a named skill. |
| E4 #50 (e4q40) | For each statement about network logs, select Yes if it is true. | No scenario: statements about VPC Flow Logs and firewall logging; acceptable recall because the outline names both log types. |
| E5 #7 (e5q11) | Which statement about Spot VMs is true? | No scenario: asks which statement about Spot VMs is true; acceptable recall because Spot behaviour (no SLA, no live migration) decides which workloads fit. |
| E5 #15 (e5q8) | Who can change the payment method on a Cloud Billing account? | No scenario: asks which billing role changes the payment method; acceptable recall because billing roles decide who gets what access. |
| E5 #22 (e5q38) | How long are Admin Activity audit logs kept in the _Required bucket, and can you change it | No scenario: asks the retention of the _Required bucket; acceptable recall because log bucket retention is a named configuration skill. |
| E5 #26 (e5q45) | For each statement about IAM inheritance, select Yes if it is true. | No scenario: statements about IAM inheritance. Statement 1 repeats E1 #15 (e1q41): a grant on a parent applies to its projects. |
| E5 #36 (e5q6) | Your team turns on Google Cloud Observability for a new project so that metrics and logs a | No scenario: asks which statement about Google Cloud Observability is true; acceptable recall because knowing what is automatic decides what to set up. |
| E5 #45 (e5q43) | Who automatically gets the Owner role when a new project is created? | No scenario: asks who gets Owner on a new project; common sense points to the creator and the distractors are not serious. |
| E5 #50 (e5q50) | Which two are good practices for service accounts? Each correct answer is a complete solut | No scenario: asks for good practices. A, C and E (Editor, one shared account, keys in images) are not serious options. B repeats E3 #35 (e3q46) and D repeats E1 #50 (e1q48). |
| E6 #45 (e6q37) | For each statement about Cloud NAT, select Yes if it is true. | No scenario: statements about Cloud NAT; acceptable recall because Cloud NAT is a named networking skill. |
| E6 #48 (e6q43) | Which basic role is the newer equivalent of the legacy Owner role and supports IAM Conditi | No scenario: asks which newer basic role matches Owner. A naming fact that drives no decision. |
| E7 #2 (e7q45) | For each statement about deny policies, select Yes if it is true. | No scenario: statements about deny policies. Statement 1 repeats an option of E1 #28 (e1q44) and statement 3 repeats E4 #9 (e4q45). |
| E7 #6 (e7q19) | Which statement about Cloud Storage bucket locations is true? | No scenario: asks which statement about bucket locations is true; acceptable recall because a bucket's location cannot change and drives design. |
| E7 #10 (e7q7) | Which statement about Cloud Billing accounts and projects is true? | No scenario: statements about billing accounts and projects. Same fact as E6 #20 (e6q7): a project has at most one billing account. |
| E7 #12 (e7q17) | Which two workloads fit Cloud Run better than GKE? Each correct answer is a complete solut | No scenario: asks which workloads fit Cloud Run. B repeats E2 #17 (e2q15) and E must be read with E3 #37 (e3q15): the same two decisions. |
| E7 #13 (e7q49) | Which statement about service agents is true? | No scenario: asks which statement about service agents is true. Same fact as E3 #9 (e3q49): Google manages service agents. |
| E7 #17 (e7q13) | Which statement about instance templates is true? | No scenario: asks which statement about instance templates is true. Same fact as E2 #44 (e2q13): templates are immutable. |
| E7 #26 (e7q47) | Who can create a key for a service account? | No scenario: asks who can create service account keys; acceptable recall because key creation rights decide who may hold long-lived credentials. |
| E7 #36 (e7q32) | Which statement about Cloud Run revisions is true? | No scenario: asks which statement about Cloud Run revisions is true; acceptable recall because immutable revisions underpin traffic splitting and rollback. |
| E7 #47 (e7q22) | Which statement about VPC networks and subnets is true? | No scenario: asks which statement about VPCs and subnets is true; acceptable recall because VPC and subnet scope decides how networks are laid out. |
| E7 #50 (e7q2) | Which statement about organization policies and IAM is true? | No scenario: asks which statement about organization policies and IAM is true; acceptable recall because the split decides which control to use. |
| E8 #4 (e8q36) | Which statement about expanding a subnet's primary IPv4 range is true? | No scenario: asks which statement about expanding a subnet is true. Same fact as E1 #45 (e1q36): a primary range can be expanded but not shrunk. |
| E8 #6 (e8q18) | Which statement about the Archive storage class is true? | No scenario: asks which statement about the Archive class is true; acceptable recall because minimum storage durations decide class choice. |
| E8 #14 (e8q2) | Which kind of organization policy constraint takes a list of allowed or denied values, suc | No scenario: asks which constraint type takes a list of values; acceptable recall because the constraint type decides how a policy is written. |
| E8 #15 (e8q41) | Which principal identifier grants a role to the Google group dev-team@example.com? | No scenario: asks which prefix identifies a group; common sense points to 'group:' and the other prefixes name other principal types. |
| E8 #17 (e8q46) | Which statement about service account keys is true? | No scenario: asks which statement about service account keys is true; acceptable recall because key lifetime drives the keyless guidance. |
| E8 #40 (e8q14) | For each statement about Compute Engine options, select Yes if it is true. | No scenario: statements about Compute Engine options. Statement 1 repeats E1 #30 (e1q11) and statement 3 repeats E1 #29 (e1q14). |
| E8 #41 (e8q25) | Which statement about Infrastructure Manager is true? | No scenario: asks which statement about Infrastructure Manager is true. Same fact as E1 #32 (e1q25): it runs Terraform as a managed service with revisions. |

## Possibly stale facts (1)

Product names, defaults or limits that may have changed; recheck the source.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #15 (e3q20) | Existing apps use Apache Kafka clients and the team wants Google to run the brokers. Which | Option D offers Pub/Sub Lite as a viable Kafka-client path, but docs.cloud.google.com/pubsub/lite/docs says it is deprecated, closed to new customers and turned down on 2027-01-31. |

## Giveaways (29)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #43 (e1q16) | A small function must run each time a new file lands in a Cloud Storage bucket. Which opti | A, B and C are not serious options (a polling VM, a boot-time startup script, a GKE CronJob) and the key echoes the stem's 'new file lands in a bucket'. |
| E2 #32 (e2q28) | You need a list of all running VMs in a project with their zones and internal IPs from the | Foundational command: 'gcloud compute instances list' for listing VMs. A, B and D list other things (feeds, zones, disks) and C echoes the stem's 'running VMs'. |
| E3 #22 (e3q14) | An app vendor licenses its software per physical core and requires a specific Windows vers | B, C and D are not serious options for a Windows licence and full admin access: Cloud Run, Cloud Run functions and Autopilot hide the OS, and the key echoes 'full admin access'. |
| E3 #32 (e3q17) | A team built an AI agent with the Agent Development Kit and wants Google to host, scale an | The three distractors (VM, GKE cluster, Workstations) are self-managed or unrelated to hosting, and the key repeats the stem's 'agent'. |
| E3 #35 (e3q46) | Three microservices run on Cloud Run. Each needs different access. How many user-managed s | The key repeats the stem's 'Three' and 'each needs different access'; A and B are not serious options. |
| E4 #3 (e4q9) | Billing data is exported to BigQuery. You want the top 10 SKUs by cost last month. What sh | Common sense answers it: query the exported table grouped by SKU. B, C and D are not serious options (C names a non-existent export), and the key echoes 'export' and 'top 10 by cost'. |
| E4 #9 (e4q45) | Who can create IAM deny policies on an organization? | No scenario: asks who can create deny policies. The key is the only option that is not a role, and it repeats the stem's 'deny'. |
| E4 #12 (e4q28) | Data scientists want managed Jupyter notebooks connected to Google Cloud services. Which p | B, C and D are not notebook products (a terminal editor, a cache, batch containers), and the key echoes 'managed notebooks'. |
| E4 #17 (e4q18) | A web shop on MySQL in one data center moves to Google Cloud with minimal changes. Which p | B, C and D are not MySQL-compatible choices, and the key echoes the stem's 'MySQL'. |
| E4 #20 (e4q19) | Order events must be decoupled from several downstream consumers. Which two products are m | A, B and C are a file service, a cache and a database; any reader knows they are not messaging services. |
| E4 #24 (e4q15) | An app must process each message published to a Pub/Sub topic with a small function and no | A, B and C all need servers or a poller, against the stem's 'no servers', and the key echoes 'Pub/Sub'. Same decision as E1 #43 (e1q16): a Cloud Run function with a trigger instead of polling. |
| E4 #33 (e4q8) | A team only wants alerts about BigQuery spending across the billing account, not other ser | B, C and D (a quota, a new billing account, a new organization) are not serious ways to scope a budget, and the key echoes 'scope' and 'BigQuery'. |
| E5 #9 (e5q41) | No predefined role fits a team exactly. Which approach usually saves the most work when yo | The key is the only option that reduces work; the others (Editor plus deny, basic roles, every permission from scratch) are not serious. |
| E5 #28 (e5q25) | A company wants to start from Google's open-source Terraform reference for an enterprise l | A, C and D (Kubernetes packages, config sync, a terminal) are not landing-zone tools, and the key echoes 'landing zone' and 'Terraform'. |
| E5 #35 (e5q30) | You must run 10 replicas of the web Deployment right away for a test. What should you run? | The key repeats the stem's 'replicas' and '10'; B and D are not serious options for setting a replica count. |
| E5 #42 (e5q46) | A vendor tool only supports JSON keys, and security allows one key as an exception. What r | A, B and C (keep the key forever, email it, grant Owner) are not serious options; only D reduces risk. |
| E5 #50 (e5q50) | Which two are good practices for service accounts? Each correct answer is a complete solut | No scenario: asks for good practices. A, C and E (Editor, one shared account, keys in images) are not serious options. B repeats E3 #35 (e3q46) and D repeats E1 #50 (e1q48). |
| E6 #13 (e6q28) | In the console, you need to find all VMs with the label env=prod that are currently runnin | Common sense answers it: filter the VM list by label. A, B and D are not serious options and the key echoes 'label'. |
| E6 #21 (e6q35) | A streaming Dataflow pipeline seems stalled. Where can you check its status and stage deta | B, C and D (a Cloud SQL page, billing reports, a peering page) cannot show a Dataflow job's state, and the key echoes 'Dataflow'. |
| E6 #22 (e6q12) | Each new web VM must install packages and pull app config on first boot, without baking a  | A, C and D (a snapshot schedule, a network tag, a label) cannot run commands at boot, and the key echoes 'first boot' as 'startup script'. |
| E6 #49 (e6q17) | A team must run a third-party Helm chart that installs operators, CRDs and a StatefulSet.  | A, B and C are not Kubernetes platforms, so the stem's 'Helm chart ... CRDs ... StatefulSet' leaves only D. |
| E7 #4 (e7q26) | You must SSH to a VM from Cloud Shell and don't want to manage keys yourself. What should  | B is the only command that signs in; A, C and D (start, copy, email a key) are not serious options and the key echoes 'SSH'. |
| E7 #9 (e7q16) | A Cloud Run function must run when an object is deleted from a bucket. Which event type sh | A and C are not Cloud Storage events and the key repeats the stem's 'deleted'; only D is a plausible rival. |
| E7 #27 (e7q38) | An app should export Prometheus-style counters to Cloud Monitoring with vendor-neutral lib | A, B and D (Logs Explorer, Profiler, billing export) cannot write metrics, and the key echoes 'vendor-neutral libraries'. |
| E7 #39 (e7q36) | A temporary rule must open TCP 8080 to the web VMs during testing and be easy to turn off  | B and D (a route, external IPs) cannot open a port, and the key echoes 'turn off later without deleting it'. |
| E8 #3 (e8q20) | A small team must upload 20 GB of local log files to a bucket once. What is simplest? | A and B (a Dataflow pipeline, an appliance) are not serious options for 20 GB, and the key echoes 'simplest'. |
| E8 #12 (e8q17) | An event-driven app must react to messages from many Google sources and route them to Clou | A, B and D (CDN, NAT, DNS) are not event routers, and the key echoes 'route these events'. |
| E8 #16 (e8q44) | The legacy Editor role was granted to a team in production. What should you replace it wit | C and D (a custom role with every permission, Owner) are broader than Editor, and the key repeats the stem's 'replace'. |
| E8 #31 (e8q29) | You want to list the nodes, Pods and Services in a GKE cluster to check its inventory. Whi | Common sense answers it: kubectl lists nodes, Pods and Services. The other options are CLIs of other products and the key echoes the Kubernetes terms of the stem. |

## Other notes (0)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).


## Near-duplicate check (17 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E1Q49 (e1q18) ~ E3Q16 (e3q18) | 0.00 | 1.00 |
| E2Q4 (e2q20) ~ E4Q42 (e4q21) | 0.00 | 1.00 |
| E3Q41 (e3q7) ~ E5Q15 (e5q8) | 0.00 | 1.00 |
| E1Q12 (e1q47) ~ E4Q40 (e4q49) | 0.00 | 0.60 |
| E1Q18 (e1q20) ~ E8Q46 (e8q19) | 0.03 | 0.60 |
| E1Q49 (e1q18) ~ E5Q31 (e5q18) | 0.03 | 0.60 |
| E1Q49 (e1q18) ~ E6Q36 (e6q18) | 0.00 | 0.60 |
| E2Q45 (e2q18) ~ E7Q32 (e7q18) | 0.03 | 0.60 |
| E3Q16 (e3q18) ~ E5Q31 (e5q18) | 0.00 | 0.60 |
| E3Q16 (e3q18) ~ E6Q36 (e6q18) | 0.00 | 0.60 |
| E3Q28 (e3q19) ~ E7Q32 (e7q18) | 0.03 | 0.60 |
| E3Q41 (e3q7) ~ E4Q29 (e4q7) | 0.03 | 0.60 |
| E3Q41 (e3q7) ~ E8Q29 (e8q10) | 0.05 | 0.60 |
| E4Q29 (e4q7) ~ E5Q15 (e5q8) | 0.00 | 0.60 |
| E4Q29 (e4q7) ~ E8Q29 (e8q10) | 0.03 | 0.60 |
| E5Q15 (e5q8) ~ E8Q29 (e8q10) | 0.00 | 0.60 |
| E8Q18 (e8q33) ~ E8Q31 (e8q29) | 0.00 | 0.60 |
