---
id: aws-ai-genai
title: Generative AI fundamentals on AWS
platform: aws
summary: Tokens, embeddings, chunking, transformers and diffusion models; the foundation model lifecycle; strengths, limits and business metrics of generative AI; AWS generative AI services and their cost tradeoffs.
verified: 2026-12
---
Generative AI uses large pre-trained **foundation models** (FMs) to produce new content from a prompt. The exam tests the vocabulary, when generative AI is the right tool, and which AWS service to pick.

## Core concepts
tags: genai.concepts
> - **Token**: the unit a model reads and writes (a word, part of a word or punctuation); limits and prices are counted in tokens.
> - **Embedding**: a numeric **vector** that captures meaning, so similar items sit close together; powers semantic search and RAG.
> - **Chunking**: splitting long documents into pieces that fit the **context window** before embedding them.
> - **Transformer** LLMs use self-attention to weigh every token against the others; **diffusion** models create images by removing noise step by step; **multimodal** models handle more than one data type.

| Concept | One-line meaning |
| --- | --- |
| Foundation model | Large model pre-trained on broad data, adaptable to many tasks |
| Context window | Maximum tokens (prompt plus response) a model can handle at once |
| Vector store | Database that stores embeddings and finds the nearest ones |
| Prompt engineering | Writing inputs that steer a model toward the output you want |
| Hallucination | Fluent output that is false or not supported by the sources |

Typical use cases: summarisation, chat assistants, translation, code generation, customer service agents, search, recommendations, and image, audio or video generation.

## Foundation model lifecycle
tags: genai.concepts, fm.customize
> - **Data selection**, **model selection**, **pre-training**, **fine-tuning**, **evaluation**, **deployment**, **feedback**.
> - Pre-training from scratch is the most expensive step; most organisations start from an existing FM.

Feedback from users and evaluations flows back into prompt changes, retrieval improvements or further fine-tuning.

## Token pricing and context engineering
tags: genai.concepts, aws.bedrock-cost
> - On-demand FM inference is billed per **input token** and per **output token**; output tokens usually cost more.
> - Longer prompts and longer answers raise **cost** and **latency**; set a maximum output length.
> - **Context engineering**: choosing what goes into the limited context window (instructions, retrieved facts, memory, tool results) so the model has what it needs and nothing more.

Context engineering techniques include retrieving only relevant chunks, summarising old conversation turns, giving each agent its own narrow context, and caching repeated prompt prefixes (**prompt caching**). Accuracy can fall as the context grows, so more context is not always better.

## Strengths and limitations
tags: genai.limits
> - Advantages: **adaptability** to many tasks, **responsiveness**, natural **conversation**, fast **content generation**.
> - Disadvantages: **hallucinations**, limited **interpretability**, **inaccuracy**, **nondeterminism** (same prompt, different answers).
> - Selection factors: model type and **modality**, performance, capabilities, constraints, **compliance**, **cost**, **latency**, model size and complexity.

Business value metrics for generative AI: **ROI**, **efficiency** (time saved), **conversion rate**, **average revenue per user**, **customer lifetime value**, accuracy and cross-domain performance. Choose metrics that match the goal of the application.

## AWS services for generative AI
tags: aws.genai-services
> - **Amazon Bedrock**: fully managed, serverless access to FMs from Amazon and other providers through one API, plus Knowledge Bases, Guardrails, evaluations, Prompt Management and customization.
> - **SageMaker AI** and **SageMaker JumpStart**: deploy, fine-tune or train models with infrastructure control.
> - **Amazon Quick**: agentic workspace for business users (chat agents, spaces, Quick Sight dashboards, Quick Research, Quick Flows and Quick Automate).
> - **Kiro**: agentic IDE that turns prompts into **specs**, then code, docs and tests. **Strands Agents**: open-source SDK for building agents. **Amazon Bedrock AgentCore**: services to run and operate agents.

Advantages of managed AWS generative AI services: low barrier to entry, no infrastructure to manage, faster time to market, pay-as-you-go cost, and AWS security and compliance controls (IAM, encryption, private connectivity, audit logging).

## Cost and capacity tradeoffs
tags: aws.bedrock-cost
> - **On-demand**: pay per token, no commitment; service tiers **Flex** (cheapest, may be throttled), **Standard**, **Priority** (lowest latency, most expensive).
> - **Batch inference**: about **50% lower** price than on-demand for large, non-urgent jobs.
> - **Provisioned Throughput** (reserved model units, hourly): guaranteed capacity for steady high volume; also used to serve many custom models.
> - **Cross-Region inference** improves availability; **prompt caching** cuts the cost of repeated context; smaller or **distilled** models cut cost and latency.

Custom models add training cost (tokens times epochs) and monthly storage. Regional coverage matters: not every model is in every Region, and data residency rules may limit where you can run inference.
