---
id: dbx-pro-streaming
title: Production Structured Streaming on Databricks
platform: databricks
summary: Stateful streaming for the professional exam - watermarks, output modes, stateful operators and RocksDB, foreachBatch and idempotent writes, checkpoints, Kafka sources, and when to pick Structured Streaming over Lakeflow pipelines.
verified: 2026-12
---
Professional questions about streaming rarely ask for syntax alone. They describe a stream that grows state, duplicates rows after a restart or drops late events, and ask which setting or pattern fixes it.

## Watermarks and late data
tags: dbx.streaming, streaming
> - `withWatermark("event_time", "10 minutes")` lets Spark **drop old state** once the watermark (newest event time seen minus the delay) passes it.
> - Records inside the threshold are always processed; later records **may** be dropped (not guaranteed either way).
> - With several input streams the global watermark follows the **slowest** stream by default (`spark.sql.streaming.multipleWatermarkPolicy = min`); `max` lowers latency but drops data from slower streams.
> - `dropDuplicatesWithinWatermark` deduplicates within the threshold; plain `dropDuplicates` without a watermark keeps every key in state forever.

Shorter delay = less state and lower latency, but less tolerance for late events. Pick the delay from how late real data arrives, not from how fast you want results.

**Stream-stream joins**: inner joins should have a watermark on both sides (and ideally a time-range condition) so state can be cleaned; **outer joins require** watermarks, and unmatched rows (with nulls) are emitted only after the threshold passes.

## Output modes
tags: dbx.streaming, streaming
> - **Append** (default): emit a row only when it can no longer change; with a windowed aggregation that means after the watermark passes the window, so output is delayed by at least the delay.
> - **Update**: emit rows changed in this trigger; they may change again.
> - **Complete**: rewrite the whole result each trigger; only for aggregations; state is never dropped.
> - **Stream-stream joins support append only.** The Delta sink supports append and complete, **not update**: for update-style results, `MERGE` inside `foreachBatch`.

## Stateful operators and the state store
tags: dbx.streaming, streaming
> - Stateful operators: streaming aggregations, `distinct`/`dropDuplicates`, stream-stream joins and custom logic (`transformWithState`, the successor to `flatMapGroupsWithState`/`applyInPandasWithState`).
> - Databricks recommends the **RocksDB** state store with **changelog checkpointing** for stateful queries.
> - Shuffle partitions for a stateful query are fixed when the checkpoint is created; up to Databricks Runtime 17.3 LTS, changing them needs a new checkpoint. From 18 LTS, set `spark.sql.streaming.stateStore.partitions` and restart: the query (RocksDB state store) repartitions its state and keeps the checkpoint.
> - Chaining several stateful operators (e.g. a windowed aggregation feeding a join) works in **append** mode only.

Unbounded state (no watermark on an aggregation, dedup or join) is the classic cause of growing micro-batch duration and memory pressure.

## foreachBatch and idempotent writes
tags: dbx.streaming, streaming
> - `foreachBatch(fn)` calls `fn(batch_df, batch_id)` per micro-batch: use it for **MERGE upserts**, writing to sinks without streaming support, or several outputs.
> - It is **at-least-once**: after a failure a batch can be replayed.
> - For Delta targets make writes idempotent with the `txnAppId` + `txnVersion` (= `batch_id`) write options; change `txnAppId` if you start a new checkpoint (batch ids restart at 0).
> - Writing several sinks inside one `foreachBatch` serialises them; separate streaming writers run in parallel.

Check `batch_df.isEmpty()` before expensive work. `foreachBatch` does not work with continuous processing mode (use `foreach` there).

## Checkpoints and restarts
tags: dbx.streaming, streaming
> - **One checkpoint location per query**, never shared; it stores offsets, commits, state and the query id.
> - Commit records + replayable sources + idempotent sinks give **exactly-once** results.
> - Safe changes on restart: adding/removing filters, rate limits, trigger interval.
> - Not allowed: changing the number or type of sources, the subscribed topics/paths, or stateful logic (grouping keys, aggregates, state schema).
> - Deleting the checkpoint or pointing to a new path restarts from scratch (reprocessing per `startingOffsets`/source options).

Put checkpoints in a Unity Catalog volume or external location dedicated to that stream.

## Kafka and message-bus sources
tags: dbx.streaming, dbx.ingest, streaming
> - `spark.readStream.format("kafka")` with `kafka.bootstrap.servers` and one of `subscribe`, `subscribePattern` or `assign`.
> - `key` and `value` arrive as **binary**: `cast("string")`, then `from_json`, or `from_avro`.
> - SQL: the `read_kafka` table-valued function, for streaming tables and Lakeflow pipelines.
> - Monitor lag with `avgOffsetsBehindLatest` / `maxOffsetsBehindLatest` in the query progress.
> - Authenticate with a Unity Catalog **service credential** (`databricks.serviceCredential`) or SASL/SSL.

Writing to Kafka needs a `value` column; idempotent producer writes are on by default in recent runtimes.

## Structured Streaming or Lakeflow pipelines?
tags: dbx.streaming, dbx.pipelines
> - **Lakeflow pipelines** (Spark Declarative Pipelines): declarative tables, managed dependencies, retries, expectations, `AUTO CDC`, event log; recommended for most new ETL.
> - **Structured Streaming in a job**: full control - custom `foreachBatch` logic, arbitrary sinks, custom state with `transformWithState`, fine-grained trigger and checkpoint handling.
> - Open-source Apache Spark Declarative Pipelines shares streaming tables, materialized views, append flows and sinks with Lakeflow pipelines; **expectations**, the queryable event log and continuous mode are Lakeflow additions.
