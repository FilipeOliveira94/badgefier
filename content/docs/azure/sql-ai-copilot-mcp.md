---
id: sql-ai-copilot-mcp
title: AI-assisted SQL development with GitHub Copilot, Copilot in Fabric and MCP
platform: azure
summary: GitHub Copilot in the MSSQL extension and SSMS, Copilot for SQL database in Fabric, instruction files, model and MCP tool choices, MCP server endpoints and the security impact of AI-assisted tools.
verified: 2026-12
---
AI assistants write and run T-SQL with **your** connection and permissions. The exam asks how to turn them on, how to steer them (instructions, models, tools) and what that means for security.

## GitHub Copilot in VS Code and SSMS
tags: azure.sql-ai-aitools
> - VS Code needs the **MSSQL extension**, the **GitHub Copilot** and **Copilot Chat** extensions, a Copilot subscription and a sign-in; schema-aware chat needs an **active database connection**.
> - **`@mssql`** chat participant (ask mode) reads schema metadata and puts it in the prompt; **agent mode** calls the extension's tools (connect, list databases, run query) without a mention; **plan mode** writes a plan before DDL.
> - **Inline completions** (ghost text) come straight from the model and **don't see your schema**.
> - In agent mode, the **Tools** menu controls which tools (including MCP tools) it may call, and the choice is kept for later chats; the MSSQL tools are picked up automatically.

Agent mode uses the same connection and credentials as the MSSQL extension: it adds no permissions, and it can do anything that login can do. Tools that change things ask for confirmation.

## Copilot in Fabric for SQL database
tags: azure.sql-ai-aitools
> - Features: **code completion**, **Fix** and **Explain** quick actions, and a **chat pane** for natural language to T-SQL.
> - Requires a paid capacity (**F2 or higher**, or **P1 or higher**); trial capacities aren't supported.
> - A Fabric admin turns on the tenant setting **"Users can use Copilot and other features powered by Azure OpenAI"**; for a capacity outside the US and the EU data boundary, also the setting that lets data be **processed outside the capacity's geographic region**. Settings can be scoped to **security groups** or delegated to capacity admins.
> - Copilot sees the **schema, not the data**, and doesn't run queries by itself in the portal.

## Instruction files
tags: azure.sql-ai-aitools
> - **Repository-wide**: `.github/copilot-instructions.md` (SSMS needs the option to load it turned on in Tools, Options).
> - **Scoped**: `.github/instructions/<name>.instructions.md` with an **`applyTo`** glob in front matter (for example `**/*.sql`); one file per language or domain.
> - **SSMS user level**: `copilot-instructions.md` in the user profile folder, combined with the repository file.
> - Write short, declarative rules: naming conventions, required audit columns, "never use SELECT *", schema-qualify objects.

Instruction files are context, not enforcement: review generated code, and keep real rules in constraints, code analysis and pull request checks.

## MCP servers and endpoints
tags: azure.sql-ai-aitools, azure.sql-ai-integ
> - **Model Context Protocol (MCP)** exposes tools to an agent; VS Code lists servers (stdio command or HTTP URL) in MCP configuration files: `.mcp.json` at the workspace root for new setups, or the older `.vscode/mcp.json`.
> - **SQL MCP Server** is part of **Data API builder** (1.7 and later): tools such as `describe_entities`, `read_records`, `create_record`, `update_record`, `delete_record`, `execute_entity` and `aggregate_records`, served at **`/mcp`** over HTTP or with `dab start --mcp-stdio`.
> - It doesn't generate SQL from natural language and doesn't run DDL: it works on configured **entities** with role permissions.
> - Fabric offers MCP servers too (Fabric MCP, data agents, API for GraphQL through a local MCP server), authenticated with Microsoft Entra.

Turn off DML tools per entity with `"mcp": { "dml-tools": false }`; expose a stored procedure as a named tool with `"custom-tool": true`.

## Security impact of AI-assisted tools
tags: azure.sql-ai-aitools, azure.sql-ai-security
> - Prompts can include **schema metadata** and, through agent tools, **query results**; inline completions see only open files.
> - The assistant acts with the **connected login's permissions**: connect with a least-privilege, non-production login when exploring.
> - Review and approve tool calls and generated scripts; never paste secrets or connection strings into prompts or instruction files.
> - GitHub Copilot doesn't store prompts or use them for training; Copilot in Fabric prompts aren't used to train foundation models.

An MCP server should expose only the entities and actions an agent needs, behind authentication; read-only roles are the safest default.
