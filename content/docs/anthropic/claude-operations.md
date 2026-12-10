---
id: claude-operations
title: Operating Claude at scale (sessions, fallback, identity, fleet policy)
platform: anthropic
summary: Agent SDK sessions, memory tool, programmatic tool calling, refusals and server-side fallback, platform parity, data residency, cache diagnostics, workload identity federation, MCP authorization, agent eval concepts and Claude Code fleet governance.
verified: 2026-12
---
Operational topics that sit on top of the basics in "Running Claude applications in production": how agent state survives restarts, how refusals differ from errors, what changes between platforms, and how an organization governs Claude Code across many developers and pipelines.

## Agent SDK sessions and the memory tool
tags: claude.agents
> - **continue** picks the most recent session in the directory; **resume** takes a specific **session ID**; **fork_session** copies history into a new session and leaves the original unchanged.
> - Sessions store the **conversation, not files**: use file checkpointing to revert edits. Session files are **local to the machine**; use a session store adapter to resume on another host.
> - The **memory tool** is **client-side**: your handler stores `/memories` files; validate paths against **traversal**.
> - Pair **compaction** (server summary of old turns) with memory for facts that must survive exactly.

Capture `session_id` from the result message (present on success and error results). After `error_max_turns` or `error_max_budget_usd`, resume with a higher limit instead of starting over. In Python, `ClaudeSDKClient` tracks the session across several queries in one process.

The memory tool (`memory_20250818`, name must be `memory`, no input schema, no beta header) supports view, create, str_replace, insert, delete and rename. The API adds a protocol telling Claude to view its memory directory first. Your handler should cap file sizes, expire stale files, strip sensitive data and reject paths that resolve outside the memory root. For multi-session coding, an initializer session writes a progress log and feature checklist; later sessions read them, work one feature at a time and mark it done only after end-to-end verification.

Context editing clears old tool results or thinking by rule; compaction replaces older turns with a summary Claude writes on the server.

## Tool search and programmatic tool calling
tags: claude.agents, claude.cost
> - **Tool search**: mark tools `defer_loading: true`; keep the **3–5 most used** tools loaded; regex variant takes patterns, **BM25** takes natural language.
> - Not worth it under about **10 tools** or when every tool is used on every request. A deferred tool can't carry `cache_control`.
> - **Programmatic tool calling**: Claude calls tools from code execution; **intermediate results stay out of context**. Best for fan-out and filtering, not strictly sequential single calls.
> - `allowed_callers` shapes how a tool is presented; it is **not a security boundary**.

Tool search returns 5 tools per search by default and supports up to 10,000 deferred tools. With programmatic tool calling, a paused call is continued by sending only `tool_result` blocks plus the **container ID** and the same `tools`; a result that takes more than about 4 minutes raises a `TimeoutError` in Claude's code. Strict tools, forced `tool_choice` and MCP connector tools aren't supported for programmatic calls, and it isn't ZDR eligible.

## Refusals and server-side fallback
tags: claude.incident, claude.reliability, claude.observability
> - A refusal is **HTTP 200** with `stop_reason: "refusal"` and `stop_details` (category, explanation). Error-code monitoring misses it.
> - **Don't resend the identical request to the same model**; retry on another model. `reasoning_extraction` needs a prompt change instead.
> - `fallbacks` (beta) triggers **only on refusals**, never on 429/529/5xx. Explicit lists hold **up to three** allowed models, tried in order.
> - Track `usage.iterations` entries of type `fallback_message`; fallback credit offsets the cache miss on the fallback model.

Discard partial output from a mid-stream refusal. After a fallback, later turns are sticky-routed to the fallback model for about an hour (best-effort). `fallbacks` isn't supported in Message Batches (items return errored) or on Bedrock, and it doesn't carry over to model calls made inside tool execution. Branch on `stop_reason` or `stop_details.type`, never on the explanation text, and emit a metric per refusal.

## Errors, limits and tenants in detail
tags: claude.reliability, claude.incident, claude.cost
> - SDKs retry **2 times** by default (3 attempts): connection errors, timeouts, **408, 409, 429, 5xx**, and they obey `x-should-retry`.
> - **402** `billing_error`, **409** `conflict_error`. A spend-cap 429 has `error.details.error_code` `enforced_spend_limit_reached`; a limit **you** set returns **400**.
> - **Ramp limits** return 429 below your per-minute limits when usage jumps; rise about one step per minute. Batches aren't ramp-limited.
> - **Workspaces** can have their own rate and spend limits; org limits still apply. `anthropic-workspace-id` shows which one a request used.

For long requests, stream (or use `messages.stream(...).get_final_message()` for one Message) rather than a non-streaming call with a huge `max_tokens`. The `tokens` rate-limit headers show the most restrictive limit in effect.

## Platform parity and data residency
tags: claude.reliability, claude.cost
> - **Bedrock** needs an **inference profile ID** (`global.`, `us.`, `eu.`…); regional profiles cost **10%** more than global.
> - Not on Bedrock: Files API, Message Batches, server tools, programmatic tool calling, server-side fallback, **automatic (top-level) caching** — use explicit breakpoints.
> - `inference_geo: "us"` pins inference to the US at **1.1x**; workspaces can restrict `allowed_inference_geos`. Workspace geo controls **storage**, not inference.
> - Response `usage.inference_geo` records where inference ran.

