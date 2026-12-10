---
id: fabric-lakehouse-tables
title: Lakehouse tables and Delta optimization in Fabric
platform: microsoft-fabric
summary: V-Order, optimize write, table maintenance, SQL endpoint sync, schemas.
verified: 2026-12
---
Fabric lakehouses store tables as Delta. Fabric adds V-Order and a table maintenance UI on top of standard Delta features (see the general Spark and Delta performance doc).

## V-Order and optimize write
tags: fabric.optimization, delta
> - **V-Order**: read-optimized Parquet layout → faster Direct Lake/SQL reads, extra write cost.
> - Apply with `OPTIMIZE t VORDER` or at write time; skip it for write-heavy staging.
> - **Optimize write** (`spark.microsoft.delta.optimizeWrite.enabled`) → fewer, larger files.

V-Order is fully Parquet-compatible; other engines read V-Ordered files normally.

## Table maintenance
tags: fabric.optimization, delta
> - Lakehouse UI runs **OPTIMIZE** (optional V-Order, Z-order) and **VACUUM** with a retention threshold.
> - Files stay Delta/Parquet.

The same commands run from notebooks: `OPTIMIZE t`, `OPTIMIZE t ZORDER BY (c)`, `OPTIMIZE t VORDER`, `VACUUM t RETAIN 168 HOURS`.

## SQL analytics endpoint
tags: fabric.optimization, fabric.troubleshooting
> - Read-only T-SQL over lakehouse Delta tables (views, functions, security allowed).
> - New tables can lag: metadata sync runs asynchronously; refresh it if needed.
> - Only Delta folders at the top level of Tables become tables.

Schema-enabled lakehouses organize tables into schemas (`sales.orders`) under Tables.
