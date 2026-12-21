# Question audit: MLA-C02 (mla-c02)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report mla-c02` after editing `mla-c02.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 9 | 38 | 3 | 0 | 1.88 | 2.16 | 3 | 4 |
| 2 | 50 | 12 | 38 | 0 | 0 | 1.76 | 2.06 | 7 | 7 |
| 3 | 50 | 13 | 37 | 0 | 0 | 1.74 | 2.10 | 1 | 11 |
| 4 | 50 | 18 | 32 | 0 | 0 | 1.64 | 2.12 | 3 | 13 |
| 5 | 50 | 20 | 29 | 1 | 0 | 1.62 | 2.00 | 6 | 19 |
| 6 | 50 | 19 | 31 | 0 | 0 | 1.62 | 2.00 | 5 | 16 |
| 7 | 50 | 25 | 25 | 0 | 0 | 1.50 | 2.02 | 6 | 22 |
| 8 | 50 | 29 | 21 | 0 | 0 | 1.42 | 1.92 | 8 | 21 |
| All | 400 | 145 | 251 | 4 | 0 | 1.65 | 2.05 | 39 | 113 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Data preparation for ML and AI | 112 | 1.79 | 2.68 | 4% |
| 2 ML model and foundation model development | 96 | 1.47 | 1.93 | 0% |
| 3 Deployment and orchestration of ML and AI workflows | 96 | 1.69 | 1.95 | 0% |
| 4 Operating, monitoring and securing ML and AI solutions | 96 | 1.61 | 1.95 | 0% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (37)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E3 #9 (e3q49) | Applications in private subnets must call Bedrock runtime without traffic leaving the AWS  | Same decision as E2 #11 (e2q34): an interface VPC endpoint (PrivateLink) for private access to a service API, here Bedrock runtime instead of SageMaker runtime. |
| E4 #1 (e4q34) | When you register a regular real-time endpoint variant with Application Auto Scaling, what | No scenario: asks the lowest allowed minimum capacity for a standard variant. Same fact as E1 #48 (e1q32): only inference components scale to zero, standard variants need at least 1. |
| E4 #12 (e4q28) | A team imported a fine-tuned Mistral model with Custom Model Import and now wants to score | Same fact as E1 #9 (e1q28), option B: Custom Model Import does not support batch inference (the Custom Model Import page lists batch inference as unsupported). |
| E5 #2 (e5q37) | A team fine-tunes a Bedrock model each month. Months later, auditors ask which dataset and | Same decision as E3 #34 (e3q38): record per-version lineage of data, code and approver for audits, here for a fine-tuned Bedrock model instead of a registered SageMaker model. |
| E5 #6 (e5q33) | Training jobs call Feature Store from private subnets and need the lowest network latency  | Same decision as E2 #11 (e2q34): an interface VPC endpoint (PrivateLink) for private access to a service API, here Feature Store Runtime. |
| E5 #8 (e5q47) | A security policy states that every training job must run with network isolation enabled.  | Same decision as E1 #12 (e1q47): an IAM policy that denies the SageMaker job API call unless a condition key shows the required setting, here sagemaker:NetworkIsolation instead of the VPC key. |
| E5 #12 (e5q44) | A company runs 12 real-time endpoints for small XGBoost models, each using under 10% of it | Same decision as E1 #16 (e1q29): host many small, under-used models of one framework on a multi-model endpoint to cut cost. |
| E5 #22 (e5q38) | Agent code and configuration change often. How should new agent versions reach production  | Same decision as E3 #4 (e3q37): gate AI changes with automated tests in CI/CD; here for agent versions. B, C and D (console edits, quarterly overwrites, laptop deploys) are not serious options. |
| E5 #33 (e5q21) | Fine-tuning an FM for 15 epochs on 800 examples gives perfect training loss but worse answ | Same decision as E1 #11 (e1q22): stop training earlier on validation loss when training loss keeps falling (overfitting), here for FM fine-tuning epochs. |
| E5 #42 (e5q46) | An agent sometimes takes 40 reasoning steps for simple requests, and model costs spike. Wh | Same fix as E3 #46 (e3q42): cap steps and tokens per session to contain a looping agent. |
| E6 #15 (e6q11) | Bad records must be caught before they are loaded into the training data lake, not after.  | Same decision as E1 #30 (e1q11): run Glue Data Quality rules inside the ETL job so bad records are caught before they are loaded. |
| E6 #17 (e6q46) | A company moved inference from ml.c5 in one Region to ml.inf2 in another Region. Does its  | Same fact as E1 #28 (e1q44): SageMaker AI Savings Plans apply across instance families, sizes and Regions. |
| E6 #20 (e6q7) | Support transcripts will be ingested into a knowledge base. Customer phone numbers must no | Same decision as E1 #26 (e1q9): remove PII from text with Comprehend before it is used for training or indexing. |
| E6 #21 (e6q35) | During a blue/green deployment, after all traffic moves to the new fleet, the old fleet is | Same fact as E2 #18 (e2q36): the blue/green baking period lets CloudWatch alarms detect problems and roll traffic back to the old fleet. |
| E6 #23 (e6q14) | A temperature feature has a few readings of 900 °C in a dataset of room sensors that never | Same decision as E3 #8 (e3q12): confirmed erroneous readings are fixed, removed or treated as missing, not kept. The key repeats the stem's "confirmed errors". |
| E6 #25 (e6q13) | A dataset for a fine-tuning job contains near-duplicate prompts, some empty completions an | Same decision as E4 #27 (e4q14): validate and clean fine-tuning records (duplicates, empty completions) before training. A, B and D are not data-cleaning steps. |
| E6 #49 (e6q17) | An HR assistant must answer from confidential policy documents and show which document eac | Same decision as E1 #43 (e1q16): RAG over a knowledge base, because policies change often and answers need citations. |
| E7 #2 (e7q45) | Which two actions lower the cost of a Bedrock chatbot that sends long, repeated system pro | Both keys repeat earlier questions: prompt caching for a repeated prefix (E1 #4, e1q45) and limiting output length with max_tokens (E4 #48, e4q46). |
| E7 #3 (e7q42) | A new team scores a nightly batch transform and wants drift and quality checks after each  | Same decision as E1 #2 (e1q40): the AWS-recommended replacement for Model Monitor is open-source Evidently checks with MLflow and CloudWatch, here for batch transform. |
| E7 #5 (e7q6) | A neural network trains slowly and unstably because input features range from 0.001 to 100 | Same decision as E1 #21 (e1q6): scale numeric features with very different ranges (standardize or normalize) so large-range features do not dominate. |
| E7 #7 (e7q29) | A team fine-tuned a Qwen2.5 model outside AWS and wants serverless access through the Bedr | Same decision as E1 #9 (e1q28): use Bedrock Custom Model Import to serve an open model trained outside AWS through the Bedrock runtime. |
| E7 #14 (e7q48) | A pipeline reads database credentials for feature extraction. The security team requires a | Same decision as E5 #39 (e5q48): keep credentials in AWS Secrets Manager. B, C and D (bucket file, image, code variables) are not serious options. |
| E7 #15 (e7q10) | A company prepares data to customize a Bedrock model. Which two pairings of method and dat | No scenario: matches each customization method to its data. Same facts as E2 #34 (e2q10): continued pre-training uses unlabeled text, fine-tuning uses labeled pairs. |
| E7 #19 (e7q27) | Each request runs a 2-minute document analysis on a 50 MB file. Requests come in bursts, a | Same decision as E1 #6 (e1q27): Asynchronous Inference for large payloads, long processing and bursts with notification. |
| E7 #35 (e7q44) | A team stores 200 million embeddings that are queried a few times a month for an archive s | Same decision as E1 #24 (e1q4): Amazon S3 Vectors as the cheapest store for a large, rarely queried embedding set. |
| E7 #37 (e7q8) | Recorded customer calls must be turned into text for model training, and card numbers spok | Same decision as E1 #26 (e1q9), option A: Amazon Transcribe with PII redaction for call recordings. A, B and C (Rekognition, Translate, Polly) cannot transcribe speech. |
| E7 #40 (e7q34) | A team must recreate identical endpoints, roles and alarms in three Regions for disaster r | Same decision as E3 #47 (e3q31): define infrastructure as code for repeatable deployment across environments. A, B and C are manual or invalid. |
| E7 #41 (e7q46) | A computer vision API on Amazon EC2-hosted GPUs has steady traffic. The team wants measure | Same decision as E1 #34 (e1q46): SageMaker Inference Recommender benchmarks instance types and reports cost per inference. |
| E7 #46 (e7q33) | Three FMs on one endpoint use inference components. One model gets most of the traffic. Ho | Same fact as E3 #11 (e3q28): with inference components each model's copies scale independently with their own policy. |
| E8 #7 (e8q1) | Customer orders live in an Amazon RDS for PostgreSQL database. A nightly job must extract  | Same decision as E4 #36 (e4q2): a serverless AWS Glue job that reads RDS and S3 sources and joins them on a schedule with the least infrastructure to manage. |
| E8 #17 (e8q46) | A company commits to steady SageMaker AI usage for training and inference. Which option of | Same fact as E1 #28 (e1q44): SageMaker AI Savings Plans cover SageMaker AI usage. The key echoes the stem and the other options are not SageMaker plans. |
| E8 #26 (e8q30) | Batch scoring of 10 million rows runs once a week on a SageMaker AI model. Results are not | Same decision as E4 #44 (e4q27): a batch transform job for offline scoring of a large dataset with no persistent endpoint. |
| E8 #27 (e8q38) | After each knowledge base refresh, a team wants to confirm that answers for 200 known ques | Same decision as E4 #28 (e4q38): run automated retrieval or RAG tests after each knowledge base refresh. A manual monthly spot check, a new embedding model and a larger vector store do not test answers. |
| E8 #29 (e8q10) | A data scientist joins two large S3 datasets of 3 TB each to build features, and a single  | Same decision as E4 #36 (e4q2): use distributed Spark (Glue or EMR) for large joins instead of a single machine. |
| E8 #37 (e8q16) | An accounts payable team receives thousands of supplier invoices as PDFs and images and ne | Same decision as E1 #41 (e1q15): Amazon Textract for extracting fields and tables from scanned documents. Lex, Polly and Translate do not read documents. |
| E8 #38 (e8q21) | A model sometimes ignores the required answer format. Without training, which prompt techn | Same decision as E4 #17 (e4q18): prompt engineering with examples is the first customization to try. The key repeats the stem's "format" cue. |
| E8 #48 (e8q42) | A team monitors a Bedrock application. For each statement, select Yes if it is true. | No scenario: statements about Bedrock metrics. Statements 1 and 3 repeat E1 #39 (e1q42, throttles are not invocations) and E3 #23 (e3q41, invocation logging is off by default). |

