---
id: sql-ai-tsql
title: Programmability and advanced T-SQL for SQL AI developers
platform: azure
summary: Views, scalar and table-valued functions, stored procedures and triggers; CTEs, window functions, JSON functions, regular expressions, fuzzy string matching, graph MATCH, correlated subqueries and error handling.
verified: 2026-12
---
The exam expects you to read and complete T-SQL: pick the right object for a job, the right function for a string or JSON task, and the right pattern for errors and transactions.

## Views and functions
tags: azure.sql-ai-prog, sql
> - **View**: a saved `SELECT`; hides joins and columns, and can be a security boundary. `WITH SCHEMABINDING` blocks changes to the underlying tables; an **indexed view** (unique clustered index) materializes the result.
> - **Scalar function**: returns one value; SQL Server can **inline** simple scalar UDFs into the calling query (scalar UDF inlining).
> - **Inline table-valued function**: a single `RETURN (SELECT ...)`; behaves like a parameterized view and is optimized with the outer query. Row-level security predicates are inline TVFs.
> - **Multi-statement TVF**: fills a table variable step by step; more flexible but harder to optimize.

Prefer an inline TVF when you need "a view with parameters". Use `CROSS APPLY` to call a TVF once per row of another table.

## Stored procedures and triggers
tags: azure.sql-ai-prog, sql
> - **Stored procedure**: parameters (including `OUTPUT`), multiple statements, transactions and error handling; the unit apps and APIs call. `EXECUTE AS` controls the security context.
> - **DML trigger**: `AFTER` (or `INSTEAD OF` on views) `INSERT`, `UPDATE`, `DELETE`; reads the `inserted` and `deleted` pseudo-tables and fires **once per statement**, not per row.
> - **DDL trigger**: reacts to schema events such as `CREATE_TABLE`; useful for auditing or blocking changes.
> - Keep triggers short: they run inside the caller's transaction and add latency to every write.

A trigger that must handle multi-row inserts joins to `inserted` instead of reading single variables. `SET NOCOUNT ON` in procedures avoids extra row-count messages.

## CTEs, window functions and correlated queries
tags: azure.sql-ai-tsql, sql
> - **CTE** (`WITH name AS (...)`): names a subquery for one statement; a **recursive CTE** has an anchor member, `UNION ALL` and a recursive member (hierarchies, org charts); `MAXRECURSION` limits depth (default 100).
> - **Window functions** use `OVER (PARTITION BY ... ORDER BY ...)`: `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `NTILE`, `LAG`, `LEAD`, running `SUM` with a frame (`ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`).
> - **Correlated subquery**: the inner query references the outer row (`WHERE EXISTS (SELECT 1 ... WHERE i.CustomerId = o.CustomerId)`); it is logically evaluated per outer row.
> - `ROW_NUMBER` gives unique numbers; `RANK` leaves gaps after ties; `DENSE_RANK` does not.

Latest row per key: `ROW_NUMBER() OVER (PARTITION BY key ORDER BY updated DESC)` in a CTE, then filter `rn = 1`.

## JSON functions
tags: azure.sql-ai-tsql, sql
> - Read: `JSON_VALUE` (scalar), `JSON_QUERY` (object or array), `OPENJSON` (rows, with a `WITH` schema), `JSON_PATH_EXISTS`, `ISJSON`.
> - Search: **`JSON_CONTAINS(doc, value, path)`** returns 1 when the value is found at the path (use `[*]` for arrays); it can use a JSON index.
> - Build: `JSON_OBJECT('k':v)`, `JSON_ARRAY(...)`, and the aggregates **`JSON_ARRAYAGG`** (supports `ORDER BY`) and **`JSON_OBJECTAGG`**; `FOR JSON PATH` formats a whole result set.
> - NULL handling: `JSON_OBJECT` defaults to **NULL ON NULL**, `JSON_ARRAY` and `JSON_ARRAYAGG` to **ABSENT ON NULL**; add `RETURNING json` to get the json type.

`JSON_VALUE` returns at most 4,000 characters by default; use `JSON_QUERY` or `OPENJSON` for long values or fragments.

## Regular expressions
tags: azure.sql-ai-tsql, sql
> - Scalar: **`REGEXP_LIKE`** (true or false, needs compatibility level **170**), `REGEXP_REPLACE`, `REGEXP_SUBSTR`, `REGEXP_INSTR`, `REGEXP_COUNT`.
> - Table-valued: **`REGEXP_MATCHES`** (one row per match with `match_id`, positions and captured groups) and **`REGEXP_SPLIT_TO_TABLE`** (`value` and `ordinal`).
> - Flags: `c` case-sensitive (the default), `i` case-insensitive, `m` multi-line, `s` dot matches newline.
> - `REGEXP_LIKE` works in `WHERE` and in **CHECK constraints**; it can seek an index only when the pattern starts with `^`.

Regex functions ignore collation rules, so add the `i` flag when you need case-insensitive matching.

## Fuzzy string matching
tags: azure.sql-ai-tsql, sql
> - **`EDIT_DISTANCE(a, b [, max])`**: number of inserts, deletes, substitutions and transpositions between two strings (0 = identical).
> - **`EDIT_DISTANCE_SIMILARITY`** and **`JARO_WINKLER_SIMILARITY`**: 0 (no match) to 100 (identical).
> - **`JARO_WINKLER_DISTANCE`**: a 0 to 1 distance that favours strings sharing the same **prefix**; good for names.
> - Use them to find typos and near-duplicates (customer names, product titles); they need Windows or binary collations.

Fuzzy functions compare characters; vector search compares meaning. "Jon Smyth" vs "John Smith" is a fuzzy problem, "laptop bag" vs "notebook sleeve" a semantic one.

## Graph queries
tags: azure.sql-ai-tsql
> - Create `NODE` tables (entities) and `EDGE` tables (relationships with `$from_id` and `$to_id`).
> - Query with **`MATCH`** in the `WHERE` clause: `MATCH(Person1-(Knows)->Person2)`; each node or edge alias appears in `FROM`.
> - **`SHORTEST_PATH`** with `FOR PATH` finds transitive paths of arbitrary length.
> - Use graph tables when relationships are many-to-many and queried by traversal (recommendations, fraud rings, bill of materials).

## Error handling and transactions
tags: azure.sql-ai-tsql, sql
> - Wrap work in **`BEGIN TRY ... END TRY BEGIN CATCH ... END CATCH`**; read `ERROR_NUMBER()`, `ERROR_MESSAGE()`, `ERROR_LINE()` in the CATCH block.
> - In CATCH, check **`XACT_STATE()`**: -1 means the transaction is uncommittable and must be rolled back; 1 means it is still committable.
> - **`THROW`** re-raises the original error (or a custom one, number 50000 or higher); prefer it to `RAISERROR` for new code.
> - **`SET XACT_ABORT ON`** rolls back the whole transaction on most run-time errors; recommended in procedures that open transactions.

A deadlock victim gets error **1205**; retry logic for it belongs in the CATCH block or in the application.
