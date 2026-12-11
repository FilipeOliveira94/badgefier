---
id: aws-ai-bedrock
title: Building with foundation models on Amazon Bedrock
platform: aws
summary: Choosing a foundation model, inference parameters, RAG with Knowledge Bases and vector stores, customization methods and their cost, Prompt Management, and model evaluation with Bedrock Evaluations.
verified: 2026-12
---
Amazon Bedrock is the managed way to use foundation models on AWS. Applications combine a model with retrieval, prompts, guardrails and sometimes agents.

## Choosing a foundation model
tags: fm.design
> - Criteria: **cost**, **modality** (text, image, video, embeddings), **latency**, **multilingual** support, **model size and complexity**, **customization** options, **input and output length** (context window), **prompt caching** support.
> - Start with the smallest model that meets quality goals; bigger is slower and costs more per token.

Compare candidates on your own prompts in the Bedrock playground or with an evaluation job before committing.

## Inference parameters
tags: fm.inference
> - **Temperature**: lower is more deterministic, higher is more varied and creative.
> - **Top P** (cumulative probability) and **Top K** (number of candidates) limit which tokens can be sampled.
> - **Maximum length** (max tokens) caps the response: shorter is cheaper but may truncate. **Stop sequences** end generation at a marker.

For factual extraction or classification use a low temperature; for brainstorming or marketing copy a higher one. Parameter names and ranges vary by model.

## Retrieval Augmented Generation and Knowledge Bases
tags: rag, fm.design
> - **RAG** retrieves relevant passages from your data and adds them to the prompt, so answers are **grounded** in current, private sources without retraining.
> - **Amazon Bedrock Knowledge Bases** is managed RAG: ingest from sources such as Amazon S3, **chunk**, **embed**, store in a vector store, retrieve, and generate answers **with citations**.
> - Chunking options: default (about 300 tokens), fixed-size with overlap, hierarchical, semantic, or none.

Supported vector stores include Amazon OpenSearch Serverless and OpenSearch Service managed clusters, **Amazon S3 Vectors**, **Amazon Aurora** (PostgreSQL with pgvector), **Amazon Neptune Analytics** (GraphRAG), Pinecone, Redis Enterprise Cloud and MongoDB Atlas. Amazon RDS for PostgreSQL can also store vectors with pgvector for self-managed RAG. RAG is the usual first choice when data changes often or answers need sources.

## Customizing a foundation model
tags: fm.customize
> - Cheapest to most expensive: **in-context learning** (prompting, few-shot) and **RAG**, then **fine-tuning** or **distillation**, then **continued pre-training**, then **pre-training** from scratch.
> - **Fine-tuning** (supervised) uses **labeled** prompt and response pairs to teach a task or style; **instruction tuning** uses instruction and answer pairs.
> - **Continued pre-training** uses large **unlabeled** domain text to teach vocabulary and knowledge of a field.
> - **Distillation** trains a smaller **student** model from a larger **teacher** model's answers, cutting cost and latency.

Reinforcement fine-tuning improves a model with reward functions instead of labeled pairs. **Transfer learning** is the general idea behind all of these: reuse what a pre-trained model learned. Fine-tuning data must be **curated**, governed, **representative** and large enough; labels must be accurate. **RLHF** uses human rankings of responses to align a model. Customization adds training cost and model storage cost, and changes the model permanently, while RAG and prompting do not.

## Prompt Management
tags: prompting
> - **Amazon Bedrock Prompt Management** stores reusable prompts with **variables**, a chosen model and inference settings.
> - Create **variants** to compare outputs side by side; save **versions** and deploy a specific version to an application or a Bedrock Flow.

Versioned prompts let teams test changes, roll back and keep a record of which prompt produced which output.

## Evaluating foundation models
tags: fm.eval
> - **Bedrock Evaluations** job types: **automatic** (built-in metrics and datasets), **human** (your own team rates responses), **LLM-as-a-judge** (a second model scores responses and explains), and **RAG evaluation** for knowledge bases.
> - Automatic metrics cover **accuracy**, **robustness** (perturbed prompts) and **toxicity**; summarisation accuracy uses **BERTScore**.
> - You can bring your own responses to evaluate models hosted outside Bedrock.

| Metric | Measures |
| --- | --- |
| ROUGE | Overlap of words or n-grams with a reference summary (recall oriented) |
| BLEU | N-gram precision against reference translations |
| BERTScore | Semantic similarity using contextual embeddings |
| LLM-as-a-judge | A model grades correctness, completeness, helpfulness, harmfulness and similar criteria |

Benchmark datasets compare models on standard tasks; human review catches tone, brand and subtle quality issues automated metrics miss. Evaluate applications end to end too: for RAG, check retrieval relevance and answer faithfulness; for agents, check **task completion rate**. Tie results to business measures such as user satisfaction, productivity and **cost per interaction**.