## Off-outline questions (1)

Not tied to a skill in the official outline.

| Question | Stem | Note |
| --- | --- | --- |
| E6 #19 (e6q50) | A team designs account boundaries for ML workloads. For each statement, select Yes if it i | No scenario: general statements about a multi-account strategy. No skill line covers account boundaries; the exam guide lists designing full solutions and setting best practices as out of scope. |

## Trivial questions (21)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #6 (e3q47) | An IAM policy allows sagemaker:* on all resources, and an SCP denies sagemaker:DeleteModel | Foundational IAM rule (an explicit deny overrides any allow). A candidate below associate level would answer it without ML or AWS ML knowledge. |
| E3 #14 (e3q44) | A manager wants an email when the forecasted monthly SageMaker AI spend will exceed $20,00 | Foundational fact (AWS Budgets alerts on forecast spend). The other options are not cost tools, so a candidate one level below would answer it. |
| E3 #35 (e3q46) | A data science team leaves several real-time endpoints running after experiments, with no  | Common sense: an idle endpoint with no traffic should be deleted. The distractors do not reduce instance cost. |
| E3 #37 (e3q15) | A call center wants searchable text from thousands of recorded phone calls each day. Which | Speech to text is a foundational service fact; B, C and D (translation, speech output, chatbots) are not serious options. |
| E4 #5 (e4q4) | A team builds a voice assistant dataset with audio files, transcripts and speaker metadata | Foundational placement (large audio files in S3, small metadata in a queryable table). A, C and D are poor practices a candidate one level below would reject. |
| E4 #25 (e4q48) | Before building a training set, a company must find which S3 buckets contain personal data | Foundational service match (Macie discovers sensitive data in S3). Inspector, Shield and GuardDuty are not serious options. |
| E4 #27 (e4q14) | Before a fine-tuning job, a team finds that some JSONL lines are missing the completion fi | Common sense: validate and clean prompt-response pairs before fine-tuning. B, C and D are not serious options. |
| E4 #42 (e4q21) | A dataset has 100,000 examples, the batch size is 500 and training runs for 10 epochs. How | Pure arithmetic (100,000 / 500 x 10) that needs no platform knowledge. |
| E5 #5 (e5q2) | A company already runs Apache Kafka producers and wants a managed Kafka service on AWS to  | Amazon MSK as managed Apache Kafka is a foundational match; the stem names Kafka and the other options are a GraphQL API, a message broker and a queue. |
| E5 #30 (e5q29) | Each agent session on AgentCore Runtime handles one user's data. Why does session isolatio | No scenario: asks why session isolation matters. Common sense answers it (no data leaks between users); the other options are absurd. |
| E5 #31 (e5q18) | A team must choose between a large FM and a smaller FM for a classification task. Both mee | When two models meet the accuracy target, the cheaper and faster one wins. Common sense without platform knowledge. |
| E5 #39 (e5q48) | A knowledge base uses a third-party vector database that needs an API key. Where should th | Foundational practice: keep credentials in Secrets Manager. B, C and D (laptop variable, plain file, description field) are not serious options. |
| E5 #41 (e5q15) | A company must publish product descriptions in nine languages and wants a managed service  | Translation service for translating product text is a foundational match; Textract, Comprehend and Transcribe do not translate. |
| E6 #3 (e6q47) | Data scientists and the production deployment pipeline currently share one broad IAM role. | Foundational least-privilege practice; the key repeats the stem's own term, and A, B and D (admin access, static keys, a role listing every action) are not serious options. |
| E6 #8 (e6q23) | Two candidate FMs are evaluated, but each team used its own prompt set and the scores cann | Common sense: scores from different prompt sets cannot be compared, so evaluate both on the same set. |
| E6 #46 (e6q33) | A Step Functions workflow provisions resources and starts training. A step sometimes fails | Foundational Step Functions practice: a transient error is handled with Retry and backoff. The other options are not serious. |
| E7 #14 (e7q48) | A pipeline reads database credentials for feature extraction. The security team requires a | Same decision as E5 #39 (e5q48): keep credentials in AWS Secrets Manager. B, C and D (bucket file, image, code variables) are not serious options. |
| E7 #24 (e7q21) | A Spot training job reports TrainingTimeInSeconds of 1,000 and BillableTimeInSeconds of 30 | Pure arithmetic from the two values given: (1 - 300/1,000) x 100. |
| E7 #32 (e7q18) | A live voice assistant needs replies to start in under 500 ms. Two FMs give similar qualit | Common sense: when quality is comparable, the latency requirement decides. Same reasoning as E5 #31 (e5q18), where equal accuracy makes the smaller, cheaper and faster model the choice. |
| E7 #49 (e7q39) | An endpoint's Invocation5XXErrors metric rises after a new container version. What do thes | Common knowledge that 5XX errors are server-side and 4XX are client errors. |
| E8 #12 (e8q17) | A team wants to use several FMs from different providers through one API without managing  | Foundational fact (Bedrock offers many FMs through one serverless API). HyperPod, EC2 P5 and AWS Batch are self-managed, which the stem rules out. |

