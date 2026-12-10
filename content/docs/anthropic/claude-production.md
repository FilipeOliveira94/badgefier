---
id: claude-production
title: Running Claude applications in production
platform: anthropic
summary: Errors and retries, rate limits, streaming failures, Message Batches, prompt caching, model routing, latency, and what to log for observability.
verified: 2026-12
---
Production Claude systems fail in predictable ways: **429** (your limits), **529** (temporary overload), **5xx** (server), and **errors inside a stream**. Design retries, budgets and telemetry around them, and use caching and batching to control cost.

## Errors and retries
tags: claude.reliability, claude.incident
> - **429 `rate_limit_error`**: you hit RPM/ITPM/OTPM or a spend cap; honor **`retry-after`** when present.
> - **529 `overloaded_error`**: temporary API overload; retry with exponential backoff and jitter, consider a fallback model.
> - **500 `api_error`**, **504 `timeout_error`**: retry with backoff; **4xx** request errors (400/401/403/404/413) are not fixed by retrying.
> - Every response carries a **`request-id`** header; log it for support and tracing.
> - A stream can fail **after HTTP 200**: the error arrives as an SSE `error` event, and the SDK does **not** retry it.

Retry only idempotent work, cap attempts, and add jitter so many clients don't retry in lockstep. For tool calls with side effects (payments, emails), use idempotency keys so a retried step doesn't repeat the action.

## Rate limits
tags: claude.reliability, claude.cost
> - Limits per model class: **RPM**, **ITPM** (input tokens/min), **OTPM** (output tokens/min), replenished continuously (token bucket).
> - **Cached reads don't count toward ITPM**; `input_tokens` and `cache_creation_input_tokens` do.
> - OTPM counts tokens actually generated, not `max_tokens`.
> - Headers: `anthropic-ratelimit-{requests,input-tokens,output-tokens}-{limit,remaining,reset}`.

Use the remaining/reset headers to throttle proactively (client-side queues), rather than waiting for 429s.

## Message Batches
tags: claude.cost, claude.reliability
> - **50%** of standard prices; up to **100,000 requests or 256 MB** per batch.
> - Most finish within an hour; batches that don't finish within **24 hours expire**.
> - Results downloadable for **29 days**; result types: `succeeded`, `errored`, `canceled`, `expired` (the last three aren't billed).

Use batches for offline, latency-tolerant work: evals, backfills, nightly classification. Resubmit only the `errored`/`expired` items.

## Prompt caching
tags: claude.cost
> - Mark prefixes with `cache_control`; default TTL **5 minutes** (refreshed on hit), optional **1 hour**.
> - Writes cost **1.25×** (5 min) or **2×** (1 h) of input price; reads cost **0.1×** or less.
> - Up to **4 breakpoints**; prefix order is **tools → system → messages**.
> - Changing tool definitions invalidates everything after them; changing `tool_choice` invalidates only messages.
> - Check `cache_creation_input_tokens` and `cache_read_input_tokens` in `usage` to confirm hits.

Put stable content first (tools, system prompt, long documents) and variable content last. Prompts shorter than the model's minimum cacheable length are processed without caching and without an error.

## Cost and latency engineering
tags: claude.cost
> - Route easy, high-volume steps (classification, routing, screening) to a smaller model; keep the strongest model for hard reasoning.
> - Stream responses to cut perceived latency; cache long shared prefixes to cut time to first token and cost.
> - Bound output with `max_tokens` and concise formats; batch anything that can wait.
> - Track cost per request from `usage` (input, output, cache write, cache read).

## Observability
tags: claude.observability
> - Log per request: `request-id`, model, latency, `stop_reason`, and all `usage` fields.
> - Trace agent runs as spans: each model call and each tool call, with inputs/outputs (redacted).
> - Alert on error rate by type (429 vs 529 vs 5xx), latency percentiles, cost per task and cache hit rate.
> - Claude Code can export usage metrics and events with **OpenTelemetry**.

Watch `stop_reason`: `max_tokens` means truncated output; `refusal` means the model declined; `tool_use` means your loop must run a tool and continue.
