---
id: dbx-pro-code
title: Python projects, dependencies, UDFs and tests on Databricks
platform: databricks
summary: Structuring Python code for bundles, serverless environments and dependency failures, choosing compute, UDF types (SQL, Python, pandas, Unity Catalog), and unit/integration tests with PySpark testing utilities.
verified: 2026-12
---
Production code on Databricks should look like any Python project: a package, tests, pinned dependencies and a deployment definition. Notebooks become thin entry points.

## Project layout for bundles
tags: dbx.code, dbx.cicd
> - Typical bundle project: `databricks.yml`, `resources/` (job and pipeline YAML), `src/<package>/` (code), `tests/`, `pyproject.toml`.
> - The `artifacts` mapping builds a **wheel** (`type: whl`, `build: ...`); a job task uses `python_wheel_task` with `package_name` and `entry_point`, plus the wheel under `libraries`.
> - Keep transformations as **pure functions** `(DataFrame, ...) -> DataFrame` in modules so they can be imported by notebooks, pipelines and tests.
> - Changed package code in a serverless job is only picked up when you **bump the version**.

## Serverless environments and dependencies
tags: dbx.code, dbx.platform
> - Serverless notebooks and jobs install libraries from an **environment**: base environment + version + dependency list (requirements-style lines, wheels from `/Workspace` or `/Volumes`, `-r requirements.txt`).
> - **Pin the environment version** for repeatable job runs; unpinned tasks use the latest version at creation.
> - Not on serverless: **init scripts**, compute policies, compute-scoped environment variables.
> - Common failures: installing **PySpark** (or a library depending on it) breaks the session; native wheels for the wrong CPU architecture (runs may be `x86_64` or `aarch64`) - prefer pure-Python wheels; private packages need `index-url`/`extra-index-url` or an admin-configured default repository.
> - **High memory** (32 GB instead of 16 GB) raises REPL memory, not Spark memory, and costs more DBUs.

On classic compute, libraries come from cluster or task libraries and init scripts; conflicts with runtime-bundled versions show in the Libraries tab and driver logs.

## Choosing compute for a workload
tags: dbx.code, dbx.platform
> - **Serverless jobs**: no cluster config; **performance-optimized** mode (default) starts fast, **standard** mode tolerates a few minutes of startup for fewer DBUs.
> - **Classic job compute** when you need init scripts, specific instance types, GPUs or dedicated access mode features.
> - Lakeflow pipelines: serverless gives incremental materialized view refresh and enhanced autoscaling.
> - Serverless usage policies add tags for cost attribution.

## UDF types
tags: dbx.code, pyspark
> - Prefer **built-in functions** and **SQL UDFs**; Python UDFs pay serialization to a Python worker.
> - **pandas UDFs** (vectorized, Arrow) can be far faster than row-at-a-time Python UDFs.
> - **Unity Catalog functions** (`CREATE FUNCTION cat.sch.f(...) RETURNS ... LANGUAGE PYTHON|SQL`) are governed (`EXECUTE`), reusable from notebooks, jobs and SQL warehouses; session UDFs live only in one SparkSession.
> - **Batch UC Python UDFs** process many rows per call; UDTFs return rows (table functions).
> - Row filters, column masks and ABAC policies use UC SQL functions.

## Unit and integration tests
tags: dbx.code, dbx.testing, pyspark
> - `pyspark.testing.assertDataFrameEqual(actual, expected)` compares rows (row order ignored by default; `rtol`/`atol` for floats).
> - `assertSchemaEqual(actual_schema, expected_schema)` compares `StructType`s - catch a silent type change.
> - Write transformations as functions and chain them with `df.transform(fn)`; test each function on small, fake DataFrames, never on production data.
> - To test a workflow on the real rows of a production table, run it on a **shallow clone**: it copies only metadata, reads the source's data files, and changes to it don't affect the source. A deep clone copies the data too.
> - Use a pytest fixture that creates one SparkSession per test session.
> - Integration tests run the deployed job or pipeline in a test target (e.g. `databricks bundle run -t test`) against test catalogs, and check outputs.

Run unit tests in CI on every pull request; run integration tests after deploying to a non-production target.
