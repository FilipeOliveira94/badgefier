---
id: dbx-pro-security
title: Security, privacy and compliance on Databricks
platform: databricks
summary: Least-privilege grants, ABAC policies with governed tags, data classification, anonymization and pseudonymization techniques, PII handling in pipelines, and GDPR-style deletion with deletion vectors and VACUUM.
verified: 2026-12
---
Compliance questions combine three layers: **who may see what** (grants, ABAC), **what the data looks like** (masking, pseudonymization) and **how long it exists** (retention and purge).

## Least privilege in Unity Catalog
tags: dbx.security, dbx.governance
> - Grant to **groups**, at the narrowest level that works; reading needs `USE CATALOG` + `USE SCHEMA` + `SELECT`.
> - `BROWSE` lets users discover objects and metadata without reading data.
> - `MANAGE` lets a non-owner manage grants, rename or drop an object; `ALL PRIVILEGES` does not include `MANAGE` or `EXTERNAL USE SCHEMA`.
> - `EXECUTE` on functions; `READ VOLUME` / `WRITE VOLUME` on volumes; `MODIFY` for DML (fine-grained `INSERT`/`UPDATE`/`DELETE` in Beta).
> - Production jobs run as a **service principal**; workspace objects (jobs, notebooks, warehouses) have their own ACLs such as CAN VIEW, CAN RUN, CAN MANAGE.

## ABAC policies
tags: dbx.security, dbx.governance
> - `CREATE POLICY p ON CATALOG|SCHEMA|TABLE ... ROW FILTER f | COLUMN MASK m TO principals EXCEPT principals FOR TABLES WHEN has_tag_value(...) MATCH COLUMNS has_tag('pii') AS c ON COLUMN c`.
> - A policy on a catalog or schema applies to **every current and future** table below it whose tags match.
> - Needs `MANAGE` (or ownership) on the object plus `EXECUTE` on the UDF; the UDF is a UC function.
> - Assigning a **governed tag** needs `ASSIGN` on that tag in addition to `APPLY TAG`.
> - `EXCEPT` exempts principals (e.g. a compliance group) who then see raw data.

## Data classification
tags: dbx.privacy, dbx.governance
> - Enable per catalog; a serverless agent scans tables and detects sensitive classes (emails, phone numbers, card numbers...).
> - Results in `system.data_classification.results`; **automatic tagging** (off by default) applies governed classification tags on later scans.
> - Pair with ABAC policies so new PII columns are masked as soon as they are tagged.
> - AI-generated comments should not be relied on to detect PII.

## Anonymization and pseudonymization
tags: dbx.privacy
> - **Hashing** (`sha2(concat(salt, email), 256)`): deterministic, joinable, irreversible; salt it to resist dictionary attacks.
> - **Tokenization**: replace the value with a random token and keep the mapping in a separate, tightly secured table; reversible only by those with access to the map.
> - **Suppression**: drop or null the attribute entirely.
> - **Generalization**: reduce precision (birth date to year, ZIP to prefix, exact age to band).
> - Pseudonymized data is still personal data; deleting the token map entry is a way to break the link for one person.

**PII in pipelines**: detect or tag PII at bronze, mask or pseudonymize while building silver (the same function in batch and streaming code), and keep raw PII only in a restricted table. `ai_mask` can mask named entities in free text.

## Retention and erasure (GDPR)
tags: dbx.privacy, delta
> - Delete from **bronze first**, then propagate to silver and gold; drive it from a table of deletion requests and `MERGE ... WHEN MATCHED THEN DELETE` for bulk deletes.
> - With **deletion vectors**, `DELETE` only marks rows: run `REORG TABLE ... APPLY (PURGE)` and then **`VACUUM`** to remove the data files.
> - Old versions stay readable by time travel until `VACUUM` removes files past the retention (default **7 days**).
> - Streaming readers of a table with deletes need `skipChangeCommits`, and downstream tables must be cleaned separately; materialized views handle source deletes on refresh.
> - Delete from upstream systems too (Kafka, files, source databases).
