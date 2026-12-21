# Question audit: AIF-C01 (aif-c01)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report aif-c01` after editing `aif-c01.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 24 | 26 | 0 | 0 | 1.52 | 1.80 | 12 | 17 |
| 2 | 50 | 33 | 17 | 0 | 0 | 1.34 | 1.64 | 21 | 28 |
| 3 | 50 | 33 | 17 | 0 | 0 | 1.34 | 1.60 | 22 | 31 |
| 4 | 50 | 35 | 15 | 0 | 0 | 1.30 | 1.66 | 18 | 32 |
| 5 | 50 | 41 | 9 | 0 | 0 | 1.18 | 1.54 | 23 | 38 |
| 6 | 50 | 39 | 11 | 0 | 0 | 1.22 | 1.50 | 25 | 43 |
| 7 | 50 | 43 | 7 | 0 | 0 | 1.14 | 1.46 | 28 | 46 |
| 8 | 50 | 43 | 7 | 0 | 0 | 1.14 | 1.36 | 32 | 48 |
| All | 400 | 291 | 109 | 0 | 0 | 1.27 | 1.57 | 181 | 283 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Fundamentals of AI and ML | 80 | 1.43 | 2.88 | 0% |
| 2 Fundamentals of generative AI | 96 | 1.18 | 2.88 | 0% |
| 3 Applications of foundation models | 112 | 1.21 | 2.88 | 0% |
| 4 Guidelines for responsible AI | 56 | 1.25 | 1.96 | 0% |
| 5 Security, compliance and governance for AI solutions | 56 | 1.38 | 2.00 | 0% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (123)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #40 (e2q27) | Which describes the business value of an AI agent compared with a plain chatbot? | No scenario. A, C and D use absolutes ("removes the need", "guarantees", "never calls any tools") and fall without product knowledge. Same fact as E1 #41 (e1q15): an agent finishes multi-step tasks by acting through tools. |
| E3 #21 (e3q3) | Which statement about generative AI and agentic AI is correct? | No scenario. B, C and D contradict well-known facts. Same fact as E1 #41 (e1q15): an agent plans and acts through tools on top of a model. |
| E3 #31 (e3q25) | Which statement about RAG compared with fine-tuning is correct? | No scenario. Same fact as E1 #13 (e1q24): RAG adds current data without retraining the model. |
| E3 #37 (e3q15) | Which component lets an agent take actions such as looking up an order or issuing a refund | A, B and D (temperature, stop sequence, embedding size) cannot take actions. Same fact as E1 #41 (e1q15) and E2 #40 (e2q27): an agent acts through tools. |
| E3 #41 (e3q7) | A marketing team has customer purchase data but no predefined segments and wants to discov | Same decision as E1 #24 (e1q4): unlabeled data with no segments, find natural groups, so clustering (unsupervised). |
| E3 #46 (e3q42) | Which feature in a loan application best supports AI decision transparency for customers? | B, C and D (hiding the model, written appeals, score with no explanation) are plainly non-transparent. Same decision as E1 #1 (e1q43): show the reasons behind a loan decision. |
| E3 #47 (e3q31) | A company has 2,000 examples of support questions paired with ideal answers in its brand v | Same decision as E1 #48 (e1q32): labeled prompt and answer pairs mean supervised fine-tuning. |
| E4 #2 (e4q36) | Which metric uses contextual embeddings to compare a generated text with a reference by me | No scenario. Same fact as E2 #18 (e2q36): BERTScore is the embedding-based semantic similarity metric. |
| E4 #6 (e4q41) | Which statement contrasts transparent models with black-box models correctly? | No scenario. Same fact as E1 #39 (e1q42): transparent models expose how inputs lead to outputs, black-box models do not. |
| E4 #10 (e4q47) | For each statement about securing AI systems on AWS, select Yes if it is true. | Statements with no situation. Statement 1 repeats E1 #4 (e1q45) (PrivateLink for Bedrock) and statement 2 repeats E1 #34 (e1q46) (Macie finds PII in S3). |
| E4 #11 (e4q44) | Which statement about security for Amazon Bedrock under the shared responsibility model is | No scenario. A, C and D (provider manages keys, customer patches hardware, AWS writes IAM policies) fall without product knowledge. Same fact as E1 #28 (e1q44): AWS secures the service, the customer secures its application. |
| E4 #18 (e4q32) | Which data preparation step is most important before fine-tuning a customer service model? | A, B and C (shortest examples only, one generic answer, random web text) are plainly poor data practice. Same decision as E2 #10 (e2q32): curate accurate, representative examples for fine-tuning. |
| E4 #19 (e4q16) | Why does MCP make it easier to add new tools to AI applications? | No scenario. B, C and D (data in weights, training per tool, no authentication) fall without product knowledge. Same fact as E1 #43 (e1q16): MCP replaces custom integrations with one standard. |
| E4 #23 (e4q22) | Which two factors affect the cost of running a custom fine-tuned model in Amazon Bedrock?  | No scenario. B, D and E (model name length, console colour, IAM users) fall without product knowledge. Same fact as E3 #12 (e3q33): customization is billed by training tokens plus monthly storage. |
| E4 #24 (e4q15) | Which memory type holds the current conversation and task state for an agent? | No scenario. Same fact as E1 #19 (e1q17), mirrored: short-term memory covers the session, long-term memory persists across sessions. |
| E4 #26 (e4q31) | A legal firm wants a model to learn legal terminology from millions of unlabeled court doc | Same decision as E1 #40 (e1q31): large unlabeled domain text means continued pre-training. |
| E4 #38 (e4q43) | Why might a team accept a slightly less accurate model for a medical triage tool? | B, C and D (context window, cost implies quality, creativity) are irrelevant to triage. Same fact as E2 #5 (e2q42): the more accurate model is often harder to explain. |
| E4 #43 (e4q11) | Two product descriptions have embeddings that are very close to each other. What does this | No scenario. B, C and D (length, font, date) are not what embeddings encode. Same fact as E1 #35 (e1q12): nearby embeddings mean similar meaning. |
| E4 #45 (e4q25) | Which customization approach usually costs the most? | No scenario. Same fact as E2 #29 (e2q14): pre-training a new foundation model is the most expensive step. |
| E4 #49 (e4q24) | A company wants a fully managed vector store with no servers to manage for its Bedrock kno | B, C and D (EBS, SQS, Direct Connect) are not vector stores. Same fact as E1 #32 (e1q25): OpenSearch is a vector store for RAG and Knowledge Bases. |
| E5 #3 (e5q35) | Which two measures show whether a customer service generative AI app meets business object | A, C and D (embedding size, chunking strategy, template size) are technical settings, not outcomes. Same decision as E1 #45 (e1q36): pick the outcome measure (task completion) over implementation details. |
| E5 #7 (e5q11) | Which statement about tokens and cost is true for most foundation models on Amazon Bedrock | No scenario. Same fact as E1 #29 (e1q14): on-demand Bedrock pricing counts input and output tokens, output typically costing more. |
| E5 #9 (e5q41) | Which statement about explainability tradeoffs is accurate? | No scenario. Same fact as E2 #5 (e2q42): simpler models are easier to explain, the accurate model is often harder to explain. |
| E5 #18 (e5q14) | For each statement about generative AI concepts, select Yes if it is true. | Statements with no situation. Statement 1 repeats E2 #44 (e2q13) (transformer), statement 2 repeats E2 #36 (e2q12) (chunking fits the context window) and statement 3 repeats E1 #35 (e1q12) (embeddings capture meaning). |
| E5 #23 (e5q9) | Why would a team choose a managed API service over self-hosting a model on its own instanc | No scenario. Same fact as E1 #11 (e1q22): managed services mean less infrastructure to run and faster delivery. |
| E5 #26 (e5q45) | Which statement about model providers on Amazon Bedrock is correct? | No scenario. Same fact as E1 #12 (e1q47) statement 1: model providers cannot access customer prompts and completions. |
| E5 #28 (e5q25) | A retailer wants a model to answer from its latest product catalogue, updated hourly. Why  | B, C and D (RAG changes weights, fine-tuning free, fine-tuning uses no text) fall without product knowledge. Same decision as E1 #13 (e1q24): RAG for changing data without retraining. |
| E5 #33 (e5q21) | Developers using the Amazon Q Developer IDE plugins are told to move before support ends.  | Same product fact as E2 #22 (e2q21): Kiro is the AWS agentic coding product. |
| E5 #35 (e5q30) | What is a key benefit of saving numbered versions of a prompt in Amazon Bedrock Prompt Man | No scenario. Same fact as E1 #27 (e1q30): Prompt Management versions let an app deploy a fixed, tested prompt. |
| E5 #36 (e5q6) | Which two scenarios are good fits for AI or ML? Each correct answer is a complete solution | No scenario. A, C and E (fixed discount, sorting, adding columns) are plainly rule-based. Same decision as E1 #21 (e1q6): a fixed exact rule does not need ML. |
| E5 #38 (e5q27) | Which describes a typical business use of an AI agent built on Amazon Bedrock? | Same fact as E1 #41 (e1q15) and E2 #40 (e2q27): an agent completes multi-step tasks by calling tools and updating systems. |
| E5 #39 (e5q48) | Which service keeps a history of configuration changes to resources used by an AI applicat | Same decision as E2 #20 (e2q48): AWS Config for resource configuration history and rule checks. |
| E5 #40 (e5q34) | Which approach puts people in the loop to judge whether model answers are helpful and appr | The stem says "people in the loop" and B is human evaluation; A, C and D are automated. Same decision as E2 #23 (e2q35): human evaluation for subjective quality. |
| E5 #41 (e5q15) | An agent decides to call a weather API, reads the result and then decides its next step. W | Same fact as E1 #41 (e1q15): an agent reasons, acts with tools, observes and repeats. |
| E5 #43 (e5q31) | Which statement about model distillation in Amazon Bedrock is correct? | No scenario. Same fact as E1 #25 (e1q33): distillation trains a smaller student on a larger teacher's outputs. |
| E5 #45 (e5q43) | Which design choice supports human-centred explainable AI in a hiring tool? | A, B and C hide reasoning or remove oversight. Same decision as E1 #1 (e1q43) and E3 #46 (e3q42): show the factors behind a decision. |
| E5 #46 (e5q20) | A team wants to use AWS-hosted generative AI but keep the option to switch models later wi | B, C and D contradict what Bedrock is. Same fact as E1 #18 (e1q20): Bedrock offers many models behind one API. |
| E5 #48 (e5q1) | Which statement about training and inference is correct? | No scenario. A, B and D (same step, reversed, always costs more) are plainly wrong. Same fact as E2 #4 (e2q4): training builds the model, inference applies it to new data. |
| E5 #50 (e5q50) | Which team practice is part of following AI governance protocols? | No scenario. A, C and D (secret policy, skipping reviews, approving everything) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): which practice belongs to an AI governance protocol. |
| E6 #2 (e6q22) | Which is a benefit of using Amazon Bedrock compared with training a model from scratch? | No scenario. B, C and D (full weights, no prompts, unlimited free inference) fall without product knowledge. Same fact as E1 #11 (e1q22): managed services give faster time to market without infrastructure. |
| E6 #3 (e6q47) | Which approach detects hallucinations by checking a response against the source documents  | Same decision as E3 #4 (e3q37): a contextual grounding check compares answers with the source documents. |
| E6 #5 (e6q34) | Which evaluation approach uses a model to grade another model's answers against criteria s | No scenario. Same fact as E1 #42 (e1q35): LLM-as-a-judge grades model answers with a model. |
| E6 #7 (e6q20) | Which AWS service gives a no-code, agentic workspace where business teams combine their do | Same decision as E3 #15 (e3q20): Amazon Quick is the no-code agentic workspace for business users. |
| E6 #8 (e6q23) | What is the effect of a stop sequence such as "###" in a request? | No scenario. Same fact as E2 #31 (e2q24): a stop sequence ends generation when the model writes it. |
| E6 #10 (e6q5) | A company wants to pull invoice numbers, dates and line-item tables from thousands of scan | Same decision as E2 #33 (e2q6): Textract extracts fields and tables from scanned documents. |
| E6 #11 (e6q49) | Which monitoring practice supports AI governance after deployment? | No scenario. A, B and D (deleting results, turning off logs, uncontrolled changes) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): regular review is a governance practice. |
| E6 #12 (e6q41) | Which tool helps auditors understand a model's purpose, training data and known limitation | A, B and C (stop sequence, vector index, batch job) are not documents. Same decision as E1 #15 (e1q41): a model card documents purpose and limits for auditors. |
| E6 #13 (e6q28) | Which prompting technique helps most on a multi-step maths word problem? | Same decision as E2 #32 (e2q28): chain-of-thought for step-by-step reasoning. |
| E6 #15 (e6q11) | Why do longer prompts generally increase latency for a foundation model? | No scenario. A, B and C fall without product knowledge. Same fact as E4 #34 (e4q13): more input tokens mean more cost and latency. |
| E6 #18 (e6q25) | Which customization option changes model behaviour with the lowest cost and effort? | No scenario. Same decision as E1 #22 (e1q26): in-context learning is the cheapest customization. |
| E6 #21 (e6q35) | A team evaluates an agentic workflow. Which measure best shows that it works end to end? | B, C and D (registered tools, context size, prompt versions) are configuration details. Same fact as E1 #45 (e1q36): task completion rate shows an agent meets its objective. |
| E6 #22 (e6q12) | Which describes a diffusion model's typical use? | No scenario. Same fact as E1 #10 (e1q13): diffusion models generate images. |
| E6 #23 (e6q14) | Which is a typical generative AI use case for a software team? | No scenario. A, B and C (credential rotation, backups, VPC routing) are not generation tasks, so common sense picks D. Same decision as E3 #22 (e3q14): which task fits generative AI. |
| E6 #33 (e6q15) | A team wants agents built with different frameworks to call the same company tools through | Same decision as E1 #43 (e1q16): MCP as the common standard instead of per-tool integrations. |
| E6 #35 (e6q24) | A company already runs Amazon Aurora PostgreSQL and wants to keep embeddings next to its r | A, B and D (Kinesis, Step Functions, Route 53) are not vector stores. Same fact as E3 #1 (e3q24): pgvector on RDS or Aurora PostgreSQL stores embeddings. |
| E6 #36 (e6q18) | Which advantage of generative AI is most relevant to a customer service chatbot that handl | A, B and C (zero cost, full interpretability, deterministic) contradict known limits. Same fact as E2 #43 (e2q19): generative AI adapts to many tasks. |
| E6 #37 (e6q3) | An overnight job sends 2 million product reviews to a model and stores the results for a m | Same decision as E1 #37 (e1q3): a large offline job with no real-time need calls for batch inference. |
| E6 #39 (e6q39) | Which practice detects whether a model's accuracy differs across age groups? | A, B and C (prompt caching, encryption, epochs) do not measure groups. Same decision as E1 #38 (e1q39): compare metrics per subgroup to find bias. |
| E6 #42 (e6q8) | Which MLOps activity checks whether a deployed model's input data still looks like the tra | Same decision as E3 #25 (e3q8): monitor for data drift and retrain. |
| E6 #45 (e6q37) | A support assistant must never reveal customers' card numbers, so any response containing  | Same decision as E2 #41 (e2q37): the Guardrails sensitive information filter handles PII, here set to block rather than mask. |
| E6 #46 (e6q33) | Which describes adapting a model for a specific domain such as finance? | No scenario. A, B and D (finance Region, console language, max tokens) cannot adapt a model. Same decision as E1 #40 (e1q31): adapt to a domain with further training on domain text. |
| E6 #47 (e6q48) | Which two AWS services help an organisation show compliance for its AI workloads? Each cor | No scenario. C, D and E (Polly, Lex, Translate) are not compliance services. Same facts as E1 #50 (e1q48) (Artifact) and E2 #20 (e2q48) (Config). |
| E6 #48 (e6q43) | Which describes a black-box model? | No scenario. A, C and D are absurd claims. Same fact as E1 #39 (e1q42): opaque models are hard to follow, transparent ones expose their logic. |
| E6 #49 (e6q17) | Which two capabilities does Amazon Bedrock AgentCore Memory provide? Each correct answer i | No scenario. B, C and D are other services' jobs. Same fact as E1 #19 (e1q17) and E4 #24 (e4q15): short-term versus long-term agent memory. |
| E6 #50 (e6q40) | For each statement about responsible AI, select Yes if it is true. | Statements with no situation. Statement 1 repeats E3 #34 (e3q38) (balanced data), statement 3 repeats E1 #38 (e1q39) (per-group results). |
| E7 #3 (e7q42) | Which feature lets users of an AI system flag a wrong answer so the team can improve it? | A, C and D (KMS policy, batch job, stop sequence) cannot collect feedback. Same fact as E1 #1 (e1q43): user feedback is part of human-centred explainable AI. |
| E7 #6 (e7q19) | Which two are disadvantages of generative AI that teams should plan for? Each correct answ | No scenario. Same knowledge as E2 #43 (e2q19), the complement: hallucination and nondeterminism are limits, adaptability and conversation are strengths. |
| E7 #9 (e7q16) | Which is a reason to use workflow orchestration instead of a fully autonomous agent? | No scenario. Same decision as E2 #8 (e2q17): fixed steps favour a workflow over an autonomous agent. |
| E7 #14 (e7q48) | Which service records who called which Bedrock API and when, for audit? | B, C and D (Lex, DataBrew, Polly) are unrelated to audit logs. Same decision as E1 #20 (e1q49): CloudTrail records who called which Bedrock API. |
| E7 #15 (e7q10) | A team compares training and validation loss curves and sees validation loss rising while  | Same fact as E4 #28 (e4q38): overfitting means strong training results with weak results on new data. This version reads it from loss curves. |
| E7 #16 (e7q12) | A team doubles the length of the answers its chatbot produces. What happens to on-demand c | Same fact as E1 #29 (e1q14): on-demand cost counts output tokens as well as input tokens. |
| E7 #18 (e7q37) | A bank's chatbot should block questions about cryptocurrency trading while allowing other  | Same decision as E1 #17 (e1q37): a denied topic blocks a subject such as investment advice. |
| E7 #20 (e7q23) | A team sets temperature to 0 and Top P to a low value. What output should it expect? | Same fact as E1 #23 (e1q23): low temperature gives consistent, deterministic output. |
| E7 #21 (e7q24) | Which statement about Amazon Bedrock Knowledge Bases and data sources is correct? | No scenario. A, B and D (fine-tune first, data in weights, prompt only) fall without product knowledge. Same fact as E2 #19 (e2q25): Knowledge Bases is the managed ingestion and retrieval workflow. |
| E7 #22 (e7q31) | What is the main difference between fine-tuning and continued pre-training? | No scenario. Same fact as E1 #40 (e1q31) and E1 #48 (e1q32): fine-tuning uses labeled pairs, continued pre-training uses unlabeled domain text. |
| E7 #23 (e7q15) | Which describes tool use by an AI agent? | No scenario. A, C and D fall without product knowledge. Same fact as E1 #41 (e1q15): an agent acts through tools it selects. |
| E7 #26 (e7q47) | Which AWS feature provides vulnerability management for the container images an AI agent r | A, B and C (Translate, Comprehend, Canvas) do not scan containers. Same fact as E3 #19 (e3q48): Amazon Inspector for vulnerability scanning. |
| E7 #29 (e7q4) | Which data type is a collection of photos of damaged cars used to train a claims model? | Photos are visibly unstructured image data, so common sense picks A. Same fact as E4 #15 (e4q3): images and audio are unstructured data. |
| E7 #30 (e7q14) | Which generative AI use case is most directly about search? | No scenario. Same decision as E3 #22 (e3q14): which task suits generative AI. |
| E7 #34 (e7q3) | A mobile game sends player events to a model only a few times an hour, and the team wants  | Same decision as E2 #46 (e2q2): sparse requests with no idle cost point to serverless inference. |
| E7 #36 (e7q32) | Which data issue most harms a fine-tuned model's fairness? | A, C and D (JSON Lines, consistent format, encrypted bucket) have no link to fairness. Same fact as E1 #44 (e1q38): an unbalanced or under-represented group skews results. |
| E7 #37 (e7q8) | Which is a sign that an ML system has technical debt that MLOps should address? | No scenario. B, C and D describe good practice, so the odd one out is obvious. Same decision as E1 #46 (e1q8): manual one-offs are bad MLOps, repeatable automation is good. |
| E7 #38 (e7q20) | A company wants a generative AI application with predictable per-token cost and no ML infr | A, B and C (AWS Batch, HyperPod, EMR) are not managed FM services. Same decision as E1 #18 (e1q20): Bedrock for managed FMs without servers. |
| E7 #39 (e7q36) | Which measure best shows whether a coding assistant improves productivity? | A, B and D are implementation details, not outcomes. Same decision as E4 #20 (e4q19): pick the outcome measure (time saved) for productivity. |
| E7 #40 (e7q34) | Which statement about ROUGE is correct? | No scenario. Same fact as E1 #14 (e1q34): ROUGE counts n-gram overlap, used for summaries. |
| E7 #43 (e7q43) | Where can a team record a model's ethical considerations and caveats for reviewers? | B, C and D are hosting, storage and inference settings. Same fact as E1 #15 (e1q41): Model Cards document a model's uses and limits for reviewers. |
| E7 #44 (e7q30) | Which two are benefits of Amazon Bedrock Prompt Management? Each correct answer is a compl | No scenario. A, C and E (KB encryption, fine-tuning, vulnerability scan) are not Prompt Management features. Same facts as E1 #27 (e1q30): Prompt Management compares variants and deploys fixed versions. |
| E7 #45 (e7q35) | Before launch, a team runs the same prompts through three candidate models and has an expe | Same decision as E2 #23 (e2q35) and E5 #40 (e5q34): experts scoring outputs is human evaluation. |
| E7 #46 (e7q33) | Which statement about RLHF data is correct? | No scenario. A, B and C fall without product knowledge. Same fact as E2 #12 (e2q33): RLHF uses human preference rankings. |
| E7 #49 (e7q39) | Which effect of bias in a model can damage a specific demographic group? | No scenario. B, C and D (slower inference, storage, longer responses) are not fairness effects. Same fact as E5 #16 (e5q3): bias means worse outcomes for some groups. |
| E7 #50 (e7q2) | For each statement about types of learning, select Yes if it is true. | Statements with no situation. Statement 1 repeats E1 #24 (e1q4) (clustering is unsupervised) and statement 3 repeats E2 #28 (e2q1) (reinforcement learning uses rewards). |
| E8 #1 (e8q6) | A contact centre wants a voice bot that answers callers, understands their intent and coll | Same decision as E4 #14 (e4q5): Amazon Lex builds conversational bots for voice and text. |
| E8 #2 (e8q24) | Which AWS service is a common choice for vector search and supports both serverless and ma | No scenario. A, B and C (CodePipeline, SES, Lightsail) are not vector stores. Same fact as E1 #32 (e1q25) and E4 #49 (e4q24): OpenSearch is a vector store for Knowledge Bases. |
| E8 #3 (e8q20) | Which service offers foundation models from Amazon and third-party providers as a fully ma | No scenario. A, C and D are not managed FM services. Same fact as E1 #18 (e1q20): Bedrock is the managed, serverless FM service. |
| E8 #5 (e8q31) | Which describes continued pre-training? | No scenario. Same fact as E1 #40 (e1q31): continued pre-training uses unlabeled domain data. |
| E8 #7 (e8q1) | Which describes deep learning? | No scenario. A, B and C are not machine learning. Same fact as E1 #31 (e1q2): deep learning is multi-layer neural networks within ML. |
| E8 #9 (e8q49) | Which governance practice keeps an AI policy effective over time? | No scenario. A, B and D (hidden, free interpretation, never revisited) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): regular review is a governance practice. |
| E8 #11 (e8q11) | What do the numbers in an embedding vector represent? | No scenario. B, C and D (order, cost, file size) fall without product knowledge. Same fact as E5 #32 (e5q12) and E1 #35 (e1q12): embedding vectors are numbers that represent meaning. |
| E8 #13 (e8q7) | Which reason favours a foundation model over a traditional ML model? | No scenario. Same decision as E6 #20 (e6q7): a broad language task favours a foundation model, narrow tabular, explainable or cheap tasks favour traditional ML. |
| E8 #14 (e8q2) | A model must score each new credit card swipe within milliseconds. What kind of inference  | Same decision as E4 #21 (e4q1): per-request scoring in milliseconds needs real-time inference. |
| E8 #16 (e8q44) | Which AWS service helps protect AI applications from software vulnerabilities in their com | A, B and D (Polly, Personalize, Nova) do not scan for vulnerabilities. Same fact as E3 #19 (e3q48) and E7 #26 (e7q47): Amazon Inspector. |
| E8 #17 (e8q46) | An agent should act on a user's behalf in Salesforce using OAuth, without the developer st | Same decision as E2 #13 (e2q47): AgentCore Identity handles delegated OAuth access for an agent. |
| E8 #18 (e8q33) | Which method lets a smaller model in Bedrock learn to imitate a larger model for one use c | No scenario. Same fact as E1 #25 (e1q33): distillation trains a smaller student on a larger teacher. |
| E8 #19 (e8q40) | Which responsible AI concern is most directly about reducing energy use? | No scenario. Same fact as E2 #1 (e2q38): sustainability and energy use in model choice. |
| E8 #20 (e8q45) | Which practice limits who can read a training dataset in Amazon S3? | No scenario. A, C and D (temperature, public link, stop sequence) are unrelated or plainly unsafe. Same decision as E3 #6 (e3q47): least-privilege access to training data. |
| E8 #25 (e8q32) | Which data practice supports responsible fine-tuning? | No scenario. B, C and D (test leakage, duplicates, unchecked data) are poor practice. Same decision as E5 #20 (e5q32): governed data with rights and privacy checks for fine-tuning. |
| E8 #26 (e8q30) | In Amazon Bedrock Prompt Management, what are prompt variables used for? | No scenario. A, C and D (IAM role, KMS key, Region) are not what variables do. Same fact as E4 #41 (e4q29): placeholders in a reusable prompt are filled at run time. |
| E8 #27 (e8q38) | Which two dataset characteristics support responsible AI? Each correct answer is a complet | No scenario. A, C and D (unchecked labels, duplicates, one narrow group) are poor data practice. Same decision as E3 #34 (e3q38): diverse, curated datasets support fairness. |
| E8 #29 (e8q10) | A team wants to try open-source foundation models quickly and deploy one to a SageMaker AI | Same decision as E2 #4 (e2q20): SageMaker JumpStart is the model hub for browsing and deploying open models. |
| E8 #30 (e8q15) | A team designs agents as planner, coder and tester that hand work to each other. Which ben | A, B and C (fewer tokens, no tools, identical output) contradict the pattern. Same fact as E3 #32 (e3q17): multi-agent designs let each agent specialise. |
| E8 #31 (e8q29) | For each statement about prompt risks, select Yes if it is true. | Statements with no situation. Statement 1 repeats E4 #48 (e4q46) (data poisoning), statement 2 repeats E2 #42 (e2q30) (jailbreaking), statement 3 repeats E3 #27 (e3q30) (indirect injection). |
| E8 #32 (e8q34) | Which statement about BLEU is correct? | No scenario. A, B and D (parameters, fairness, latency) are not translation metrics. Same fact as E2 #11 (e2q34): BLEU scores machine translation. |
| E8 #33 (e8q27) | Which describes the role of an AI agent in an application? | No scenario. A, C and D fall without product knowledge. Same fact as E1 #41 (e1q15): an agent reaches multi-step goals by reasoning and calling tools. |
| E8 #36 (e8q26) | Which statement about smaller foundation models is generally true? | No scenario. Same fact as E7 #32 (e7q18): smaller models are cheaper and faster but less capable. |
| E8 #40 (e8q14) | Which type of model can accept a chart image and produce a written explanation of it? | Same fact as E3 #8 (e3q12): a model that takes an image and produces text is multimodal. |
| E8 #41 (e8q25) | Which approach adapts a foundation model's knowledge of a company's products without chang | Same decision as E1 #13 (e1q24): RAG adds company knowledge without changing the model. |
| E8 #42 (e8q28) | Which is a good example of a specific prompt instruction? | No scenario. A, B and C are plainly vague. Same fact as E3 #7 (e3q29): state the task, length and format clearly. |
| E8 #44 (e8q47) | Which grounding technique reduces hallucinations in a RAG chatbot? | A, B and D (higher temperature, larger max tokens, no citations) do not ground answers. Same decision as E2 #38 (e2q45): answer only from retrieved, cited sources. |
| E8 #45 (e8q9) | Which two are business metrics for judging an ML project? Each correct answer is a complet | No scenario. Same decision as E3 #30 (e3q9): separate business metrics (ROI, customer feedback) from model metrics. |
| E8 #47 (e8q23) | A team wants slightly varied but still relevant replies from a customer chatbot. Which set | Same fact as E2 #26 (e2q23): temperature controls the variety of output; here a moderate value. |
| E8 #48 (e8q42) | Which source gives documented evidence of a foundation model's accuracy and robustness on  | No scenario. A, B and D (logo, display name, IP address) are no evidence of anything. Same decision as E3 #29 (e3q43): evaluation results document model behaviour. |
| E8 #49 (e8q48) | Which service gives on-demand access to AWS security and compliance reports for an audit? | Same decision as E1 #50 (e1q48): AWS Artifact for on-demand compliance reports. |
| E8 #50 (e8q8) | Which describes model monitoring in production? | No scenario. Same fact as E3 #25 (e3q8) and E6 #42 (e6q8): monitoring tracks quality and input data in production. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (21)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #46 (e1q8) | Which practice is a core part of MLOps? | No scenario. A, B and C (manual one-offs, unversioned data, no monitoring) are bad practice that common sense rejects without MLOps knowledge. |
| E3 #6 (e3q47) | Which practice is part of secure data engineering for AI training data? | No scenario. A, B and C (laptop copies, disabling logs, skipping quality checks) are bad practice that common sense rejects without product knowledge. |
| E3 #7 (e3q29) | Which is a recommended prompt engineering practice? | No scenario. A and D (vague task, longest possible prompt) fall without product knowledge, and B repeats the idea of a clear, specific prompt. |
| E3 #18 (e3q2) | Which field of AI focuses on understanding and generating human language? | No scenario. NLP is named by the stem's own words (human language); A, B and C are other fields that fall without product knowledge. |
| E3 #20 (e3q50) | Which practice belongs to a governance protocol for AI systems? | No scenario. A, C and D (no review, no training, deleting audit logs) are bad practice that common sense rejects. |
| E3 #22 (e3q14) | Which use case is a natural fit for generative AI? | No scenario. A, B and D (database storage, fixed tax tables, packet routing) are not generation tasks, so common sense picks C. |
| E4 #17 (e4q18) | Which factor matters most when choosing a model for a voice assistant that must reply almo | The stem asks for the factor of a voice assistant that must reply instantly; common sense gives latency, and A, C and D (logo, provider count, corpus size) are not serious criteria. |
| E4 #32 (e4q26) | A team needs embeddings for semantic search. What kind of model should it select? | The key repeats the stem's "embeddings"; A, B and C (speech synthesiser, image generator, video model) cannot produce embeddings. |
| E5 #21 (e5q26) | Which criterion matters most when a company needs one model to serve customers in Japanese | The stem lists three languages and the key is multilingual support; B, C and D (video frame rate, image resolution, embedding size) are not text-model criteria. |
| E5 #25 (e5q49) | Which practice supports data governance for AI training datasets? | No scenario. A, B and D (unencrypted public bucket, deleting metadata, uncontrolled copies) are bad practice that common sense rejects. |
| E5 #50 (e5q50) | Which team practice is part of following AI governance protocols? | No scenario. A, C and D (secret policy, skipping reviews, approving everything) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): which practice belongs to an AI governance protocol. |
| E6 #11 (e6q49) | Which monitoring practice supports AI governance after deployment? | No scenario. A, B and D (deleting results, turning off logs, uncontrolled changes) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): regular review is a governance practice. |
| E6 #23 (e6q14) | Which is a typical generative AI use case for a software team? | No scenario. A, B and C (credential rotation, backups, VPC routing) are not generation tasks, so common sense picks D. Same decision as E3 #22 (e3q14): which task fits generative AI. |
| E7 #29 (e7q4) | Which data type is a collection of photos of damaged cars used to train a claims model? | Photos are visibly unstructured image data, so common sense picks A. Same fact as E4 #15 (e4q3): images and audio are unstructured data. |
| E7 #37 (e7q8) | Which is a sign that an ML system has technical debt that MLOps should address? | No scenario. B, C and D describe good practice, so the odd one out is obvious. Same decision as E1 #46 (e1q8): manual one-offs are bad MLOps, repeatable automation is good. |
| E8 #9 (e8q49) | Which governance practice keeps an AI policy effective over time? | No scenario. A, B and D (hidden, free interpretation, never revisited) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): regular review is a governance practice. |
| E8 #10 (e8q37) | Which Guardrails filter strength setting would block more borderline harmful content? | No scenario. A and B ("random strength", "no strength") are not options and a higher strength blocking more follows from the words. Filter strength is a setting detail. |
| E8 #20 (e8q45) | Which practice limits who can read a training dataset in Amazon S3? | No scenario. A, C and D (temperature, public link, stop sequence) are unrelated or plainly unsafe. Same decision as E3 #6 (e3q47): least-privilege access to training data. |
| E8 #39 (e8q43) | Which practice supports AI decision transparency for end users? | No scenario. A, B and D (hiding the model, removing explanations, blocking questions) are plainly non-transparent. |
| E8 #42 (e8q28) | Which is a good example of a specific prompt instruction? | No scenario. A, B and C are plainly vague. Same fact as E3 #7 (e3q29): state the task, length and format clearly. |
| E8 #48 (e8q42) | Which source gives documented evidence of a foundation model's accuracy and robustness on  | No scenario. A, B and D (logo, display name, IP address) are no evidence of anything. Same decision as E3 #29 (e3q43): evaluation results document model behaviour. |

