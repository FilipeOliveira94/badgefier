---
id: stream-processing
title: Stream processing concepts
platform: general
summary: Window types, watermarks, output modes and checkpoints, independent of engine.
verified: 2026-12
---
Streaming questions usually hinge on two things: which **window** groups the events, and how the engine handles **late data** and restarts.

## Window types
tags: streaming
> - **Tumbling**: fixed, back to back, no overlap ("per 5 minutes").
> - **Hopping**: fixed size, starts every hop, overlaps ("last 5 min, every 1 min").
> - **Sliding**: evaluated when events occur over the preceding length.
> - **Session**: closes after a gap of inactivity.
> - **Snapshot**: events with the same timestamp.

| Window | Shape | Stem cue | Spark | KQL |
| --- | --- | --- | --- | --- |
| Tumbling | Fixed size, no overlap; each event in one window | "count per 5 minutes" | `window('ts','5 minutes')` | `bin(ts, 5m)` |
| Hopping | Fixed size, new window every hop; overlap | "last 5 minutes, recalculated every minute" | `window('ts','5 minutes','1 minute')` | No single operator; build from `bin` + range |
| Sliding | Output when events arrive, covering the preceding length | "at every event, how many in the previous 5 minutes" | `window` with a short slide | No single operator |
| Session | Groups events separated by less than a timeout | "per user until 10 minutes idle" | `session_window('ts','10 minutes')` | `row_window_session()` |
| Snapshot | Events sharing the same timestamp | "events that occur at the same time" | group by timestamp | `summarize by ts` |

## Late data and watermarks
tags: streaming
> - A **watermark** says how late an event may arrive and still be counted.
> - It bounds the state the engine keeps; later events are dropped.
> - Spark: `.withWatermark('event_time', '10 minutes')` before the windowed aggregation.

Event time (when it happened) differs from processing/ingestion time (when the engine saw it). Windowed aggregations by event time need a watermark so the engine knows when a window is final.

## Output modes, triggers, checkpoints
tags: streaming
> - **Append**: only new final rows (needs a watermark for aggregations).
> - **Complete**: the whole result table every trigger.
> - **Update**: only rows that changed.
> - **Checkpoint location** = exactly-once resume after a restart.
> - `availableNow` trigger: process everything pending, then stop.

| Setting | Options |
| --- | --- |
| Output mode | append, complete, update |
| Trigger | `processingTime='1 minute'`, `availableNow=True`, continuous (experimental) |
| Upserts | `foreachBatch(fn)` where `fn` runs a MERGE per micro-batch |
| Restart safety | `checkpointLocation` per query; never share between queries |

## Choosing a streaming engine
tags: streaming
> - No-code ingestion and routing → managed event-stream service.
> - Low-latency ad-hoc analytics over telemetry → time-series/log store (e.g. KQL).
> - Custom code, ML, MERGE into tables → Spark structured streaming.

The same pattern appears on every platform: a managed streaming ingestion service, an analytics store optimized for time series, and a general-purpose code engine.
