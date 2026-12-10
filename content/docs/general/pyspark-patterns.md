---
id: pyspark-patterns
title: PySpark transformation patterns
platform: general
summary: Dedup, nulls, arrays, window functions and aggregation snippets.
verified: 2026-12
---
Most transformation questions are "which snippet does X". These are the patterns that recur.

## Deduplication
tags: pyspark
> - Keep the **latest row per key**: `row_number()` partitioned by key, ordered by timestamp desc, keep 1.
> - `dropDuplicates(['id'])` keeps an arbitrary row.
> - `distinct()` only removes fully identical rows.

```
w = Window.partitionBy('order_id').orderBy(F.col('updated_at').desc())
latest = df.withColumn('rn', F.row_number().over(w)).filter('rn = 1').drop('rn')
```

## Missing values
tags: pyspark
> - `fillna({'qty': 0, 'region': 'Unknown'})` sets per-column defaults.
> - `dropna()` removes rows; flag first with `isNull()` if you must track data quality.

```
df = (df.withColumn('email_missing', F.col('email').isNull())
        .fillna({'email': 'unknown', 'qty': 0}))
```

## Arrays, windows and aggregates
tags: pyspark
> - One row per array element → `explode('items')`.
> - Previous/next row → `lag()` / `lead()` over a partitioned, ordered window.
> - Multiple aggregates → `groupBy(...).agg(F.sum(...), F.count('*'))`.

| Task | Code |
| --- | --- |
| One row per array item | `df.select('id', F.explode('items').alias('item'))` |
| Previous value per key | `F.lag('value').over(Window.partitionBy('k').orderBy('ts'))` |
| Running total | `F.sum('amt').over(Window.partitionBy('k').orderBy('ts').rowsBetween(Window.unboundedPreceding, 0))` |
| Aggregate | `df.groupBy('country').agg(F.sum('rev').alias('rev'), F.count('*').alias('n'))` |
| Read CSV fast | `spark.read.option('header', True).schema(s).csv(path)` |
| Struct field | `F.col('payload.temp')` |
| JSON string to struct | `F.from_json('raw', schema)` |