## Low-context stems (181)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #2 (e1q40) | Which responsible AI dimension is about a system producing truthful and accurate outputs? | No scenario: asks which dimension means truthful output; acceptable recall (4.1 lists veracity). |
| E1 #10 (e1q13) | Which type of model generates images by starting from random noise and removing it step by | No scenario: names the diffusion denoising process; acceptable recall (2.1 lists diffusion models). |
| E1 #11 (e1q22) | Which two are advantages of using managed AWS generative AI services instead of hosting mo | No scenario: advantages of managed services. B, C and D (guaranteed no hallucination, free unlimited tokens, full weights) fall without product knowledge. |
| E1 #12 (e1q47) | For each statement about Amazon Bedrock data protection, select Yes if it is true. | Statements about Bedrock data protection with no situation; acceptable recall (5.1 security considerations). |
| E1 #14 (e1q34) | Which metric compares the overlap of words and n-grams between a generated summary and a r | No scenario: names the metric for n-gram overlap; acceptable recall (3.4 lists ROUGE). |
| E1 #30 (e1q11) | In the context of large language models, what is a token? | No scenario: defines a token; acceptable recall (2.1 asks candidates to define tokens). |
| E1 #31 (e1q2) | Which statement best describes the relationship between machine learning and deep learning | No scenario: relationship of ML to deep learning; acceptable recall (1.1 differences between AI, ML, deep learning). |
| E1 #35 (e1q12) | Why does a semantic search system convert documents into embeddings? | No scenario: why embeddings are used; acceptable recall (2.1 lists embeddings and vectors). |
| E1 #39 (e1q42) | Why is a small decision tree usually considered more transparent than a large neural netwo | No scenario: why a decision tree is more transparent; acceptable recall (4.2 transparent vs non-transparent models). |
| E1 #41 (e1q15) | What distinguishes an AI agent from a single call to a foundation model? | No scenario: what distinguishes an agent from a single FM call; acceptable recall (3.1 role of AI agents). |
| E1 #46 (e1q8) | Which practice is a core part of MLOps? | No scenario. A, B and C (manual one-offs, unversioned data, no monitoring) are bad practice that common sense rejects without MLOps knowledge. |
| E1 #48 (e1q32) | What kind of data does supervised fine-tuning of a foundation model require? | No scenario: what data supervised fine-tuning needs; acceptable recall (3.3 data preparation, labeling). |
| E2 #1 (e2q38) | Which practice is most aligned with environmentally responsible model selection? | No scenario. A, C and D (always train from scratch, always use the largest model, double the context) are plainly wasteful and fall without product knowledge. |
| E2 #2 (e2q26) | Which AWS graph database can serve as a vector store for GraphRAG with Bedrock Knowledge B | No scenario: which graph database is a Knowledge Bases GraphRAG store; acceptable recall (3.1 lists Amazon Neptune as a vector store). |
| E2 #5 (e2q42) | What is a common tradeoff when choosing between an interpretable model and a large neural  | No scenario: tradeoff between interpretable and large models; acceptable recall (4.2 tradeoffs between safety and transparency). |
| E2 #6 (e2q11) | What is a foundation model? | No scenario: defines a foundation model; acceptable recall (2.1 asks candidates to define FMs). |
| E2 #11 (e2q34) | Which metric is most associated with evaluating machine translation against reference tran | No scenario: names the metric for machine translation; acceptable recall (3.4 lists BLEU). |
| E2 #12 (e2q33) | How does reinforcement learning from human feedback (RLHF) improve a language model? | No scenario: how RLHF works; acceptable recall (3.3 lists RLHF). |
| E2 #14 (e2q41) | For each statement about Amazon SageMaker Model Cards, select Yes if it is true. | Statements on Model Card details (risk rating, PDF export, versions) with no situation; acceptable recall of a product detail. |
| E2 #16 (e2q4) | What happens during inference? | No scenario: what happens during inference; acceptable recall (1.1 training and inferencing). |
| E2 #18 (e2q36) | In a Bedrock automatic evaluation for text summarisation, which method scores accuracy? | No scenario: which method scores summarisation accuracy in Bedrock evaluation; acceptable recall (3.4 lists BERTScore). |
| E2 #19 (e2q25) | What does Amazon Bedrock Knowledge Bases provide? | No scenario: what Knowledge Bases provides; acceptable recall (3.1 names Bedrock Knowledge Bases). |
| E2 #21 (e2q8) | In the ML lifecycle, what normally comes right after the business goal is defined? | No scenario: step that follows the business goal; acceptable recall (1.3 AI/ML pipeline components). |
| E2 #24 (e2q43) | Which method attributes a model's prediction to each input feature? | No scenario. B, C and D (prompt caching, data masking, stop sequences) are not attribution methods and fall without product knowledge. SHAP is a side detail of the explainability line. |
| E2 #25 (e2q3) | Which data is an example of time-series data? | No scenario: which data is time-series; acceptable recall (1.1 lists data types). |
| E2 #27 (e2q40) | Which property describes a model that keeps working reliably when inputs contain typos or  | No scenario: names the robustness property; acceptable recall (4.1 lists robustness). |
| E2 #29 (e2q14) | Which stage of the foundation model lifecycle is by far the most expensive in compute and  | No scenario: most expensive FM lifecycle stage; acceptable recall (2.1 FM lifecycle). |
| E2 #35 (e2q31) | What is instruction tuning? | No scenario: defines instruction tuning; acceptable recall (3.3 lists instruction tuning). |
| E2 #36 (e2q12) | Why are long documents split into chunks before they are embedded for retrieval? | No scenario: why documents are chunked; acceptable recall (2.1 lists chunking). |
| E2 #37 (e2q16) | In the Model Context Protocol, what does an MCP server expose to AI applications? | No scenario: what an MCP server exposes; acceptable recall (2.1 lists MCP). |
| E2 #40 (e2q27) | Which describes the business value of an AI agent compared with a plain chatbot? | No scenario. A, C and D use absolutes ("removes the need", "guarantees", "never calls any tools") and fall without product knowledge. Same fact as E1 #41 (e1q15): an agent finishes multi-step tasks by acting through tools. |
| E2 #43 (e2q19) | Which two are advantages of generative AI for business applications? Each correct answer i | No scenario. A, B and C (full transparency, no human review, identical output) contradict the known limits and fall without product knowledge. |
| E2 #44 (e2q13) | Which architecture underlies most modern large language models? | No scenario. B, C and D are classical ML methods that a reader with general ML knowledge rules out as LLM architectures. |
| E3 #1 (e3q24) | Which relational database option can store embeddings with the pgvector extension for RAG? | No scenario: which service stores embeddings with pgvector; acceptable recall (3.1 lists RDS for PostgreSQL). B, C and D are not databases. |
| E3 #2 (e3q40) | Which Guardrails content filter category detects attempts to override the model's instruct | No scenario: which content filter category detects instruction overrides; acceptable recall of a Guardrails setting. |
| E3 #5 (e3q36) | For each statement about Amazon Bedrock Evaluations, select Yes if it is true. | Statements about Bedrock Evaluations with no situation; acceptable recall (3.4). |
| E3 #6 (e3q47) | Which practice is part of secure data engineering for AI training data? | No scenario. A, B and C (laptop copies, disabling logs, skipping quality checks) are bad practice that common sense rejects without product knowledge. |
| E3 #7 (e3q29) | Which is a recommended prompt engineering practice? | No scenario. A and D (vague task, longest possible prompt) fall without product knowledge, and B repeats the idea of a clear, specific prompt. |
| E3 #10 (e3q23) | Lowering Top P from 0.9 to 0.5 has which effect? | No scenario: effect of lowering Top P; acceptable recall (3.1 inference parameters). |
| E3 #11 (e3q28) | Which prompt is an example of zero-shot prompting? | No scenario: which prompt is zero-shot; acceptable recall (3.2 lists zero-shot). |
| E3 #12 (e3q33) | Which statement about the cost of customizing a foundation model in Amazon Bedrock is corr | No scenario. A, B and C (free customization, playground GPU hours, same as one call) fall without product knowledge. Billing detail of customization is a side detail of the cost-tradeoff line. |
| E3 #13 (e3q32) | What is transfer learning? | No scenario: defines transfer learning (3.3 lists it). A, C and D (shared prompt, Region copy, S3 move) are not learning concepts. |
| E3 #18 (e3q2) | Which field of AI focuses on understanding and generating human language? | No scenario. NLP is named by the stem's own words (human language); A, B and C are other fields that fall without product knowledge. |
| E3 #20 (e3q50) | Which practice belongs to a governance protocol for AI systems? | No scenario. A, C and D (no review, no training, deleting audit logs) are bad practice that common sense rejects. |
| E3 #21 (e3q3) | Which statement about generative AI and agentic AI is correct? | No scenario. B, C and D contradict well-known facts. Same fact as E1 #41 (e1q15): an agent plans and acts through tools on top of a model. |
| E3 #22 (e3q14) | Which use case is a natural fit for generative AI? | No scenario. A, B and D (database storage, fixed tax tables, packet routing) are not generation tasks, so common sense picks C. |
| E3 #23 (e3q41) | What makes an open source model with published weights and training data more transparent? | No scenario. A, C and D (no license, never biased, faster than any proprietary model) are absolutes that fall without product knowledge. |
| E3 #26 (e3q39) | Which two are legal or business risks of deploying generative AI? Each correct answer is a | No scenario. A, C and D are benefits (lower storage cost, faster responses, simpler code) and cannot be risks. |
| E3 #28 (e3q19) | Why is limited interpretability a disadvantage of generative AI in some industries? | No scenario. A, C and D (too slow, no text input, identical responses) have no link to interpretability and fall without product knowledge. |
| E3 #30 (e3q9) | Which is a business metric rather than a model performance metric? | No scenario; acceptable recall (1.3 business vs performance metrics). A, B and C are all model metrics, so D is the only option outside the category. |
| E3 #31 (e3q25) | Which statement about RAG compared with fine-tuning is correct? | No scenario. Same fact as E1 #13 (e1q24): RAG adds current data without retraining the model. |
| E3 #32 (e3q17) | Which two are benefits of a multi-agent design over a single large agent? Each correct ans | No scenario. A, C and E use "always" or "removes the need" and fall without product knowledge. |
| E3 #33 (e3q11) | What is the context window of a large language model? | No scenario: defines the context window; acceptable recall (3.1 input and output length). A, C and D (Regions, time window, console) fall without product knowledge. |
| E3 #39 (e3q34) | Which approach compares several foundation models on standard tasks with known answers? | No scenario; acceptable recall (3.4 lists benchmark datasets). A, C and D (prompt templates, denied topics, stop sequences) are not evaluation methods. |
| E3 #45 (e3q16) | In MCP, what is the role of the host application? | No scenario: role of the MCP host; acceptable recall (2.1 lists MCP). |
| E4 #2 (e4q36) | Which metric uses contextual embeddings to compare a generated text with a reference by me | No scenario. Same fact as E2 #18 (e2q36): BERTScore is the embedding-based semantic similarity metric. |
| E4 #5 (e4q4) | What is a neural network? | No scenario: defines a neural network; acceptable recall (1.1 lists neural networks). A, B and C fall without product knowledge. |
| E4 #6 (e4q41) | Which statement contrasts transparent models with black-box models correctly? | No scenario. Same fact as E1 #39 (e1q42): transparent models expose how inputs lead to outputs, black-box models do not. |
| E4 #8 (e4q42) | Which information would you expect in a SageMaker model card's intended uses section? | No scenario: contents of a model card section, a side detail. A, C and D (password, GPU Regions, endpoint price) fall without product knowledge. |
| E4 #10 (e4q47) | For each statement about securing AI systems on AWS, select Yes if it is true. | Statements with no situation. Statement 1 repeats E1 #4 (e1q45) (PrivateLink for Bedrock) and statement 2 repeats E1 #34 (e1q46) (Macie finds PII in S3). |
| E4 #11 (e4q44) | Which statement about security for Amazon Bedrock under the shared responsibility model is | No scenario. A, C and D (provider manages keys, customer patches hardware, AWS writes IAM policies) fall without product knowledge. Same fact as E1 #28 (e1q44): AWS secures the service, the customer secures its application. |
| E4 #15 (e4q3) | Which is an example of unstructured data? | No scenario: which data is unstructured; acceptable recall (1.1 lists structured and unstructured data). |
| E4 #16 (e4q23) | Setting Top K to 1 has which effect on generation? | No scenario; acceptable recall (3.1 inference parameters). B, C and D (one sentence, one request per second, first token of the prompt) fall without product knowledge. |
| E4 #19 (e4q16) | Why does MCP make it easier to add new tools to AI applications? | No scenario. B, C and D (data in weights, training per tool, no authentication) fall without product knowledge. Same fact as E1 #43 (e1q16): MCP replaces custom integrations with one standard. |
| E4 #22 (e4q17) | In a supervisor multi-agent pattern, what does the supervisor do? | No scenario: what the supervisor does in a multi-agent pattern; acceptable recall (2.1 multi-agent system patterns). |
| E4 #23 (e4q22) | Which two factors affect the cost of running a custom fine-tuned model in Amazon Bedrock?  | No scenario. B, D and E (model name length, console colour, IAM users) fall without product knowledge. Same fact as E3 #12 (e3q33): customization is billed by training tokens plus monthly storage. |
| E4 #24 (e4q15) | Which memory type holds the current conversation and task state for an agent? | No scenario. Same fact as E1 #19 (e1q17), mirrored: short-term memory covers the session, long-term memory persists across sessions. |
| E4 #27 (e4q14) | Which describes prompt engineering? | No scenario: defines prompt engineering; acceptable recall (2.1 and 3.2). |
| E4 #31 (e4q39) | Which practice helps detect label quality problems that cause biased outcomes? | No scenario. A, C and D (storage class, more epochs, bigger batch size) do not touch labels and fall without product knowledge. |
| E4 #39 (e4q12) | In the foundation model lifecycle, what follows deployment? | No scenario: stage after deployment; acceptable recall (2.1 FM lifecycle). |
| E4 #43 (e4q11) | Two product descriptions have embeddings that are very close to each other. What does this | No scenario. B, C and D (length, font, date) are not what embeddings encode. Same fact as E1 #35 (e1q12): nearby embeddings mean similar meaning. |
| E4 #45 (e4q25) | Which customization approach usually costs the most? | No scenario. Same fact as E2 #29 (e2q14): pre-training a new foundation model is the most expensive step. |
| E4 #46 (e4q20) | Which statement describes Amazon Bedrock AgentCore? | No scenario: what AgentCore is; acceptable recall (2.3 lists Bedrock AgentCore). |
| E5 #6 (e5q33) | Which is a key element of the pre-training stage of a foundation model? | No scenario: key element of pre-training; acceptable recall (3.3 lists pre-training). |
| E5 #7 (e5q11) | Which statement about tokens and cost is true for most foundation models on Amazon Bedrock | No scenario. Same fact as E1 #29 (e1q14): on-demand Bedrock pricing counts input and output tokens, output typically costing more. |
| E5 #9 (e5q41) | Which statement about explainability tradeoffs is accurate? | No scenario. Same fact as E2 #5 (e2q42): simpler models are easier to explain, the accurate model is often harder to explain. |
| E5 #10 (e5q24) | A team stores embeddings directly in Amazon S3 for a low-cost Bedrock knowledge base. Whic | No scenario: which vector store keeps embeddings in S3; acceptable recall (3.1 lists vector database services). |
| E5 #11 (e5q40) | Which statement about Amazon Bedrock Guardrails is correct? | No scenario: statement about what Guardrails does; acceptable recall (4.1 names Guardrails). |
| E5 #16 (e5q3) | What does it mean that a model is biased in the fairness sense? | No scenario: defines fairness bias; acceptable recall (1.1 lists bias and fairness). |
| E5 #18 (e5q14) | For each statement about generative AI concepts, select Yes if it is true. | Statements with no situation. Statement 1 repeats E2 #44 (e2q13) (transformer), statement 2 repeats E2 #36 (e2q12) (chunking fits the context window) and statement 3 repeats E1 #35 (e1q12) (embeddings capture meaning). |
| E5 #19 (e5q39) | What effect can a model with high bias (underfitting) have on users? | No scenario: effect of an underfit model; acceptable recall (4.1 lists underfitting). |
| E5 #20 (e5q32) | Why is governance important for data used to fine-tune a model? | No scenario. A, C and D (ignores content, always faster, replaces labeling) fall without product knowledge. |
| E5 #23 (e5q9) | Why would a team choose a managed API service over self-hosting a model on its own instanc | No scenario. Same fact as E1 #11 (e1q22): managed services mean less infrastructure to run and faster delivery. |
| E5 #25 (e5q49) | Which practice supports data governance for AI training datasets? | No scenario. A, B and D (unencrypted public bucket, deleting metadata, uncontrolled copies) are bad practice that common sense rejects. |
| E5 #26 (e5q45) | Which statement about model providers on Amazon Bedrock is correct? | No scenario. Same fact as E1 #12 (e1q47) statement 1: model providers cannot access customer prompts and completions. |
| E5 #27 (e5q13) | What is context engineering in foundation model applications? | No scenario: defines context engineering; acceptable recall (2.1 lists context engineering). |
| E5 #29 (e5q22) | Which statement about AWS infrastructure benefits for generative AI is correct? | No scenario; acceptable recall (2.3 benefits of AWS infrastructure). A, C and D (own data centres, staff checking outputs, data leaving the Region) fall without product knowledge. |
| E5 #32 (e5q12) | What is a vector in the context of generative AI applications? | No scenario: defines a vector; acceptable recall (2.1 lists vectors). B, C and D fall without product knowledge. |
| E5 #34 (e5q42) | Which record keeps an immutable history of a model's documentation for auditors? | No scenario. A, C and D (SQS messages, cache entries, Lambda variables) are not documentation records. |
| E5 #35 (e5q30) | What is a key benefit of saving numbered versions of a prompt in Amazon Bedrock Prompt Man | No scenario. Same fact as E1 #27 (e1q30): Prompt Management versions let an app deploy a fixed, tested prompt. |
| E5 #36 (e5q6) | Which two scenarios are good fits for AI or ML? Each correct answer is a complete solution | No scenario. A, C and E (fixed discount, sorting, adding columns) are plainly rule-based. Same decision as E1 #21 (e1q6): a fixed exact rule does not need ML. |
| E5 #37 (e5q7) | Which is Amazon's own family of foundation models, available through Amazon Bedrock? | tagging: tagged usecase (domain 1) but Amazon Nova is a generative AI service, so domain 2. A, C and D (Inspector, Kendra, Lex) are not foundation model families. |
| E5 #43 (e5q31) | Which statement about model distillation in Amazon Bedrock is correct? | No scenario. Same fact as E1 #25 (e1q33): distillation trains a smaller student on a larger teacher's outputs. |
| E5 #44 (e5q28) | Which prompt is single-shot (one-shot)? | No scenario: which prompt is one-shot; acceptable recall (3.2 lists single-shot). |
| E5 #48 (e5q1) | Which statement about training and inference is correct? | No scenario. A, B and D (same step, reversed, always costs more) are plainly wrong. Same fact as E2 #4 (e2q4): training builds the model, inference applies it to new data. |
| E5 #50 (e5q50) | Which team practice is part of following AI governance protocols? | No scenario. A, C and D (secret policy, skipping reviews, approving everything) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): which practice belongs to an AI governance protocol. |
| E6 #1 (e6q29) | What is the main benefit of experimenting with several prompt variants? | No scenario; acceptable recall (3.2 lists experimentation). A, C and D (bigger context window, training, lower price) are not effects of prompt variants. |
| E6 #2 (e6q22) | Which is a benefit of using Amazon Bedrock compared with training a model from scratch? | No scenario. B, C and D (full weights, no prompts, unlimited free inference) fall without product knowledge. Same fact as E1 #11 (e1q22): managed services give faster time to market without infrastructure. |
| E6 #5 (e6q34) | Which evaluation approach uses a model to grade another model's answers against criteria s | No scenario. Same fact as E1 #42 (e1q35): LLM-as-a-judge grades model answers with a model. |
| E6 #6 (e6q16) | Which risk grows when many agents negotiate with each other to solve a task? | No scenario. A, B and C (lower accuracy on every subtask, no tools, no FM) are absurd claims. |
| E6 #8 (e6q23) | What is the effect of a stop sequence such as "###" in a request? | No scenario. Same fact as E2 #31 (e2q24): a stop sequence ends generation when the model writes it. |
| E6 #11 (e6q49) | Which monitoring practice supports AI governance after deployment? | No scenario. A, B and D (deleting results, turning off logs, uncontrolled changes) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): regular review is a governance practice. |
| E6 #14 (e6q32) | Why does dataset size matter when fine-tuning? | No scenario. B, C and D (more data always cheaper, one example, size irrelevant) are absolutes that fall without product knowledge. |
| E6 #15 (e6q11) | Why do longer prompts generally increase latency for a foundation model? | No scenario. A, B and C fall without product knowledge. Same fact as E4 #34 (e4q13): more input tokens mean more cost and latency. |
| E6 #18 (e6q25) | Which customization option changes model behaviour with the lowest cost and effort? | No scenario. Same decision as E1 #22 (e1q26): in-context learning is the cheapest customization. |
| E6 #22 (e6q12) | Which describes a diffusion model's typical use? | No scenario. Same fact as E1 #10 (e1q13): diffusion models generate images. |
| E6 #23 (e6q14) | Which is a typical generative AI use case for a software team? | No scenario. A, B and C (credential rotation, backups, VPC routing) are not generation tasks, so common sense picks D. Same decision as E3 #22 (e3q14): which task fits generative AI. |
| E6 #24 (e6q1) | Which is the broadest term, containing the others? | No scenario: which term is broadest; acceptable recall (1.1 asks for the differences between AI, ML and deep learning). |
| E6 #25 (e6q13) | In the foundation model lifecycle, which step adapts a pre-trained model to a specific tas | No scenario: which lifecycle step specialises a model; acceptable recall (2.1 FM lifecycle). |
| E6 #26 (e6q9) | Which metric balances precision and recall in a single number? | No scenario: which metric combines precision and recall; acceptable recall (1.3 lists F1 score). |
| E6 #27 (e6q4) | What is a large language model (LLM)? | No scenario: defines an LLM; acceptable recall (1.1 lists LLM). |
| E6 #29 (e6q38) | Which responsible AI dimension means the system works well for users of different language | No scenario: names the dimension for diverse users; acceptable recall (4.1 lists inclusivity). A and D (throughput, elastic scaling) are not responsible AI dimensions. |
| E6 #31 (e6q42) | Why do licensing terms matter for model transparency? | No scenario: why licensing matters for transparency; acceptable recall (4.2 mentions licensing). |
| E6 #38 (e6q27) | Which statement about RAG business applications is correct? | No scenario; acceptable recall (3.1 asks for RAG business applications). A, B and D are absurd claims. |
| E6 #41 (e6q45) | Which describes prompt injection compared with SQL injection? | No scenario: compares prompt injection with SQL injection; acceptable recall (3.2 lists injection risks). A, B and D fall without product knowledge. |
| E6 #44 (e6q36) | Which Bedrock automatic evaluation metric checks whether responses contain harmful languag | No scenario. A, B and C (throughput, latency, recall) are not harm metrics. |
| E6 #46 (e6q33) | Which describes adapting a model for a specific domain such as finance? | No scenario. A, B and D (finance Region, console language, max tokens) cannot adapt a model. Same decision as E1 #40 (e1q31): adapt to a domain with further training on domain text. |
| E6 #47 (e6q48) | Which two AWS services help an organisation show compliance for its AI workloads? Each cor | No scenario. C, D and E (Polly, Lex, Translate) are not compliance services. Same facts as E1 #50 (e1q48) (Artifact) and E2 #20 (e2q48) (Config). |
| E6 #48 (e6q43) | Which describes a black-box model? | No scenario. A, C and D are absurd claims. Same fact as E1 #39 (e1q42): opaque models are hard to follow, transparent ones expose their logic. |
| E6 #49 (e6q17) | Which two capabilities does Amazon Bedrock AgentCore Memory provide? Each correct answer i | No scenario. B, C and D are other services' jobs. Same fact as E1 #19 (e1q17) and E4 #24 (e4q15): short-term versus long-term agent memory. |
| E6 #50 (e6q40) | For each statement about responsible AI, select Yes if it is true. | Statements with no situation. Statement 1 repeats E3 #34 (e3q38) (balanced data), statement 3 repeats E1 #38 (e1q39) (per-group results). |
| E7 #1 (e7q40) | Which practice reduces the legal risk of generating content that copies protected works? | No scenario. B, C and D (raise temperature, train on unpermitted data, remove citations) are plainly poor practice. |
| E7 #2 (e7q45) | Which threat is toxicity filtering designed to reduce? | No scenario: what toxicity filtering reduces. A, B and C (unpatched containers, slow responses, expired certificates) are unrelated. |
| E7 #4 (e7q26) | Which describes chunk overlap in fixed-size chunking? | No scenario: defines chunk overlap. A, B and D fall without product knowledge. |
| E7 #6 (e7q19) | Which two are disadvantages of generative AI that teams should plan for? Each correct answ | No scenario. Same knowledge as E2 #43 (e2q19), the complement: hallucination and nondeterminism are limits, adaptability and conversation are strengths. |
| E7 #8 (e7q11) | Which statement about embeddings and RAG is correct? | No scenario. A, B and C (embeddings replace the LLM, per-query retraining, image compression) fall without product knowledge. |
| E7 #9 (e7q16) | Which is a reason to use workflow orchestration instead of a fully autonomous agent? | No scenario. Same decision as E2 #8 (e2q17): fixed steps favour a workflow over an autonomous agent. |
| E7 #10 (e7q7) | When is a machine learning project most likely NOT worth building? | No scenario: when ML is not worth building; acceptable recall (1.2 cost-benefit analysis). |
| E7 #11 (e7q50) | Which practice is a data lifecycle control for AI training data? | No scenario. A, C and D (overwrite in place, skip classification, keep every copy) are bad practice that falls without product knowledge. |
| E7 #17 (e7q13) | Which describes the role of self-attention in a transformer? | No scenario: role of self-attention; acceptable recall (2.1 transformer-based LLMs). A, B and D fall without product knowledge. |
| E7 #19 (e7q27) | Which statement about the cost of RAG compared with fine-tuning is generally true? | No scenario: cost of RAG against fine-tuning (3.1 customization cost tradeoffs). A, B and C are absolutes that fall without product knowledge. |
| E7 #21 (e7q24) | Which statement about Amazon Bedrock Knowledge Bases and data sources is correct? | No scenario. A, B and D (fine-tune first, data in weights, prompt only) fall without product knowledge. Same fact as E2 #19 (e2q25): Knowledge Bases is the managed ingestion and retrieval workflow. |
| E7 #22 (e7q31) | What is the main difference between fine-tuning and continued pre-training? | No scenario. Same fact as E1 #40 (e1q31) and E1 #48 (e1q32): fine-tuning uses labeled pairs, continued pre-training uses unlabeled domain text. |
| E7 #23 (e7q15) | Which describes tool use by an AI agent? | No scenario. A, C and D fall without product knowledge. Same fact as E1 #41 (e1q15): an agent acts through tools it selects. |
| E7 #24 (e7q21) | Which Bedrock cost tradeoff is correct? | No scenario: which tier tradeoff is correct (2.3 cost tradeoffs). B, C and D (never throttled, batch instant, free first year) are absolutes. |
| E7 #25 (e7q9) | Which metric summarises a classifier's ability to rank positives above negatives across al | No scenario: names the metric that ranks across thresholds; acceptable recall (1.3 model metrics). AUC is a side detail of the listed metrics. |
| E7 #27 (e7q38) | Which describes safety as a responsible AI dimension? | No scenario: defines safety (4.1). A, B and D (cost, speed, version) are not responsible AI dimensions. |
| E7 #30 (e7q14) | Which generative AI use case is most directly about search? | No scenario. Same decision as E3 #22 (e3q14): which task suits generative AI. |
| E7 #33 (e7q5) | Which statement describes a valuable use of AI for decision making? | No scenario; acceptable recall (1.2 assist human decision making). A, B and D (guaranteed legal correctness, no data, replaces all review) are absolutes. |
| E7 #35 (e7q44) | Which statement about encryption for AI data on AWS is correct? | No scenario: TLS in transit and KMS at rest (5.1 encryption). A, B and C fall without product knowledge. |
| E7 #37 (e7q8) | Which is a sign that an ML system has technical debt that MLOps should address? | No scenario. B, C and D describe good practice, so the odd one out is obvious. Same decision as E1 #46 (e1q8): manual one-offs are bad MLOps, repeatable automation is good. |
| E7 #40 (e7q34) | Which statement about ROUGE is correct? | No scenario. Same fact as E1 #14 (e1q34): ROUGE counts n-gram overlap, used for summaries. |
| E7 #42 (e7q1) | What is the difference between an algorithm and a model in machine learning? | No scenario: algorithm versus model; acceptable recall (1.1 lists model and algorithm). |
| E7 #44 (e7q30) | Which two are benefits of Amazon Bedrock Prompt Management? Each correct answer is a compl | No scenario. A, C and E (KB encryption, fine-tuning, vulnerability scan) are not Prompt Management features. Same facts as E1 #27 (e1q30): Prompt Management compares variants and deploys fixed versions. |
| E7 #46 (e7q33) | Which statement about RLHF data is correct? | No scenario. A, B and C fall without product knowledge. Same fact as E2 #12 (e2q33): RLHF uses human preference rankings. |
| E7 #47 (e7q22) | Which statement about Kiro steering files is correct? | No scenario: purpose of Kiro steering files, a side detail of a listed product. A, C and D (guardrail topics, embeddings in S3, GPU type) fall without product knowledge. |
| E7 #48 (e7q41) | Which statement about model transparency and safety is correct? | No scenario: tradeoff between transparency and safety (4.2). A, B and D are absolutes. |
| E7 #49 (e7q39) | Which effect of bias in a model can damage a specific demographic group? | No scenario. B, C and D (slower inference, storage, longer responses) are not fairness effects. Same fact as E5 #16 (e5q3): bias means worse outcomes for some groups. |
| E7 #50 (e7q2) | For each statement about types of learning, select Yes if it is true. | Statements with no situation. Statement 1 repeats E1 #24 (e1q4) (clustering is unsupervised) and statement 3 repeats E2 #28 (e2q1) (reinforcement learning uses rewards). |
| E8 #2 (e8q24) | Which AWS service is a common choice for vector search and supports both serverless and ma | No scenario. A, B and C (CodePipeline, SES, Lightsail) are not vector stores. Same fact as E1 #32 (e1q25) and E4 #49 (e4q24): OpenSearch is a vector store for Knowledge Bases. |
| E8 #3 (e8q20) | Which service offers foundation models from Amazon and third-party providers as a fully ma | No scenario. A, C and D are not managed FM services. Same fact as E1 #18 (e1q20): Bedrock is the managed, serverless FM service. |
| E8 #5 (e8q31) | Which describes continued pre-training? | No scenario. Same fact as E1 #40 (e1q31): continued pre-training uses unlabeled domain data. |
| E8 #6 (e8q18) | Which statement about using generative AI to solve business problems is correct? | No scenario. A, B and D (always correct, cannot generate text, structured tables only) are absolutes that fall without product knowledge. |
| E8 #7 (e8q1) | Which describes deep learning? | No scenario. A, B and C are not machine learning. Same fact as E1 #31 (e1q2): deep learning is multi-layer neural networks within ML. |
| E8 #8 (e8q35) | Which statement about Bedrock automatic evaluations is correct? | No scenario: what automatic evaluations use (3.4). A, C and D (human workforce required, images only, change weights) fall without product knowledge. |
| E8 #9 (e8q49) | Which governance practice keeps an AI policy effective over time? | No scenario. A, B and D (hidden, free interpretation, never revisited) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): regular review is a governance practice. |
| E8 #10 (e8q37) | Which Guardrails filter strength setting would block more borderline harmful content? | No scenario. A and B ("random strength", "no strength") are not options and a higher strength blocking more follows from the words. Filter strength is a setting detail. |
| E8 #11 (e8q11) | What do the numbers in an embedding vector represent? | No scenario. B, C and D (order, cost, file size) fall without product knowledge. Same fact as E5 #32 (e5q12) and E1 #35 (e1q12): embedding vectors are numbers that represent meaning. |
| E8 #13 (e8q7) | Which reason favours a foundation model over a traditional ML model? | No scenario. Same decision as E6 #20 (e6q7): a broad language task favours a foundation model, narrow tabular, explainable or cheap tasks favour traditional ML. |
| E8 #15 (e8q41) | Which describes explainability for an ML model? | No scenario: defines explainability; acceptable recall (4.2). A, B and C (hardware, SDK, Region) are unrelated. |
| E8 #18 (e8q33) | Which method lets a smaller model in Bedrock learn to imitate a larger model for one use c | No scenario. Same fact as E1 #25 (e1q33): distillation trains a smaller student on a larger teacher. |
| E8 #19 (e8q40) | Which responsible AI concern is most directly about reducing energy use? | No scenario. Same fact as E2 #1 (e2q38): sustainability and energy use in model choice. |
| E8 #20 (e8q45) | Which practice limits who can read a training dataset in Amazon S3? | No scenario. A, C and D (temperature, public link, stop sequence) are unrelated or plainly unsafe. Same decision as E3 #6 (e3q47): least-privilege access to training data. |
| E8 #21 (e8q12) | Which step of the foundation model lifecycle compares candidate models before choosing one | No scenario: which lifecycle step compares candidate models; acceptable recall (2.1 FM lifecycle). |
| E8 #22 (e8q4) | Which statement about fit is correct? | No scenario: what fit means; acceptable recall (1.1 lists fit). |
| E8 #23 (e8q22) | Which statement about regional coverage of foundation models on AWS is correct? | No scenario; acceptable recall (2.3 lists regional coverage). A, B and D are absolutes that fall without product knowledge. |
| E8 #25 (e8q32) | Which data practice supports responsible fine-tuning? | No scenario. B, C and D (test leakage, duplicates, unchecked data) are poor practice. Same decision as E5 #20 (e5q32): governed data with rights and privacy checks for fine-tuning. |
| E8 #26 (e8q30) | In Amazon Bedrock Prompt Management, what are prompt variables used for? | No scenario. A, C and D (IAM role, KMS key, Region) are not what variables do. Same fact as E4 #41 (e4q29): placeholders in a reusable prompt are filled at run time. |
| E8 #27 (e8q38) | Which two dataset characteristics support responsible AI? Each correct answer is a complet | No scenario. A, C and D (unchecked labels, duplicates, one narrow group) are poor data practice. Same decision as E3 #34 (e3q38): diverse, curated datasets support fairness. |
| E8 #31 (e8q29) | For each statement about prompt risks, select Yes if it is true. | Statements with no situation. Statement 1 repeats E4 #48 (e4q46) (data poisoning), statement 2 repeats E2 #42 (e2q30) (jailbreaking), statement 3 repeats E3 #27 (e3q30) (indirect injection). |
| E8 #32 (e8q34) | Which statement about BLEU is correct? | No scenario. A, B and D (parameters, fairness, latency) are not translation metrics. Same fact as E2 #11 (e2q34): BLEU scores machine translation. |
| E8 #33 (e8q27) | Which describes the role of an AI agent in an application? | No scenario. A, C and D fall without product knowledge. Same fact as E1 #41 (e1q15): an agent reaches multi-step goals by reasoning and calling tools. |
| E8 #36 (e8q26) | Which statement about smaller foundation models is generally true? | No scenario. Same fact as E7 #32 (e7q18): smaller models are cheaper and faster but less capable. |
| E8 #37 (e8q16) | Which statement about MCP and security is correct? | No scenario: MCP and security; acceptable recall (2.1 lists MCP). A, B and D are absolutes. |
| E8 #38 (e8q21) | Which statement about Amazon Bedrock Agents is correct in December 2026? | No scenario: product status of Bedrock Agents, a side detail of the agent services. rationale: the explanation says AWS points new builds to Strands and AgentCore, but the cited availability page only lists Bedrock Agents as moving to maintenance and names no replacement. |
| E8 #39 (e8q43) | Which practice supports AI decision transparency for end users? | No scenario. A, B and D (hiding the model, removing explanations, blocking questions) are plainly non-transparent. |
| E8 #42 (e8q28) | Which is a good example of a specific prompt instruction? | No scenario. A, B and C are plainly vague. Same fact as E3 #7 (e3q29): state the task, length and format clearly. |
| E8 #43 (e8q39) | Which practice helps measure truthfulness of a generative model before launch? | No scenario. A, C and D (guardrails off, higher temperature, token count) do not measure truthfulness. |
| E8 #45 (e8q9) | Which two are business metrics for judging an ML project? Each correct answer is a complet | No scenario. Same decision as E3 #30 (e3q9): separate business metrics (ROI, customer feedback) from model metrics. |
| E8 #48 (e8q42) | Which source gives documented evidence of a foundation model's accuracy and robustness on  | No scenario. A, B and D (logo, display name, IP address) are no evidence of anything. Same decision as E3 #29 (e3q43): evaluation results document model behaviour. |
| E8 #50 (e8q8) | Which describes model monitoring in production? | No scenario. Same fact as E3 #25 (e3q8) and E6 #42 (e6q8): monitoring tracks quality and input data in production. |

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (168)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #6 (e1q27) | A company processes very long legal contracts with an FM. Which model selection criterion  | B is the only option about input; A, C and D (image languages, video, console colours) fall without product knowledge. |
| E1 #11 (e1q22) | Which two are advantages of using managed AWS generative AI services instead of hosting mo | No scenario: advantages of managed services. B, C and D (guaranteed no hallucination, free unlimited tokens, full weights) fall without product knowledge. |
| E1 #32 (e1q25) | Which AWS database service can store vector embeddings for a RAG application? | B, C and D (a queue, DNS, a workflow service) are not data stores and fall without product knowledge. |
| E1 #36 (e1q19) | An online store adds a generative shopping assistant. Which metric best shows its direct b | A, B and C are implementation details nobody would choose as a business-value metric; only D is an outcome. |
| E1 #38 (e1q39) | Which two actions help detect bias in a deployed classification model? Each correct answer | A, C and E (temperature, KMS encryption, another Region) have no link to bias and fall without product knowledge. |
| E1 #45 (e1q36) | An insurer launched a claims agent. Which metric best shows whether it meets the business  | A, C and D (embedding size, prompt tokens, provider count) are not business metrics; only B is an outcome. |
| E1 #46 (e1q8) | Which practice is a core part of MLOps? | No scenario. A, B and C (manual one-offs, unversioned data, no monitoring) are bad practice that common sense rejects without MLOps knowledge. |
| E2 #1 (e2q38) | Which practice is most aligned with environmentally responsible model selection? | No scenario. A, C and D (always train from scratch, always use the largest model, double the context) are plainly wasteful and fall without product knowledge. |
| E2 #3 (e2q39) | A generative image tool produces pictures that closely copy a famous artist's protected wo | The stem says the tool copies protected work, and B, C and D (data residency, throttling, model drift) are unrelated concepts. |
| E2 #9 (e2q46) | Which two controls help prevent sensitive data from leaking through a generative AI applic | C, D and E (admin access for the role, a public bucket, turning off encryption) are bad practice that falls without product knowledge. |
| E2 #10 (e2q32) | A team prepares data to fine-tune a support model. Which practice improves the result most | A, C and D (unrelated text, removing edge cases, duplicate copies) are plainly poor data practice; only B is a sensible practice. |
| E2 #20 (e2q48) | A company wants to check continuously that its SageMaker AI and Bedrock resources follow r | B and C (Polly, Lex) are from other product areas and fall without product knowledge. |
| E2 #22 (e2q21) | A developer team wants an agentic IDE that turns a feature request into specs, then into c | A, C and D (Config, Lex, Rekognition) are from other product areas; the stem's agentic specs-to-code wording points to the key. |
| E2 #24 (e2q43) | Which method attributes a model's prediction to each input feature? | No scenario. B, C and D (prompt caching, data masking, stop sequences) are not attribution methods and fall without product knowledge. SHAP is a side detail of the explainability line. |
| E2 #30 (e2q44) | A data scientist should be able to invoke one approved Bedrock model but not create custom | B and C (public bucket, sharing root credentials) are bad practice that falls without product knowledge. |
| E2 #40 (e2q27) | Which describes the business value of an AI agent compared with a plain chatbot? | No scenario. A, C and D use absolutes ("removes the need", "guarantees", "never calls any tools") and fall without product knowledge. Same fact as E1 #41 (e1q15): an agent finishes multi-step tasks by acting through tools. |
| E2 #43 (e2q19) | Which two are advantages of generative AI for business applications? Each correct answer i | No scenario. A, B and C (full transparency, no human review, identical output) contradict the known limits and fall without product knowledge. |
| E2 #44 (e2q13) | Which architecture underlies most modern large language models? | No scenario. B, C and D are classical ML methods that a reader with general ML knowledge rules out as LLM architectures. |
| E2 #50 (e2q49) | Patient data used for model training must stay in one country. Which governance concern is | A, B and C (data drift, token pricing, model latency) are unrelated to where data is stored. |
| E3 #1 (e3q24) | Which relational database option can store embeddings with the pgvector extension for RAG? | No scenario: which service stores embeddings with pgvector; acceptable recall (3.1 lists RDS for PostgreSQL). B, C and D are not databases. |
| E3 #6 (e3q47) | Which practice is part of secure data engineering for AI training data? | No scenario. A, B and C (laptop copies, disabling logs, skipping quality checks) are bad practice that common sense rejects without product knowledge. |
| E3 #7 (e3q29) | Which is a recommended prompt engineering practice? | No scenario. A and D (vague task, longest possible prompt) fall without product knowledge, and B repeats the idea of a clear, specific prompt. |
| E3 #9 (e3q49) | A governance team wants to know where each training dataset came from and how it was trans | The stem defines lineage (origin and transformation of data); B, C and D are cost and latency terms that fall without product knowledge. |
| E3 #12 (e3q33) | Which statement about the cost of customizing a foundation model in Amazon Bedrock is corr | No scenario. A, B and C (free customization, playground GPU hours, same as one call) fall without product knowledge. Billing detail of customization is a side detail of the cost-tradeoff line. |
| E3 #13 (e3q32) | What is transfer learning? | No scenario: defines transfer learning (3.3 lists it). A, C and D (shared prompt, Region copy, S3 move) are not learning concepts. |
| E3 #14 (e3q44) | A company must encrypt its fine-tuning data in S3 with keys it controls and can audit. Wha | A, B and C (public bucket policy, plain HTTP, Polly) fall without product knowledge; the stem names the requirement (keys it controls and can audit). |
| E3 #16 (e3q18) | A bank must choose a foundation model for a customer chatbot in a regulated market. Which  | A, B and D (poetry, social media popularity, logo colours) are not selection criteria and fall without product knowledge. |
| E3 #18 (e3q2) | Which field of AI focuses on understanding and generating human language? | No scenario. NLP is named by the stem's own words (human language); A, B and C are other fields that fall without product knowledge. |
| E3 #20 (e3q50) | Which practice belongs to a governance protocol for AI systems? | No scenario. A, C and D (no review, no training, deleting audit logs) are bad practice that common sense rejects. |
| E3 #21 (e3q3) | Which statement about generative AI and agentic AI is correct? | No scenario. B, C and D contradict well-known facts. Same fact as E1 #41 (e1q15): an agent plans and acts through tools on top of a model. |
| E3 #22 (e3q14) | Which use case is a natural fit for generative AI? | No scenario. A, B and D (database storage, fixed tax tables, packet routing) are not generation tasks, so common sense picks C. |
| E3 #23 (e3q41) | What makes an open source model with published weights and training data more transparent? | No scenario. A, C and D (no license, never biased, faster than any proprietary model) are absolutes that fall without product knowledge. |
| E3 #26 (e3q39) | Which two are legal or business risks of deploying generative AI? Each correct answer is a | No scenario. A, C and D are benefits (lower storage cost, faster responses, simpler code) and cannot be risks. |
| E3 #28 (e3q19) | Why is limited interpretability a disadvantage of generative AI in some industries? | No scenario. A, C and D (too slow, no text input, identical responses) have no link to interpretability and fall without product knowledge. |
| E3 #30 (e3q9) | Which is a business metric rather than a model performance metric? | No scenario; acceptable recall (1.3 business vs performance metrics). A, B and C are all model metrics, so D is the only option outside the category. |
| E3 #32 (e3q17) | Which two are benefits of a multi-agent design over a single large agent? Each correct ans | No scenario. A, C and E use "always" or "removes the need" and fall without product knowledge. |
| E3 #33 (e3q11) | What is the context window of a large language model? | No scenario: defines the context window; acceptable recall (3.1 input and output length). A, C and D (Regions, time window, console) fall without product knowledge. |
| E3 #34 (e3q38) | Which dataset characteristic helps a face-matching model work well for people of all ages  | B, C and D (removing groups, one city, one age range) are plainly skewed data choices; only A is a sensible one. |
| E3 #37 (e3q15) | Which component lets an agent take actions such as looking up an order or issuing a refund | A, B and D (temperature, stop sequence, embedding size) cannot take actions. Same fact as E1 #41 (e1q15) and E2 #40 (e2q27): an agent acts through tools. |
| E3 #39 (e3q34) | Which approach compares several foundation models on standard tasks with known answers? | No scenario; acceptable recall (3.4 lists benchmark datasets). A, C and D (prompt templates, denied topics, stop sequences) are not evaluation methods. |
| E3 #46 (e3q42) | Which feature in a loan application best supports AI decision transparency for customers? | B, C and D (hiding the model, written appeals, score with no explanation) are plainly non-transparent. Same decision as E1 #1 (e1q43): show the reasons behind a loan decision. |
| E3 #49 (e3q21) | A team is building custom agents in Python and wants an open-source SDK where the model dr | The key repeats the stem's wording (open-source, model-driven); A, B and D (Glue, Lex, Kendra) are not agent SDKs. |
| E4 #1 (e4q34) | A team wants to know whether a new prompt reduced support costs. Which metric fits? | A, B and D (BLEU, Top K, chunk size) are not business metrics and fall without product knowledge. |
| E4 #5 (e4q4) | What is a neural network? | No scenario: defines a neural network; acceptable recall (1.1 lists neural networks). A, B and C fall without product knowledge. |
| E4 #8 (e4q42) | Which information would you expect in a SageMaker model card's intended uses section? | No scenario: contents of a model card section, a side detail. A, C and D (password, GPU Regions, endpoint price) fall without product knowledge. |
| E4 #9 (e4q45) | An application should only accept model output that matches a JSON schema, and route low-c | The stem describes the two controls; A, B and C (compression, RAG ingestion, cost features) are off-topic. |
| E4 #11 (e4q44) | Which statement about security for Amazon Bedrock under the shared responsibility model is | No scenario. A, C and D (provider manages keys, customer patches hardware, AWS writes IAM policies) fall without product knowledge. Same fact as E1 #28 (e1q44): AWS secures the service, the customer secures its application. |
| E4 #13 (e4q30) | Which two measures reduce the risk of prompt injection in a Bedrock application? Each corr | A, B and C (unchecked input in the system prompt, admin permissions, turning off logging) are bad practice that falls without product knowledge. |
| E4 #16 (e4q23) | Setting Top K to 1 has which effect on generation? | No scenario; acceptable recall (3.1 inference parameters). B, C and D (one sentence, one request per second, first token of the prompt) fall without product knowledge. |
| E4 #17 (e4q18) | Which factor matters most when choosing a model for a voice assistant that must reply almo | The stem asks for the factor of a voice assistant that must reply instantly; common sense gives latency, and A, C and D (logo, provider count, corpus size) are not serious criteria. |
| E4 #18 (e4q32) | Which data preparation step is most important before fine-tuning a customer service model? | A, B and C (shortest examples only, one generic answer, random web text) are plainly poor data practice. Same decision as E2 #10 (e2q32): curate accurate, representative examples for fine-tuning. |
| E4 #19 (e4q16) | Why does MCP make it easier to add new tools to AI applications? | No scenario. B, C and D (data in weights, training per tool, no authentication) fall without product knowledge. Same fact as E1 #43 (e1q16): MCP replaces custom integrations with one standard. |
| E4 #20 (e4q19) | A company uses generative AI to draft support replies that agents edit. Which metric best  | A, C and D (index size, parameter count, template count) are technical details, not efficiency measures. |
| E4 #23 (e4q22) | Which two factors affect the cost of running a custom fine-tuned model in Amazon Bedrock?  | No scenario. B, D and E (model name length, console colour, IAM users) fall without product knowledge. Same fact as E3 #12 (e3q33): customization is billed by training tokens plus monthly storage. |
| E4 #31 (e4q39) | Which practice helps detect label quality problems that cause biased outcomes? | No scenario. A, C and D (storage class, more epochs, bigger batch size) do not touch labels and fall without product knowledge. |
| E4 #32 (e4q26) | A team needs embeddings for semantic search. What kind of model should it select? | The key repeats the stem's "embeddings"; A, B and C (speech synthesiser, image generator, video model) cannot produce embeddings. |
| E4 #33 (e4q8) | Which MLOps practice makes it possible to reproduce how a model was trained months later? | A, C and D (laptop-only training, personal notes, overwriting) are plainly non-reproducible practice. |
| E4 #36 (e4q2) | A factory camera system spots scratches on products moving along a line. Which AI field is | A, B and C (speech recognition, recommendations, translation) fall for a camera spotting scratches. |
| E4 #38 (e4q43) | Why might a team accept a slightly less accurate model for a medical triage tool? | B, C and D (context window, cost implies quality, creativity) are irrelevant to triage. Same fact as E2 #5 (e2q42): the more accurate model is often harder to explain. |
| E4 #40 (e4q49) | Logs of model prompts must be kept for exactly two years and then deleted. Which part of d | A, C and D (model drift, chunking, lineage) fall for a fixed keep-then-delete rule. |
| E4 #43 (e4q11) | Two product descriptions have embeddings that are very close to each other. What does this | No scenario. B, C and D (length, font, date) are not what embeddings encode. Same fact as E1 #35 (e1q12): nearby embeddings mean similar meaning. |
| E4 #48 (e4q46) | Which threat involves an attacker adding false documents to a knowledge base so a RAG app  | A, B and C (cold start, underfitting, throttling) have nothing to do with false documents in a knowledge base. |
| E4 #49 (e4q24) | A company wants a fully managed vector store with no servers to manage for its Bedrock kno | B, C and D (EBS, SQS, Direct Connect) are not vector stores. Same fact as E1 #32 (e1q25): OpenSearch is a vector store for RAG and Knowledge Bases. |
| E5 #3 (e5q35) | Which two measures show whether a customer service generative AI app meets business object | A, C and D (embedding size, chunking strategy, template size) are technical settings, not outcomes. Same decision as E1 #45 (e1q36): pick the outcome measure (task completion) over implementation details. |
| E5 #12 (e5q44) | Which practice reduces the impact if an agent is tricked by prompt injection? | A, C and D (admin access, one shared IAM user, disabled logging) are bad practice that falls without product knowledge. |
| E5 #20 (e5q32) | Why is governance important for data used to fine-tune a model? | No scenario. A, C and D (ignores content, always faster, replaces labeling) fall without product knowledge. |
| E5 #21 (e5q26) | Which criterion matters most when a company needs one model to serve customers in Japanese | The stem lists three languages and the key is multilingual support; B, C and D (video frame rate, image resolution, embedding size) are not text-model criteria. |
| E5 #22 (e5q38) | A loan model is retrained with more data from previously under-represented applicants. Whi | A, B and C (latency, compression, throughput) are performance terms unrelated to under-represented applicants. |
| E5 #25 (e5q49) | Which practice supports data governance for AI training datasets? | No scenario. A, B and D (unencrypted public bucket, deleting metadata, uncontrolled copies) are bad practice that common sense rejects. |
| E5 #28 (e5q25) | A retailer wants a model to answer from its latest product catalogue, updated hourly. Why  | B, C and D (RAG changes weights, fine-tuning free, fine-tuning uses no text) fall without product knowledge. Same decision as E1 #13 (e1q24): RAG for changing data without retraining. |
| E5 #29 (e5q22) | Which statement about AWS infrastructure benefits for generative AI is correct? | No scenario; acceptable recall (2.3 benefits of AWS infrastructure). A, C and D (own data centres, staff checking outputs, data leaving the Region) fall without product knowledge. |
| E5 #31 (e5q18) | Which is a key disadvantage of generative AI for tasks that need exact numbers, such as ta | A, B and C (cannot read numbers, on-premises only, refuses money requests) are absurd claims. |
| E5 #32 (e5q12) | What is a vector in the context of generative AI applications? | No scenario: defines a vector; acceptable recall (2.1 lists vectors). B, C and D fall without product knowledge. |
| E5 #34 (e5q42) | Which record keeps an immutable history of a model's documentation for auditors? | No scenario. A, C and D (SQS messages, cache entries, Lambda variables) are not documentation records. |
| E5 #36 (e5q6) | Which two scenarios are good fits for AI or ML? Each correct answer is a complete solution | No scenario. A, C and E (fixed discount, sorting, adding columns) are plainly rule-based. Same decision as E1 #21 (e1q6): a fixed exact rule does not need ML. |
| E5 #37 (e5q7) | Which is Amazon's own family of foundation models, available through Amazon Bedrock? | tagging: tagged usecase (domain 1) but Amazon Nova is a generative AI service, so domain 2. A, C and D (Inspector, Kendra, Lex) are not foundation model families. |
| E5 #40 (e5q34) | Which approach puts people in the loop to judge whether model answers are helpful and appr | The stem says "people in the loop" and B is human evaluation; A, C and D are automated. Same decision as E2 #23 (e2q35): human evaluation for subjective quality. |
| E5 #42 (e5q46) | Before training a model, a team replaces customer names and account numbers with random to | A, B and C (quality metric, inference parameter, vector store setting) are unrelated to replacing names with tokens. |
| E5 #45 (e5q43) | Which design choice supports human-centred explainable AI in a hiring tool? | A, B and C hide reasoning or remove oversight. Same decision as E1 #1 (e1q43) and E3 #46 (e3q42): show the factors behind a decision. |
| E5 #46 (e5q20) | A team wants to use AWS-hosted generative AI but keep the option to switch models later wi | B, C and D contradict what Bedrock is. Same fact as E1 #18 (e1q20): Bedrock offers many models behind one API. |
| E5 #47 (e5q19) | A subscription service uses generative AI personalisation. Which business metric captures  | A, C and D (embedding size, chunk overlap, tokens per second) are technical settings, not business metrics. |
| E5 #48 (e5q1) | Which statement about training and inference is correct? | No scenario. A, B and D (same step, reversed, always costs more) are plainly wrong. Same fact as E2 #4 (e2q4): training builds the model, inference applies it to new data. |
| E5 #50 (e5q50) | Which team practice is part of following AI governance protocols? | No scenario. A, C and D (secret policy, skipping reviews, approving everything) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): which practice belongs to an AI governance protocol. |
| E6 #1 (e6q29) | What is the main benefit of experimenting with several prompt variants? | No scenario; acceptable recall (3.2 lists experimentation). A, C and D (bigger context window, training, lower price) are not effects of prompt variants. |
| E6 #2 (e6q22) | Which is a benefit of using Amazon Bedrock compared with training a model from scratch? | No scenario. B, C and D (full weights, no prompts, unlimited free inference) fall without product knowledge. Same fact as E1 #11 (e1q22): managed services give faster time to market without infrastructure. |
| E6 #4 (e6q19) | A media company compares two models: one is more accurate but three times the price per to | A, B and C (data residency, licensing audit, labeling quality) have nothing to do with price against accuracy. |
| E6 #6 (e6q16) | Which risk grows when many agents negotiate with each other to solve a task? | No scenario. A, B and C (lower accuracy on every subtask, no tools, no FM) are absurd claims. |
| E6 #9 (e6q26) | A team must pick a model to generate short marketing videos. Which criterion rules most ca | The key repeats the stem's "video" need as output modality; A, C and D are settings that do not rule out models. |
| E6 #11 (e6q49) | Which monitoring practice supports AI governance after deployment? | No scenario. A, B and D (deleting results, turning off logs, uncontrolled changes) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): regular review is a governance practice. |
| E6 #12 (e6q41) | Which tool helps auditors understand a model's purpose, training data and known limitation | A, B and C (stop sequence, vector index, batch job) are not documents. Same decision as E1 #15 (e1q41): a model card documents purpose and limits for auditors. |
| E6 #14 (e6q32) | Why does dataset size matter when fine-tuning? | No scenario. B, C and D (more data always cheaper, one example, size irrelevant) are absolutes that fall without product knowledge. |
| E6 #15 (e6q11) | Why do longer prompts generally increase latency for a foundation model? | No scenario. A, B and C fall without product knowledge. Same fact as E4 #34 (e4q13): more input tokens mean more cost and latency. |
| E6 #17 (e6q46) | Which data should be audit-logged for an AI application that gives financial guidance? | A, B and D (no logging, model name only, colour scheme) are plainly inadequate. |
| E6 #21 (e6q35) | A team evaluates an agentic workflow. Which measure best shows that it works end to end? | B, C and D (registered tools, context size, prompt versions) are configuration details. Same fact as E1 #45 (e1q36): task completion rate shows an agent meets its objective. |
| E6 #23 (e6q14) | Which is a typical generative AI use case for a software team? | No scenario. A, B and C (credential rotation, backups, VPC routing) are not generation tasks, so common sense picks D. Same decision as E3 #22 (e3q14): which task fits generative AI. |
| E6 #28 (e6q2) | A sales table has columns for region, month, units and revenue. What kind of data is this? | The columns in the stem give the tabular answer; A, C and D (images, free text, audio) are visibly absent. |
| E6 #29 (e6q38) | Which responsible AI dimension means the system works well for users of different language | No scenario: names the dimension for diverse users; acceptable recall (4.1 lists inclusivity). A and D (throughput, elastic scaling) are not responsible AI dimensions. |
| E6 #35 (e6q24) | A company already runs Amazon Aurora PostgreSQL and wants to keep embeddings next to its r | A, B and D (Kinesis, Step Functions, Route 53) are not vector stores. Same fact as E3 #1 (e3q24): pgvector on RDS or Aurora PostgreSQL stores embeddings. |
| E6 #36 (e6q18) | Which advantage of generative AI is most relevant to a customer service chatbot that handl | A, B and C (zero cost, full interpretability, deterministic) contradict known limits. Same fact as E2 #43 (e2q19): generative AI adapts to many tasks. |
| E6 #38 (e6q27) | Which statement about RAG business applications is correct? | No scenario; acceptable recall (3.1 asks for RAG business applications). A, B and D are absurd claims. |
| E6 #39 (e6q39) | Which practice detects whether a model's accuracy differs across age groups? | A, B and C (prompt caching, encryption, epochs) do not measure groups. Same decision as E1 #38 (e1q39): compare metrics per subgroup to find bias. |
| E6 #40 (e6q44) | Which AWS service stores and rotates the database credentials an AI application uses, so t | B, C and D (Trusted Advisor, Translate, Polly) do not store credentials. Secrets Manager is in the in-scope list but no skill line asks about it. |
| E6 #41 (e6q45) | Which describes prompt injection compared with SQL injection? | No scenario: compares prompt injection with SQL injection; acceptable recall (3.2 lists injection risks). A, B and D fall without product knowledge. |
| E6 #44 (e6q36) | Which Bedrock automatic evaluation metric checks whether responses contain harmful languag | No scenario. A, B and C (throughput, latency, recall) are not harm metrics. |
| E6 #46 (e6q33) | Which describes adapting a model for a specific domain such as finance? | No scenario. A, B and D (finance Region, console language, max tokens) cannot adapt a model. Same decision as E1 #40 (e1q31): adapt to a domain with further training on domain text. |
| E6 #47 (e6q48) | Which two AWS services help an organisation show compliance for its AI workloads? Each cor | No scenario. C, D and E (Polly, Lex, Translate) are not compliance services. Same facts as E1 #50 (e1q48) (Artifact) and E2 #20 (e2q48) (Config). |
| E6 #48 (e6q43) | Which describes a black-box model? | No scenario. A, C and D are absurd claims. Same fact as E1 #39 (e1q42): opaque models are hard to follow, transparent ones expose their logic. |
| E6 #49 (e6q17) | Which two capabilities does Amazon Bedrock AgentCore Memory provide? Each correct answer i | No scenario. B, C and D are other services' jobs. Same fact as E1 #19 (e1q17) and E4 #24 (e4q15): short-term versus long-term agent memory. |
| E7 #1 (e7q40) | Which practice reduces the legal risk of generating content that copies protected works? | No scenario. B, C and D (raise temperature, train on unpermitted data, remove citations) are plainly poor practice. |
| E7 #2 (e7q45) | Which threat is toxicity filtering designed to reduce? | No scenario: what toxicity filtering reduces. A, B and C (unpatched containers, slow responses, expired certificates) are unrelated. |
| E7 #3 (e7q42) | Which feature lets users of an AI system flag a wrong answer so the team can improve it? | A, C and D (KMS policy, batch job, stop sequence) cannot collect feedback. Same fact as E1 #1 (e1q43): user feedback is part of human-centred explainable AI. |
| E7 #4 (e7q26) | Which describes chunk overlap in fixed-size chunking? | No scenario: defines chunk overlap. A, B and D fall without product knowledge. |
| E7 #8 (e7q11) | Which statement about embeddings and RAG is correct? | No scenario. A, B and C (embeddings replace the LLM, per-query retraining, image compression) fall without product knowledge. |
| E7 #11 (e7q50) | Which practice is a data lifecycle control for AI training data? | No scenario. A, C and D (overwrite in place, skip classification, keep every copy) are bad practice that falls without product knowledge. |
| E7 #13 (e7q49) | Which governance framework helps a company decide security controls based on whether it us | B, C and D (Pricing Calculator, S3 storage classes, instance list) are not security frameworks. |
| E7 #14 (e7q48) | Which service records who called which Bedrock API and when, for audit? | B, C and D (Lex, DataBrew, Polly) are unrelated to audit logs. Same decision as E1 #20 (e1q49): CloudTrail records who called which Bedrock API. |
| E7 #17 (e7q13) | Which describes the role of self-attention in a transformer? | No scenario: role of self-attention; acceptable recall (2.1 transformer-based LLMs). A, B and D fall without product knowledge. |
| E7 #19 (e7q27) | Which statement about the cost of RAG compared with fine-tuning is generally true? | No scenario: cost of RAG against fine-tuning (3.1 customization cost tradeoffs). A, B and C are absolutes that fall without product knowledge. |
| E7 #21 (e7q24) | Which statement about Amazon Bedrock Knowledge Bases and data sources is correct? | No scenario. A, B and D (fine-tune first, data in weights, prompt only) fall without product knowledge. Same fact as E2 #19 (e2q25): Knowledge Bases is the managed ingestion and retrieval workflow. |
| E7 #23 (e7q15) | Which describes tool use by an AI agent? | No scenario. A, C and D fall without product knowledge. Same fact as E1 #41 (e1q15): an agent acts through tools it selects. |
| E7 #24 (e7q21) | Which Bedrock cost tradeoff is correct? | No scenario: which tier tradeoff is correct (2.3 cost tradeoffs). B, C and D (never throttled, batch instant, free first year) are absolutes. |
| E7 #26 (e7q47) | Which AWS feature provides vulnerability management for the container images an AI agent r | A, B and C (Translate, Comprehend, Canvas) do not scan containers. Same fact as E3 #19 (e3q48): Amazon Inspector for vulnerability scanning. |
| E7 #27 (e7q38) | Which describes safety as a responsible AI dimension? | No scenario: defines safety (4.1). A, B and D (cost, speed, version) are not responsible AI dimensions. |
| E7 #28 (e7q28) | Which addition to a prompt makes the output format more reliable? | A, C and D (shorter task, be creative, higher temperature) work against format reliability. |
| E7 #29 (e7q4) | Which data type is a collection of photos of damaged cars used to train a claims model? | Photos are visibly unstructured image data, so common sense picks A. Same fact as E4 #15 (e4q3): images and audio are unstructured data. |
| E7 #32 (e7q18) | Which factor makes a very large foundation model a poor choice for a high-volume, simple c | A, C and D (cannot read short text, refuses classification, cannot be called from AWS) are absurd claims. |
| E7 #33 (e7q5) | Which statement describes a valuable use of AI for decision making? | No scenario; acceptable recall (1.2 assist human decision making). A, B and D (guaranteed legal correctness, no data, replaces all review) are absolutes. |
| E7 #35 (e7q44) | Which statement about encryption for AI data on AWS is correct? | No scenario: TLS in transit and KMS at rest (5.1 encryption). A, B and C fall without product knowledge. |
| E7 #36 (e7q32) | Which data issue most harms a fine-tuned model's fairness? | A, C and D (JSON Lines, consistent format, encrypted bucket) have no link to fairness. Same fact as E1 #44 (e1q38): an unbalanced or under-represented group skews results. |
| E7 #37 (e7q8) | Which is a sign that an ML system has technical debt that MLOps should address? | No scenario. B, C and D describe good practice, so the odd one out is obvious. Same decision as E1 #46 (e1q8): manual one-offs are bad MLOps, repeatable automation is good. |
| E7 #38 (e7q20) | A company wants a generative AI application with predictable per-token cost and no ML infr | A, B and C (AWS Batch, HyperPod, EMR) are not managed FM services. Same decision as E1 #18 (e1q20): Bedrock for managed FMs without servers. |
| E7 #39 (e7q36) | Which measure best shows whether a coding assistant improves productivity? | A, B and D are implementation details, not outcomes. Same decision as E4 #20 (e4q19): pick the outcome measure (time saved) for productivity. |
| E7 #41 (e7q46) | Which Amazon Bedrock setting lets an organisation choose that no inference data is retaine | A, C and D (denied topic, batch inference, temperature) have nothing to do with retention. The account retention mode is a side detail of data governance. |
| E7 #43 (e7q43) | Where can a team record a model's ethical considerations and caveats for reviewers? | B, C and D are hosting, storage and inference settings. Same fact as E1 #15 (e1q41): Model Cards document a model's uses and limits for reviewers. |
| E7 #44 (e7q30) | Which two are benefits of Amazon Bedrock Prompt Management? Each correct answer is a compl | No scenario. A, C and E (KB encryption, fine-tuning, vulnerability scan) are not Prompt Management features. Same facts as E1 #27 (e1q30): Prompt Management compares variants and deploys fixed versions. |
| E7 #46 (e7q33) | Which statement about RLHF data is correct? | No scenario. A, B and C fall without product knowledge. Same fact as E2 #12 (e2q33): RLHF uses human preference rankings. |
| E7 #47 (e7q22) | Which statement about Kiro steering files is correct? | No scenario: purpose of Kiro steering files, a side detail of a listed product. A, C and D (guardrail topics, embeddings in S3, GPU type) fall without product knowledge. |
| E7 #48 (e7q41) | Which statement about model transparency and safety is correct? | No scenario: tradeoff between transparency and safety (4.2). A, B and D are absolutes. |
| E7 #49 (e7q39) | Which effect of bias in a model can damage a specific demographic group? | No scenario. B, C and D (slower inference, storage, longer responses) are not fairness effects. Same fact as E5 #16 (e5q3): bias means worse outcomes for some groups. |
| E8 #2 (e8q24) | Which AWS service is a common choice for vector search and supports both serverless and ma | No scenario. A, B and C (CodePipeline, SES, Lightsail) are not vector stores. Same fact as E1 #32 (e1q25) and E4 #49 (e4q24): OpenSearch is a vector store for Knowledge Bases. |
| E8 #3 (e8q20) | Which service offers foundation models from Amazon and third-party providers as a fully ma | No scenario. A, C and D are not managed FM services. Same fact as E1 #18 (e1q20): Bedrock is the managed, serverless FM service. |
| E8 #4 (e8q36) | A team wants to confirm that its FM-based assistant raised user engagement. Which measure  | B, C and D (guardrail count, BERTScore, embedding size) are not engagement measures. |
| E8 #6 (e8q18) | Which statement about using generative AI to solve business problems is correct? | No scenario. A, B and D (always correct, cannot generate text, structured tables only) are absolutes that fall without product knowledge. |
| E8 #7 (e8q1) | Which describes deep learning? | No scenario. A, B and C are not machine learning. Same fact as E1 #31 (e1q2): deep learning is multi-layer neural networks within ML. |
| E8 #8 (e8q35) | Which statement about Bedrock automatic evaluations is correct? | No scenario: what automatic evaluations use (3.4). A, C and D (human workforce required, images only, change weights) fall without product knowledge. |
| E8 #9 (e8q49) | Which governance practice keeps an AI policy effective over time? | No scenario. A, B and D (hidden, free interpretation, never revisited) are bad practice that common sense rejects. Same decision as E3 #20 (e3q50): regular review is a governance practice. |
| E8 #10 (e8q37) | Which Guardrails filter strength setting would block more borderline harmful content? | No scenario. A and B ("random strength", "no strength") are not options and a higher strength blocking more follows from the words. Filter strength is a setting detail. |
| E8 #11 (e8q11) | What do the numbers in an embedding vector represent? | No scenario. B, C and D (order, cost, file size) fall without product knowledge. Same fact as E5 #32 (e5q12) and E1 #35 (e1q12): embedding vectors are numbers that represent meaning. |
| E8 #15 (e8q41) | Which describes explainability for an ML model? | No scenario: defines explainability; acceptable recall (4.2). A, B and C (hardware, SDK, Region) are unrelated. |
| E8 #16 (e8q44) | Which AWS service helps protect AI applications from software vulnerabilities in their com | A, B and D (Polly, Personalize, Nova) do not scan for vulnerabilities. Same fact as E3 #19 (e3q48) and E7 #26 (e7q47): Amazon Inspector. |
| E8 #20 (e8q45) | Which practice limits who can read a training dataset in Amazon S3? | No scenario. A, C and D (temperature, public link, stop sequence) are unrelated or plainly unsafe. Same decision as E3 #6 (e3q47): least-privilege access to training data. |
| E8 #23 (e8q22) | Which statement about regional coverage of foundation models on AWS is correct? | No scenario; acceptable recall (2.3 lists regional coverage). A, B and D are absolutes that fall without product knowledge. |
| E8 #24 (e8q5) | A retailer wants to predict next quarter's demand for each store from three years of daily | A, B and C (image generation, speech recognition, translation) cannot forecast demand. |
| E8 #25 (e8q32) | Which data practice supports responsible fine-tuning? | No scenario. B, C and D (test leakage, duplicates, unchecked data) are poor practice. Same decision as E5 #20 (e5q32): governed data with rights and privacy checks for fine-tuning. |
| E8 #26 (e8q30) | In Amazon Bedrock Prompt Management, what are prompt variables used for? | No scenario. A, C and D (IAM role, KMS key, Region) are not what variables do. Same fact as E4 #41 (e4q29): placeholders in a reusable prompt are filled at run time. |
| E8 #27 (e8q38) | Which two dataset characteristics support responsible AI? Each correct answer is a complet | No scenario. A, C and D (unchecked labels, duplicates, one narrow group) are poor data practice. Same decision as E3 #34 (e3q38): diverse, curated datasets support fairness. |
| E8 #30 (e8q15) | A team designs agents as planner, coder and tester that hand work to each other. Which ben | A, B and C (fewer tokens, no tools, identical output) contradict the pattern. Same fact as E3 #32 (e3q17): multi-agent designs let each agent specialise. |
| E8 #32 (e8q34) | Which statement about BLEU is correct? | No scenario. A, B and D (parameters, fairness, latency) are not translation metrics. Same fact as E2 #11 (e2q34): BLEU scores machine translation. |
| E8 #33 (e8q27) | Which describes the role of an AI agent in an application? | No scenario. A, C and D fall without product knowledge. Same fact as E1 #41 (e1q15): an agent reaches multi-step goals by reasoning and calling tools. |
| E8 #34 (e8q13) | Why is it useful to count tokens before sending a long document to a model? | B, C and D (Region, stop sequence, encryption) have nothing to do with counting tokens. |
| E8 #35 (e8q3) | A dataset has photos tagged "cat" or "dog". What kind of data is it? | A, C and D (sales data, sensor data, audio) are plainly absent from a photo dataset. |
| E8 #37 (e8q16) | Which statement about MCP and security is correct? | No scenario: MCP and security; acceptable recall (2.1 lists MCP). A, B and D are absolutes. |
| E8 #39 (e8q43) | Which practice supports AI decision transparency for end users? | No scenario. A, B and D (hiding the model, removing explanations, blocking questions) are plainly non-transparent. |
| E8 #42 (e8q28) | Which is a good example of a specific prompt instruction? | No scenario. A, B and C are plainly vague. Same fact as E3 #7 (e3q29): state the task, length and format clearly. |
| E8 #43 (e8q39) | Which practice helps measure truthfulness of a generative model before launch? | No scenario. A, C and D (guardrails off, higher temperature, token count) do not measure truthfulness. |
| E8 #44 (e8q47) | Which grounding technique reduces hallucinations in a RAG chatbot? | A, B and D (higher temperature, larger max tokens, no citations) do not ground answers. Same decision as E2 #38 (e2q45): answer only from retrieved, cited sources. |
| E8 #46 (e8q19) | A bank wants to measure whether its generative assistant increases revenue from existing c | B, C and D (embedding size, chunk overlap, context length) are technical settings, not revenue metrics. |
| E8 #48 (e8q42) | Which source gives documented evidence of a foundation model's accuracy and robustness on  | No scenario. A, B and D (logo, display name, IP address) are no evidence of anything. Same decision as E3 #29 (e3q43): evaluation results document model behaviour. |

