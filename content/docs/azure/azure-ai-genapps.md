---
id: azure-ai-genapps
title: Building generative apps with Foundry models
platform: azure
summary: The Responses API and conversation state, structured outputs, reasoning models and generation parameters, model router, reflection loops and RAG inside an application.
verified: 2026-12
---
Most Foundry apps call models through the OpenAI-compatible **v1** endpoint with the OpenAI SDK, or through a client returned by the Foundry SDK. The **Responses API** is the current interface; chat completions remains available.

## Responses API and conversation state
tags: azure.ai-genapps
> - `client.responses.create(model=<deployment>, input=..., instructions=...)`; read `response.output_text`.
> - Chain turns with `previous_response_id`, or keep a **conversation** object; or resend history yourself with `store=false` (stateless).
> - Stored responses are kept **30 days** by default and can be deleted by ID; `previous_response_id` doesn't work with `store=false`.
> - **Background mode** (`background=True`) queues long tasks; poll while `queued` or `in_progress`; needs `store=true`.
> - Streaming returns `response.output_text.delta` events; errors can arrive inside the stream.

Tools in the Responses API include `function`, `code_interpreter`, `mcp` and `image_generation`.

## Structured outputs
tags: azure.ai-genapps, azure.ai-language
> - Structured outputs make the model follow a **JSON Schema**; JSON mode only guarantees valid JSON.
> - Responses API: `text.format` with `type: json_schema`, `name`, `schema`, `strict: true`. Chat completions: `response_format`.
> - Python helper: `client.responses.parse(..., text_format=MyModel)` then `response.output_parsed`.
> - Every field must be **required** (use a union with `null` for optional) and every object needs `additionalProperties: false`.
> - Not supported with parallel function calls: set `parallel_tool_calls=false`.

Keywords such as `minLength`, `pattern` or `minimum` aren't supported; validate those in code.

## Generation parameters and reasoning models
tags: azure.ai-tuning
> - Non-reasoning models: `temperature` and `top_p` control randomness (lower = more repeatable); `max_output_tokens` caps length; stop sequences end output early.
> - Reasoning models: tune **`reasoning_effort`** (for example low, medium, high); they reject `temperature`, `top_p`, penalties and `max_tokens`.
> - Cap reasoning models with `max_completion_tokens` (chat) or `max_output_tokens` (Responses); the cap includes **reasoning tokens**, which are billed as output.
> - **Developer** messages work like system messages for reasoning models.
> - `reasoning.summary` returns a summary of the reasoning; it is not guaranteed on every request.

For reasoning models give a clear goal, constraints and an output contract instead of prescribing every intermediate step.

## Model router
tags: azure.ai-tuning, azure.ai-plan
> - One deployment that sends each request to the best model in a pool; the response `model` field names the model that answered.
> - Routing modes: **Balanced** (default), **Quality**, **Cost**; you can restrict the **model subset**.
> - Billing = a routing fee per input tokens plus the chosen model's usage.
> - Effective context window = the **smallest** in the pool; unsupported optional parameters (such as `temperature` on a reasoning model) are dropped.

## Reflection, self-critique and hybrid flows
tags: azure.ai-tuning, azure.ai-orchestration
> - **Reflection**: generate, then have a model (or a second pass) critique the draft against a rubric and revise.
> - Use an **evaluator** (groundedness, relevance, task adherence) as the critic so the loop stops on a measurable score, with a maximum number of rounds.
> - **Hybrid LLM and rules**: let deterministic code handle validation, routing and calculations; call the model only where judgment is needed.
> - Chain-of-thought style prompting helps non-reasoning models on multistep tasks; reasoning models do this internally.

## RAG inside an application
tags: azure.ai-genapps, azure.rag
> - Steps: embed and index content; at query time retrieve the top chunks (hybrid plus semantic ranker for best relevance); put them in the prompt with an instruction to answer only from them and cite sources.
> - Use the **same embedding model** for indexing and queries.
> - Agents get RAG through tools (file search, Foundry IQ, Azure AI Search) instead of hand-built retrieval.
> - Measure with **groundedness**, **relevance** and **retrieval** evaluators; fabrications show up as low groundedness.

Tuning chunk size, `k` and hybrid weights is covered in [Optimizing RAG](#doc-azure-mlops-genai-optimize).
