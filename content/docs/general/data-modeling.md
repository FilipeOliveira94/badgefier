---
id: data-modeling
title: Dimensional modeling
platform: general
summary: Star schemas, slowly changing dimensions, surrogate keys and late-arriving data.
verified: 2026-12
---
Dimensional models split data into **facts** (events with measures) and **dimensions** (descriptive context). Exams test which SCD type to use, how keys are generated and how to handle data that arrives out of order.

## Star schema
tags: modeling
> - Facts hold measures and foreign keys; dimensions hold descriptive attributes.
> - **Denormalize** snowflaked hierarchies (category → subcategory → product) into one dimension.
> - Grain first: decide what one fact row represents before adding columns.

A star schema keeps one join between each dimension and the fact table, which is simpler for users and faster for BI engines. Snowflaking (normalized dimensions) saves little space and adds joins. Bridge tables are only for genuine many-to-many relationships.

## Slowly changing dimensions
tags: modeling
> - **Type 1**: overwrite in place, no history.
> - **Type 2**: new row per change with a **surrogate key** and valid-from / valid-to (plus IsCurrent).
> - **Type 3**: a "previous value" column, limited history.
> - Type 0: never changes.

| Type | History | Implementation |
| --- | --- | --- |
| 0 | None, value fixed | Insert only |
| 1 | None | MERGE update matched attributes |
| 2 | Full | Expire current row (valid_to, IsCurrent = 0), insert new row with new surrogate key |
| 3 | One previous value | Extra column such as `previous_city` |

Facts linked to a Type 2 dimension must use the surrogate key of the row **valid at the transaction date**, not the current row.

## Surrogate keys
tags: modeling, pyspark
> - Surrogate keys are meaningless integers owned by the warehouse.
> - In Spark: `max_existing_key + row_number()` over an ordered window.
> - `monotonically_increasing_id()` is unique but not consecutive.

```
w = Window.orderBy('business_key')
new = new_rows.withColumn('sk', F.row_number().over(w) + F.lit(max_key))
```

Warehouses with IDENTITY columns can generate keys natively; hashes of business keys are deterministic but can collide and aren't compact.

## Late-arriving data
tags: modeling, loading
> - **Late-arriving dimension**: insert an *inferred member* (business key + placeholder attributes), then update it when details arrive.
> - **Late-arriving facts**: reprocess the affected window/partition.
> - Never drop facts because the dimension row is missing.

An "Unknown" member (key -1) is acceptable for facts whose dimension value is genuinely absent, but not for values that will arrive later, because those facts would never be re-linked.
