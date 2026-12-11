---
id: aws-ai-agents
title: Agentic AI on AWS
platform: aws
summary: What AI agents are, tools, memory, multi-agent patterns and the Model Context Protocol; Strands Agents, Amazon Bedrock AgentCore, Bedrock Agents Classic, Kiro and Amazon Quick.
verified: 2026-12
---
An **AI agent** uses a foundation model to reason about a goal, choose an action, call a **tool**, observe the result and repeat until the task is done.

## Agent concepts
tags: genai.agents, fm.design
> - Loop: **reason**, pick an **action** (tool call or retrieval), **observe** the result, repeat.
> - **Tools** are functions or APIs the agent may call; **memory** keeps context: **short-term** (current session) and **long-term** (across sessions).
> - **Workflow orchestration** fixes the steps in advance; an autonomous agent decides the steps at run time.
> - Business uses: customer service that takes actions, IT automation, research assistants, coding agents, claims processing.

Agents add value when a task needs several steps, access to live systems and decisions that depend on intermediate results. A fixed workflow is simpler and more predictable when the steps never change.

## Model Context Protocol (MCP)
tags: genai.agents
> - **MCP** is an open standard that connects AI applications to external tools and data in one common way.
> - A **host** application runs **clients**; each client connects to one **server**; servers expose **tools**, **resources** and **prompts**.
> - Build one MCP server for a system and any MCP-capable agent can use it.

MCP replaces one-off integrations per model and per tool. Servers only see the context the host gives them, which keeps a security boundary between systems.

## Multi-agent patterns
tags: genai.agents
> - Split a complex job across **specialised agents** (planner, researcher, executor, critic).
> - A **supervisor** or orchestrator agent can delegate and combine results; peer agents can also share a common memory or message channel.
> - Benefits: specialisation, parallel work, modularity. Costs: more latency, tokens and harder testing.

Common communication patterns are supervisor and workers, sequential hand-off (graph or workflow), and a swarm of peers. Strands Agents ships graph, swarm and workflow patterns.

## Building agents on AWS
tags: aws.agentcore, aws.genai-services
> - **Strands Agents**: open-source, **model-driven** SDK (Python and TypeScript); supports Bedrock and other model providers and native MCP.
> - **Amazon Bedrock AgentCore**: framework- and model-agnostic services to **deploy and operate** agents: Runtime, Memory, Gateway, Identity, Policy, Observability, Evaluations, Code Interpreter, Browser and more.
> - **Amazon Bedrock Agents** is now **Agents Classic**, closed to new customers since July 2026; AWS points new builds to Strands plus AgentCore.

| AgentCore service | What it does |
| --- | --- |
| Runtime | Serverless, session-isolated hosting for agents and tools (supports MCP and A2A) |
| Memory | Short-term and long-term memory shared across sessions |
| Gateway | Turns APIs and Lambda functions into MCP tools; connects existing MCP servers |
| Identity | Agent identity and access to tools on behalf of users (OAuth, API keys, token vault) |
| Policy | Deterministic allow or deny rules on every tool call, written in natural language or Cedar |
| Observability | Traces and metrics of agent steps (OpenTelemetry) |
| Evaluations | Scores how well agents complete tasks |

AgentCore is billed by consumption with no upfront commitment.

## Agentic tools for builders and business users
tags: aws.genai-services
> - **Kiro**: agentic coding with **specs** (requirements, design, tasks), **steering** files (project conventions) and **hooks** (actions triggered by file events). Replaces the Amazon Q Developer IDE plugins.
> - **Amazon Quick**: business users chat with agents grounded in **spaces** and knowledge bases, build dashboards (Quick Sight), deep cited reports (Quick Research) and automations (Quick Flows, Quick Automate).

Pick Kiro for software development, Amazon Quick for business knowledge work and analytics, and Strands with AgentCore for custom agents built into your own applications.