## Low-context stems (39)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #20 (e1q49) | A team enables network isolation on a SageMaker AI training job. For each statement, selec | No scenario: statements about what network isolation does to a training container. |
| E1 #32 (e1q25) | A shadow test runs a new model version next to the production variant on a SageMaker AI en | No scenario: asks what happens to shadow-variant responses. |
| E1 #33 (e1q10) | You prepare data to fine-tune a text model in Amazon Bedrock with the non-conversational f | No scenario: asks which record shape the fine-tuning file uses; acceptable recall because preparing fine-tuning data is a named skill (1.2.9) and the format drives the data build. |
| E2 #1 (e2q38) | A SageMaker AI project template creates a deployment pipeline for an approved model. What  | No scenario: asks what the project template does between staging and production. |
| E2 #3 (e2q39) | You enable data capture on a busy real-time endpoint. What is the effect on inference late | No scenario: asks the effect of enabling data capture on latency. |
| E2 #15 (e2q22) | You enable managed Spot Training with MaxRuntimeInSeconds set to 36,000. What must MaxWait | No scenario: asks what MaxWaitTimeInSeconds must be relative to MaxRuntimeInSeconds. |
| E2 #21 (e2q8) | A team compares chunking options for a Bedrock knowledge base. Which two statements are co | No scenario: compares what chunking options do; acceptable recall because chunking strategy is a named skill (1.2.7) and the choice depends on these properties. |
| E2 #25 (e2q3) | You create a SageMaker Feature Store feature group for customer profiles. Which two featur | No scenario: asks which two fields every feature group record needs. |
| E2 #35 (e2q31) | You deploy a model with the low-level SageMaker AI API. In what order do you call the oper | No scenario: asks the order of the low-level deployment API calls. |
| E2 #49 (e2q50) | An auditor asks how API activity on SageMaker AI is recorded. For each statement, select Y | No scenario: statements about what CloudTrail and Config record. |
| E3 #20 (e3q50) | A team configures Bedrock Guardrails for a customer support assistant. For each statement, | No scenario: statements about what Guardrails filters do. |
| E4 #1 (e4q34) | When you register a regular real-time endpoint variant with Application Auto Scaling, what | No scenario: asks the lowest allowed minimum capacity for a standard variant. Same fact as E1 #48 (e1q32): only inference components scale to zero, standard variants need at least 1. |
| E4 #31 (e4q39) | An existing Model Monitor customer reviews how the service works. For each statement, sele | No scenario: statements about what Model Monitor supports and how baselines are made. |
| E4 #38 (e4q43) | A company commits to a steady amount of SageMaker AI usage. What commitment terms do SageM | No scenario: asks which commitment terms SageMaker AI Savings Plans offer. |
| E5 #10 (e5q24) | A regression model reports an R2 of -0.3 on test data. What does this mean? | No scenario: asks what a negative R2 means; acceptable recall because reading a metric correctly drives model evaluation. |
| E5 #30 (e5q29) | Each agent session on AgentCore Runtime handles one user's data. Why does session isolatio | No scenario: asks why session isolation matters. Common sense answers it (no data leaks between users); the other options are absurd. |
| E5 #35 (e5q30) | Agents built by different teams must call shared tools and delegate tasks to each other. W | No scenario: asks which protocols AgentCore Runtime supports; acceptable recall because agent communication protocols are a named skill (3.1.6). |
| E5 #37 (e5q7) | With default chunking in a Bedrock knowledge base, how is text split? | No scenario: asks how default chunking splits text. |
| E5 #43 (e5q31) | An endpoint hosts inference components. Which predefined metric tracks load per model copy | No scenario: asks which predefined metric tracks load per inference component copy; acceptable recall because choosing the scaling metric is a named skill (3.2.6). |
| E5 #50 (e5q50) | A team reviews encryption for SageMaker AI jobs. For each statement, select Yes if it is t | No scenario: statements about KMS keys and encryption of SageMaker AI jobs. |
| E6 #2 (e6q22) | A managed Spot training job waits for capacity until MaxWaitTimeInSeconds is reached. What | No scenario: asks what happens when MaxWaitTimeInSeconds is reached. |
| E6 #19 (e6q50) | A team designs account boundaries for ML workloads. For each statement, select Yes if it i | No scenario: general statements about a multi-account strategy. No skill line covers account boundaries; the exam guide lists designing full solutions and setting best practices as out of scope. |
| E6 #38 (e6q27) | A Bedrock request does not set any service tier. Which tier serves it? | No scenario: asks which tier serves a request with no tier set. |
| E6 #39 (e6q39) | A team builds drift monitoring with the open-source solutions AWS recommends for SageMaker | No scenario: asks which statistics the Evidently data drift preset computes. |
| E6 #44 (e6q36) | In SageMaker Model Registry, what groups all versions of the same model, such as every ret | No scenario: asks which Model Registry object groups the versions of one model; acceptable recall because the model package group is the basic registry concept. |
| E7 #6 (e7q19) | A tuning job uses the Hyperband strategy. How should TrainingJobEarlyStoppingType be set? | No scenario: asks what value TrainingJobEarlyStoppingType takes with Hyperband. |
| E7 #11 (e7q50) | A team secures a SageMaker AI endpoint used by internal apps. For each statement, select Y | No scenario: statements about interface endpoints and VpcConfig. |
| E7 #15 (e7q10) | A company prepares data to customize a Bedrock model. Which two pairings of method and dat | No scenario: matches each customization method to its data. Same facts as E2 #34 (e2q10): continued pre-training uses unlabeled text, fine-tuning uses labeled pairs. |
| E7 #16 (e7q12) | Glue Data Quality reports a data quality score of 80% for a ruleset. What does the score m | No scenario: asks what the Glue Data Quality score means; acceptable recall because reading the score drives data-quality checks. |
| E7 #21 (e7q24) | How is balanced accuracy calculated for a binary classifier? | No scenario: asks how balanced accuracy is calculated; acceptable recall because the definition explains when the metric suits imbalanced data. |
| E7 #28 (e7q28) | Which statement about multi-model endpoints is true? | No scenario: asks which statement about multi-model endpoints is true. |
| E8 #1 (e8q6) | A knowledge base will index training videos with Nova multimodal embeddings. How is video  | No scenario: asks how video is split into chunks with Nova multimodal embeddings. |
| E8 #20 (e8q45) | In Bedrock prompt caching, how are cache reads billed compared with standard input tokens? | No scenario: asks how prompt cache reads are billed. |
| E8 #23 (e8q22) | How does XGBoost build its ensemble? | No scenario: asks how XGBoost builds its ensemble; background knowledge listed under general ML understanding, not a decision. |
| E8 #24 (e8q5) | A GraphRAG knowledge base uses Neptune Analytics. When must the vector index dimension be  | No scenario: asks when the Neptune Analytics index dimension must be set. |
| E8 #41 (e8q25) | A team prepares a dataset for a Bedrock RAG evaluation job of its knowledge base. What mus | No scenario: asks what each record of a RAG evaluation dataset must include. |
| E8 #43 (e8q39) | A team plans Bedrock capacity from the EstimatedTPMQuotaUsage metric alone. What does AWS  | No scenario: asks what AWS cautions about EstimatedTPMQuotaUsage. |
| E8 #47 (e8q23) | A new classifier has an AUC of 0.50 on the test set. What does this mean? | No scenario: asks what an AUC of 0.50 means; acceptable recall because reading this value is a basic model-evaluation skill. |
| E8 #48 (e8q42) | A team monitors a Bedrock application. For each statement, select Yes if it is true. | No scenario: statements about Bedrock metrics. Statements 1 and 3 repeat E1 #39 (e1q42, throttles are not invocations) and E3 #23 (e3q41, invocation logging is off by default). |

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (23)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #49 (e1q18) | Two Bedrock models look similar on public benchmarks. Which approach gives the most reliab | Distractors A, B and C (newest, cheapest, largest context) fall to common sense; only D names a task-specific comparison. |
| E3 #4 (e3q37) | A team changes prompts and retrieval settings often and has shipped two regressions. What  | Distractors A, B and C (longer logs, Friday-only deploys, review of major upgrades only) do not test prompt quality; D repeats the stem's regressions problem with an obvious fix. |
| E3 #5 (e3q36) | A deployment should move traffic to the new fleet in four equal steps of 25%, checking ala | The stem defines the key ("four equal steps of 25%") and the key B is described by "equal steps"; A, C and D plainly do not fit. |
| E3 #25 (e3q8) | Business analysts with no coding skills must clean and reshape sales files every week with | The stem says the analysts have no coding skills; A, B and C are each described as needing code or Spark skills, so only D remains. |
| E3 #37 (e3q15) | A call center wants searchable text from thousands of recorded phone calls each day. Which | Speech to text is a foundational service fact; B, C and D (translation, speech output, chatbots) are not serious options. |
| E3 #38 (e3q26) | A marketing team must judge whether generated ad copy matches its brand voice before launc | The stem says automatic metrics do not capture brand voice, which removes A, B and C (AUC, latency, ROUGE) and leaves the human evaluation. |
| E3 #47 (e3q31) | A team wants endpoints, IAM roles, S3 buckets and the SageMaker pipeline defined as code i | CDK is the only infrastructure-as-code tool among the options; B, C and D (DataSync, Budgets, Config) are not deployment tools. |
| E4 #2 (e4q36) | Data scientists log models in MLflow on SageMaker AI. Production deployments read from Sag | A, B and C are manual or duplicating workarounds; "with little effort" points straight to the built-in automatic registration in D. |
| E4 #10 (e4q47) | A benefits chatbot must only state eligibility rules that follow from a written policy, an | The stem asks for responses "checked against formal logic rules" and only B names logic checks; A, C and D are unrelated filters. |
| E4 #17 (e4q18) | A team wants to improve an FM's answers for a new task. They have not yet tried changing t | The stem says the prompt has not been changed yet and asks what to try first before customization, so D repeats the stem's own cue. |
| E4 #20 (e4q19) | You want to tune two categorical hyperparameters with 3 and 4 values and test every combin | The stem asks to test every combination of categorical values, and D is the one strategy defined by exactly that. |
| E4 #35 (e4q6) | A data scientist built a visual data flow with dozens of transforms in Data Wrangler in Sa | A, C and D are manual or duplicate-effort options; the weekly production requirement points directly to exporting the flow. |
| E5 #22 (e5q38) | Agent code and configuration change often. How should new agent versions reach production  | Same decision as E3 #4 (e3q37): gate AI changes with automated tests in CI/CD; here for agent versions. B, C and D (console edits, quarterly overwrites, laptop deploys) are not serious options. |
| E5 #24 (e5q16) | A team wants a strong tabular model fast, with automatic stacking and ensembling of severa | The stem asks for automatic stacking and ensembling, and the key repeats exactly that; Object2Vec and IP Insights are unrelated. |
| E5 #45 (e5q43) | Hyperparameter tuning runs 200 training jobs a week, and the team can wait longer for resu | Three distractors are not serious options (grid search on continuous ranges, the largest GPU everywhere, early stopping turned off); D and E are the only cost measures. |
| E6 #6 (e6q16) | A web service wants to flag logins from IP addresses that are unusual for a given user acc | The key IP Insights repeats the distinctive word of the stem (IP addresses); A, B and C are unrelated algorithms. |
| E7 #31 (e7q25) | A team uses an LLM judge to score answers. Leaders worry the judge's scores may not match  | B and D (self-scoring, trusting an unverified automated method) fall without product knowledge; only validating against humans remains. |
| E7 #38 (e7q20) | A tuning job searches 25 hyperparameters and is slow and expensive. What does AWS advise? | A, C and D (more hyperparameters, no objective metric, grid search over 25) are not serious options; tuning fewer remains. |
| E8 #4 (e8q36) | A new model version is low risk, and the team wants the simplest blue/green update with on | The stem asks for "one traffic switch", which is the definition of all at once; B, C and D are described by batches, two steps and several steps. |
| E8 #10 (e8q37) | Before releasing a new prompt version, a team wants to see exactly what changed from the c | A, B and C (translate the prompt, fine-tune on it, merge accounts) are not Prompt Management features; only comparing versions fits the need. |
| E8 #28 (e8q50) | A Bedrock knowledge base reads from one S3 prefix and writes to one OpenSearch Serverless  | A, C and D (bedrock:*, AdministratorAccess, s3:* everywhere) are far too broad, so only the two scoped choices remain. |
| E8 #36 (e8q26) | A model tracked and registered in MLflow on SageMaker AI must now be deployed to a SageMak | A, B and D (MLflow server on the endpoint, UI as a container, copying the database) are not deployment methods. |
| E8 #49 (e8q48) | Security wants Amazon Inspector findings for ML container images to appear alongside other | A, B and C (Translate, Personalize, Cost Explorer) are not security consoles; only Security Hub fits central findings. |

