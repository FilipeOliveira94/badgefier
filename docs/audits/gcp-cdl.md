# Question audit: CDL (gcp-cdl)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://cloud.google.com/learn/certification/cloud-digital-leader). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report gcp-cdl` after editing `gcp-cdl.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 29 | 21 | 0 | 0 | 1.42 | 1.78 | 13 | 18 |
| 2 | 50 | 35 | 15 | 0 | 0 | 1.30 | 1.76 | 14 | 22 |
| 3 | 50 | 40 | 10 | 0 | 0 | 1.20 | 1.64 | 22 | 33 |
| 4 | 50 | 44 | 6 | 0 | 0 | 1.12 | 1.54 | 25 | 38 |
| 5 | 50 | 43 | 7 | 0 | 0 | 1.14 | 1.60 | 22 | 47 |
| 6 | 50 | 42 | 8 | 0 | 0 | 1.16 | 1.48 | 27 | 45 |
| 7 | 50 | 42 | 8 | 0 | 0 | 1.16 | 1.62 | 21 | 48 |
| 8 | 50 | 44 | 6 | 0 | 0 | 1.12 | 1.54 | 24 | 50 |
| All | 400 | 319 | 81 | 0 | 0 | 1.20 | 1.62 | 168 | 301 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Digital transformation with Google Cloud | 72 | 1.17 | 2.69 | 0% |
| 2 Exploring data transformation with Google Cloud | 72 | 1.32 | 2.67 | 0% |
| 3 Innovating with Google Cloud artificial intelligence | 72 | 1.14 | 2.64 | 0% |
| 4 Modernize infrastructure and applications with Google Cloud | 72 | 1.31 | 2.53 | 0% |
| 5 Trust and security with Google Cloud | 72 | 1.07 | 2.38 | 0% |
| 6 Scaling with Google Cloud operations | 40 | 1.23 | 1.90 | 0% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (138)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #4 (e2q20) | A company's spam filter has thousands of hand-written rules that keep breaking. Why might  | Same fact as E1 #36 (e1q19): ML learns patterns from example data instead of hand-written rules. |
| E3 #15 (e3q20) | A sales team uses an AI agent that researches leads, drafts emails and updates the CRM by  | Same fact as E1 #3 (e1q5): agentic AI plans and acts with tools toward a goal. |
| E3 #30 (e3q9) | Under the shared responsibility model, which task stays with the customer even with SaaS? | No scenario: which task stays with the customer under SaaS. Same fact as statement 1 of E1 #26 (e1q9): the customer always controls access to its data. |
| E3 #31 (e3q25) | A global retailer wants product descriptions translated into 20 languages automatically. W | Same decision as E1 #23 (e1q23): a ready-made Translation API beats custom ML for translation. A, B and C (database, API proxy, TPU cluster) are not serious options. |
| E3 #40 (e3q1) | A news site gets ten times its normal traffic when a big story breaks. Which cloud benefit | Same decision as E1 #7 (e1q1): elastic capacity so peak demand needs no permanent hardware. |
| E3 #48 (e3q10) | What separates a data warehouse from a data lake? | No scenario: warehouse versus lake. Same distinction as E2 #6 (e2q11): lake holds raw data of any type, warehouse holds processed structured data. |
| E4 #1 (e4q34) | Which Google Cloud capability groups Kubernetes clusters on Google Cloud and in other envi | Same decision as E1 #25 (e1q33): GKE fleets manage clusters inside and outside Google Cloud together. A, B and D (storage class, profiler, messaging) are not cluster tools. |
| E4 #3 (e4q9) | For each statement about cloud service models, select Yes if it is true. | No scenario: statements about service models. Statements 1 and 3 repeat what E1 #47 (e1q7) tests: IaaS leaves the OS to the customer and PaaS lets developers run code without managing servers. |
| E4 #5 (e4q4) | A leader asks which Google Cloud strength lets AI teams use TPUs, GPUs and open frameworks | Same fact as E2 #40 (e2q27): AI Hypercomputer is Google Cloud's integrated AI infrastructure (accelerators plus open frameworks). |
| E4 #14 (e4q5) | A retailer avoided cloud adoption for years and now struggles to hire engineers and to lau | Same decision as E1 #37 (e1q3): the risk of falling behind by not adopting new technology. |
| E4 #18 (e4q32) | A software vendor's licensed app must run on a VM with a specific OS. What gives the most  | Same decision as E1 #48 (e1q32): software that needs a specific OS goes on Compute Engine VMs. A, B and C (database, warehouse, event functions) are not VM options. |
| E4 #21 (e4q1) | A company wants new environments for developers in minutes instead of waiting six weeks fo | Same benefit as E2 #28 (e2q1): resources in minutes make teams faster and more agile. |
| E4 #22 (e4q17) | A ride-sharing app wants to update driver availability on a map every few seconds. Why doe | Same fact as E1 #49 (e1q18): streaming analytics lets a business act on events as they happen. |
| E4 #23 (e4q22) | Which statement about generative AI is accurate? | No scenario: asks which statement about generative AI is accurate. Same fact as E1 #11 (e1q22): generative AI creates new content. |
| E4 #25 (e4q48) | Which statement about budgets in Cloud Billing is true? | No scenario: true statement about budgets. Same fact as E1 #12 (e1q47): budgets alert but do not stop usage. |
| E4 #26 (e4q31) | Which pricing traits does Cloud Run offer? | No scenario: Cloud Run pricing. Same fact as E1 #40 (e1q31): Cloud Run charges for use and scales to zero. |
| E4 #39 (e4q12) | Data governance covers data across its whole lifecycle. Which list follows that lifecycle  | No scenario: lifecycle order. Same fact as E1 #30 (e1q11): governance covers acquisition, ingestion, analytics and secure disposal. |
| E4 #45 (e4q25) | Which statement about AutoML is true? | No scenario: true statement about AutoML. Same fact as E1 #13 (e1q24): AutoML trains custom models on your data with little code. |
| E5 #6 (e5q33) | Which statement about modern application development is accurate? | No scenario: accurate statement about modern app development. Same fact as E3 #13 (e3q32): managed services and microservices let teams ship faster with less operations work. |
| E5 #7 (e5q11) | A bank wants to stop storing its data in proprietary formats only one product can read. Wh | Same fact as E1 #24 (e1q4): open formats and interoperable tools reduce vendor lock-in. |
| E5 #8 (e5q47) | An AI team needs GPUs for a one-week training run and wants capacity when it becomes avail | Same decision as E3 #44 (e3q27): Dynamic Workload Scheduler for getting scarce GPUs when capacity is available. |
| E5 #9 (e5q41) | A healthcare firm runs analytics on sensitive data and wants it encrypted even while in me | Same fact as E1 #2 (e1q40): Confidential Computing protects data in use. A, B and C (tracing, BI, CDN) are unrelated to encryption in memory. |
| E5 #12 (e5q44) | A company must store EU customer data only in the EU and prove compliance to regulators. W | Same decision as E2 #38 (e2q45): Assured Workloads for residency and regulated controls. C, D and E (disabling audit logs, public buckets, Spot VMs anywhere) are not serious options. |
| E5 #15 (e5q8) | A manager asks which cloud model needs the most in-house technical staff to run. What is t | Same fact as statement 1 of E4 #3 (e4q9): IaaS gives the customer the most control and the most work. |
| E5 #17 (e5q23) | Which factor favors building a custom model over using a pre-trained API? | No scenario: asks which factor favors a custom model. Same decision as E3 #1 (e3q24): custom models for differentiation, pre-trained APIs for speed and low expertise. |
| E5 #23 (e5q9) | For each statement about hybrid and multicloud, select Yes if it is true. | No scenario: statements about hybrid and multicloud. They repeat E1 #21 (e1q6) for hybrid and E2 #33 (e2q6) for multicloud. |
| E5 #24 (e5q16) | Which two statements about BigQuery are true? Choose two. | No scenario: true statements about BigQuery. A repeats E2 #10 (e2q32), BigQuery Omni on other clouds, and E repeats E3 #3 (e3q13), serverless warehouse. |
| E5 #27 (e5q13) | A ticketing company needs a relational database that will not go down during a global laun | Same decision as E1 #10 (e1q13): Spanner for a relational database that scales globally with high availability. |
| E5 #28 (e5q25) | What is the business benefit of Model Garden? | No scenario: asks the benefit of Model Garden. Same fact as E2 #2 (e2q26): Model Garden is the catalog of many models. A, B and D (budgets, network links, archive storage) are unrelated. |
| E5 #29 (e5q22) | Why is explainability important for AI used in regulated industries? | No scenario: asks why explainability matters. Same fact as E1 #5 (e1q21): explainable AI lets decisions be justified. A, B and C (storage cost, latency, training speed) are unrelated. |
| E5 #30 (e5q29) | Which term describes a VM sold at a deep discount that the provider can reclaim at any tim | No scenario: asks which term means a reclaimable discounted VM. Same fact as E3 #12 (e3q33): Spot VMs are cheap and interruptible. |
| E5 #31 (e5q18) | Which product processes streaming events using Apache Beam, without servers to manage? | Same decision as E3 #32 (e3q17): Dataflow for serverless Beam batch and streaming processing. |
| E5 #33 (e5q21) | How can agentic AI change customer support? | No scenario: how agentic AI changes support. Same fact as E1 #3 (e1q5) and E3 #15 (e3q20): agents take steps with tools. A, B and D (log storage, no data, blocking requests) are not credible. |
| E5 #35 (e5q30) | A company moves an app to the cloud and packages it in containers on GKE, without rewritin | Same decision as E2 #32 (e2q28): replatform means a move with targeted optimization and no rewrite. |
| E5 #36 (e5q6) | A retailer uses Google Cloud for analytics and another public cloud for its legacy ERP, an | Same decision as E2 #33 (e2q6): two public cloud providers make a multicloud setup. |
| E5 #37 (e5q7) | What are Google's edge locations used for? | No scenario: asks what edge locations are for. Same fact as statement 3 of E3 #25 (e3q8): edge locations serve users from nearby. |
| E5 #38 (e5q27) | A marketing analyst wants to cluster customers into segments using SQL on BigQuery data. W | Same decision as E1 #32 (e1q25): analysts use BigQuery ML to build models with SQL where the data lives. |
| E5 #39 (e5q48) | How does moving to the cloud usually affect TCO for variable workloads? | Same reason as E1 #7 (e1q1): capacity that follows demand means no paying for idle peak capacity. |
| E5 #40 (e5q34) | Which product suits a containerized app if the team wants Kubernetes features but no node  | Same decision as E2 #11 (e2q34): GKE Autopilot when Google manages the nodes. |
| E5 #41 (e5q15) | A company wants to move its SQL Server database to a managed service while keeping the sam | Same decision as E1 #29 (e1q14): Cloud SQL as the managed relational engine for a lift to a managed service. |
| E5 #42 (e5q46) | A department head says a project's costs must be visible to her team every week. Which too | Same decision as E2 #20 (e2q48): Cloud Billing reports show spend by project and service. B, C and D (AI safety, VPN, profiler) are unrelated. |
| E5 #43 (e5q31) | A team's single small function must resize images whenever one is uploaded. It wants the s | Same decision as E1 #14 (e1q34): Cloud Run functions for a small event-driven piece of code on upload. |
| E5 #44 (e5q28) | During migration planning, a team inventories apps, maps dependencies and estimates total  | Same fact as E3 #7 (e3q29): the assess phase inventories workloads and comes first. |
| E5 #45 (e5q43) | A security leader wants a single platform that collects security telemetry at scale and sp | Same decision as E2 #24 (e2q43): Google Security Operations as the unified detection and response platform. |
| E5 #48 (e5q1) | A company's online sales fall sharply each January. In the cloud, what happens to the reso | Same reason as E1 #7 (e1q1) and E3 #40 (e3q1): elastic capacity releases what is no longer needed, so the company stops paying for it. |
| E6 #1 (e6q29) | What is the business value of choosing rehost for a specialized legacy app? | Same fact as E1 #9 (e1q28): rehost is the fast, low-risk move that changes nothing. |
| E6 #2 (e6q22) | Which industry change does agentic AI bring to operations teams? | No scenario: asks what agentic AI brings to operations. Same fact as E1 #3 (e1q5): agents plan and take multi-step actions. B, C and D (no data, replacing hardware, removing security) are not credible. |
| E6 #3 (e6q47) | What is the benefit of policy inheritance in the resource hierarchy? | No scenario: asks the benefit of policy inheritance. Same fact as E1 #50 (e1q48): policies set on a folder or organization apply below it. |
| E6 #5 (e6q34) | What do serverless products such as Cloud Run let developers focus on? | No scenario: asks what serverless lets developers focus on. Same fact as E2 #7 (e2q29): serverless means no server management. A, B and D are not credible. |
| E6 #8 (e6q23) | A manufacturer has labeled images of good and faulty parts and wants a defect detector wit | Same decision as E1 #13 (e1q24): AutoML for a custom image model from labeled data with little ML skill. |
| E6 #9 (e6q26) | An insurer wants to extract text from scanned claim forms today, with no model training. W | Same decision as E2 #26 (e2q23): the Vision API for OCR on images without training. |
| E6 #10 (e6q5) | A team must handle sudden traffic spikes and also scale down quickly afterwards. Which ter | Same fact as E1 #7 (e1q1): elasticity is capacity that grows and shrinks with demand. |
| E6 #12 (e6q41) | Which Google security offering screens prompts sent to a generative AI app for jailbreak a | Same decision as E1 #1 (e1q43): Model Armor screens prompts for injection and jailbreaks. |
| E6 #13 (e6q28) | A company replaces its on-premises email server with a SaaS email product. Which migration | Same decision as E3 #11 (e3q28): repurchase swaps an on-premises product for SaaS. |
| E6 #14 (e6q32) | What is a main benefit of GKE for a company running hundreds of microservices? | No scenario: asks the main benefit of GKE. Same decision as E2 #35 (e2q31): GKE is managed Kubernetes for many microservices. A, B and C (free hosting, log translation, SQL engine) are not credible. |
| E6 #16 (e6q6) | A company wants to move an app to Google Cloud gradually, keeping its database on-premises | Same decision as E1 #21 (e1q6): hybrid cloud when part of the estate stays on-premises. |
| E6 #18 (e6q25) | Which tradeoff applies when moving from pre-trained APIs to custom models? | No scenario: tradeoff of moving from pre-trained APIs to custom models. Same decision as E3 #1 (e3q24): custom means more effort for more differentiation. |
| E6 #20 (e6q7) | Which statement best compares IaaS and PaaS? | No scenario: compares IaaS and PaaS. Same facts as statements 1 and 3 of E4 #3 (e4q9): IaaS leaves the OS to the customer, PaaS hides servers. |
| E6 #21 (e6q35) | A logistics firm wants to earn money by letting e-commerce sites book deliveries through i | Same decision as E2 #23 (e2q35): earning revenue by exposing APIs to partners. A, B and C (CSV emails, printed rate card, shared admin account) are not credible. |
| E6 #23 (e6q14) | Which is a relational database? | No scenario: asks which product is relational. Same classification as E1 #43 (e1q16): Cloud SQL is relational, Bigtable and Firestore are NoSQL. |
| E6 #25 (e6q13) | A personalization engine needs to read user activity by key in milliseconds across petabyt | Same decision as E2 #44 (e2q13): Bigtable for very large, low-latency key-based reads. |
| E6 #26 (e6q9) | For each statement about shared responsibility, select Yes if it is true. | No scenario: statements about shared responsibility. Statement 3 repeats statement 1 of E1 #26 (e1q9): data access always stays with the customer, and statement 2 repeats the IaaS and PaaS split. |
| E6 #28 (e6q2) | Which is a typical driver for a public agency's digital transformation? | No scenario: asks for a driver of transformation. Same fact as E2 #25 (e2q3): rising user expectations drive transformation. A, B and C (more paper forms, spare servers, banning analysis) are not credible. |
| E6 #31 (e6q42) | Why does Google building its own servers and network hardware matter to customers? | No scenario: asks why Google builds its own hardware. Same fact as E2 #30 (e2q44): purpose-built hardware and security chips defend each layer. |
| E6 #32 (e6q10) | Why do organizations move data to the cloud to unlock its value? | No scenario: asks why move data to the cloud. Same fact as E5 #32 (e5q12): cloud analytics and AI extract value from all data at scale. A, C and D are not credible. |
| E6 #34 (e6q21) | Which describes an AI agent? | No scenario: asks what an AI agent is. Same fact as E1 #3 (e1q5): software that plans and acts with tools. B, C and D (salesperson, table, chart) are not credible. |
| E6 #36 (e6q18) | A factory sends sensor readings that must be decoupled from the systems that process them. | Same decision as E2 #8 (e2q17): Pub/Sub ingests and decouples event messages. |
| E6 #40 (e6q44) | Which two Google Cloud products help connect an on-premises network securely to Google Clo | No scenario: asks which products connect on-premises securely. Same pair as E3 #23 (e3q41): Cloud Interconnect and Cloud VPN. B, D and E (BI, SQL ML, AI safety) are unrelated. |
| E6 #43 (e6q31) | A gaming company expects players worldwide and wants its containerized game API to scale f | Same decision as E1 #40 (e1q31): Cloud Run for a containerized app that scales with no clusters to run. |
| E6 #44 (e6q36) | Which Apigee feature protects back-end systems from being overloaded by one partner's call | Same fact as E4 #7 (e4q35): Apigee enforces quotas and limits per consumer. A, C and D (model catalog, archive storage, discounts) are unrelated. |
| E6 #47 (e6q48) | Which statement about capital expenditure (CapEx) is accurate? | No scenario: asks what CapEx is. Same fact as E1 #34 (e1q46): CapEx is the up-front hardware purchase that cloud replaces with usage spend. |
| E6 #48 (e6q43) | A team must find where personal data such as passport numbers is stored across its BigQuer | Same decision as E2 #5 (e2q42): Sensitive Data Protection finds sensitive data. A, B and C (Spot VMs, Agent Studio, Trace) are unrelated. |
| E6 #49 (e6q17) | What does it mean that Looker 'democratizes' data? | No scenario: asks what democratizing data means. Same fact as E3 #16 (e3q18): Looker gives many people self-service access to governed data. |
| E6 #50 (e6q40) | Which describes threat intelligence in SecOps? | No scenario: asks what threat intelligence is. Same fact as E3 #46 (e3q42): knowledge about attackers, campaigns and tactics. |
| E7 #3 (e7q42) | A security team wants to find misconfigurations, publicly exposed resources and leaked cre | Same decision as E1 #15 (e1q41): Security Command Center surfaces misconfigurations and exposure across projects. |
| E7 #5 (e7q6) | A regulator requires that a bank's core ledger stay on hardware the bank controls, while n | Same decision as E1 #21 (e1q6): hybrid cloud when regulated systems stay on-premises and new services run on Google Cloud. |
| E7 #7 (e7q29) | Which statement about autoscaling is true? | No scenario: asks which statement about autoscaling is true. Same fact as E2 #12 (e2q33): autoscaling adds and removes instances with demand. A, B and C are not credible. |
| E7 #13 (e7q49) | Which measures how full a system is, such as CPU or memory use? | No scenario: asks which signal measures how full a system is. Same list as E4 #40 (e4q49): latency, traffic, errors and saturation. |
| E7 #14 (e7q48) | Why does an organization node help control access for the whole company? | No scenario: asks why the organization node controls access. Same fact as E1 #50 (e1q48): policies set at the top are inherited below. |
| E7 #16 (e7q12) | A company keeps its data in open formats that several engines and clouds can read. What bu | Same fact as E5 #7 (e5q11): open formats avoid vendor lock-in. |
| E7 #17 (e7q13) | A gaming studio needs a backend that stores player documents and pushes updates to devices | Same decision as E2 #29 (e2q14): Firestore for documents that sync to devices in real time. |
| E7 #19 (e7q27) | Which option lets a company train a custom model on its own tabular data using a guided, l | Same decision as E1 #13 (e1q24): AutoML trains a custom model on your own data with little code. A, B and C (database, messaging, security) are unrelated. |
| E7 #20 (e7q23) | A bank wants analysts to score loan applicants with a classification model built in SQL on | Same decision as E1 #32 (e1q25): BigQuery ML builds models with SQL on data already in BigQuery. |
| E7 #21 (e7q24) | What does choosing among Google, third-party and open models give a business? | No scenario: asks what model choice gives a business. Same fact as E5 #28 (e5q25): choice and flexibility. A, B and D (guaranteed accuracy, no data, free training) are not credible. |
| E7 #22 (e7q31) | A team needs to run hundreds of VMs with GPUs for simulations, choosing machine sizes itse | Same decision as E1 #48 (e1q32): Compute Engine when a team needs control of VM configuration. A, B and D (database, BI, event functions) are not VM options. |
| E7 #23 (e7q15) | A company's database must keep working through a region outage and stay consistent for use | Same decision as E1 #10 (e1q13): Spanner for strongly consistent, highly available relational data across continents. |
| E7 #26 (e7q47) | A company wants engineering, finance and business teams to share responsibility for cloud  | Same fact as E3 #35 (e3q46): FinOps means engineering, finance and business teams share accountability for cloud spend. |
| E7 #30 (e7q14) | Which benefit of BigQuery matters most to a company without a database administration team | Same fact as E3 #3 (e3q13): BigQuery is serverless, so there are no servers to manage. B, C and D are not credible. |
| E7 #32 (e7q18) | Which product suits a team that wants to keep using Spark code for large batch transformat | Same decision as E2 #45 (e2q18): Managed Service for Apache Spark for existing Spark code. A, B and C (BI, messaging, database) are unrelated. |
| E7 #34 (e7q3) | A CEO wants the company to use AI and data to make better decisions faster than competitor | Same fact as E5 #16 (e5q3): cloud adoption is strategic value through data, AI and innovation. A, B and D are not benefits. |
| E7 #35 (e7q44) | Which two describe what Google does to earn customer trust? Choose two. | No scenario: asks what Google does to earn trust. Same facts as E3 #14 (e3q44): third-party audits and default controls. A, B and E (ads, secret reports, backdoors) are not credible. |
| E7 #36 (e7q32) | What does Cloud Run do when no requests arrive for a while? | No scenario: asks what Cloud Run does when idle. Same fact as E4 #26 (e4q31): Cloud Run scales to zero. |
| E7 #39 (e7q36) | Which statement about APIs and business is true? | No scenario: asks which statement about APIs and business is true. Same fact as E2 #23 (e2q35): APIs open new revenue channels. A, B and C are not credible. |
| E7 #40 (e7q34) | A company wants to manage policy and configuration consistently across many Kubernetes clu | Same decision as E1 #25 (e1q33): GKE fleets manage many clusters together. B, C and D (billing, storage, translation) are unrelated. |
| E7 #41 (e7q46) | Which tool shows projected end-of-month cloud costs based on current spending? | Same decision as E2 #20 (e2q48): Cloud Billing reports show spend with a forecast. A, B and C (AI models, tracing, security) are unrelated. |
| E7 #43 (e7q43) | Which offering protects a web app from attacks such as SQL injection at the edge? | Same product as E1 #39 (e1q42): Cloud Armor protects web apps, here through WAF rules. |
| E7 #45 (e7q35) | A company publishes an API catalog where outside developers sign up, read docs and get key | Same fact as E2 #18 (e2q36): a developer portal is part of Apigee. B, C and D (warehouse, firewall rule, storage class) are unrelated. |
| E7 #46 (e7q33) | Which statement about containers and VMs is accurate? | No scenario: asks which statement about containers and VMs is accurate. Same fact as E1 #27 (e1q30): containers share the host kernel and are lighter. |
| E7 #47 (e7q22) | Which statement about responsible AI is true? | No scenario: asks which statement about responsible AI is true. Same fact as E2 #15 (e2q22): responsible AI affects risk and trust for every business. |
| E7 #48 (e7q41) | Which source in Google Threat Intelligence comes from frontline incident response work? | No scenario: asks which source comes from incident response. Same fact as E1 #28 (e1q44): Mandiant is a named Threat Intelligence source. A and B (billing, BI) are unrelated. |
| E7 #50 (e7q2) | Which of these is a business benefit of Google's global network for digital transformation | No scenario: asks the benefit of Google's global network. Same fact as E3 #50 (e3q4): global reach serves users from nearby with low latency. B, C and D are not credible. |
| E8 #1 (e8q6) | Which use case is a strong fit for a private cloud? | No scenario: asks which use case fits a private cloud. Same decision as E3 #24 (e3q6): private cloud for strict control over dedicated hardware. |
| E8 #2 (e8q24) | Which factor matters most when a team must ship an AI feature in two weeks with no data sc | Same decision as E3 #1 (e3q24): speed and low expertise favor pre-trained APIs over custom models. |
| E8 #3 (e8q20) | A recommendation model is trained on data where many purchases are recorded twice. What is | Same fact as E1 #18 (e1q20): duplicate records break uniqueness and distort what a model learns. |
| E8 #5 (e8q31) | A company wants to run a third-party application that only ships as a Windows VM image. Wh | Same decision as E1 #48 (e1q32): software that needs a particular OS runs on Compute Engine VMs. B, C and D (warehouse, functions, database) are not VM options. |
| E8 #6 (e8q18) | Which statement about real-time analytics is accurate? | No scenario: asks which statement about real-time analytics is accurate. Same fact as E1 #49 (e1q18): streaming lets a business react as events happen. A, B and D are not credible. |
| E8 #7 (e8q1) | A charity wants to launch a donation app in three new countries next month without buildin | Same benefit as E3 #50 (e3q4): global reach lets a company serve users in new countries without building data centers. |
| E8 #11 (e8q11) | A company finds that its sales and inventory systems use different product codes, so repor | Same decision as E2 #36 (e2q12): governance sets shared definitions and standards so data can be combined and trusted. |
| E8 #12 (e8q17) | A bank wants analysts and AI agents to use the same certified metric definitions. Which Lo | Same decision as E1 #19 (e1q17): Looker's semantic layer gives everyone the same metric definitions. A, C and D (storage, compute, network) are unrelated. |
| E8 #13 (e8q7) | A company wants developers to write code and not worry about OS patches, but still build i | Same decision as E1 #47 (e1q7): PaaS for developers who bring code without managing the OS. |
| E8 #14 (e8q2) | Which statement best describes the role of the cloud in digital transformation? | No scenario: asks the role of the cloud in digital transformation. Same idea as E1 #31 (e1q2): the cloud enables change, the goal is business outcomes. |
| E8 #15 (e8q41) | Which source in Google Threat Intelligence adds crowdsourced malware detection? | No scenario: asks which source adds crowdsourced detection. Same fact as E1 #28 (e1q44): VirusTotal is a named Threat Intelligence source. B and C (API management, BI) are unrelated. |
| E8 #16 (e8q44) | Which two Google offerings use or protect AI as part of security? Choose two. | No scenario: asks which two offerings use or protect AI for security. Same offerings as E1 #1 (e1q43) and E3 #29 (e3q43): Model Armor and AI Protection. B, C and E are unrelated. |
| E8 #17 (e8q46) | A company wants to stop development teams from creating very large GPU fleets by mistake.  | Same decision as E2 #13 (e2q47): a resource quota is the hard cap on usage, while alerts only inform. |
| E8 #18 (e8q33) | A company stores data on-premises and in two clouds and wants to analyze it without copyin | Same decision as E2 #10 (e2q32): BigQuery Omni analyzes data where it sits in other clouds. A, B and C (CDN, cache, database) are unrelated. |
| E8 #20 (e8q45) | A team needs proof that Google Cloud meets SOC 2 controls for its auditors. What should it | Same decision as E1 #4 (e1q45): customers get certifications and audit reports such as SOC 2 from Google's published compliance resources. B, C and D are unrelated. |
| E8 #21 (e8q12) | Customer emails, chat logs and call recordings are examples of which data type? | Same fact as E1 #35 (e1q12): recordings and free text are unstructured data. |
| E8 #22 (e8q4) | Which Google Cloud differentiator lets companies run workloads across other clouds and on- | Same fact as E1 #24 (e1q4): openness and multicloud support reduce lock-in. A, B and C (proprietary format, hardware, banning open source) are not credible. |
| E8 #23 (e8q22) | Which describes the business risk of deploying AI without responsible AI practices? | No scenario: asks the business risk of skipping responsible AI. Same fact as E2 #15 (e2q22): responsible AI avoids harm and builds trust. B, C and D are not risks. |
| E8 #24 (e8q5) | Which term names AI that can carry out multi-step tasks for a user, such as booking travel | Same fact as E1 #3 (e1q5): agentic AI plans and acts on a goal with tools. |
| E8 #27 (e8q38) | Which statement describes zero-trust architecture? | No scenario: asks what zero-trust architecture is. Same fact as E2 #27 (e2q40): every request is verified by identity and context. |
| E8 #29 (e8q10) | Which describes a data warehouse's main use? | No scenario: asks what a data warehouse is mainly for. Same fact as E1 #33 (e1q10): a warehouse holds history for analysis. |
| E8 #30 (e8q15) | A media archive is rarely read, but some files suddenly become popular. Which feature avoi | Same decision as E2 #17 (e2q15): Autoclass moves objects between classes by access pattern. |
| E8 #31 (e8q29) | Why should a migration start with discovery and assessment? | No scenario: asks why a migration starts with discovery and assessment. Same fact as E5 #44 (e5q28): assessment inventories workloads and dependencies. A, B and D are not credible. |
| E8 #32 (e8q34) | What business benefit do containers bring to software delivery? | No scenario: asks the business benefit of containers. Same fact as E4 #30 (e4q33): containers package the app so it runs the same everywhere. A, C and D contradict containers. |
| E8 #34 (e8q13) | An analytics team wants to query terabytes of sales data with SQL in seconds, paying for w | Same decision as E3 #3 (e3q13): BigQuery is the serverless warehouse for SQL analytics at scale. |
| E8 #36 (e8q26) | Which statement about using BigQuery ML is accurate? | No scenario: asks which statement about BigQuery ML is accurate. Same fact as E3 #38 (e3q26): BigQuery ML works in SQL where the data lives. |
| E8 #37 (e8q16) | A company wants to modernize databases as it moves to the cloud. Which two are valid paths | No scenario: asks which paths modernize databases. Same decisions as E1 #29 (e1q14) and E1 #10 (e1q13): Cloud SQL for a lift and Spanner for global scale. B, C and D (Archive, Pub/Sub, Looker) are not databases. |
| E8 #38 (e8q21) | Which business problem fits ML because rules would be too many to write by hand? | Same decision as E3 #42 (e3q22): ML suits complex changing patterns, not simple fixed rules. |
| E8 #39 (e8q43) | Which benefit does a unified SecOps platform bring to a security team? | No scenario: asks the benefit of a unified SecOps platform. Same fact as E5 #45 (e5q43): faster detection and response. A, B and D are unrelated. |
| E8 #40 (e8q14) | Which product suits time-series data from millions of smart meters, written constantly and | Same decision as E2 #44 (e2q13): Bigtable for high-volume time series with key-based reads. |
| E8 #41 (e8q25) | Which Google offering combines GPUs, TPUs, open frameworks and flexible consumption for AI | Same fact as E2 #40 (e2q27): AI Hypercomputer combines accelerators, open frameworks and flexible consumption. A, C and D (APIs, database, BI) are unrelated. |
| E8 #42 (e8q28) | A company decides to rebuild an old app from scratch as a cloud-native service. Which cate | Same decision as E4 #12 (e4q28): rebuilding an app as cloud-native is reimagine. |
| E8 #44 (e8q47) | Which describes operational expenditure (OpEx) in the cloud? | No scenario: asks what OpEx is. Same fact as E1 #34 (e1q46) and E6 #47 (e6q48): cloud moves spend from CapEx to ongoing OpEx. |
| E8 #45 (e8q9) | For each statement about cloud models and responsibility, select Yes if it is true. | No scenario: statements about shared responsibility. Statements 1 and 2 repeat E1 #26 (e1q9) (customer patches the IaaS OS, customer always controls data access). |
| E8 #47 (e8q23) | A startup wants to add image understanding, summarization and chat to its app using one fa | Same decision as E4 #49 (e4q24): Gemini as one multimodal model family for many tasks. A, B and C (storage, database, security) are unrelated. |
| E8 #49 (e8q48) | Why do folders in the resource hierarchy help with cost control? | No scenario: asks why folders help cost control. Same fact as E4 #10 (e4q47): spend can be grouped by folder and project. |
| E8 #50 (e8q8) | Why does Google Cloud organize data centers into regions and zones? | No scenario: asks why Google organizes locations into regions and zones. Same fact as statements 1 and 2 of E3 #25 (e3q8): regions hold isolated zones. B, C and D are not credible. |

