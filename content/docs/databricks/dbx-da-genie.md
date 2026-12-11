---
id: dbx-da-genie
title: Genie Agents (formerly Genie spaces)
platform: databricks
summary: What a Genie Agent is, how to build one (data, instructions, example SQL, trusted assets), permissions and compute, distribution (links, embedding, Slack, Teams, API) and quality (monitoring, feedback, benchmarks, metadata).
verified: 2026-12
---
A **Genie Agent** (called a **Genie space** until 2026) lets business users ask questions in plain language. Genie writes **read-only SQL** against curated Unity Catalog data, runs it on a SQL warehouse and returns a table, chart or report. Analysts are the authors: they pick the data and teach Genie the business language.

## Components of a Genie Agent
tags: dbx.genie
> - **Data**: up to **50** UC tables, views or **metric views** per agent; keep it focused on one domain.
> - **Knowledge store**: table/column descriptions, **synonyms**, **join relationships**, SQL expressions, prompt matching (format assistance, entity matching). Scoped to the agent; doesn't change UC metadata.
> - **Instructions**: plain-text business rules and terms; **example SQL queries**; **SQL functions**. Up to 100 instructions (each example query and function counts).
> - **Trusted assets** = parameterized example queries and UC SQL functions verified by the author; answers that use them come from that verified logic. Users need `EXECUTE` on those functions.
> - **Common (sample) questions** appear on the landing page; **Chat mode** answers with one SQL query, **Agent mode** plans multi-step research and writes a report.

## Creating an agent and permissions
tags: dbx.genie, dbx.security
> - Author needs the Databricks SQL entitlement, **CAN USE on a pro or serverless SQL warehouse** (serverless recommended), `SELECT` on the data, and CAN EDIT on the agent (creators get CAN MANAGE).
> - Sidebar **Genie Agents > New** > pick data sources; Genie Code can suggest descriptions and example queries.
> - The author's **compute** credentials are embedded, so users don't need warehouse permissions, but **data access is checked as each user** in Unity Catalog (row filters and masks apply).
> - Agent ACLs: **CAN VIEW / CAN RUN** (use it), **CAN EDIT** (configure, run benchmarks), **CAN MANAGE** (share, review feedback, delete conversations, embed).
> - Users need **SELECT** on every UC object the agent uses.

## Distributing Genie Agents
tags: dbx.genie
> - **Share** dialog: add users or groups, then **Copy link**.
> - **Embed** in an external site as an iframe (admin sets allowed embedding surfaces; author needs CAN MANAGE; users still sign in and need data access).
> - **Channel apps**: the **Databricks Genie app for Slack** and the **Genie app for Microsoft Teams**; users sign in with their own Databricks identity, a channel can pin an agent; in public channel replies everyone sees the answer.
> - **Conversation API** to build your own chatbot or app; **Genie One** gives business users one chat across agents, dashboards and apps.
> - Published AI/BI dashboards include **Ask Genie** with a companion agent.

## Monitoring, feedback and benchmarks
tags: dbx.genie
> - **Monitor** tab lists questions and answers (filter by time, rating, user); a weekly digest shows volume, users and thumbs up/down.
> - Users rate answers ("Is this correct?" Yes / Fix it / **Request review**); feedback does **not** retrain Genie by itself; CAN MANAGE users review flagged answers.
> - **Benchmarks**: test questions with a reference **SQL answer** and/or evaluation notes (up to 500); an LLM judge rates each answer **Good** or **Bad**; rerun after every change to measure accuracy.
> - Improve with: clearer UC **table and column comments**, primary/foreign keys (saved as join relationships), example SQL for tricky questions, synonyms, and **refreshing prompt matching** when values change.
> - Keep general instructions short and non-conflicting; put narrow logic in example queries or functions.
