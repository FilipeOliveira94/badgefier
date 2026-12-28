---
id: azure-ai-safety
title: Responsible AI for Foundry apps and agents
platform: azure
summary: Foundry guardrails and their controls, intervention points and actions, Azure AI Content Safety APIs, governing agent tools with approvals, and auditing with traces and content credentials.
verified: 2026-12
---
Responsible AI in Foundry has three layers: **guardrails** that scan inputs, tool traffic and outputs at run time; **evaluations** that measure quality and safety before and after release (see [Evaluating and observing generative AI apps](#doc-azure-mlops-genai-quality)); and **governance** of what an agent may do.

## Guardrails and controls
tags: azure.ai-safety
> - A **guardrail** is a named set of **controls**; each control = a risk, the intervention points it scans and an action.
> - Risks: **hate**, **sexual**, **violence**, **self-harm**, **user prompt attacks** (jailbreaks), **indirect attacks** (instructions hidden in documents or tool results), **protected material** for text and for code, PII (preview), task adherence (preview).
> - Intervention points: **user input** and **output** (models and agents); **tool call** and **tool response** (agents only, preview).
> - Actions: **annotate** (models only) or **annotate and block**.
> - Models get `Microsoft.DefaultV2` by default. A **prompt agent** (without the Copilot harness) inherits its model deployment's guardrail, and its own guardrail overrides the model's. On a **hosted agent** both apply: the agent's at the agent boundary, the model's on each model call.
> - Blocking level for harm categories: **Low** blocks only high severity, **Medium** blocks medium and high, **High** blocks low, medium and high.

Blocked prompts return an error with code `content_filter` (or `contentFilter` for images); filtered completions end with `finish_reason` `content_filter`. Handle both in the app.

## Azure AI Content Safety APIs
tags: azure.ai-safety
> - **Analyze text** and **Analyze image**: hate, sexual, violence and self-harm with severity levels.
> - **Prompt Shields**: detect user prompt attacks and document (indirect) attacks before the model sees them.
> - **Groundedness detection** (preview): checks a response against supplied sources.
> - **Protected material detection**: known text such as lyrics or articles in generated output.
> - **Blocklists**: custom terms to block on top of the classifiers; **custom categories** are going away (standard was due to retire on 1 September 2026, rapid retires on 30 April 2027).

Use the standalone APIs when you need moderation outside a model call, for example on user-uploaded images before they reach a gallery, or on text that never goes to an LLM.

## Governing agent behavior
tags: azure.ai-safety, azure.ai-agents
> - Limit tools: give each agent only the tools it needs and set **`allowed_tools`** on MCP servers.
> - Require **approval**: MCP `require_approval="always"` (default) pauses with an `mcp_approval_request`; Agent Framework tools use `approval_mode="always_require"`.
> - Scan tool traffic with **tool call** and **tool response** guardrail intervention points.
> - Give each agent its own **Microsoft Entra agent identity** with least-privilege roles, and use OAuth identity passthrough when the agent must act as the user.
> - Treat tool arguments, tool output and web results as **untrusted input**; never put secrets in tool output.

Side-effecting actions (payments, deletes, emails) should need human approval or confirmation; read-only lookups can run without it.

## Multimodal safety and prompt injection in images
tags: azure.ai-safety, azure.ai-vision
> - Text inside an image (a sign, a screenshot, a scanned page) can carry **indirect prompt injection**; treat extracted text as data, not instructions.
> - Use **indirect attack** detection on content the model reads, delimit untrusted content in the prompt (spotlighting), and keep tools behind approvals.
> - **Analyze image** classifies unsafe visual content; image generation applies content filtering to prompts and outputs.
> - Brand and policy rules (prohibited symbols, logo use) can be checked with a multimodal model and a strict rubric.

## Auditing and provenance
tags: azure.ai-safety, azure.genai-observability
> - **Tracing** (OpenTelemetry into Application Insights) records every model call, tool call and decision with timing; use it as the audit trail.
> - Generated images carry **Content Credentials**: a signed **C2PA** manifest saying the image is AI generated, with the issuer and time; verify at the Content Credentials site.
> - Stored responses are kept for 30 days by default; delete them by ID when needed.
> - Agent versions are snapshotted, so you can show which instructions and tools were live at a given time.
