---
id: sql-ai-search
title: Full-text, vector and hybrid search in SQL
platform: azure
summary: Choosing full-text, semantic vector or hybrid search; full-text indexes and CONTAINSTABLE; the vector type, VECTOR_DISTANCE, VECTOR_NORMALIZE and VECTORPROPERTY; exact (ENN) vs approximate (ANN) search with DiskANN vector indexes and VECTOR_SEARCH; hybrid search with reciprocal rank fusion.
verified: 2026-12
---
**Full-text search** finds documents that contain the words (or their forms); **vector search** finds documents that mean something similar; **hybrid search** runs both and merges the ranked lists.

## Choosing a search approach
tags: azure.sql-ai-search
> - **Full-text**: exact terms, product codes, names, jargon, Boolean and proximity queries; no model needed.
> - **Vector (semantic)**: paraphrases, synonyms, natural-language questions, cross-language matches with a multilingual model.
> - **Hybrid**: both kinds of queries in one box (for example "waterproof jacket SKU-4411"); usually the best general relevance.
> - Add ordinary `WHERE` filters (price, stock, tenant) to any of them.

## Full-text search
tags: azure.sql-ai-search
> - Create a **full-text catalog** and a **full-text index** on character columns; the table needs a **unique, single-column, non-nullable key index**.
> - Predicates `CONTAINS` (exact words, phrases, `"prefix*"`, `NEAR`, `FORMSOF(INFLECTIONAL, ...)`) and `FREETEXT` (meaning-style matching of all forms) go in `WHERE`.
> - Rowset functions **`CONTAINSTABLE`** and **`FREETEXTTABLE`** return `[KEY]` and **`RANK`**; join `[KEY]` back to the table and order by `RANK DESC`.
> - Stopwords are ignored; queries are case-insensitive; the index is populated asynchronously (change tracking `AUTO` by default).

## Vector data and functions
tags: azure.sql-ai-search
> - **`VECTOR(n)`** stores `n` float32 values (up to **1,998** dimensions); `VECTOR(n, float16)` halves storage and allows up to **3,996**. Values are written and read as JSON arrays.
> - Size estimate: about 4 bytes per dimension for float32 (1,536 dimensions is about 6 KB per row) and 2 bytes for float16.
> - **`VECTOR_DISTANCE('cosine' | 'euclidean' | 'dot', v1, v2)`**: cosine distance is 0 (same direction) to 2 (opposite); `dot` returns the **negative** dot product, so smaller is always more similar.
> - **`VECTOR_NORM(v, 'norm2')`**, **`VECTOR_NORMALIZE(v, 'norm2')`** (unit length, so dot product equals cosine similarity) and **`VECTORPROPERTY(v, 'Dimensions' | 'BaseType')`**.

Vector columns can't be keys, can't have `CHECK` or `DEFAULT` constraints, can't use B-tree or columnstore indexes and can't live in memory-optimized tables.

## Exact (ENN) vs approximate (ANN) search
tags: azure.sql-ai-search
> - **Exact** k-nearest neighbour (kNN or ENN): `SELECT TOP (k) ... ORDER BY VECTOR_DISTANCE(...)`; perfect results, cost grows with rows. Recommended up to about **50,000 vectors** (after filters).
> - **Approximate** (ANN): a **DiskANN vector index** returns near-perfect neighbours much faster; quality is measured as **recall** (1 = same as exact).
> - **`CREATE VECTOR INDEX ix ON dbo.T(Embedding) WITH (METRIC = 'cosine', TYPE = 'DiskANN')`**: base table only, at least **100 rows** with non-null vectors, metric must match the query.
> - Latest-version indexes allow `INSERT`, `UPDATE`, `DELETE` and `MERGE` (maintained in the background); older versions made the table read-only. `TRUNCATE TABLE` isn't allowed while the index exists.

Vector indexes and `VECTOR_SEARCH` are GA in Azure SQL Database, SQL database in Fabric and Managed Instance (Always-up-to-date) and **preview** in SQL Server 2025 (`PREVIEW_FEATURES = ON`).

## VECTOR_SEARCH
tags: azure.sql-ai-search
> - Table-valued function: `VECTOR_SEARCH(TABLE = dbo.T AS t, COLUMN = Embedding, SIMILAR_TO = @qv, METRIC = 'cosine') AS r`; it adds a **`distance`** column.
> - Current syntax: **`SELECT TOP (10) WITH APPROXIMATE ... ORDER BY r.distance`** (ascending only); the older `TOP_N` argument is deprecated.
> - `WHERE` predicates are applied **during** the search (iterative filtering) with latest-version indexes, so filtered queries still return k rows.
> - The optimizer can fall back to exact search; the **`FORCE_ANN_ONLY`** hint forces the index. `VECTOR_SEARCH` can't be used inside a view.

Monitor indexes with `sys.vector_indexes` and `sys.dm_db_vector_indexes`.

## Hybrid search and reciprocal rank fusion
tags: azure.sql-ai-search
> - Run a full-text query (`CONTAINSTABLE` or `FREETEXTTABLE` with `RANK`) and a vector query (`VECTOR_SEARCH` or `VECTOR_DISTANCE`) for the same request.
> - Number each result list with `ROW_NUMBER()` (rank 1 = best), then **fuse**: RRF score = sum over lists of **1 / (k + rank)**, with k commonly **60**.
> - RRF uses **ranks, not raw scores**, so it doesn't need full-text `RANK` and cosine distance on the same scale.
> - A document missing from one list just gets no contribution from it; order by the fused score descending.

```sql
WITH ft AS (SELECT [KEY] AS id, ROW_NUMBER() OVER (ORDER BY RANK DESC) AS r
            FROM CONTAINSTABLE(dbo.Product, Description, @terms, 50)),
     vs AS (SELECT TOP (50) Id AS id,
              ROW_NUMBER() OVER (ORDER BY VECTOR_DISTANCE('cosine', Embedding, @qv)) AS r
            FROM dbo.Product ORDER BY VECTOR_DISTANCE('cosine', Embedding, @qv))
SELECT TOP (10) COALESCE(ft.id, vs.id) AS id,
       ISNULL(1.0/(60 + ft.r), 0) + ISNULL(1.0/(60 + vs.r), 0) AS rrf
FROM ft FULL OUTER JOIN vs ON ft.id = vs.id
ORDER BY rrf DESC;
```

## Evaluating search performance
tags: azure.sql-ai-search
> - Measure **relevance** (recall against exact search, precision of the top results) and **latency** separately.
> - Compare ANN results with an exact `VECTOR_DISTANCE` query on a sample to estimate recall.
> - Check the execution plan: whether the vector index is used, and whether filters run before or after the vector step.
> - Shrink vectors (fewer dimensions, float16) or pre-filter to cut cost; deduplicate identical vectors before indexing.
