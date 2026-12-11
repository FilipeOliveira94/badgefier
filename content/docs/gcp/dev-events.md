---
id: gcp-dev-events
title: Event-driven and asynchronous integration
platform: gcp
summary: Pub/Sub subscriptions, push to Cloud Run, retries and dead-letter topics, ordering keys and exactly-once delivery; Eventarc triggers and CloudEvents; Cloud Tasks, Workflows and Cloud Scheduler.
verified: 2026-12
---
Asynchronous designs decouple producers from consumers. Know which service gives fan-out, which gives explicit rate-controlled calls, which orchestrates steps and which runs on a schedule.

## Pub/Sub subscriptions
tags: gcp.dev-events
> - **Pull**: the subscriber asks for messages (StreamingPull in client libraries); best for high throughput and flow control.
> - **Push**: Pub/Sub sends an HTTPS POST to an endpoint such as a Cloud Run service; a **2xx** response acknowledges, any error causes a retry.
> - **Export** subscriptions write straight to **BigQuery**, **Cloud Storage** (or Bigtable, preview) with no subscriber code.
> - Delivery is **at least once** by default, so handlers must be **idempotent**.

A push message arrives as a JSON envelope whose `message.data` is **base64**. For a private Cloud Run service, create the subscription with `--push-auth-service-account` set to a service account that has `roles/run.invoker`; Pub/Sub then sends an OIDC token.

## Retries, dead letters, ordering and exactly once
tags: gcp.dev-events
> - Set a **dead-letter topic** on the subscription with **max delivery attempts 5 to 100** (default 5); the Pub/Sub service agent needs publisher on that topic and subscriber on the subscription.
> - **Ordering keys** keep messages with the same key in order; ordering is enabled **when the subscription is created**, and messages with one key must be published in **one region**. Each key is limited to about 1 MBps.
> - **Exactly-once delivery** works only with **pull** subscriptions, within one region; use the client library's ack-with-response.
> - Retry policy: immediate redelivery or exponential backoff between a minimum and maximum delay.

## Eventarc
tags: gcp.dev-events
> - Routes events to **Cloud Run services**, Cloud Run functions, Workflows, GKE services and internal HTTP endpoints, in **CloudEvents** format.
> - **Eventarc Standard**: triggers filter by source and type: direct events (for example Cloud Storage object finalized), **Cloud Audit Logs** events (any API call that writes an audit log) and Pub/Sub messages. Dead letters through a Pub/Sub topic.
> - **Eventarc Advanced**: a central **bus** with enrollments, many-to-many routing and CEL transformations.
> - At-least-once delivery with retries and exponential backoff; **no ordering guarantee**. The trigger uses a service account that can invoke the destination.

An event receiver on Cloud Run reads the CloudEvents attributes from `ce-` HTTP headers (binary mode) and the event body, does its work and returns 2xx quickly.

## Cloud Tasks, Workflows and Cloud Scheduler
tags: gcp.dev-events
> - **Cloud Tasks**: **explicit** invocation of one named endpoint per task, with **rate limits** per queue (up to 500 dispatches per second), **scheduled delivery** and **deduplication** by task name; max task size 1 MB.
> - **Pub/Sub**: **implicit** fan-out to many subscribers, no rate control, messages up to 10 MB, ordering with keys.
> - **Workflows**: YAML or JSON definitions that call services and APIs in order, with retries, conditions, parallel steps, **callbacks** and waits of up to a year; no charge while idle.
> - **Cloud Scheduler**: cron jobs that call HTTP endpoints, Pub/Sub topics or App Engine; at-least-once, retries with backoff.

| Need | Use |
|---|---|
| Call a slow third-party API at no more than 10 per second | Cloud Tasks queue |
| Several systems react to one order event | Pub/Sub topic with a subscription each |
| Multi-step process with branches and human approval callback | Workflows |
| Run a report endpoint every night at 02:00 | Cloud Scheduler |
