---
id: aws-ml-genai-data
title: Preparing data for generative AI on AWS
platform: aws
summary: Embeddings, text pre-processing, chunking for RAG, masking sensitive data and preparing datasets for fine-tuning, continued pre-training and distillation.
verified: 2026-12
---
Generative AI adds new data preparation work: documents must be parsed and chunked for retrieval, text must be converted to embeddings, sensitive values must be removed before they reach a model, and customization datasets need a strict JSON Lines format.

## Embeddings
tags: aws.ml-genai-data
> - An **embedding model** turns text or images into vectors so that similar meaning gives nearby vectors.
> - Titan Text Embeddings V2 outputs **256, 512 or 1,024** dimensions; smaller vectors cost less to store and search, larger ones keep more detail.
> - Use the **same embedding model** for documents and queries; changing it means re-embedding the corpus.
> - Multimodal embedding models place images and text in one space for cross-modal search.

The vector index dimension is fixed when you create it and must match the model. Embedding computation is billed per input token, so re-embedding a large corpus is a real cost: embed only changed documents on refresh.

## Text pre-processing
tags: aws.ml-genai-data
> - **Tokenization** splits text into model tokens; token counts drive context limits and cost.
> - Normalize text (encoding, whitespace, boilerplate) before chunking or training.
> - **Domain-specific augmentation**: paraphrases, synonym swaps or synthetic examples for rare classes.
> - Remove near-duplicates so a model does not over-learn repeated passages.

## Chunking documents for RAG
tags: aws.ml-genai-data, aws.vector
> - **Default chunking**: about 300 tokens, respecting sentence boundaries.
> - **Fixed-size**: you set max tokens per chunk and an **overlap percentage**.
> - **Hierarchical**: small child chunks are matched, then replaced with their larger **parent** chunk for context.
> - **Semantic**: splits where meaning changes (buffer size, breakpoint percentile); uses a model, so it costs more.
> - **No chunking**: each file is one chunk; pre-split files yourself or use a custom Lambda transformation.

Choose small chunks for precise fact lookup and larger or hierarchical chunks when answers need surrounding context. Attach **metadata** (source, date, department) to each document so retrieval can filter on it; Bedrock Knowledge Bases read metadata from a `.metadata.json` file next to each source document. Advanced parsing (foundation model or Bedrock Data Automation parsers) extracts tables and figures from PDFs before chunking.

## Masking, redacting and anonymizing data
tags: aws.ml-genai-data, aws.ml-security
> - **Amazon Comprehend** detects and redacts PII entities in text; **Comprehend Medical** handles health data.
> - **Amazon Transcribe** can redact PII in transcripts.
> - **Glue** has a Detect PII transform for ETL jobs; **Amazon Macie** discovers sensitive data in S3.
> - **Bedrock Guardrails** sensitive information filters block or mask PII in prompts and responses at run time.

Mask before data enters training sets, knowledge bases or logs. Prefer tokenization or pseudonymization when records still need to be joined later.

## Data for FM customization
tags: aws.ml-genai-data
> - Bedrock fine-tuning data is **JSON Lines** in S3: `prompt` and `completion` pairs, or a conversational `messages` format.
> - **Continued pre-training** uses unlabeled domain text to teach vocabulary and facts.
> - **Distillation**: you supply prompts (or reuse **invocation logs**); a teacher model generates responses used to fine-tune a smaller student.
> - **Reinforcement fine-tuning** uses prompts plus a reward function (Lambda) instead of labeled answers.

Keep a held-out validation file, remove duplicates and contradictory answers, and check that examples match the target output style.

## Validating AI training data
tags: aws.ml-genai-data, aws.ml-dataquality
> - Validate each **prompt-response pair**: required fields present, valid JSON, within token limits.
> - Screen content for toxicity, PII and copyrighted or confidential text before training.
> - Check label consistency: the same prompt should not have conflicting answers.
> - Sample and review a subset by hand before an expensive customization job.
