---
id: gcp-dev-integration
title: Calling Google Cloud APIs and observing applications
platform: gcp
summary: Enabling services, Cloud Client Libraries, REST and gRPC, partial responses, pagination, batching, retries with exponential backoff; structured logging, trace correlation with OpenTelemetry, Error Reporting, Profiler and AI-assisted troubleshooting.
verified: 2026-12
---
Integration questions are about calling Google APIs efficiently and reliably from code, and about instrumenting the code so problems can be found fast.

## Calling Google Cloud APIs
tags: gcp.dev-client
> - **Enable** each API in the project first (`gcloud services enable run.googleapis.com`); calls to a disabled API fail.
> - Prefer **Cloud Client Libraries**: idiomatic, handle auth through ADC, retries and often **gRPC** (higher throughput); the older Google API Client Libraries are REST only.
> - Use REST directly or **API Explorer** to try calls; send the access token from ADC.
> - Call APIs as a **service account** with least privilege, not as a user.

## Efficient requests
tags: gcp.dev-client
> - **Partial response**: the `fields` parameter returns only the fields you need.
> - **Pagination**: request a page size and follow `nextPageToken` until it is empty; client libraries iterate pages for you.
> - **Batching**: combine many small calls in one HTTP request (Cloud Storage JSON API: up to 100 calls, each still counted for quota; results come back per call).
> - **Compression** (`Accept-Encoding: gzip`) and **caching** of results that change rarely cut bandwidth and quota use.

## Retries and error handling
tags: gcp.dev-client
> - Retry **408, 429 and 5xx** responses and network errors with **truncated exponential backoff with jitter**; don't retry 400, 401, 403 or 404 without fixing the cause.
> - Retry only **idempotent** operations, or make them idempotent with preconditions (for example `ifGenerationMatch` on Cloud Storage).
> - Client libraries already retry idempotent calls; don't stack your own retries on top.
> - On quota errors (429 or RESOURCE_EXHAUSTED), back off, spread load or request a higher quota.

## Logging and metrics from code
tags: gcp.dev-observability
> - On Cloud Run and GKE, write **one-line JSON** to stdout or stderr: `severity`, `message`, `httpRequest` and `logging.googleapis.com/labels` become LogEntry fields; other keys stay in `jsonPayload`.
> - Add `logging.googleapis.com/trace` (`projects/PROJECT_ID/traces/TRACE_ID`) and `logging.googleapis.com/spanId` to link log lines to a trace.
> - Create **log-based metrics** from log entries, or write **custom metrics** (OpenTelemetry or the Monitoring API) and alert on them.

## Tracing across services
tags: gcp.dev-observability
> - Instrument with **OpenTelemetry**; the recommended path exports OTLP to a **collector** that sends to the Telemetry API (Cloud Trace).
> - Propagate the trace context (W3C `traceparent` header) on every outgoing call so spans from all services join one **trace ID**.
> - Cloud Trace shows latency per span; use it to find the slow hop in a chain of services.
> - Writers need `roles/cloudtrace.agent` or `roles/telemetry.writer`.

## Error Reporting, Profiler and AI-assisted troubleshooting
tags: gcp.dev-observability
> - **Error Reporting** groups errors from logged **stack traces** (or its API) by exception type and top frames, counts them and can notify you of new error groups.
> - **Cloud Profiler** samples CPU and heap continuously in production with low overhead and shows which functions use the most resources.
> - **Gemini Cloud Assist investigations** propose root causes from logs, metrics and config; access is limited to Premium Support customers since April 2026.
> - Typical flow: alert fires, check the dashboard, find the failing span in Trace, read correlated logs, fix, watch Error Reporting.