## Other notes (0)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).


## Near-duplicate check (32 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E1Q8 (e1q50) ~ E4Q37 (e4q50) | 0.00 | 1.00 |
| E5Q39 (e5q48) ~ E8Q49 (e8q48) | 0.00 | 1.00 |
| E6Q19 (e6q50) ~ E8Q28 (e8q50) | 0.07 | 1.00 |
| E2Q20 (e2q48) ~ E6Q47 (e6q48) | 0.00 | 0.80 |
| E1Q2 (e1q40) ~ E8Q19 (e8q40) | 0.05 | 0.60 |
| E1Q3 (e1q5) ~ E2Q33 (e2q6) | 0.00 | 0.60 |
| E1Q3 (e1q5) ~ E3Q43 (e3q5) | 0.00 | 0.60 |
| E1Q3 (e1q5) ~ E4Q14 (e4q5) | 0.00 | 0.60 |
| E1Q8 (e1q50) ~ E2Q49 (e2q50) | 0.12 | 0.60 |
| E1Q8 (e1q50) ~ E6Q19 (e6q50) | 0.03 | 0.60 |
| E1Q8 (e1q50) ~ E8Q28 (e8q50) | 0.00 | 0.60 |
| E1Q33 (e1q10) ~ E3Q48 (e3q10) | 0.08 | 0.60 |
| E1Q34 (e1q46) ~ E3Q19 (e3q48) | 0.00 | 0.60 |
| E1Q34 (e1q46) ~ E5Q39 (e5q48) | 0.00 | 0.60 |
| E1Q34 (e1q46) ~ E8Q49 (e8q48) | 0.00 | 0.60 |
| E1Q50 (e1q48) ~ E5Q39 (e5q48) | 0.00 | 0.60 |
| E1Q50 (e1q48) ~ E8Q49 (e8q48) | 0.00 | 0.60 |
| E2Q27 (e2q40) ~ E8Q19 (e8q40) | 0.00 | 0.60 |
| E2Q33 (e2q6) ~ E8Q1 (e8q6) | 0.00 | 0.60 |
| E2Q49 (e2q50) ~ E4Q37 (e4q50) | 0.03 | 0.60 |
| E2Q49 (e2q50) ~ E6Q19 (e6q50) | 0.00 | 0.60 |
| E2Q49 (e2q50) ~ E8Q28 (e8q50) | 0.00 | 0.60 |
| E3Q19 (e3q48) ~ E5Q39 (e5q48) | 0.10 | 0.60 |
| E3Q19 (e3q48) ~ E8Q49 (e8q48) | 0.00 | 0.60 |
| E3Q24 (e3q6) ~ E4Q35 (e4q6) | 0.03 | 0.60 |
| E3Q43 (e3q5) ~ E4Q14 (e4q5) | 0.00 | 0.60 |
| E4Q3 (e4q9) ~ E6Q44 (e6q36) | 0.00 | 0.60 |
| E4Q14 (e4q5) ~ E6Q10 (e6q5) | 0.07 | 0.60 |
| E4Q28 (e4q38) ~ E7Q15 (e7q10) | 0.00 | 0.60 |
| E4Q37 (e4q50) ~ E6Q19 (e6q50) | 0.08 | 0.60 |
| E4Q37 (e4q50) ~ E8Q28 (e8q50) | 0.06 | 0.60 |
| E6Q10 (e6q5) ~ E8Q1 (e8q6) | 0.07 | 0.60 |
