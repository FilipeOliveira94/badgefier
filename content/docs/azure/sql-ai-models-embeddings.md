---
id: sql-ai-models-embeddings
title: AI models and embeddings in the SQL Database Engine
platform: azure
summary: Evaluating external models, CREATE EXTERNAL MODEL, AI_GENERATE_EMBEDDINGS and AI_GENERATE_CHUNKS, choosing columns and chunk sizes, and keeping embeddings in sync with triggers, change tracking, Functions, Logic Apps, CDC, CES or Foundry.
verified: 2026-12
---
An **embedding** is a vector of numbers that represents the meaning of text (or an image). Similar meanings give vectors that are close together. SQL Server 2025, Azure SQL and SQL database in Fabric can call an embedding model from T-SQL and store the result in a `vector` column.

## Evaluating models
tags: azure.sql-ai-models
> - **Embedding models** turn content into vectors; **chat (completion) models** generate text. RAG needs both.
> - **Dimensions and size**: more dimensions can capture more nuance but cost more storage and slower search; some models accept a `dimensions` parameter to shorten vectors. Smaller models are cheaper and faster.
> - **Multilingual** models put the same meaning in different languages close together; **multimodal** models also embed or read images.
> - **Structured output**: chat models that follow a JSON schema return machine-readable answers you can parse with `OPENJSON`.

Every row and every query must use the **same embedding model** (and dimension count): vectors from different models aren't comparable. Changing the model means re-embedding everything.

## External models
tags: azure.sql-ai-models
> - **`CREATE EXTERNAL MODEL`** registers an inference endpoint: `LOCATION` (HTTPS URL), `API_FORMAT` (`Azure OpenAI`, `OpenAI`, `Ollama`, `ONNX Runtime`), `MODEL_TYPE = EMBEDDINGS`, `MODEL`, optional `CREDENTIAL` and `PARAMETERS` (JSON, for example `{"dimensions":1536}`).
> - Permissions: `CREATE EXTERNAL MODEL` or `ALTER ANY EXTERNAL MODEL` to manage it; **`GRANT EXECUTE ON EXTERNAL MODEL::name`** to use it in AI functions.
> - The credential is a **database scoped credential** named after the endpoint URL; use `IDENTITY = 'Managed Identity'` (Azure) or `HTTPEndpointHeaders` with an API key.
> - `ALTER EXTERNAL MODEL` switches endpoint or model without changing calling code; `DROP EXTERNAL MODEL` removes it.

On SQL Server 2025, enable REST calls with `sp_configure 'external rest endpoint enabled', 1`; it's on by default in Azure SQL Database and SQL database in Fabric. Local ONNX Runtime models need preview features and run on Windows only.

## Choosing what to embed and chunking
tags: azure.sql-ai-models
> - Embed the **descriptive text** users search by (title, description, review text), often concatenated with labels: `CONCAT('Name: ', Name, ' | Category: ', Category, ' | ', Description)`.
> - Keep **exact-match fields** (IDs, prices, dates, SKUs, stock) out of the embedding: filter on them with normal `WHERE` clauses.
> - **Chunk** long documents so each chunk fits the model's token limit and holds one idea; add **overlap** so sentences cut at a boundary keep context.
> - Store chunks in a child table (`DocumentId`, `ChunkOrder`, `ChunkText`, `Embedding VECTOR(n)`) so a match points back to its source row.

**`AI_GENERATE_CHUNKS(SOURCE = text, CHUNK_TYPE = FIXED, CHUNK_SIZE = n [, OVERLAP = pct] [, ENABLE_CHUNK_SET_ID = 1])`** is a table-valued function: call it with `CROSS APPLY`. It returns `chunk`, `chunk_order`, `chunk_offset`, `chunk_length` (and `chunk_set_id`). `CHUNK_SIZE` counts characters; `OVERLAP` is a percentage from 0 to 50. Compatibility level 170 is required.

## Generating embeddings
tags: azure.sql-ai-models
> - **`AI_GENERATE_EMBEDDINGS(text USE MODEL ModelName [PARAMETERS json])`** returns the vector as a JSON array that converts into a `vector` column.
> - Bulk: `UPDATE t SET Embedding = AI_GENERATE_EMBEDDINGS(t.Description USE MODEL Emb) FROM dbo.Product t WHERE t.Embedding IS NULL`.
> - Chunk and embed in one statement: `INSERT ... SELECT c.chunk, AI_GENERATE_EMBEDDINGS(c.chunk USE MODEL Emb) FROM dbo.Doc d CROSS APPLY AI_GENERATE_CHUNKS(...) c`.
> - Without an external model, call the embeddings endpoint with `sp_invoke_external_rest_endpoint` and cast `JSON_QUERY(@response, '$.result.data[0].embedding')` to `VECTOR(n)`.

Add `{"sql_rest_options":{"retry_count":3}}` to `PARAMETERS` to retry throttled (429) or transient errors. Large backfills run in batches to stay within endpoint rate limits.

## Keeping embeddings up to date
tags: azure.sql-ai-models
> - **Table trigger**: re-embed inside the write transaction; simplest, but every insert or update waits for the model call and fails if the endpoint is down.
> - **Change tracking + scheduled job**, or the **Azure Functions SQL trigger** (built on change tracking): asynchronous, batched, retries outside the transaction.
> - **CDC** or **CES** feed changes to other services (CES pushes to Event Hubs); **Logic Apps** gives a low-code workflow; **Microsoft Foundry** hosts the models and agents that consume the vectors.
> - Only re-embed when **embedded columns** change; mark rows stale (Embedding = NULL or a flag) and let a batch catch up.

| Situation | Method |
| --- | --- |
| Few writes, embeddings must be current when the transaction commits | Trigger |
| High write volume, small delay acceptable | Change tracking with a Function or scheduled batch |
| Event-driven architecture already on Event Hubs | CES |
| Need old and new values for audit as well | CDC |
