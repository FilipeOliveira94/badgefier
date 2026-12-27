---
id: azure-ai-orchestration
title: Multi-agent orchestration with Microsoft Agent Framework
platform: azure
summary: Agents versus workflows, orchestration patterns (sequential, concurrent, handoff, group chat, Magentic), human-in-the-loop tool approval, and the retirement of Foundry portal workflows and prompt flow.
verified: 2026-12
---
**Microsoft Agent Framework** is the open-source SDK (.NET and Python, Go in preview) for agents and multi-agent workflows. It is the direct successor of **Semantic Kernel** and **AutoGen**. Python: `pip install agent-framework`.

## Agents versus workflows
tags: azure.ai-orchestration
> - Use an **agent** for open-ended or conversational tasks where the model plans and picks tools.
> - Use a **workflow** when steps are well defined, order must be explicit, or several agents and functions must coordinate.
> - If a plain function can do the task, write the function instead of an agent.
> - Building blocks: tools, MCP clients, middleware, **sessions** for conversation state and **context providers** for memory.

Agent Framework agents can run on Foundry models through the Responses API, and code-first agents can be deployed to Foundry as **hosted agents**.

## Orchestration patterns
tags: azure.ai-orchestration
> - **Sequential**: agents run one after another, each building on the previous output (draft → review → polish).
> - **Concurrent**: agents run in parallel on the same input; results are combined (several expert opinions).
> - **Handoff**: an agent passes control to another based on context (triage → billing specialist).
> - **Group chat**: agents share one conversation, coordinated by a manager that picks the next speaker.
> - **Magentic**: a manager agent plans and dynamically coordinates specialised agents for open-ended tasks.

Multi-agent designs cost more tokens and latency than a single agent; split work only when roles, tools or permissions differ.

## Human in the loop
tags: azure.ai-orchestration, azure.ai-safety
> - Mark a tool with `@tool(approval_mode="always_require")` (Python) or wrap it in `ApprovalRequiredAIFunction` (.NET).
> - A run then returns **`user_input_requests`** instead of calling the tool.
> - Reply with `request.to_function_approval_response(True or False)` in a user `Message` on the **same session**, and repeat until no requests remain.
> - Workflows can also pause for request info (a question to a person) before continuing.

Use approvals for actions with side effects; keep read-only tools automatic so the agent stays usable.

## Retiring designers: Foundry workflows and prompt flow
tags: azure.ai-orchestration, azure.foundry-prompts
> - The Foundry portal **workflow** designer (preview: sequential, group chat and human-in-the-loop templates, Power Fx expressions) was retired on **1 December 2026**; calls to such a workflow return HTTP 410.
> - Where to go: **Agent Framework** (reuses the workflow's **YAML**, deployed as a hosted agent), **Azure Logic Apps** (keeps a visual designer) or **A2A** endpoints (one agent simply calls another).
> - **Prompt flow** is unavailable from **20 April 2027**; migrate flows to Agent Framework.

New multi-step designs should start in Agent Framework code or declarative YAML.