## Off-outline questions (1)

Not tied to a skill in the official outline.

| Question | Stem | Note |
| --- | --- | --- |
| E7 #25 (e7q9) | For each statement about networking, select Yes if it is true. | No scenario: statements about network tiers and latency. Statements 1 and 2 turn on Standard versus Premium Network Service Tier routing, which the exam guide does not list (it names IP address, DNS, latency, bandwidth, regions, zones and edge locations). |

## Trivial questions (7)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #17 (e1q37) | An employee receives a fake email that looks like the IT team and enters her password on a | Common-sense attack definition (fake email, lookalike site); the other options are different attack types that obviously do not fit. |
| E2 #50 (e2q49) | Which practice helps a system survive the loss of one server? | Common sense answers it (redundancy removes a single point of failure); A, B and C are options nobody would choose. |
| E3 #4 (e3q37) | Attackers encrypted a company's files and demanded payment to unlock them. What is this? | The stem defines the answer (files encrypted, payment demanded); no product knowledge decides it. |
| E4 #33 (e4q8) | A company moves large video files between offices daily and wants them to transfer faster. | Common sense answers it: more throughput needs more bandwidth, and the other options (IP addresses, DNS records) obviously do not move data faster. |
| E4 #47 (e4q37) | Attackers break into a company's cloud project and run VMs to mine digital currency, raisi | The stem defines the answer (VMs run to mine currency); the other options (phishing, residency breach, laptop virus) obviously do not fit. |
| E6 #45 (e6q37) | A web store becomes unreachable because millions of fake requests flood it. What attack is | The stem defines the answer (millions of fake requests flood a site); no product knowledge decides it. |
| E8 #10 (e8q37) | A flood damages a company's only data center. Which kind of disruption is this? | The stem defines the answer (a flood damages a data center); the other options (misconfiguration, cryptomining, phishing) obviously do not fit. |