`inference_geo` is supported on Claude 4.6 and later models; older models return 400. On Bedrock, Google-managed Vertex and Foundry, region comes from the endpoint instead.

## Cache diagnostics and mid-conversation changes
tags: claude.cost, claude.observability
> - Send `diagnostics: {"previous_message_id": <last id>}` every turn; the response's `cache_miss_reason` names the **first divergence**: `model_changed`, `system_changed`, `tools_changed`, `messages_changed`.
> - `previous_message_not_found` is **inconclusive**, not proof of a change.
> - Invalidation runs tools → system → messages: changing **tools** invalidates everything; **tool_choice** or images invalidate only messages.
> - On supported models, add instructions mid-conversation with a **`role: "system"` message** instead of editing `system`.

Total input = `cache_read_input_tokens + cache_creation_input_tokens + input_tokens`. Changing top-level effort can invalidate the cache, so hold it constant within a conversation. For Message Batches with shared context, use the 1-hour cache.

## Workload identity and MCP authorization
tags: claude.guardrails
> - **Workload identity federation** swaps static API keys for short-lived tokens: an IdP JWT (GitHub OIDC, AWS, GCP, Entra, Kubernetes…) is exchanged for a token bound to a **service account**.
> - A **federation rule** binds an issuer and claim conditions to a service account; each token is scoped to **one workspace** (`workspace_id` needed when a rule covers several).
> - A leftover `ANTHROPIC_API_KEY` **wins over federation**; JWTs with `jti` are single-use (`jti_reused`).
> - MCP over HTTP: OAuth 2.1 with **PKCE**, Protected Resource Metadata via `WWW-Authenticate` on 401, the **`resource`** parameter, tokens only in the `Authorization` header.

MCP servers return 401 for missing or invalid tokens, 403 for insufficient scope and 400 for malformed requests. Dynamic Client Registration is recommended so clients get IDs without manual setup. A proxy that uses a static client ID must get user consent for each dynamically registered client (confused deputy). Stdio servers take credentials from the environment instead.

## Evaluating agents
tags: claude.evals
> - **pass@k**: at least one of k trials succeeds; **pass^k**: all k succeed (consistency). 75% per trial → about 42% for pass^3.
> - **Capability** evals start low; **regression** evals sit near 100%; passing capability tasks graduate into regression.
> - **Saturation** → add harder tasks. Near-0% everywhere → suspect the task or grader. Prove solvability with a **reference solution**.
> - Isolate trials in clean environments; test when a behavior should **and shouldn't** happen; read transcripts.

Start with 20–50 tasks from real failures. A well-specified task gets the same verdict from two domain experts. Give LLM judges an "Unknown" option and recalibrate them against human labels when the judge model changes. Coding agents: deterministic tests. Conversational agents: end-state checks plus a simulated user. Research agents: groundedness, coverage and source quality. You always evaluate the harness and the model together.

## Governing a Claude Code fleet
tags: claude.fleet, claude.guardrails
> - Managed policy: `managed-settings.json` plus **`managed-settings.d/`** drop-ins; an unparseable file stops Claude Code from starting.
> - MCP: `managed-mcp.json` for exclusive control (empty map disables MCP); **`allowedMcpServers` + `allowManagedMcpServersOnly`** for an approved catalog; match by **serverUrl/serverCommand**, not serverName.
> - Gateways: `allowedProviders: ["customEndpoint"]` plus `ANTHROPIC_BASE_URL` in managed `env`; keep the gateway forwarding new features.
> - Share skills, hooks and MCP servers through a **plugin marketplace** (`.claude-plugin/marketplace.json`).

Worktrees: `claude --worktree <name>` creates `.claude/worktrees/<name>` on branch `worktree-<name>`; `.worktreeinclude` copies gitignored files such as `.env`; `isolation: worktree` isolates subagents; `-p` runs don't clean up their worktrees.

Code Review (Team and Enterprise, not with ZDR) posts findings and a check run but doesn't approve or block by itself; it reads `REVIEW.md` from the base branch; levels Quick, Standard, Deep set cost. The GitHub Action runs in automation mode when given a `prompt`, requires write access from human actors, and can use workload identity federation; fork PRs don't get secrets and scheduled workflows run only from the default branch. Cloud scheduled tasks run at most hourly, push to `claude/` branches and treat `/fire` text as untrusted data. Hooks: `allowManagedHooksOnly` limits hooks to managed ones; a Stop hook exiting 2 keeps Claude working; set `onFailure: "block"` to make a PreToolUse hook fail closed.

Telemetry: prompts are redacted unless `OTEL_LOG_USER_PROMPTS=1`; `OTEL_LOG_TOOL_DETAILS=1` adds MCP server and tool names; traces need `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` and `OTEL_TRACES_EXPORTER`; repositories can't redirect exporters; `otelHeadersHelper` supplies short-lived collector credentials.
