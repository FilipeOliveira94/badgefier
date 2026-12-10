---
id: gcp-streaming
title: Pub/Sub, Dataflow and streaming on Google Cloud
platform: gcp
summary: Pub/Sub subscriptions, ordering, dead-letter topics and replay; Dataflow and Apache Beam windows, watermarks, triggers, exactly-once, templates, updates and cost options; Managed Kafka and continuous queries.
verified: 2026-12
---
The standard streaming path is **Pub/Sub → Dataflow → BigQuery / Bigtable / Cloud Storage**. Simpler cases skip Dataflow (BigQuery subscriptions, single message transforms); heavier event-time logic needs Dataflow.

## Pub/Sub basics and subscription types
tags: gcp.streaming, streaming
> - Delivery is **at-least-once** by default with no ordering; subscribers must be **idempotent**.
> - **Pull** (client asks, including StreamingPull), **push** (HTTPS POST to an endpoint), **export** subscriptions (write straight to **BigQuery**, **Cloud Storage** or Bigtable).
> - A subscription only sees messages published **after** it was created; unacked messages are redelivered after the **ack deadline**.
> - **Single Message Transforms** (JavaScript UDFs, up to 5) mask, convert or filter one message at a time on a topic or subscription.

BigQuery subscriptions use the topic schema or the table schema, are at-least-once, and send failures to a dead-letter topic if one is set. Use Dataflow when you need joins, windows, aggregation or complex enrichment.

## Ordering, exactly-once, dead letters and replay
tags: gcp.streaming, gcp.reliability
> - **Ordering keys** + `enable_message_ordering` on the subscription (set at creation, can't change); publish a key to one region; about **1 MBps per key**.
> - **Exactly-once delivery** only on **pull** subscriptions, with subscribers in the same region; higher latency.
> - **Dead-letter topic** set on the subscription; **max delivery attempts 5–100** (default 5); the Pub/Sub service agent needs Publisher on the dead-letter topic and Subscriber on the subscription.
> - **Seek**: to a timestamp (needs retained acknowledged messages) or to a **snapshot** (max lifetime 7 days) to replay or purge.

Typical recovery: a bad subscriber release acked messages wrongly → seek the subscription back to a timestamp before the release (with retention enabled) and reprocess.

## Beam model on Dataflow: windows, watermarks, triggers
tags: gcp.streaming, streaming
> - Windows: **tumbling** (Beam *fixed*), **hopping** (Beam *sliding*, overlapping, for moving averages) and **session** (per key, closed by an inactivity gap).
> - The **watermark** estimates when all data for a window has arrived; data after it is **late**.
> - **Allowed lateness** keeps a window open for late data; **triggers** decide when results fire (event time, processing time, element count) and can fire early and late panes.
> - Default: one result when the watermark passes the end of the window.

Use event-time timestamps from the data, not arrival time, when results must reflect when things happened. Side inputs suit small lookup data that fits in worker memory; large joins use `CoGroupByKey`.

## Exactly-once and pipeline patterns
tags: gcp.streaming, gcp.pipelines
> - Dataflow processes records **exactly once** by default (batch always; streaming unless you choose **at-least-once mode** for lower cost and latency).
> - Exactly-once covers results inside the pipeline, not **side effects** such as external API calls; make custom sinks idempotent.
> - **Dead-letter pattern**: catch exceptions in a `DoFn`, send bad elements to a side output and write them to BigQuery or Cloud Storage.
> - Break **fusion** or spread **hot keys** with `Reshuffle`; batch external calls with `GroupIntoBatches`.

Dataflow ML adds `RunInference` for model inference in a pipeline, an `Enrichment` transform for feature lookups and `MLTransform` for embeddings, with GPU workers when needed.

## Templates, updates, draining and cost options
tags: gcp.streaming, gcp.orchestration
> - **Flex Templates** (recommended) package the pipeline as a container image plus a spec file; **Google-provided templates** cover common jobs (Pub/Sub to BigQuery, Cloud Storage to BigQuery, and so on).
> - Update a running streaming job with a **replacement job** (`--update`, same job name and region, `--transform_name_mapping` for renamed steps); a failed compatibility check leaves the old job running.
> - **Drain** (streaming only) stops reading and finishes buffered work; **cancel** stops at once and can lose in-flight data.
> - **Streaming Engine** moves state and shuffle off the workers (smaller workers, faster autoscaling); **FlexRS** cuts batch cost by delaying start up to **6 hours**.

Templates let operators launch jobs from the console, gcloud or a scheduler without a development environment, and fit CI/CD: build the template in a pipeline, test, then promote.

## Managed Kafka and continuous queries
tags: gcp.streaming, gcp.migration
> - **Managed Service for Apache Kafka** runs open-source Kafka; existing clients work unchanged; MirrorMaker 2 moves topics; Kafka Connect clusters link to BigQuery, Cloud Storage and Pub/Sub.
> - **BigQuery continuous queries** run SQL continuously on new rows and write to BigQuery tables, **Pub/Sub**, Bigtable or Spanner.
> - Continuous queries need an **Enterprise or Enterprise Plus reservation** with a `CONTINUOUS` assignment (not on-demand).

Pick Managed Kafka when the company already depends on Kafka APIs; pick Pub/Sub for a serverless, Google-native message bus.