## Other notes (1)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).

| Question | Stem | Note |
| --- | --- | --- |
| E6 #18 (e6q25) | After training, a team checks whether the model approves loans at very different rates for | tagging: dump domain is 2, but the outline places identifying bias in data and bias metrics under domain 1 (skill 1.3.3). |

## Near-duplicate check (20 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E2Q38 (e2q45) ~ E3Q17 (e3q45) | 0.00 | 1.00 |
| E2Q38 (e2q45) ~ E4Q11 (e4q44) | 0.00 | 1.00 |
| E2Q38 (e2q45) ~ E6Q38 (e6q27) | 0.00 | 1.00 |
| E2Q43 (e2q19) ~ E4Q20 (e4q19) | 0.00 | 1.00 |
| E3Q17 (e3q45) ~ E4Q11 (e4q44) | 0.02 | 1.00 |
| E3Q17 (e3q45) ~ E6Q38 (e6q27) | 0.00 | 1.00 |
| E4Q11 (e4q44) ~ E6Q38 (e6q27) | 0.00 | 1.00 |
| E1Q3 (e1q5) ~ E7Q29 (e7q4) | 0.04 | 0.60 |
| E1Q6 (e1q27) ~ E7Q19 (e7q27) | 0.00 | 0.60 |
| E1Q19 (e1q17) ~ E2Q37 (e2q16) | 0.08 | 0.60 |
| E1Q23 (e1q23) ~ E3Q1 (e3q24) | 0.00 | 0.60 |
| E1Q23 (e1q23) ~ E4Q16 (e4q23) | 0.00 | 0.60 |
| E1Q41 (e1q15) ~ E2Q17 (e2q15) | 0.02 | 0.60 |
| E3Q1 (e3q24) ~ E4Q16 (e4q23) | 0.00 | 0.60 |
| E3Q5 (e3q36) ~ E8Q4 (e8q36) | 0.00 | 0.60 |
| E3Q36 (e3q35) ~ E6Q29 (e6q38) | 0.05 | 0.60 |
| E3Q37 (e3q15) ~ E8Q37 (e8q16) | 0.03 | 0.60 |
| E4Q44 (e4q27) ~ E5Q44 (e5q28) | 0.00 | 0.60 |
| E6Q1 (e6q29) ~ E8Q42 (e8q28) | 0.02 | 0.60 |
| E7Q20 (e7q23) ~ E8Q2 (e8q24) | 0.02 | 0.60 |