## Low-context stems (168)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #2 (e1q40) | Which state of data does Confidential Computing protect that standard encryption does not? | No scenario: asks which data state Confidential Computing protects. Acceptable recall: a named security feature the outline expects candidates to describe. |
| E1 #3 (e1q5) | Which statement best describes agentic AI? | No scenario: asks what agentic AI means. Acceptable recall: definition of a concept the outline expects candidates to describe. |
| E1 #6 (e1q27) | What are Tensor Processing Units (TPUs)? | No scenario: asks what TPUs are. Acceptable recall: defines a named AI infrastructure term. |
| E1 #11 (e1q22) | Which task is a clear fit for generative AI? | No scenario: asks which listed task suits generative AI. Acceptable recall: recognising gen AI use cases is an outline skill. |
| E1 #22 (e1q26) | What is Gemini Enterprise Agent Platform? | No scenario: asks what the platform is. Acceptable recall: names the product the outline expects candidates to know. |
| E1 #26 (e1q9) | For each statement about the shared responsibility model, select Yes if it is true. | No scenario: statements about the shared responsibility model. Acceptable recall: a core outline concept. |
| E1 #27 (e1q30) | How does a container differ from a virtual machine? | No scenario: asks how a container differs from a VM. Acceptable recall: defines a core term. |
| E1 #28 (e1q44) | Google Threat Intelligence draws on which two sources named by Google? Choose two. | No scenario: asks for named sources. C, D and E (storage lifecycle rules, weather data, billing exports) are unrelated to threat intelligence, so both picks fall out without product knowledge. |
| E1 #30 (e1q11) | Data governance covers data across its whole lifecycle. Which stage ends that lifecycle on | No scenario: asks which stage ends the data lifecycle. Acceptable recall: lifecycle stages are on the outline. |
| E1 #36 (e1q19) | How does machine learning differ from a traditional rules-based program? | No scenario: asks how ML differs from rules-based programs. Acceptable recall: core AI concept. |
| E1 #42 (e1q35) | What is an application programming interface (API)? | No scenario: asks what an API is. B, C and D (table, cable, dashboard) are not APIs, so a reader with no product knowledge picks A. |
| E1 #43 (e1q16) | Which two products are NoSQL databases? Choose two. | No scenario: asks which products are NoSQL. Acceptable recall: classifying database products is an outline skill. |
| E1 #44 (e1q38) | Which principle says users should get only the access they need to do their job? | No scenario: asks which principle limits access to what is needed. Key C repeats the stem's wording (only needed access). Acceptable recall. |
| E2 #1 (e2q38) | Which principle means ensuring that data is not changed without authorization? | No scenario: asks which security principle means data is not changed without authorization. Acceptable recall: core security terms. |
| E2 #3 (e2q39) | What is the difference between authentication and authorization? | No scenario: authentication versus authorization. Acceptable recall: core identity concept. |
| E2 #7 (e2q29) | Which describes serverless computing? | No scenario: asks what serverless means. Acceptable recall: defines a core term. |
| E2 #8 (e2q17) | Which service ingests and distributes event messages between independent systems? | No scenario: asks which service distributes event messages. B, C and D (cold storage, relational database, BI) are unrelated to messaging. |
| E2 #9 (e2q46) | Which costs does total cost of ownership (TCO) include? | No scenario: asks what TCO includes. B, C and D each say 'Only ...', so the all-inclusive key A stands out. |
| E2 #15 (e2q22) | Why does Google publish AI Principles and responsible AI practices? | No scenario: asks why Google publishes AI Principles. B, C and D (pricing, GPU speed, replacing governance) are unrelated to responsible AI. |
| E2 #18 (e2q36) | Which capability is part of Apigee API Management? | No scenario: asks which capability is part of Apigee. A, B and C name other products' capabilities (GPU cluster, mobile database, warehouse). |
| E2 #30 (e2q44) | Which two describe how Google secures its own infrastructure? Choose two. | No scenario: asks how Google secures its infrastructure. B, C and E (unreviewed hardware, shared admin passwords, unencrypted traffic) are not serious options. |
| E2 #39 (e2q5) | Which pair names an open standard and an open-source project? | No scenario: asks for an open standard and an open-source project. Acceptable recall: openness is a named Google Cloud differentiator. |
| E2 #40 (e2q27) | What does AI Hypercomputer combine? | No scenario: asks what AI Hypercomputer combines. B, C and D list security, data and cost products, so only the accelerator option fits an AI system. |
| E2 #42 (e2q30) | What is the main benefit of microservices over one large monolithic application? | No scenario: main benefit of microservices. Acceptable recall: core modernisation concept. |
| E2 #43 (e2q19) | How does machine learning relate to artificial intelligence? | No scenario: how ML relates to AI. C and D are not credible and B is the reverse, so a reader who knows the field picks A. |
| E2 #46 (e2q2) | What does cloud computing mean? | No scenario: asks what cloud computing means. Acceptable recall: the outline says to define the term cloud. |
| E2 #47 (e2q9) | For each statement about networking terms, select Yes if it is true. | No scenario: statements about networking terms. Acceptable recall: latency, bandwidth and Google's network are outline terms. |
| E3 #1 (e3q24) | When choosing an AI solution, which factor favors a pre-trained API over a custom model? | No scenario: asks which factor favors a pre-trained API. A decision skill asked without a situation; not trivial. |
| E3 #3 (e3q13) | Which product is a serverless data warehouse for SQL analytics at petabyte scale? | No scenario: asks which product is a serverless data warehouse. Acceptable recall: identifying core data products is an outline skill. |
| E3 #6 (e3q47) | Which node sits at the top of Google Cloud's resource hierarchy? | No scenario: asks which node tops the resource hierarchy. Acceptable recall: hierarchy levels are an outline term. |
| E3 #7 (e3q29) | What is the first phase of Google's recommended migration journey? | No scenario: asks the first phase of the migration journey. Acceptable recall: phases are an outline term. |
| E3 #9 (e3q49) | Which describes a service level agreement (SLA)? | No scenario: asks what an SLA is. Acceptable recall: SLI, SLO and SLA are named outline terms. |
| E3 #13 (e3q32) | What is the business value of running modern apps on managed services? | No scenario: asks the business value of managed services. Acceptable recall: a core modernisation benefit. |
| E3 #14 (e3q44) | Which two help an organization trust that Google Cloud meets its stated controls? Choose t | No scenario: asks which two items build trust in Google Cloud. B, C and E (sharing admin passwords, disabling audit logs, keeping no records) are not serious options. |
| E3 #16 (e3q18) | What is a main business benefit of Looker on BigQuery? | No scenario: asks the main business benefit of Looker on BigQuery. Acceptable recall: names the product value the outline expects. |
| E3 #17 (e3q45) | Which statement describes Google's approach of defense in depth? | No scenario: asks which statement describes defense in depth. Acceptable recall: a named Google security principle. |
| E3 #18 (e3q2) | Which is a common hurdle when an organization starts a cloud transformation? | No scenario: asks for a common transformation hurdle. A, B and C (spare capacity, hardware that never needs replacing, fewer customer demands) are not serious options. |
| E3 #25 (e3q8) | For each statement about Google Cloud locations, select Yes if it is true. | No scenario: statements about regions, zones and edge locations. Acceptable recall: locations are an outline term. |
| E3 #27 (e3q30) | Which describes Kubernetes? | No scenario: asks what Kubernetes is. A, B and D each describe a different named product (billing reports, Spanner, Vision API). |
| E3 #28 (e3q19) | What does a foundation model such as Gemini allow a business to do? | No scenario: what a foundation model lets a business do. Acceptable recall: core generative AI concept. |
| E3 #30 (e3q9) | Under the shared responsibility model, which task stays with the customer even with SaaS? | No scenario: which task stays with the customer under SaaS. Same fact as statement 1 of E1 #26 (e1q9): the customer always controls access to its data. |
| E3 #34 (e3q38) | Which statement about encryption at rest on Google Cloud is true? | No scenario: asks which statement about encryption at rest is true. Acceptable recall: default encryption is an outline fact. |
| E3 #35 (e3q46) | In cloud financial governance (FinOps), who should own the cost of a team's cloud resource | No scenario: asks who should own cloud costs. A (provider only), B (nobody) and D (CFO once a year) are not credible FinOps answers. |
| E3 #37 (e3q15) | What does SQL stand for, and what is it used for? | No scenario: asks what SQL stands for. A, C and D are invented terms. Acceptable recall: the outline lists SQL as a term to define. |
| E3 #38 (e3q26) | Which statement about BigQuery ML is true? | No scenario: asks what an admin account that can change anything is called. Acceptable recall: core identity term. |
| E3 #39 (e3q34) | Why do companies choose a hybrid or multicloud strategy? | No scenario: asks why companies choose hybrid or multicloud. Acceptable recall: a core concept the outline expects. |
| E3 #41 (e3q7) | Moving from IaaS toward SaaS generally changes what? | No scenario: asks how the move from IaaS to SaaS changes the work. Acceptable recall: the service-model trade-off is an outline concept. |
| E3 #48 (e3q10) | What separates a data warehouse from a data lake? | No scenario: warehouse versus lake. Same distinction as E2 #6 (e2q11): lake holds raw data of any type, warehouse holds processed structured data. |
| E3 #50 (e3q4) | Why do many companies list global reach as a cloud benefit? | No scenario: asks why global reach is a cloud benefit. Acceptable recall: a stated benefit of cloud. |
| E4 #2 (e4q36) | Which pricing model can Apigee monetization support for API products? | No scenario: asks which pricing model Apigee monetization supports. Acceptable recall: rate plans are the named monetization feature. |
| E4 #3 (e4q9) | For each statement about cloud service models, select Yes if it is true. | No scenario: statements about service models. Statements 1 and 3 repeat what E1 #47 (e1q7) tests: IaaS leaves the OS to the customer and PaaS lets developers run code without managing servers. |
| E4 #4 (e4q10) | Under a data governance program, who is usually accountable for the quality and proper use | No scenario: asks who is accountable for data quality under governance. Acceptable recall: governance roles are an outline term. |
| E4 #9 (e4q45) | What does Google's 'shared fate' approach add to shared responsibility? | No scenario: asks what shared fate adds. A, C and D (Google takes no part, equal split, customers secure Google's data centers) are not credible. |
| E4 #10 (e4q47) | Why does the resource hierarchy help with visibility and auditing of costs? | No scenario: asks why the resource hierarchy helps with cost visibility. A, B and C (automatic region moves, no budgets, hiding cost data) are not credible. |
| E4 #11 (e4q44) | Which two products help protect web applications? Choose two. | No scenario: asks which products protect web apps. A, B and C (cross-cloud analytics, billing reports, AutoML) are unrelated to protection. |
| E4 #13 (e4q30) | What does load balancing do? | No scenario: asks what load balancing does. Acceptable recall: defines a core networking term. |
| E4 #17 (e4q18) | Which typical pipeline delivers live events to a dashboard? | No scenario: asks which pipeline delivers live events to a dashboard. Acceptable recall: the ingest, process, store, visualize chain is an outline concept. |
| E4 #19 (e4q16) | Which two statements about Cloud Storage classes are true? Choose two. | No scenario: true statements about Cloud Storage classes. Acceptable recall: storage class trade-offs are an outline term. |
| E4 #20 (e4q19) | How does machine learning differ from business intelligence? | No scenario: asks how ML differs from BI. A, C and D (ML needs no data, same thing, reversed roles) are not credible. |
| E4 #23 (e4q22) | Which statement about generative AI is accurate? | No scenario: asks which statement about generative AI is accurate. Same fact as E1 #11 (e1q22): generative AI creates new content. |
| E4 #25 (e4q48) | Which statement about budgets in Cloud Billing is true? | No scenario: true statement about budgets. Same fact as E1 #12 (e1q47): budgets alert but do not stop usage. |
| E4 #26 (e4q31) | Which pricing traits does Cloud Run offer? | No scenario: Cloud Run pricing. Same fact as E1 #40 (e1q31): Cloud Run charges for use and scales to zero. |
| E4 #27 (e4q14) | What is a non-relational (NoSQL) database best suited for? | No scenario: asks what NoSQL databases suit. Acceptable recall: database types are an outline concept. |
| E4 #28 (e4q38) | Which describes 'security by default'? | No scenario: asks what security by default means. Acceptable recall: a named Google security principle. |
| E4 #30 (e4q33) | What makes containers attractive for moving apps between environments? | No scenario: asks why containers suit moving apps. A, B and D (cannot scale, new OS per app, one provider only) contradict what containers are. |
| E4 #36 (e4q2) | Which describes 'cloud-native'? | No scenario: asks what cloud-native means. A, B and C describe legacy, desktop and on-premises software, so a reader without product knowledge picks D. |
| E4 #38 (e4q43) | Google says it secures each layer of the AI stack. Which list matches those layers? | No scenario: asks for the layers of the AI stack. B, C and D list cost, location and resource terms unrelated to a stack. |
| E4 #39 (e4q12) | Data governance covers data across its whole lifecycle. Which list follows that lifecycle  | No scenario: lifecycle order. Same fact as E1 #30 (e1q11): governance covers acquisition, ingestion, analytics and secure disposal. |
| E4 #40 (e4q49) | Which four signals are commonly watched to measure a service's health? | No scenario: asks which four signals measure health. A, C and D list cost, migration and infrastructure terms. |
| E4 #41 (e4q29) | What is a workload, in migration terms? | No scenario: asks what a workload is. A, B and C (invoice, storage unit, firewall rule) are not workloads. |
| E4 #43 (e4q11) | What is a lakehouse? | No scenario: asks what a lakehouse is. Acceptable recall: a named data architecture. |
| E4 #45 (e4q25) | Which statement about AutoML is true? | No scenario: true statement about AutoML. Same fact as E1 #13 (e1q24): AutoML trains custom models on your data with little code. |
| E4 #48 (e4q46) | Which three elements does Google recommend for effective cloud cost control? | No scenario: asks for the three cost-control elements. A, B and C are migration, reliability and location trios unrelated to cost. |
| E4 #50 (e4q40) | Which term means a company's ability to keep operating and recover during and after a cybe | No scenario: asks which term means operating and recovering through an attack. Acceptable recall: a named security term. |
| E5 #3 (e5q35) | Why do APIs speed up partner integrations? | No scenario: asks why APIs speed partner integration. B, C and D (manual copying, sharing source code, direct database access) are not credible. |
| E5 #5 (e5q2) | Which statement describes open source software? | No scenario: asks what open source software is. Acceptable recall: openness is a named Google Cloud differentiator. |
| E5 #6 (e5q33) | Which statement about modern application development is accurate? | No scenario: accurate statement about modern app development. Same fact as E3 #13 (e3q32): managed services and microservices let teams ship faster with less operations work. |
| E5 #11 (e5q40) | Compared with on-premises security, what gets more emphasis in the cloud? | No scenario: asks what gets more emphasis in cloud security. Acceptable recall: the shared responsibility shift is an outline concept. |
| E5 #13 (e5q10) | Which source of new value comes from data a company does not yet have? | No scenario: asks which source adds new value. B, C and D (more copies, deleting data, printed reports) are not credible. |
| E5 #14 (e5q4) | Which Google Cloud differentiator refers to the company's own family of large AI models? | No scenario: asks which differentiator is Google's own AI models. Acceptable recall: differentiators are a named outline topic. |
| E5 #17 (e5q23) | Which factor favors building a custom model over using a pre-trained API? | No scenario: asks which factor favors a custom model. Same decision as E3 #1 (e3q24): custom models for differentiation, pre-trained APIs for speed and low expertise. |
| E5 #18 (e5q14) | Which storage type keeps whole files with metadata, addressed by name in a bucket? | No scenario: asks which storage type holds files in buckets. Acceptable recall: storage types are an outline term. |
| E5 #19 (e5q39) | Which describes a firewall? | No scenario: asks what a firewall is. Acceptable recall: firewall is a named outline term. |
| E5 #20 (e5q32) | What is the business value of Compute Engine? | No scenario: asks the business value of Compute Engine. A, C and D describe Looker, Apigee and Pub/Sub, so only B fits. |
| E5 #21 (e5q26) | What does AI Hypercomputer offer to control AI infrastructure cost? | No scenario: asks how AI Hypercomputer controls cost. A, B and C (fixed unlimited price, free TPUs, only three-year purchases) are not credible. |
| E5 #22 (e5q38) | Which describes data loss prevention (DLP)? | No scenario: asks what DLP is. Acceptable recall: defines a named security term. |
| E5 #23 (e5q9) | For each statement about hybrid and multicloud, select Yes if it is true. | No scenario: statements about hybrid and multicloud. They repeat E1 #21 (e1q6) for hybrid and E2 #33 (e2q6) for multicloud. |
| E5 #24 (e5q16) | Which two statements about BigQuery are true? Choose two. | No scenario: true statements about BigQuery. A repeats E2 #10 (e2q32), BigQuery Omni on other clouds, and E repeats E3 #3 (e3q13), serverless warehouse. |
| E5 #26 (e5q45) | Why does Google publish transparency reports? | No scenario: asks why Google publishes transparency reports. Acceptable recall: transparency is a named trust topic. |
| E5 #28 (e5q25) | What is the business benefit of Model Garden? | No scenario: asks the benefit of Model Garden. Same fact as E2 #2 (e2q26): Model Garden is the catalog of many models. A, B and D (budgets, network links, archive storage) are unrelated. |
| E5 #29 (e5q22) | Why is explainability important for AI used in regulated industries? | No scenario: asks why explainability matters. Same fact as E1 #5 (e1q21): explainable AI lets decisions be justified. A, B and C (storage cost, latency, training speed) are unrelated. |
| E5 #30 (e5q29) | Which term describes a VM sold at a deep discount that the provider can reclaim at any tim | No scenario: asks which term means a reclaimable discounted VM. Same fact as E3 #12 (e3q33): Spot VMs are cheap and interruptible. |
| E5 #32 (e5q12) | Why is most unstructured data now more valuable than before? | No scenario: asks why unstructured data is more valuable now. A, C and D (fits tables, needs no storage, regulators forbid structured data) are not credible. |
| E5 #33 (e5q21) | How can agentic AI change customer support? | No scenario: how agentic AI changes support. Same fact as E1 #3 (e1q5) and E3 #15 (e3q20): agents take steps with tools. A, B and D (log storage, no data, blocking requests) are not credible. |
| E5 #37 (e5q7) | What are Google's edge locations used for? | No scenario: asks what edge locations are for. Same fact as statement 3 of E3 #25 (e3q8): edge locations serve users from nearby. |
| E5 #47 (e5q19) | Which describes artificial intelligence (AI)? | No scenario: asks what AI is. Acceptable recall: defines a core term. |
| E6 #2 (e6q22) | Which industry change does agentic AI bring to operations teams? | No scenario: asks what agentic AI brings to operations. Same fact as E1 #3 (e1q5): agents plan and take multi-step actions. B, C and D (no data, replacing hardware, removing security) are not credible. |
| E6 #3 (e6q47) | What is the benefit of policy inheritance in the resource hierarchy? | No scenario: asks the benefit of policy inheritance. Same fact as E1 #50 (e1q48): policies set on a folder or organization apply below it. |
| E6 #4 (e6q19) | Which statement about ML and large datasets is true? | No scenario: asks which statement about ML and large datasets is true. A, B and C (small data, no unstructured data, no storage) are not credible. |
| E6 #5 (e6q34) | What do serverless products such as Cloud Run let developers focus on? | No scenario: asks what serverless lets developers focus on. Same fact as E2 #7 (e2q29): serverless means no server management. A, B and D are not credible. |
| E6 #11 (e6q49) | Which describes reliability? | No scenario: asks what reliability means. Acceptable recall: SRE terms are on the outline. |
| E6 #14 (e6q32) | What is a main benefit of GKE for a company running hundreds of microservices? | No scenario: asks the main benefit of GKE. Same decision as E2 #35 (e2q31): GKE is managed Kubernetes for many microservices. A, B and C (free hosting, log translation, SQL engine) are not credible. |
| E6 #15 (e6q11) | Google's data governance guidance judges data quality on six dimensions. Which of these is | No scenario: asks which item is a data quality dimension. Acceptable recall: the six dimensions are named in Google's governance guidance. |
| E6 #18 (e6q25) | Which tradeoff applies when moving from pre-trained APIs to custom models? | No scenario: tradeoff of moving from pre-trained APIs to custom models. Same decision as E3 #1 (e3q24): custom means more effort for more differentiation. |
| E6 #19 (e6q50) | Which practice is part of SRE culture after an outage? | No scenario: asks which practice is part of SRE culture after an outage. B, C and D (punishing, freezing releases forever, turning off monitoring) are not credible. |
| E6 #20 (e6q7) | Which statement best compares IaaS and PaaS? | No scenario: compares IaaS and PaaS. Same facts as statements 1 and 3 of E4 #3 (e4q9): IaaS leaves the OS to the customer, PaaS hides servers. |
| E6 #23 (e6q14) | Which is a relational database? | No scenario: asks which product is relational. Same classification as E1 #43 (e1q16): Cloud SQL is relational, Bigtable and Firestore are NoSQL. |
| E6 #26 (e6q9) | For each statement about shared responsibility, select Yes if it is true. | No scenario: statements about shared responsibility. Statement 3 repeats statement 1 of E1 #26 (e1q9): data access always stays with the customer, and statement 2 repeats the IaaS and PaaS split. |
| E6 #28 (e6q2) | Which is a typical driver for a public agency's digital transformation? | No scenario: asks for a driver of transformation. Same fact as E2 #25 (e2q3): rising user expectations drive transformation. A, B and C (more paper forms, spare servers, banning analysis) are not credible. |
| E6 #29 (e6q38) | Which principle ensures that systems and data are accessible when authorized users need th | No scenario: asks which principle means data is accessible when needed. Acceptable recall: the CIA principles are core security terms. |
| E6 #30 (e6q30) | Which describes a managed service? | No scenario: asks what a managed service is. A, C and D (laptop-only, consultants, own racks) are not credible. |
| E6 #31 (e6q42) | Why does Google building its own servers and network hardware matter to customers? | No scenario: asks why Google builds its own hardware. Same fact as E2 #30 (e2q44): purpose-built hardware and security chips defend each layer. |
| E6 #32 (e6q10) | Why do organizations move data to the cloud to unlock its value? | No scenario: asks why move data to the cloud. Same fact as E5 #32 (e5q12): cloud analytics and AI extract value from all data at scale. A, C and D are not credible. |
| E6 #34 (e6q21) | Which describes an AI agent? | No scenario: asks what an AI agent is. Same fact as E1 #3 (e1q5): software that plans and acts with tools. B, C and D (salesperson, table, chart) are not credible. |
| E6 #35 (e6q24) | Which statement about TensorFlow is true? | No scenario: asks what TensorFlow is. B, C and D (firewall, database, translation API) are not credible. |
| E6 #37 (e6q3) | What does the term 'infrastructure' mean in a cloud context? | No scenario: asks what infrastructure means. Acceptable recall: the outline says to define infrastructure. |
| E6 #38 (e6q27) | What does the Agent Development Kit (ADK) provide? | No scenario: asks what the Agent Development Kit provides. A, B and C name a VPN, billing reports and a BI tool, so only D fits an agent framework. |
| E6 #39 (e6q39) | What does Google Cloud now require of human users who sign in to the console? | No scenario: asks what sign-in is required. A, C and D (hardware VPN, paper badge, static IP) are not credible. |
| E6 #40 (e6q44) | Which two Google Cloud products help connect an on-premises network securely to Google Clo | No scenario: asks which products connect on-premises securely. Same pair as E3 #23 (e3q41): Cloud Interconnect and Cloud VPN. B, D and E (BI, SQL ML, AI safety) are unrelated. |
| E6 #42 (e6q8) | What is an IP address? | No scenario: asks what an IP address is. Acceptable recall: IP address is a named outline term. |
| E6 #47 (e6q48) | Which statement about capital expenditure (CapEx) is accurate? | No scenario: asks what CapEx is. Same fact as E1 #34 (e1q46): CapEx is the up-front hardware purchase that cloud replaces with usage spend. |
| E6 #49 (e6q17) | What does it mean that Looker 'democratizes' data? | No scenario: asks what democratizing data means. Same fact as E3 #16 (e3q18): Looker gives many people self-service access to governed data. |
| E6 #50 (e6q40) | Which describes threat intelligence in SecOps? | No scenario: asks what threat intelligence is. Same fact as E3 #46 (e3q42): knowledge about attackers, campaigns and tactics. |
| E7 #1 (e7q40) | Which term describes a company's overall security status and readiness? | No scenario: asks which term means overall security status. Acceptable recall: security posture is a named outline term. |
| E7 #2 (e7q45) | Which statement describes digital sovereignty? | No scenario: asks what digital sovereignty means. A, B and C (discounts, a database, a profiler) are unrelated to sovereignty. |
| E7 #7 (e7q29) | Which statement about autoscaling is true? | No scenario: asks which statement about autoscaling is true. Same fact as E2 #12 (e2q33): autoscaling adds and removes instances with demand. A, B and C are not credible. |
| E7 #8 (e7q11) | Why is data governance essential before training AI models on company data? | No scenario: asks why governance matters before training AI. A, C and D (no security reviews, no evaluation, no data) are not credible. |
| E7 #9 (e7q16) | Which two describe relational databases? Choose two. | No scenario: asks which two statements describe relational databases. B, C and E (cannot enforce relationships, only images, files in buckets) are not credible. |
| E7 #11 (e7q50) | Which describes high availability? | No scenario: asks what high availability means. A, C and D (yearly releases, cold storage only, one server) are not credible. |
| E7 #13 (e7q49) | Which measures how full a system is, such as CPU or memory use? | No scenario: asks which signal measures how full a system is. Same list as E4 #40 (e4q49): latency, traffic, errors and saturation. |
| E7 #14 (e7q48) | Why does an organization node help control access for the whole company? | No scenario: asks why the organization node controls access. Same fact as E1 #50 (e1q48): policies set at the top are inherited below. |
| E7 #21 (e7q24) | What does choosing among Google, third-party and open models give a business? | No scenario: asks what model choice gives a business. Same fact as E5 #28 (e5q25): choice and flexibility. A, B and D (guaranteed accuracy, no data, free training) are not credible. |
| E7 #25 (e7q9) | For each statement about networking, select Yes if it is true. | No scenario: statements about network tiers and latency. Statements 1 and 2 turn on Standard versus Premium Network Service Tier routing, which the exam guide does not list (it names IP address, DNS, latency, bandwidth, regions, zones and edge locations). |
| E7 #27 (e7q38) | Which principle means only authorized people can see certain data? | No scenario: asks which principle keeps data private to authorized people. Acceptable recall: the CIA principles are named outline terms. |
| E7 #29 (e7q4) | Which describes an open standard? | No scenario: asks what an open standard is. Acceptable recall: the outline says to define open standard. |
| E7 #35 (e7q44) | Which two describe what Google does to earn customer trust? Choose two. | No scenario: asks what Google does to earn trust. Same facts as E3 #14 (e3q44): third-party audits and default controls. A, B and E (ads, secret reports, backdoors) are not credible. |
| E7 #36 (e7q32) | What does Cloud Run do when no requests arrive for a while? | No scenario: asks what Cloud Run does when idle. Same fact as E4 #26 (e4q31): Cloud Run scales to zero. |
| E7 #38 (e7q20) | Which describes generative AI's business value in product innovation? | No scenario: asks what generative AI adds to product innovation. A, C and D (storage prices, network links, compliance certificates) are unrelated. |
| E7 #39 (e7q36) | Which statement about APIs and business is true? | No scenario: asks which statement about APIs and business is true. Same fact as E2 #23 (e2q35): APIs open new revenue channels. A, B and C are not credible. |
| E7 #44 (e7q30) | Which phase of a migration follows deployment and focuses on improving cost and performanc | No scenario: asks which migration phase follows deployment. Acceptable recall: the phases are an outline term. |
| E7 #46 (e7q33) | Which statement about containers and VMs is accurate? | No scenario: asks which statement about containers and VMs is accurate. Same fact as E1 #27 (e1q30): containers share the host kernel and are lighter. |
| E7 #47 (e7q22) | Which statement about responsible AI is true? | No scenario: asks which statement about responsible AI is true. Same fact as E2 #15 (e2q22): responsible AI affects risk and trust for every business. |
| E7 #48 (e7q41) | Which source in Google Threat Intelligence comes from frontline incident response work? | No scenario: asks which source comes from incident response. Same fact as E1 #28 (e1q44): Mandiant is a named Threat Intelligence source. A and B (billing, BI) are unrelated. |
| E7 #50 (e7q2) | Which of these is a business benefit of Google's global network for digital transformation | No scenario: asks the benefit of Google's global network. Same fact as E3 #50 (e3q4): global reach serves users from nearby with low latency. B, C and D are not credible. |
| E8 #1 (e8q6) | Which use case is a strong fit for a private cloud? | No scenario: asks which use case fits a private cloud. Same decision as E3 #24 (e3q6): private cloud for strict control over dedicated hardware. |
| E8 #6 (e8q18) | Which statement about real-time analytics is accurate? | No scenario: asks which statement about real-time analytics is accurate. Same fact as E1 #49 (e1q18): streaming lets a business react as events happen. A, B and D are not credible. |
| E8 #8 (e8q35) | Which describes API monetization? | No scenario: asks what API monetization is. Acceptable recall: monetizing APIs is a named outline skill. |
| E8 #9 (e8q49) | Which describes a service level indicator (SLI)? | No scenario: asks what an SLI is. Acceptable recall: SLI, SLO and SLA are named outline terms. |
| E8 #14 (e8q2) | Which statement best describes the role of the cloud in digital transformation? | No scenario: asks the role of the cloud in digital transformation. Same idea as E1 #31 (e1q2): the cloud enables change, the goal is business outcomes. |
| E8 #15 (e8q41) | Which source in Google Threat Intelligence adds crowdsourced malware detection? | No scenario: asks which source adds crowdsourced detection. Same fact as E1 #28 (e1q44): VirusTotal is a named Threat Intelligence source. B and C (API management, BI) are unrelated. |
| E8 #16 (e8q44) | Which two Google offerings use or protect AI as part of security? Choose two. | No scenario: asks which two offerings use or protect AI for security. Same offerings as E1 #1 (e1q43) and E3 #29 (e3q43): Model Armor and AI Protection. B, C and E are unrelated. |
| E8 #19 (e8q40) | Which SecOps term means containing and fixing an active security incident? | No scenario: asks which SecOps term means containing an incident. A, B and D (residency, data creation, least privilege) are not SecOps response terms. |
| E8 #23 (e8q22) | Which describes the business risk of deploying AI without responsible AI practices? | No scenario: asks the business risk of skipping responsible AI. Same fact as E2 #15 (e2q22): responsible AI avoids harm and builds trust. B, C and D are not risks. |
| E8 #25 (e8q32) | Which statement about GKE and Cloud Run is accurate? | No scenario: compares GKE and Cloud Run. Acceptable recall: both services are named in the outline. |
| E8 #26 (e8q30) | Which term describes splitting an app into small services that communicate over APIs? | No scenario: asks which term means splitting an app into small services. Acceptable recall: microservices is a named outline term. |
| E8 #27 (e8q38) | Which statement describes zero-trust architecture? | No scenario: asks what zero-trust architecture is. Same fact as E2 #27 (e2q40): every request is verified by identity and context. |
| E8 #29 (e8q10) | Which describes a data warehouse's main use? | No scenario: asks what a data warehouse is mainly for. Same fact as E1 #33 (e1q10): a warehouse holds history for analysis. |
| E8 #31 (e8q29) | Why should a migration start with discovery and assessment? | No scenario: asks why a migration starts with discovery and assessment. Same fact as E5 #44 (e5q28): assessment inventories workloads and dependencies. A, B and D are not credible. |
| E8 #32 (e8q34) | What business benefit do containers bring to software delivery? | No scenario: asks the business benefit of containers. Same fact as E4 #30 (e4q33): containers package the app so it runs the same everywhere. A, C and D contradict containers. |
| E8 #36 (e8q26) | Which statement about using BigQuery ML is accurate? | No scenario: asks which statement about BigQuery ML is accurate. Same fact as E3 #38 (e3q26): BigQuery ML works in SQL where the data lives. |
| E8 #37 (e8q16) | A company wants to modernize databases as it moves to the cloud. Which two are valid paths | No scenario: asks which paths modernize databases. Same decisions as E1 #29 (e1q14) and E1 #10 (e1q13): Cloud SQL for a lift and Spanner for global scale. B, C and D (Archive, Pub/Sub, Looker) are not databases. |
| E8 #39 (e8q43) | Which benefit does a unified SecOps platform bring to a security team? | No scenario: asks the benefit of a unified SecOps platform. Same fact as E5 #45 (e5q43): faster detection and response. A, B and D are unrelated. |
| E8 #43 (e8q39) | Which describes decryption? | No scenario: asks what decryption is. A, B and D (firewall, replication, deletion) are unrelated. Acceptable recall: decryption is a named outline term. |
| E8 #44 (e8q47) | Which describes operational expenditure (OpEx) in the cloud? | No scenario: asks what OpEx is. Same fact as E1 #34 (e1q46) and E6 #47 (e6q48): cloud moves spend from CapEx to ongoing OpEx. |
| E8 #45 (e8q9) | For each statement about cloud models and responsibility, select Yes if it is true. | No scenario: statements about shared responsibility. Statements 1 and 2 repeat E1 #26 (e1q9) (customer patches the IaaS OS, customer always controls data access). |
| E8 #46 (e8q19) | Which describes the relationship between deep learning and machine learning? | No scenario: asks how deep learning relates to ML. Acceptable recall: AI and ML definitions are an outline term; deep learning itself is a side detail. |
| E8 #49 (e8q48) | Why do folders in the resource hierarchy help with cost control? | No scenario: asks why folders help cost control. Same fact as E4 #10 (e4q47): spend can be grouped by folder and project. |
| E8 #50 (e8q8) | Why does Google Cloud organize data centers into regions and zones? | No scenario: asks why Google organizes locations into regions and zones. Same fact as statements 1 and 2 of E3 #25 (e3q8): regions hold isolated zones. B, C and D are not credible. |

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (142)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #7 (e1q1) | A retailer buys servers sized for the holiday peak, and they sit mostly idle the rest of t | A, B and C each keep or add idle hardware, so a reader without product knowledge picks D, which also echoes the stem's idle capacity versus demand. |
| E1 #15 (e1q41) | A security team wants one view of misconfigurations, vulnerabilities and threats across it | Distractors A (billing), B (translation) and C (database migration) are unrelated to a security view, so the key falls out without product knowledge. |
| E1 #28 (e1q44) | Google Threat Intelligence draws on which two sources named by Google? Choose two. | No scenario: asks for named sources. C, D and E (storage lifecycle rules, weather data, billing exports) are unrelated to threat intelligence, so both picks fall out without product knowledge. |
| E1 #32 (e1q25) | Analysts who know SQL want to predict customer churn using data already in BigQuery, witho | Key D repeats the stem's BigQuery and SQL; A, B and C (vision API, event functions, messaging) are not ML-in-SQL options. |
| E1 #42 (e1q35) | What is an application programming interface (API)? | No scenario: asks what an API is. B, C and D (table, cable, dashboard) are not APIs, so a reader with no product knowledge picks A. |
| E1 #44 (e1q38) | Which principle says users should get only the access they need to do their job? | No scenario: asks which principle limits access to what is needed. Key C repeats the stem's wording (only needed access). Acceptable recall. |
| E1 #49 (e1q18) | A card issuer wants to flag suspicious transactions within seconds of a purchase. Which ap | A, B and D are batch or manual and cannot meet 'within seconds', so a reader without product knowledge picks C. |
| E2 #5 (e2q42) | A company must find and mask credit card numbers in data before sharing it with analysts.  | A (billing), B (latency tracing) and D (containers) are unrelated to masking card numbers, so the key falls out without product knowledge. |
| E2 #8 (e2q17) | Which service ingests and distributes event messages between independent systems? | No scenario: asks which service distributes event messages. B, C and D (cold storage, relational database, BI) are unrelated to messaging. |
| E2 #9 (e2q46) | Which costs does total cost of ownership (TCO) include? | No scenario: asks what TCO includes. B, C and D each say 'Only ...', so the all-inclusive key A stands out. |
| E2 #15 (e2q22) | Why does Google publish AI Principles and responsible AI practices? | No scenario: asks why Google publishes AI Principles. B, C and D (pricing, GPU speed, replacing governance) are unrelated to responsible AI. |
| E2 #18 (e2q36) | Which capability is part of Apigee API Management? | No scenario: asks which capability is part of Apigee. A, B and C name other products' capabilities (GPU cluster, mobile database, warehouse). |
| E2 #20 (e2q48) | Finance wants charts of spend by project and service over the last six months, with a fore | B (AI models), C (logs) and D (security findings) are unrelated to spend charts, and 'spend ... forecast' points at billing reports. |
| E2 #23 (e2q35) | How can an airline create new revenue with its flight-status data? | B (newsletter), C (private spreadsheet) and D (archive bucket) generate no revenue, so a reader without product knowledge picks A. |
| E2 #24 (e2q43) | A security team wants to ingest logs from many systems, detect threats quickly and automat | A (translation), C (log storage) and D (BI) cannot detect threats or automate response, so the key falls out without product knowledge. |
| E2 #30 (e2q44) | Which two describe how Google secures its own infrastructure? Choose two. | No scenario: asks how Google secures its infrastructure. B, C and E (unreviewed hardware, shared admin passwords, unencrypted traffic) are not serious options. |
| E2 #38 (e2q45) | A government agency must keep data in its own country and apply regulated controls to a wo | B (discounted VMs), C (profiling) and D (messaging) are unrelated to residency and regulated controls, so the key falls out without product knowledge. |
| E2 #40 (e2q27) | What does AI Hypercomputer combine? | No scenario: asks what AI Hypercomputer combines. B, C and D list security, data and cost products, so only the accelerator option fits an AI system. |
| E2 #43 (e2q19) | How does machine learning relate to artificial intelligence? | No scenario: how ML relates to AI. C and D are not credible and B is the reverse, so a reader who knows the field picks A. |
| E2 #45 (e2q18) | A team runs many existing Apache Spark jobs on-premises and wants to move them with little | A, B and D (document database, API manager, translation) have nothing to do with Spark, and key C repeats the stem's Spark. |
| E2 #50 (e2q49) | Which practice helps a system survive the loss of one server? | Common sense answers it (redundancy removes a single point of failure); A, B and C are options nobody would choose. |
| E3 #5 (e3q36) | A company publishes many APIs and needs to see which partners call them most and where err | A (cold storage), B (discounted VMs) and C (custom ML) are unrelated to API usage insight, and D echoes the stem's call counts and errors. |
| E3 #10 (e3q23) | A business wants to design and test an AI agent on a visual, low-code canvas. Which part o | Key A (Agent Studio) is the only low-code design tool; B, C and D (prompt screening, SQL ML, code profiler) are unrelated, and the stem says low-code canvas. |
| E3 #14 (e3q44) | Which two help an organization trust that Google Cloud meets its stated controls? Choose t | No scenario: asks which two items build trust in Google Cloud. B, C and E (sharing admin passwords, disabling audit logs, keeping no records) are not serious options. |
| E3 #18 (e3q2) | Which is a common hurdle when an organization starts a cloud transformation? | No scenario: asks for a common transformation hurdle. A, B and C (spare capacity, hardware that never needs replacing, fewer customer demands) are not serious options. |
| E3 #21 (e3q3) | A company wants to use generative AI on its own data with security and governance in one p | A (on-premises network), C (paper audits) and D (proprietary formats) are not Google Cloud strengths for AI on data, so the key falls out without product knowledge. |
| E3 #27 (e3q30) | Which describes Kubernetes? | No scenario: asks what Kubernetes is. A, B and D each describe a different named product (billing reports, Spanner, Vision API). |
| E3 #29 (e3q43) | A company runs AI models and agents on Google Cloud and wants to discover and protect thos | B, C and D (SQL ML, AutoML, event functions) are not security tools, and the stem says 'within its security posture tool'. |
| E3 #31 (e3q25) | A global retailer wants product descriptions translated into 20 languages automatically. W | Same decision as E1 #23 (e1q23): a ready-made Translation API beats custom ML for translation. A, B and C (database, API proxy, TPU cluster) are not serious options. |
| E3 #35 (e3q46) | In cloud financial governance (FinOps), who should own the cost of a team's cloud resource | No scenario: asks who should own cloud costs. A (provider only), B (nobody) and D (CFO once a year) are not credible FinOps answers. |
| E3 #36 (e3q35) | A bank's old core system can't be changed, but a new mobile app must read balances from it | A (email), B (rewrite in COBOL) and C (paper) are not integrations, so a reader without product knowledge picks D. |
| E3 #37 (e3q15) | What does SQL stand for, and what is it used for? | No scenario: asks what SQL stands for. A, C and D are invented terms. Acceptable recall: the outline lists SQL as a term to define. |
| E3 #44 (e3q27) | Which consumption option in AI Hypercomputer helps a company get scarce GPUs for a trainin | A (archive storage), C (billing reports) and D (IAP) are unrelated to getting scarce GPUs, so the key falls out without product knowledge. |
| E3 #46 (e3q42) | A security team wants to know which threat groups target its industry and what tools they  | A (billing reports), B (database) and C (load balancing) are unrelated to threat actor insight, so the key falls out without product knowledge. |
| E4 #1 (e4q34) | Which Google Cloud capability groups Kubernetes clusters on Google Cloud and in other envi | Same decision as E1 #25 (e1q33): GKE fleets manage clusters inside and outside Google Cloud together. A, B and D (storage class, profiler, messaging) are not cluster tools. |
| E4 #8 (e4q42) | A security operations analyst wants AI help to summarize alerts and write detection rules. | A (translation), B (SQL ML) and D (image models) are unrelated to SecOps, and the key repeats the stem's security operations framing. |
| E4 #9 (e4q45) | What does Google's 'shared fate' approach add to shared responsibility? | No scenario: asks what shared fate adds. A, C and D (Google takes no part, equal split, customers secure Google's data centers) are not credible. |
| E4 #10 (e4q47) | Why does the resource hierarchy help with visibility and auditing of costs? | No scenario: asks why the resource hierarchy helps with cost visibility. A, B and C (automatic region moves, no budgets, hiding cost data) are not credible. |
| E4 #11 (e4q44) | Which two products help protect web applications? Choose two. | No scenario: asks which products protect web apps. A, B and C (cross-cloud analytics, billing reports, AutoML) are unrelated to protection. |
| E4 #15 (e4q3) | An insurer has years of claims data but makes pricing decisions from gut feeling. Which cl | A, B and D (smaller office, fewer licenses, lower electricity) have nothing to do with pricing decisions, so a reader without product knowledge picks C. |
| E4 #16 (e4q23) | A museum wants to tag thousands of artwork photos with descriptive labels automatically, s | B (audio), C (custom TPU model) and D (translation) cannot label photos or are overkill, so the key falls out without product knowledge. |
| E4 #18 (e4q32) | A software vendor's licensed app must run on a VM with a specific OS. What gives the most  | Same decision as E1 #48 (e1q32): software that needs a specific OS goes on Compute Engine VMs. A, B and C (database, warehouse, event functions) are not VM options. |
| E4 #20 (e4q19) | How does machine learning differ from business intelligence? | No scenario: asks how ML differs from BI. A, C and D (ML needs no data, same thing, reversed roles) are not credible. |
| E4 #30 (e4q33) | What makes containers attractive for moving apps between environments? | No scenario: asks why containers suit moving apps. A, B and D (cannot scale, new OS per app, one provider only) contradict what containers are. |
| E4 #32 (e4q26) | A data team wants to run Gemini on product reviews stored in BigQuery to summarize them, u | A (storage rules), B (database) and C (network link) are not AI options, and the key repeats the stem's generative AI in BigQuery with SQL. |
| E4 #36 (e4q2) | Which describes 'cloud-native'? | No scenario: asks what cloud-native means. A, B and C describe legacy, desktop and on-premises software, so a reader without product knowledge picks D. |
| E4 #38 (e4q43) | Google says it secures each layer of the AI stack. Which list matches those layers? | No scenario: asks for the layers of the AI stack. B, C and D list cost, location and resource terms unrelated to a stack. |
| E4 #40 (e4q49) | Which four signals are commonly watched to measure a service's health? | No scenario: asks which four signals measure health. A, C and D list cost, migration and infrastructure terms. |
| E4 #41 (e4q29) | What is a workload, in migration terms? | No scenario: asks what a workload is. A, B and C (invoice, storage unit, firewall rule) are not workloads. |
| E4 #42 (e4q21) | A hiring model trained mostly on past hires from one group starts favoring that group. Whi | A, B and D (storage cost, latency, data residency) are unrelated to biased hiring, so a reader without product knowledge picks C. |
| E4 #48 (e4q46) | Which three elements does Google recommend for effective cloud cost control? | No scenario: asks for the three cost-control elements. A, B and C are migration, reliability and location trios unrelated to cost. |
| E5 #1 (e5q36) | A retailer wants one platform to design, secure, publish and analyze all its APIs. Which p | A (billing), B (storage) and D (BI) are unrelated to API design and publishing, so the key falls out without product knowledge. |
| E5 #3 (e5q35) | Why do APIs speed up partner integrations? | No scenario: asks why APIs speed partner integration. B, C and D (manual copying, sharing source code, direct database access) are not credible. |
| E5 #4 (e5q5) | A firm's leaders fear the cost of moving to the cloud. Which hurdle is this? | A, B and C (fast provisioning, too much agility, excess global reach) are benefits, not hurdles, so a reader without product knowledge picks D. |
| E5 #9 (e5q41) | A healthcare firm runs analytics on sensitive data and wants it encrypted even while in me | Same fact as E1 #2 (e1q40): Confidential Computing protects data in use. A, B and C (tracing, BI, CDN) are unrelated to encryption in memory. |
| E5 #12 (e5q44) | A company must store EU customer data only in the EU and prove compliance to regulators. W | Same decision as E2 #38 (e2q45): Assured Workloads for residency and regulated controls. C, D and E (disabling audit logs, public buckets, Spot VMs anywhere) are not serious options. |
| E5 #13 (e5q10) | Which source of new value comes from data a company does not yet have? | No scenario: asks which source adds new value. B, C and D (more copies, deleting data, printed reports) are not credible. |
| E5 #16 (e5q3) | A board asks why cloud adoption is described as strategic and not just an IT cost decision | A, C and D (removes every IT job, more hardware, guaranteed lower costs) are not credible, so the key falls out without product knowledge. |
| E5 #20 (e5q32) | What is the business value of Compute Engine? | No scenario: asks the business value of Compute Engine. A, C and D describe Looker, Apigee and Pub/Sub, so only B fits. |
| E5 #21 (e5q26) | What does AI Hypercomputer offer to control AI infrastructure cost? | No scenario: asks how AI Hypercomputer controls cost. A, B and C (fixed unlimited price, free TPUs, only three-year purchases) are not credible. |
| E5 #25 (e5q49) | A team wants grouped, counted reports of the crashes and exceptions in its applications. W | A (billing), C (VPN) and D (CDN) cannot group application crashes, so the key falls out without product knowledge. |
| E5 #28 (e5q25) | What is the business benefit of Model Garden? | No scenario: asks the benefit of Model Garden. Same fact as E2 #2 (e2q26): Model Garden is the catalog of many models. A, B and D (budgets, network links, archive storage) are unrelated. |
| E5 #29 (e5q22) | Why is explainability important for AI used in regulated industries? | No scenario: asks why explainability matters. Same fact as E1 #5 (e1q21): explainable AI lets decisions be justified. A, B and C (storage cost, latency, training speed) are unrelated. |
| E5 #32 (e5q12) | Why is most unstructured data now more valuable than before? | No scenario: asks why unstructured data is more valuable now. A, C and D (fits tables, needs no storage, regulators forbid structured data) are not credible. |
| E5 #33 (e5q21) | How can agentic AI change customer support? | No scenario: how agentic AI changes support. Same fact as E1 #3 (e1q5) and E3 #15 (e3q20): agents take steps with tools. A, B and D (log storage, no data, blocking requests) are not credible. |
| E5 #34 (e5q42) | A CISO wants hundreds of projects to follow one security baseline and to see when they dri | B, C and D (cheaper archived logs, faster BigQuery, API monetization) are not security posture features, so the key falls out without product knowledge. |
| E5 #42 (e5q46) | A department head says a project's costs must be visible to her team every week. Which too | Same decision as E2 #20 (e2q48): Cloud Billing reports show spend by project and service. B, C and D (AI safety, VPN, profiler) are unrelated. |
| E5 #49 (e5q17) | A company wants employees to ask questions of governed data in plain language and get char | A (Spot VMs), B (Pub/Sub) and D (VPN) are unrelated to self-service BI, so the key falls out without product knowledge. |
| E5 #50 (e5q50) | Which practice best protects against losing data if a whole region fails? | A, B and C (single server, no backups, one zone) are not serious options for surviving a regional outage. |
| E6 #2 (e6q22) | Which industry change does agentic AI bring to operations teams? | No scenario: asks what agentic AI brings to operations. Same fact as E1 #3 (e1q5): agents plan and take multi-step actions. B, C and D (no data, replacing hardware, removing security) are not credible. |
| E6 #4 (e6q19) | Which statement about ML and large datasets is true? | No scenario: asks which statement about ML and large datasets is true. A, B and C (small data, no unstructured data, no storage) are not credible. |
| E6 #5 (e6q34) | What do serverless products such as Cloud Run let developers focus on? | No scenario: asks what serverless lets developers focus on. Same fact as E2 #7 (e2q29): serverless means no server management. A, B and D are not credible. |
| E6 #14 (e6q32) | What is a main benefit of GKE for a company running hundreds of microservices? | No scenario: asks the main benefit of GKE. Same decision as E2 #35 (e2q31): GKE is managed Kubernetes for many microservices. A, B and C (free hosting, log translation, SQL engine) are not credible. |
| E6 #19 (e6q50) | Which practice is part of SRE culture after an outage? | No scenario: asks which practice is part of SRE culture after an outage. B, C and D (punishing, freezing releases forever, turning off monitoring) are not credible. |
| E6 #21 (e6q35) | A logistics firm wants to earn money by letting e-commerce sites book deliveries through i | Same decision as E2 #23 (e2q35): earning revenue by exposing APIs to partners. A, B and C (CSV emails, printed rate card, shared admin account) are not credible. |
| E6 #27 (e6q4) | A company plans to build AI agents and wants one provider that offers models, a developer  | B, C and D (Spot discounts, fiber network, archive prices) are unrelated to an all-in-one AI platform, so the key falls out without product knowledge. |
| E6 #28 (e6q2) | Which is a typical driver for a public agency's digital transformation? | No scenario: asks for a driver of transformation. Same fact as E2 #25 (e2q3): rising user expectations drive transformation. A, B and C (more paper forms, spare servers, banning analysis) are not credible. |
| E6 #30 (e6q30) | Which describes a managed service? | No scenario: asks what a managed service is. A, C and D (laptop-only, consultants, own racks) are not credible. |
| E6 #32 (e6q10) | Why do organizations move data to the cloud to unlock its value? | No scenario: asks why move data to the cloud. Same fact as E5 #32 (e5q12): cloud analytics and AI extract value from all data at scale. A, C and D are not credible. |
| E6 #33 (e6q15) | Which tool helps move a MySQL database from on-premises to Cloud SQL with little downtime? | A (security tool), B (billing reports) and C (AI agents) are unrelated to database migration, so the key falls out without product knowledge. |
| E6 #34 (e6q21) | Which describes an AI agent? | No scenario: asks what an AI agent is. Same fact as E1 #3 (e1q5): software that plans and acts with tools. B, C and D (salesperson, table, chart) are not credible. |
| E6 #35 (e6q24) | Which statement about TensorFlow is true? | No scenario: asks what TensorFlow is. B, C and D (firewall, database, translation API) are not credible. |
| E6 #38 (e6q27) | What does the Agent Development Kit (ADK) provide? | No scenario: asks what the Agent Development Kit provides. A, B and C name a VPN, billing reports and a BI tool, so only D fits an agent framework. |
| E6 #39 (e6q39) | What does Google Cloud now require of human users who sign in to the console? | No scenario: asks what sign-in is required. A, C and D (hardware VPN, paper badge, static IP) are not credible. |
| E6 #40 (e6q44) | Which two Google Cloud products help connect an on-premises network securely to Google Clo | No scenario: asks which products connect on-premises securely. Same pair as E3 #23 (e3q41): Cloud Interconnect and Cloud VPN. B, D and E (BI, SQL ML, AI safety) are unrelated. |
| E6 #41 (e6q45) | A company keeps audit trails of who accessed which resources. Which product stores and sea | A (AutoML), B (Firestore) and D (CDN) cannot store or search audit logs, so the key falls out without product knowledge. |
| E6 #44 (e6q36) | Which Apigee feature protects back-end systems from being overloaded by one partner's call | Same fact as E4 #7 (e4q35): Apigee enforces quotas and limits per consumer. A, C and D (model catalog, archive storage, discounts) are unrelated. |
| E6 #46 (e6q33) | Which product lets a company run Looker-based analytics across data in several clouds and  | B, C and D (Spot VMs, VPN, Cloud Armor) cannot run Looker analytics, and the key repeats the stem's Looker. |
| E6 #48 (e6q43) | A team must find where personal data such as passport numbers is stored across its BigQuer | Same decision as E2 #5 (e2q42): Sensitive Data Protection finds sensitive data. A, B and C (Spot VMs, Agent Studio, Trace) are unrelated. |
| E7 #2 (e7q45) | Which statement describes digital sovereignty? | No scenario: asks what digital sovereignty means. A, B and C (discounts, a database, a profiler) are unrelated to sovereignty. |
| E7 #4 (e7q26) | A company wants an AI assistant to answer questions using its own policy documents. Which  | A (billing), B (web security) and D (database) are not Agent Platform components, so the key falls out without product knowledge. |
| E7 #6 (e7q19) | A company's chatbot sometimes gives confident but wrong answers about its policies. Why do | B, C and D (latency, storage cost only, chatbots never use data) are not credible, so a reader without product knowledge picks A. |
| E7 #7 (e7q29) | Which statement about autoscaling is true? | No scenario: asks which statement about autoscaling is true. Same fact as E2 #12 (e2q33): autoscaling adds and removes instances with demand. A, B and C are not credible. |
| E7 #8 (e7q11) | Why is data governance essential before training AI models on company data? | No scenario: asks why governance matters before training AI. A, C and D (no security reviews, no evaluation, no data) are not credible. |
| E7 #9 (e7q16) | Which two describe relational databases? Choose two. | No scenario: asks which two statements describe relational databases. B, C and E (cannot enforce relationships, only images, files in buckets) are not credible. |
| E7 #10 (e7q7) | Which model suits a team that wants to deploy containers without managing VMs, sitting bet | A, B and C (SaaS, desktop software, on-premises) do not offer managed containers, and the stem names the answer's position between IaaS and PaaS. |
| E7 #11 (e7q50) | Which describes high availability? | No scenario: asks what high availability means. A, C and D (yearly releases, cold storage only, one server) are not credible. |
| E7 #12 (e7q17) | A company wants sales insights to appear inside its own customer portal. Which Looker capa | A (messaging), B (storage class) and D (pricing) are not Looker capabilities, so the key falls out without product knowledge. |
| E7 #15 (e7q10) | A retailer uses sales data to spot that umbrellas sell more when rain is forecast, then ad | A, B and C (legal requirement, outage, storage cost) are not described in the scenario, so a reader without product knowledge picks D. |
| E7 #18 (e7q37) | A company's apps use a large language model, and attackers try to make it reveal confident | Key B repeats the stem's large language model, and A, C and D (physical damage, cryptomining, DNS outage) do not fit prompt-based attacks. |
| E7 #19 (e7q27) | Which option lets a company train a custom model on its own tabular data using a guided, l | Same decision as E1 #13 (e1q24): AutoML trains a custom model on your own data with little code. A, B and C (database, messaging, security) are unrelated. |
| E7 #21 (e7q24) | What does choosing among Google, third-party and open models give a business? | No scenario: asks what model choice gives a business. Same fact as E5 #28 (e5q25): choice and flexibility. A, B and D (guaranteed accuracy, no data, free training) are not credible. |
| E7 #22 (e7q31) | A team needs to run hundreds of VMs with GPUs for simulations, choosing machine sizes itse | Same decision as E1 #48 (e1q32): Compute Engine when a team needs control of VM configuration. A, B and D (database, BI, event functions) are not VM options. |
| E7 #24 (e7q21) | What kind of problem is predicting next month's demand for each product? | B, C and D (translation, encryption, routing) are not prediction problems, and 'predicting' in the stem points to forecasting. |
| E7 #30 (e7q14) | Which benefit of BigQuery matters most to a company without a database administration team | Same fact as E3 #3 (e3q13): BigQuery is serverless, so there are no servers to manage. B, C and D are not credible. |
| E7 #31 (e7q25) | A company wants to scale ML training across many TPU chips with little code change. Which  | B, C and D (TPU is a database, replaces governance, runs only on laptops) are not credible. |
| E7 #32 (e7q18) | Which product suits a team that wants to keep using Spark code for large batch transformat | Same decision as E2 #45 (e2q18): Managed Service for Apache Spark for existing Spark code. A, B and C (BI, messaging, database) are unrelated. |
| E7 #33 (e7q5) | A company fears its staff will resist new ways of working after the move to the cloud. Wha | A, C and D (never adopt, report to regulators, wrong technology) are not credible, so the key falls out without product knowledge. |
| E7 #34 (e7q3) | A CEO wants the company to use AI and data to make better decisions faster than competitor | Same fact as E5 #16 (e5q3): cloud adoption is strategic value through data, AI and innovation. A, B and D are not benefits. |
| E7 #35 (e7q44) | Which two describe what Google does to earn customer trust? Choose two. | No scenario: asks what Google does to earn trust. Same facts as E3 #14 (e3q44): third-party audits and default controls. A, B and E (ads, secret reports, backdoors) are not credible. |
| E7 #37 (e7q8) | A trading app must respond in milliseconds to users in Singapore. What should the company  | A, B and D (archive class, DNS records, bigger budget) do not affect latency, so a reader without product knowledge picks C. |
| E7 #38 (e7q20) | Which describes generative AI's business value in product innovation? | No scenario: asks what generative AI adds to product innovation. A, C and D (storage prices, network links, compliance certificates) are unrelated. |
| E7 #39 (e7q36) | Which statement about APIs and business is true? | No scenario: asks which statement about APIs and business is true. Same fact as E2 #23 (e2q35): APIs open new revenue channels. A, B and C are not credible. |
| E7 #40 (e7q34) | A company wants to manage policy and configuration consistently across many Kubernetes clu | Same decision as E1 #25 (e1q33): GKE fleets manage many clusters together. B, C and D (billing, storage, translation) are unrelated. |
| E7 #41 (e7q46) | Which tool shows projected end-of-month cloud costs based on current spending? | Same decision as E2 #20 (e2q48): Cloud Billing reports show spend with a forecast. A, B and C (AI models, tracing, security) are unrelated. |
| E7 #42 (e7q1) | A bakery chain wants to pay for IT the way it pays for electricity: only for what it uses. | A, B and D (owning servers, multi-year leases, a second data center) are the opposite of paying for use, so the key falls out without product knowledge. |
| E7 #45 (e7q35) | A company publishes an API catalog where outside developers sign up, read docs and get key | Same fact as E2 #18 (e2q36): a developer portal is part of Apigee. B, C and D (warehouse, firewall rule, storage class) are unrelated. |
| E7 #48 (e7q41) | Which source in Google Threat Intelligence comes from frontline incident response work? | No scenario: asks which source comes from incident response. Same fact as E1 #28 (e1q44): Mandiant is a named Threat Intelligence source. A and B (billing, BI) are unrelated. |
| E7 #50 (e7q2) | Which of these is a business benefit of Google's global network for digital transformation | No scenario: asks the benefit of Google's global network. Same fact as E3 #50 (e3q4): global reach serves users from nearby with low latency. B, C and D are not credible. |
| E8 #4 (e8q36) | A company wants to add security, usage limits and analytics in front of its existing back- | B, C and D (billing exports, buckets, VM snapshots) cannot sit in front of back ends, so the key falls out without product knowledge. |
| E8 #5 (e8q31) | A company wants to run a third-party application that only ships as a Windows VM image. Wh | Same decision as E1 #48 (e1q32): software that needs a particular OS runs on Compute Engine VMs. B, C and D (warehouse, functions, database) are not VM options. |
| E8 #6 (e8q18) | Which statement about real-time analytics is accurate? | No scenario: asks which statement about real-time analytics is accurate. Same fact as E1 #49 (e1q18): streaming lets a business react as events happen. A, B and D are not credible. |
| E8 #12 (e8q17) | A bank wants analysts and AI agents to use the same certified metric definitions. Which Lo | Same decision as E1 #19 (e1q17): Looker's semantic layer gives everyone the same metric definitions. A, C and D (storage, compute, network) are unrelated. |
| E8 #15 (e8q41) | Which source in Google Threat Intelligence adds crowdsourced malware detection? | No scenario: asks which source adds crowdsourced detection. Same fact as E1 #28 (e1q44): VirusTotal is a named Threat Intelligence source. B and C (API management, BI) are unrelated. |
| E8 #16 (e8q44) | Which two Google offerings use or protect AI as part of security? Choose two. | No scenario: asks which two offerings use or protect AI for security. Same offerings as E1 #1 (e1q43) and E3 #29 (e3q43): Model Armor and AI Protection. B, C and E are unrelated. |
| E8 #18 (e8q33) | A company stores data on-premises and in two clouds and wants to analyze it without copyin | Same decision as E2 #10 (e2q32): BigQuery Omni analyzes data where it sits in other clouds. A, B and C (CDN, cache, database) are unrelated. |
| E8 #19 (e8q40) | Which SecOps term means containing and fixing an active security incident? | No scenario: asks which SecOps term means containing an incident. A, B and D (residency, data creation, least privilege) are not SecOps response terms. |
| E8 #20 (e8q45) | A team needs proof that Google Cloud meets SOC 2 controls for its auditors. What should it | Same decision as E1 #4 (e1q45): customers get certifications and audit reports such as SOC 2 from Google's published compliance resources. B, C and D are unrelated. |
| E8 #22 (e8q4) | Which Google Cloud differentiator lets companies run workloads across other clouds and on- | Same fact as E1 #24 (e1q4): openness and multicloud support reduce lock-in. A, B and C (proprietary format, hardware, banning open source) are not credible. |
| E8 #23 (e8q22) | Which describes the business risk of deploying AI without responsible AI practices? | No scenario: asks the business risk of skipping responsible AI. Same fact as E2 #15 (e2q22): responsible AI avoids harm and builds trust. B, C and D are not risks. |
| E8 #28 (e8q50) | A team wants to know within a minute if its public website stops responding. What should i | B, C and D (billing export, storage rule, pricing) cannot detect an outage, so the key falls out without product knowledge. |
| E8 #31 (e8q29) | Why should a migration start with discovery and assessment? | No scenario: asks why a migration starts with discovery and assessment. Same fact as E5 #44 (e5q28): assessment inventories workloads and dependencies. A, B and D are not credible. |
| E8 #32 (e8q34) | What business benefit do containers bring to software delivery? | No scenario: asks the business benefit of containers. Same fact as E4 #30 (e4q33): containers package the app so it runs the same everywhere. A, C and D contradict containers. |
| E8 #33 (e8q27) | A retailer wants agents that search its product catalog by meaning, not just keywords. Whi | B, C and D (Spot VMs, bucket lock, CDN) are unrelated to semantic catalog search, so the key falls out without product knowledge. |
| E8 #35 (e8q3) | A company's existing systems cannot share data, so each new idea needs months of integrati | B, C and D (elastic pricing, global reach, too much agility) are benefits, not hurdles, so a reader without product knowledge picks A. |
| E8 #37 (e8q16) | A company wants to modernize databases as it moves to the cloud. Which two are valid paths | No scenario: asks which paths modernize databases. Same decisions as E1 #29 (e1q14) and E1 #10 (e1q13): Cloud SQL for a lift and Spanner for global scale. B, C and D (Archive, Pub/Sub, Looker) are not databases. |
| E8 #39 (e8q43) | Which benefit does a unified SecOps platform bring to a security team? | No scenario: asks the benefit of a unified SecOps platform. Same fact as E5 #45 (e5q43): faster detection and response. A, B and D are unrelated. |
| E8 #41 (e8q25) | Which Google offering combines GPUs, TPUs, open frameworks and flexible consumption for AI | Same fact as E2 #40 (e2q27): AI Hypercomputer combines accelerators, open frameworks and flexible consumption. A, C and D (APIs, database, BI) are unrelated. |
| E8 #43 (e8q39) | Which describes decryption? | No scenario: asks what decryption is. A, B and D (firewall, replication, deletion) are unrelated. Acceptable recall: decryption is a named outline term. |
| E8 #47 (e8q23) | A startup wants to add image understanding, summarization and chat to its app using one fa | Same decision as E4 #49 (e4q24): Gemini as one multimodal model family for many tasks. A, B and C (storage, database, security) are unrelated. |
| E8 #48 (e8q42) | A company wants to allow only web traffic to its VMs and block every other port. What shou | A, B and C (messaging, profiler, database) cannot filter traffic by port, so the key falls out without product knowledge. |
| E8 #50 (e8q8) | Why does Google Cloud organize data centers into regions and zones? | No scenario: asks why Google organizes locations into regions and zones. Same fact as statements 1 and 2 of E3 #25 (e3q8): regions hold isolated zones. B, C and D are not credible. |

