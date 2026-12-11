---
id: azure-mlops-genai-optimize
title: Optimizing RAG and fine-tuning models in Microsoft Foundry
platform: azure
summary: Chunk size and overlap, similarity thresholds, hybrid search with RRF and the semantic ranker, embedding model choice and dimension truncation, retrieval metrics and A/B comparison, fine-tuning methods (SFT, DPO, RFT), training types, synthetic data and running fine-tuned models in production.
verified: 2026-12
---
Generative AI optimisation has two levers: improve what the model **retrieves** (RAG with Azure AI Search) or change the model itself (**fine-tuning**). Retrieval fixes missing or stale knowledge; fine-tuning fixes behaviour, style, format and tool use.

## Chunking documents
tags: azure.rag
> - Chunk because embedding models have input limits (`text-embedding-3-small`: 8,191 tokens) and because one vector for a long, mixed document retrieves poorly.
> - Starting point: about **512 tokens** per chunk with **25% overlap**; tune against your own queries.
> - **Text Split skill**: `textSplitMode` (`pages` or `sentences`), `maximumPageLength`, `pageOverlapLength` (less than half the page length).
> - Structure-aware or **semantic chunking** (Content Understanding skill) keeps headings and related paragraphs together.

Smaller chunks give precise matches but lose context; larger chunks keep context but dilute the vector and use more prompt tokens.

## Retrieval settings: k, thresholds and weights
tags: azure.rag
> - `k` = nearest neighbours per vector query; `top` = results returned for hybrid queries.
> - A vector **threshold** (`kind: vectorSimilarity`, preview) drops results below a minimum similarity, even if fewer than `k` remain.
> - Vector query **weight** (default 1.0) changes how much a vector query counts in fusion; text importance is tuned with `maxTextRecallSize`.
> - `exhaustive: true` forces exact KNN instead of HNSW, for accuracy checks.

## Hybrid search and semantic ranking
tags: azure.rag
> - **Hybrid search** runs a full-text (BM25) query and vector queries in one request and merges them with **Reciprocal Rank Fusion (RRF)**.
> - Keyword search catches exact terms (product codes, names, dates); vector search catches meaning. Hybrid gets both.
> - The **semantic ranker** reranks up to **50** merged results with a language understanding model; set `k` to 50 so it has enough input.
> - Avoid `orderby` on relevance queries: an explicit sort overrides ranking.

## Embedding models
tags: azure.rag
> - Choose the embedding model with the **embedding leaderboard** and a test on your own queries; use the **same model** for indexing and for queries.
> - `text-embedding-3` models support shorter vectors (**MRL truncation**); Azure AI Search exposes `truncationDimension` with scalar or binary quantization to save storage.
> - Truncating too far (below about 1,000 dimensions with binary quantization) reduces quality.
> - Changing the embedding model means **re-embedding and re-indexing** every document.

Domain vocabulary that general embeddings miss can be handled with hybrid search, a domain-tuned open embedding model hosted on managed compute, or query rewriting; measure each option with retrieval metrics.

## Measuring and comparing RAG quality
tags: azure.rag, azure.genai-eval
> - **Document retrieval** evaluator: compares retrieved documents to labelled relevance (**NDCG**, **XDCG**, **Fidelity**, top-k max relevance, holes). Use it in a **parameter sweep** over chunk size, `top_k` and search mode.
> - **Retrieval** (chunk relevance), **groundedness** (no fabrication) and **response completeness** (no missing facts) cover the generation side.
> - **A/B testing**: run each variant on the same dataset with the same evaluators, compare with a significance test, then expose the winner to a share of real traffic before full rollout.

## Fine-tuning methods
tags: azure.fine-tuning
> - **SFT** (supervised fine-tuning): prompts with the desired responses; use when you can demonstrate the behaviour.
> - **DPO** (direct preference optimization): a preferred and a rejected response per prompt; use for tone or completeness preferences.
> - **RFT** (reinforcement fine-tuning): prompts plus a **grader**; use when many answers are valid and quality can be scored. Rising reward can mean the model is gaming the grader.
> - Fine-tuning doesn't replace retrieval for current facts; compare against a **baseline on held-out data**.

Training types: **Standard** (in-region, data residency), **Data zone**, **Global** (cheaper, no residency guarantee) and **Developer** (lowest cost, preemptible, for experiments).

## Training data and metrics
tags: azure.fine-tuning
> - Data is **JSONL** in chat format (`messages` with system, user and assistant roles); upload a **training** and a **validation** file.
> - Hyperparameters: `n_epochs`, `batch_size`, `learning_rate_multiplier` (start with `auto`).
> - Watch `train_loss`, `full_valid_loss` and token accuracy; a falling training loss with rising validation loss means **overfitting**.
> - Compare **checkpoints** on validation data; the last one isn't always the best.

## Synthetic data for fine-tuning
tags: azure.fine-tuning
> - Foundry **data generation** (preview) creates JSONL training data from **one reference file**: **Simple Q&A** from a PDF, Markdown or text document; **Tool use** from an **OpenAPI** 3.0 or 3.1 spec.
> - Choose 50 to 1,000 examples and an optional automatic **80/20 train-validation split**.
> - Start with a small sample and review it; remove PII from reference files; mix in real examples.
> - Use a **lower learning rate** with synthetic data to reduce overfitting, and evaluate for bias it may introduce.

## Fine-tuned models in production
tags: azure.fine-tuning
> - Evaluate a new fine-tuned model on a **Developer** deployment (24-hour lifetime, no hosting fee, no SLA) before paying for a production deployment.
> - A **Standard** fine-tuned deployment adds a **hosting charge** on top of per-token billing; delete unused deployments.
> - Cancelling a training job doesn't delete existing deployments or stop their charges.
> - Keep the training data, job ID and evaluation results with each model version; retrain when the base model retires or data changes.
