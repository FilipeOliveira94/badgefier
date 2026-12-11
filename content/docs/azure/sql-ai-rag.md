---
id: sql-ai-rag
title: Retrieval-augmented generation (RAG) with SQL
platform: azure
summary: When to use RAG, building a prompt in T-SQL, converting rows to JSON, calling a chat model with sp_invoke_external_rest_endpoint and extracting the answer from the response.
verified: 2026-12
---
**RAG** answers a question with a language model **grounded in your own data**: retrieve the relevant rows, put them in the prompt, and let the model write the answer from that context. With SQL, every step can run in T-SQL inside the database.

## When to use RAG
tags: azure.sql-ai-rag
> - Use it when answers depend on **current or private data** the model wasn't trained on: product catalogues, orders, policies, support tickets.
> - It reduces hallucinations by telling the model to answer **only from the supplied context** and to say when the answer isn't there.
> - Prefer RAG to fine-tuning when data changes often or must respect per-user access (row-level security applies to the retrieval query).
> - Not needed for pure lookups ("order 123 status"): a plain query is cheaper and exact.

The flow: **chunk, embed, store** (ahead of time), then per question **embed the question, retrieve** (vector, full-text or hybrid search plus filters), **augment** the prompt, **generate**, **extract** the answer.

## Preparing context as JSON
tags: azure.sql-ai-rag, sql
> - Keep only the columns the model needs and the top few rows: smaller prompts cost less and stay inside the context window.
> - Convert rows with **`FOR JSON PATH`** (optionally `ROOT('products')`) or build objects with `JSON_OBJECT` and **`JSON_ARRAYAGG`**.
> - JSON keeps field names next to values, so the model can cite "price" or "stock" correctly.
> - Escape nothing by hand: build the request body with `JSON_OBJECT`/`JSON_ARRAY` or `JSON_MODIFY` rather than string concatenation.

```sql
DECLARE @context NVARCHAR(MAX) =
  (SELECT TOP (5) p.Name, p.Price, p.Description
   FROM dbo.Product AS p
   WHERE p.InStock = 1
   ORDER BY VECTOR_DISTANCE('cosine', p.Embedding, @qv)
   FOR JSON PATH);
```

## Building the prompt and calling the model
tags: azure.sql-ai-rag
> - A chat completions payload has `messages`: a **system** message (role, rules, "answer only from the context"), and a **user** message with the context JSON and the question.
> - Call it with **`sp_invoke_external_rest_endpoint`**: `@url` (chat completions URL), `@method = 'POST'` (the default), `@payload`, `@credential`, `@timeout` (default 30 s, up to 230), `@response OUTPUT`.
> - The procedure needs **`EXECUTE ANY EXTERNAL ENDPOINT`**; on SQL Server 2025 enable `external rest endpoint enabled` first.
> - Use `max_tokens` (`max_completion_tokens` in newer API versions) to cap the answer and a low `temperature` for factual answers; ask for **structured output** (JSON) when code must parse the answer.

The return value is **0** for an HTTP 2xx response and the HTTP status code otherwise; `@retry_count` (0 to 10) retries 408, 429, 500, 502, 503 and 504 responses, honouring `Retry-After` when present.

## Extracting the response
tags: azure.sql-ai-rag, sql
> - `@response` wraps the endpoint's body: `{"response": {"status": {"http": {"code": 200}}, "headers": {...}}, "result": {...}}`.
> - The chat answer is at **`$.result.choices[0].message.content`**: `JSON_VALUE(@response, '$.result.choices[0].message.content')`.
> - `JSON_VALUE` returns up to 4,000 characters; for longer text use `OPENJSON` with an `NVARCHAR(MAX)` column or `JSON_QUERY` for objects.
> - Check `$.response.status.http.code` (or the return value) before trusting the result; log failures.

When the model returns JSON (structured output), parse `message.content` again with `OPENJSON` to turn it into rows.
