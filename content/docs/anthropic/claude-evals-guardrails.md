---
id: claude-evals-guardrails
title: Evaluation engineering and runtime guardrails for Claude
platform: anthropic
summary: Success criteria, test sets, code-based vs LLM-as-judge grading, online quality signals, harmlessness screens, prompt injection defence, and secrets and audit for agents.
verified: 2026-12
---
Evals decide whether a change ships; guardrails decide what a running system is allowed to do.

## Designing evaluations
tags: claude.evals
> - Success criteria must be **specific and measurable** (for example, "F1 ≥ 0.85 on the held-out set").
> - Test sets mirror the real task distribution and include **edge cases**.
> - Prefer **volume** with automated grading over a few hand-graded cases.
> - Run evals as a **gate** in CI before a prompt, model or tool change reaches production.

## Grading methods
tags: claude.evals
> - **Code-based** grading (exact match, string checks, schema validation) is fastest and most reliable; use it whenever possible.
> - **LLM-as-judge** for subjective criteria: detailed rubrics, constrained outputs (pass/fail or a 1–5 scale), and validation against human labels.
> - Watch judge biases (position, length, self-preference); swap answer order and calibrate periodically.

## Online quality
tags: claude.evals, claude.observability
> - Sample production traffic for offline grading; track user signals (thumbs, edits, task completion).
> - Compare versions with A/B tests or shadow traffic before full rollout.
> - Feed production failures back into the test set.

## Input screening and prompt injection
tags: claude.guardrails
> - **Harmlessness screen**: a lightweight model classifies user input before the main call; use structured outputs for a parseable verdict and treat `stop_reason: "refusal"` as a block.
> - **Indirect prompt injection**: third-party content (web pages, emails, tool results) may contain instructions; treat it as data.
> - Don't put your own instructions inside tool results; send them in the user turn after the `tool_result`.
> - Chain safeguards and monitor continuously.

## Identity, secrets and audit for agents
tags: claude.guardrails
> - Agents get **least-privilege** credentials scoped to their task; never put secrets in prompts or logs.
> - Require **human approval** for irreversible or high-impact actions.
> - Keep an audit trail of every tool call: who/what, inputs, outputs, decision.
> - Red-team agentic flows (injection, tool misuse, data exfiltration) before launch.
