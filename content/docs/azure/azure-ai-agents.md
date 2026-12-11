---
id: azure-ai-agents
title: Building agents with Foundry Agent Service
platform: azure
summary: Prompt, voice and hosted agents, agent definitions and versions, function calling, MCP tools and approvals, built-in tools and toolboxes, agent memory, publishing and agent identity.
verified: 2026-12
---
**Foundry Agent Service** hosts and scales agents. An agent is a model plus **instructions** plus **tools**; the service runs the tool loop, keeps conversations and traces each step. Apps talk to agents through the **Responses API** on the project endpoint.

## Agent types
tags: azure.ai-agents
> - **Prompt agents**: defined by configuration only (model, instructions, tools) in the portal, SDK, REST or `azd`.
> - **Voice-based prompt agents**: real-time voice through **Voice Live** over WebSocket.
> - **Hosted agents**: your own code (Agent Framework, LangGraph, other SDKs) packaged as a **container image** in Azure Container Registry; each gets its own **Entra agent identity**.
> - Calling the Responses API directly without an agent resource is an **ephemeral agent**: the definition lives only in app code.

Choose hosted agents when you need custom code or frameworks, custom protocols, CPU and memory control or long-running stateful work. Hosted agents scale per session (each session in its own sandbox).

## Defining and running a prompt agent
tags: azure.ai-agents
> - `project.agents.create_version(agent_name=..., definition=PromptAgentDefinition(model=..., instructions=..., tools=[...]))`.
> - Each create makes a new **version**; versions are snapshotted for compare and rollback.
> - `project.get_openai_client(agent_name=...)`, then `openai.conversations.create()` and `openai.responses.create(conversation=..., input=...)`.
> - Instructions should state the agent's **role, goal, rules, tool-use guidance and output format**.

Publishing turns an agent into a managed resource with a stable endpoint that can be shared to Microsoft Teams, Microsoft 365 Copilot or the Entra Agent Registry.

## Function calling
tags: azure.ai-agents, azure.ai-agent-tools
> - Define `FunctionTool(name, description, parameters=<JSON schema>, strict=True)`.
> - The model returns a `function_call` item (`call_id`, `name`, `arguments`); **your app runs the function**.
> - Return a `function_call_output` item with the same `call_id` in the same conversation.
> - Runs **expire 10 minutes** after creation: return outputs before then, or start slow work asynchronously and return a status.
> - Handle all calls in one response and send every output in a single request.

The portal can run agents that have function tools but can't edit function definitions; use the SDK or REST.

## MCP tools and approvals
tags: azure.ai-agent-tools
> - `MCPTool(server_label=..., server_url=..., require_approval=..., allowed_tools=[...], project_connection_id=...)`.
> - `require_approval`: `"always"` (default), `"never"`, or per-tool lists such as `{"never": ["search"]}`.
> - Approval flow: output item `mcp_approval_request` → app sends `mcp_approval_response` with `approval_request_id` and `approve` in the **same conversation**.
> - Only **remote** MCP endpoints are supported; host a local server (for example on Container Apps or Functions) to use it.
> - Keep credentials in a **project connection** (key headers, OAuth, managed identity, user Entra token), not in code.

Set `allowed_tools` explicitly; an empty or missing list allows every tool the server exposes. Non-streaming MCP calls time out after 100 seconds.

## Built-in tools and toolboxes
tags: azure.ai-agent-tools
> - **File search**: vector store over uploaded files (chunks of 800 tokens with 400 overlap by default; one vector store per agent; up to 10,000 files per store).
> - **Foundry IQ** (Azure AI Search): existing enterprise indexes and knowledge bases.
> - **Web search**: public web with `url_citation` annotations; domain-restricted search uses **Grounding with Bing Custom Search**.
> - **Code interpreter**: runs Python in a sandbox for calculations, files and charts.
> - Others: OpenAPI, A2A, browser automation, computer use, image generation, SharePoint, Fabric data agent, Azure Functions.
> - A **toolbox** curates tools once and exposes them through a single **MCP-compatible endpoint** with central credentials and governance.

Function calling can't go in a toolbox because the client executes it.

## Agent memory
tags: azure.ai-agents
> - Foundry **memory** (preview) is long-term memory across sessions, stored as items in a **memory store**.
> - Types: **user profile**, **chat summary**, **procedural**; extraction, consolidation and retrieval are managed for you.
> - Attach the **memory search tool** to a prompt agent; set `scope` to `{{$userId}}` to separate memories per caller automatically.
> - Needs a chat model and an **embedding** model deployment; supports delete per item and a default TTL.
> - Limits: 100 scopes per store, 10,000 memories per scope, no virtual network integration.

## Monitoring and evaluating agents
tags: azure.ai-agents, azure.genai-observability
> - **Agent tracing** shows each model call, tool call and decision; connect Application Insights to the project.
> - Agent evaluators: **intent resolution**, **task adherence**, **task completion**, **tool call accuracy**.
> - Error analysis: filter traces for failed tool calls, long latency or low evaluator scores, then fix instructions, tool descriptions or schemas.
> - Continuous evaluation samples production traffic; alerts fire on drops.