## Other notes (2)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).

| Question | Stem | Note |
| --- | --- | --- |
| E3 #23 (e3q41) | A company connects its data center to Google Cloud and needs a private, high-bandwidth lin | tagging: tests private connectivity (Cloud Interconnect versus Cloud VPN), filed as domain 5 secgoog; it fits hybrid and multicloud connectivity in domain 4 or networking in domain 1. |
| E4 #6 (e4q41) | A company needs an encrypted connection between its office network and Google Cloud over t | tagging: tests Cloud VPN versus Cloud Interconnect, filed as domain 5 secgoog; it is hybrid connectivity (domain 4 or networking in domain 1), like E3 #23 (e3q41). |

## Near-duplicate check (96 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E1Q10 (e1q13) ~ E5Q27 (e5q13) | 0.11 | 1.00 |
| E1Q18 (e1q20) ~ E4Q46 (e4q20) | 0.09 | 1.00 |
| E1Q41 (e1q15) ~ E3Q22 (e3q14) | 0.05 | 1.00 |
| E2Q1 (e2q38) ~ E7Q27 (e7q38) | 0.06 | 1.00 |
| E2Q32 (e2q28) ~ E5Q35 (e5q30) | 0.00 | 1.00 |
| E3Q7 (e3q29) ~ E5Q44 (e5q28) | 0.00 | 1.00 |
| E3Q49 (e3q21) ~ E5Q46 (e5q20) | 0.00 | 1.00 |
| E4Q18 (e4q32) ~ E8Q5 (e8q31) | 0.00 | 1.00 |
| E1Q10 (e1q13) ~ E1Q43 (e1q16) | 0.00 | 0.80 |
| E1Q43 (e1q16) ~ E5Q27 (e5q13) | 0.00 | 0.80 |
| E2Q37 (e2q16) ~ E4Q24 (e4q15) | 0.00 | 0.80 |
| E1Q1 (e1q43) ~ E6Q12 (e6q41) | 0.00 | 0.60 |
| E1Q10 (e1q13) ~ E2Q29 (e2q14) | 0.00 | 0.60 |
| E1Q10 (e1q13) ~ E2Q44 (e2q13) | 0.03 | 0.60 |
| E1Q10 (e1q13) ~ E4Q34 (e4q13) | 0.04 | 0.60 |
| E1Q10 (e1q13) ~ E5Q41 (e5q15) | 0.03 | 0.60 |
| E1Q10 (e1q13) ~ E6Q23 (e6q14) | 0.05 | 0.60 |
| E1Q10 (e1q13) ~ E7Q17 (e7q13) | 0.03 | 0.60 |
| E1Q10 (e1q13) ~ E8Q40 (e8q14) | 0.00 | 0.60 |
| E1Q14 (e1q34) ~ E5Q40 (e5q34) | 0.00 | 0.60 |
| E1Q15 (e1q41) ~ E6Q33 (e6q15) | 0.00 | 0.60 |
| E1Q17 (e1q37) ~ E3Q4 (e3q37) | 0.00 | 0.60 |
| E1Q17 (e1q37) ~ E6Q45 (e6q37) | 0.06 | 0.60 |
| E1Q18 (e1q20) ~ E2Q22 (e2q21) | 0.09 | 0.60 |
| E1Q18 (e1q20) ~ E3Q49 (e3q21) | 0.00 | 0.60 |
| E1Q18 (e1q20) ~ E5Q46 (e5q20) | 0.06 | 0.60 |
| E1Q18 (e1q20) ~ E6Q7 (e6q20) | 0.00 | 0.60 |
| E1Q21 (e1q6) ~ E6Q16 (e6q6) | 0.00 | 0.60 |
| E1Q21 (e1q6) ~ E7Q5 (e7q6) | 0.05 | 0.60 |
| E1Q29 (e1q14) ~ E4Q34 (e4q13) | 0.10 | 0.60 |
| E1Q32 (e1q25) ~ E7Q20 (e7q23) | 0.00 | 0.60 |
| E1Q45 (e1q36) ~ E5Q1 (e5q36) | 0.00 | 0.60 |
| E1Q47 (e1q7) ~ E2Q21 (e2q8) | 0.00 | 0.60 |
| E2Q1 (e2q38) ~ E6Q29 (e6q38) | 0.00 | 0.60 |
| E2Q8 (e2q17) ~ E3Q32 (e3q17) | 0.00 | 0.60 |
| E2Q8 (e2q17) ~ E6Q25 (e6q13) | 0.00 | 0.60 |
| E2Q14 (e2q41) ~ E3Q23 (e3q41) | 0.02 | 0.60 |
| E2Q22 (e2q21) ~ E3Q49 (e3q21) | 0.15 | 0.60 |
| E2Q22 (e2q21) ~ E4Q46 (e4q20) | 0.10 | 0.60 |
| E2Q22 (e2q21) ~ E5Q46 (e5q20) | 0.06 | 0.60 |
| E2Q22 (e2q21) ~ E6Q7 (e6q20) | 0.00 | 0.60 |
| E2Q26 (e2q23) ~ E2Q31 (e2q24) | 0.12 | 0.60 |
| E2Q26 (e2q23) ~ E4Q16 (e4q23) | 0.00 | 0.60 |
| E2Q29 (e2q14) ~ E5Q27 (e5q13) | 0.00 | 0.60 |
| E2Q31 (e2q24) ~ E4Q16 (e4q23) | 0.00 | 0.60 |
| E2Q32 (e2q28) ~ E4Q12 (e4q28) | 0.00 | 0.60 |
| E2Q32 (e2q28) ~ E7Q28 (e7q28) | 0.00 | 0.60 |
| E2Q32 (e2q28) ~ E8Q42 (e8q28) | 0.00 | 0.60 |
| E2Q35 (e2q31) ~ E4Q18 (e4q32) | 0.00 | 0.60 |
| E2Q35 (e2q31) ~ E7Q22 (e7q31) | 0.03 | 0.60 |
| E2Q35 (e2q31) ~ E8Q5 (e8q31) | 0.00 | 0.60 |
| E2Q44 (e2q13) ~ E5Q27 (e5q13) | 0.00 | 0.60 |
| E2Q44 (e2q13) ~ E5Q41 (e5q15) | 0.03 | 0.60 |
| E2Q44 (e2q13) ~ E6Q23 (e6q14) | 0.00 | 0.60 |
| E2Q44 (e2q13) ~ E6Q25 (e6q13) | 0.03 | 0.60 |
| E2Q44 (e2q13) ~ E7Q17 (e7q13) | 0.03 | 0.60 |
| E2Q44 (e2q13) ~ E8Q40 (e8q14) | 0.00 | 0.60 |
| E3Q3 (e3q13) ~ E7Q17 (e7q13) | 0.00 | 0.60 |
| E3Q3 (e3q13) ~ E8Q34 (e8q13) | 0.00 | 0.60 |
| E3Q11 (e3q28) ~ E6Q13 (e6q28) | 0.06 | 0.60 |
| E3Q23 (e3q41) ~ E4Q6 (e4q41) | 0.02 | 0.60 |
| E3Q24 (e3q6) ~ E4Q35 (e4q6) | 0.00 | 0.60 |
| E3Q32 (e3q17) ~ E5Q31 (e5q18) | 0.00 | 0.60 |
| E3Q49 (e3q21) ~ E4Q46 (e4q20) | 0.00 | 0.60 |
| E4Q12 (e4q28) ~ E5Q35 (e5q30) | 0.06 | 0.60 |
| E4Q12 (e4q28) ~ E7Q28 (e7q28) | 0.05 | 0.60 |
| E4Q12 (e4q28) ~ E8Q42 (e8q28) | 0.00 | 0.60 |
| E4Q18 (e4q32) ~ E7Q22 (e7q31) | 0.00 | 0.60 |
| E4Q24 (e4q15) ~ E6Q23 (e6q14) | 0.00 | 0.60 |
| E4Q34 (e4q13) ~ E5Q27 (e5q13) | 0.00 | 0.60 |
| E4Q34 (e4q13) ~ E6Q23 (e6q14) | 0.00 | 0.60 |
| E4Q34 (e4q13) ~ E8Q40 (e8q14) | 0.00 | 0.60 |
| E4Q35 (e4q6) ~ E5Q36 (e5q6) | 0.06 | 0.60 |
| E4Q35 (e4q6) ~ E6Q16 (e6q6) | 0.00 | 0.60 |
| E4Q46 (e4q20) ~ E5Q46 (e5q20) | 0.06 | 0.60 |
| E4Q46 (e4q20) ~ E6Q7 (e6q20) | 0.00 | 0.60 |
| E5Q15 (e5q8) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E5Q27 (e5q13) ~ E5Q41 (e5q15) | 0.00 | 0.60 |
| E5Q27 (e5q13) ~ E6Q23 (e6q14) | 0.04 | 0.60 |
| E5Q27 (e5q13) ~ E7Q17 (e7q13) | 0.00 | 0.60 |
| E5Q27 (e5q13) ~ E8Q40 (e8q14) | 0.00 | 0.60 |
| E5Q35 (e5q30) ~ E7Q28 (e7q28) | 0.05 | 0.60 |
| E5Q35 (e5q30) ~ E8Q42 (e8q28) | 0.00 | 0.60 |
| E5Q36 (e5q6) ~ E6Q16 (e6q6) | 0.00 | 0.60 |
| E5Q41 (e5q15) ~ E6Q23 (e6q14) | 0.00 | 0.60 |
| E5Q41 (e5q15) ~ E6Q25 (e6q13) | 0.03 | 0.60 |
| E5Q41 (e5q15) ~ E7Q17 (e7q13) | 0.03 | 0.60 |
| E5Q49 (e5q17) ~ E6Q46 (e6q33) | 0.00 | 0.60 |
| E6Q13 (e6q28) ~ E7Q28 (e7q28) | 0.00 | 0.60 |
| E6Q16 (e6q6) ~ E7Q5 (e7q6) | 0.00 | 0.60 |
| E6Q23 (e6q14) ~ E7Q17 (e7q13) | 0.00 | 0.60 |
| E6Q25 (e6q13) ~ E8Q40 (e8q14) | 0.00 | 0.60 |
| E6Q29 (e6q38) ~ E7Q27 (e7q38) | 0.00 | 0.60 |
| E7Q22 (e7q31) ~ E8Q5 (e8q31) | 0.00 | 0.60 |
| E7Q28 (e7q28) ~ E8Q42 (e8q28) | 0.00 | 0.60 |
| E7Q48 (e7q41) ~ E8Q15 (e8q41) | 0.29 | 0.60 |
