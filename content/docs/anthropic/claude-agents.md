---
id: claude-agents
title: Agent architecture and agent fleets with Claude
platform: anthropic
summary: Workflows vs agents, orchestrator-worker multi-agent systems, durable state, context and memory, MCP in production, retrieval grounding, and running Claude Code agents for software delivery.
verified: 2026-12
---
Use the simplest pattern that works: a single call, then a fixed workflow, and only then an autonomous agent. Every extra agent adds cost, latency and failure modes.

## Choosing an architecture
tags: claude.agents
> - **Workflows** (prompt chaining, routing, parallelization) when steps are known in advance.
> - **Agents** (model decides tools and steps in a loop) when the path can't be predicted.
> - **Orchestrator-worker**: a lead agent splits work and spawns subagents with **separate context windows**, then synthesizes.
> - Multi-agent systems use many more tokens; reserve them for broad, parallelizable work.

## Durable execution and state
tags: claude.agents, claude.reliability
> - Long runs need **checkpoints**: persist the conversation/state after each step so a crash resumes instead of restarting.
> - Make tool side effects **idempotent** (idempotency keys) so resumed steps don't repeat actions.
> - Bound loops: max iterations, budgets, timeouts; escalate to a human when exceeded.

## Context and memory
tags: claude.agents
> - Context is finite: keep only what the next step needs; summarize or **compact** older turns.
> - Give subagents focused instructions and return condensed results to the orchestrator.
> - Persist durable facts outside the context (files, a memory tool) and retrieve them when needed.

## Retrieval and grounding
tags: claude.reliability
> - Combine semantic embeddings with lexical **BM25**, then **rerank**; add chunk context before embedding (**contextual retrieval**) to cut failed retrievals.
> - Ask for answers grounded in quoted sources; the **citations** feature returns spans from provided documents.
> - Let the model say "I don't know" when sources don't contain the answer.

## MCP in production
tags: claude.reliability, claude.guardrails
> - MCP servers expose **tools, resources and prompts**; transports are **stdio** (local process) and **streamable HTTP** (remote).
> - Version tool schemas and roll out changes gradually; a changed tool definition also invalidates prompt caches.
> - Give each server the least privilege it needs and authenticate remote servers.

## Agent fleets for software delivery
tags: claude.fleet
> - **Headless Claude Code**: `claude -p` with `--output-format json` or `stream-json`; `--json-schema` for structured output; JSON results include cost.
> - Restrict tools with `--allowedTools` and permission rules; `--permission-mode dontAsk` denies anything that would prompt.
> - `--bare` skips hooks, CLAUDE.md, MCP and skills discovery for reproducible CI runs.
> - Run parallel agents in **separate git worktrees**; verify their output with tests and review before merging.
> - Organization-wide config: **managed settings** override user and project settings; share team settings in `.claude/settings.json`.

Hooks enforce policy deterministically: a `PreToolUse` hook that exits with code **2** blocks the tool call and returns its stderr to Claude; other non-zero exits don't block. Claude Code GitHub Actions run Claude on pull requests and issues.
