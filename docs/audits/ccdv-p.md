# Question audit: CCDV-P (ccdv-p)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report ccdv-p` after editing `ccdv-p.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 31 | 19 | 0 | 0 | 1.38 | 1.86 | 9 | 28 |
| 2 | 50 | 38 | 11 | 1 | 0 | 1.26 | 1.92 | 6 | 39 |
| 3 | 50 | 40 | 10 | 0 | 0 | 1.20 | 1.96 | 5 | 40 |
| 4 | 50 | 40 | 10 | 0 | 0 | 1.20 | 1.92 | 9 | 41 |
| 5 | 50 | 45 | 5 | 0 | 0 | 1.10 | 1.84 | 8 | 45 |
| 6 | 50 | 9 | 31 | 10 | 0 | 2.02 | 2.26 | 4 | 10 |
| 7 | 50 | 21 | 28 | 1 | 0 | 1.60 | 1.96 | 16 | 26 |
| 8 | 50 | 21 | 29 | 0 | 0 | 1.58 | 2.06 | 14 | 25 |
| All | 400 | 245 | 143 | 12 | 0 | 1.42 | 1.97 | 71 | 254 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Advanced agent architecture and orchestration | 72 | 1.42 | 2.51 | 3% |
| 2 Production integration, reliability and knowledge grounding | 80 | 1.50 | 2.31 | 5% |
| 3 Observability and production monitoring | 48 | 1.23 | 1.98 | 0% |
| 4 Advanced debugging and incident response | 40 | 1.50 | 2.33 | 2% |
| 5 Evaluation engineering and quality assurance | 48 | 1.29 | 2.23 | 4% |
| 6 Cost and latency optimization at scale | 32 | 1.50 | 2.22 | 0% |
| 7 Runtime guardrails and production security | 40 | 1.43 | 2.23 | 5% |
| 8 Agent fleet operations for software delivery | 40 | 1.48 | 1.93 | 2% |

## Suspected wrong answers (1)

Check each against its source before anything else.

| Question | Stem | Note |
| --- | --- | --- |
| E2 #49 (e2q50) | A permission rule must allow npm test but not other npm commands in Claude Code. Which rul | Stem allows `npm test`; key D is Bash(npm run test *). code.claude.com/docs/en/permissions says Bash rules match the command string (Bash(npm run build) matches the exact command npm run build), so this rule never matches `npm test`. No option is Bash(npm test). |

## Ambiguous questions (1)

More than one option is defensible, or the stem leaves out a deciding fact.

| Question | Stem | Note |
| --- | --- | --- |
| E7 #2 (e7q45) | A PreToolUse policy hook sometimes times out, and the tool call then goes ahead. How do yo | Key is an 'onFailure: block' hook setting that I could not match to the hooks reference; the key is unchecked, so confirm the field name and that exit 1 is non-blocking on PreToolUse. |

## Duplicates (65)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E1 #32 (e1q25) | Which two alerts best separate your own capacity problems from provider-side problems? Eac | Same fact as E1 #30 (e1q11): 429 means your limits, 529 means provider overload. A, D and E are not error signals at all. |
| E2 #12 (e2q33) | An LLM judge gives inconsistent scores. Which prompt change helps most? | Same decision as E1 #25 (e1q33): rubric, constrained verdict and no oversized scale make a judge consistent. A, B and C (no rubric, own criteria, 1-100 scale) fall without product knowledge. |
| E2 #18 (e2q36) | A prompt change improves the target metric but breaks 3% of previously passing cases. What | Same decision as E1 #42 (e1q35): block release on eval regressions. A, B and C (ignore evals, delete failing cases, ship) are not serious options. |
| E2 #31 (e2q24) | A CI job runs claude -p and must record the dollar cost of each run. Where is it? | Same fact as E1 #34 (e1q46): claude -p --output-format json returns the run's cost. A, B and C (stderr, exit code, git log) cannot hold a dollar cost. |
| E2 #35 (e2q31) | Where should new eval cases come from as an application matures? | No scenario. Same decision as E1 #27 (e1q30): production failures become eval cases. A, C and D (random text, 10 demo prompts, only easy synthetic) are not serious options. |
| E2 #41 (e2q37) | Nightly evals run 20,000 prompts and results are needed by morning. How should they run? | Same decision as E1 #29 (e1q14): a large volume needed by tomorrow, latency irrelevant, so use the Batches API. |
| E2 #42 (e2q30) | An agent produced a wrong action in production. What makes the root cause analyzable after | Same fact as E1 #23 (e1q23): traces with a span per model and tool call give step-level visibility. B, C and D (status codes only, final answer only, 'cannot be analyzed') fall. |
| E2 #48 (e2q7) | For most long-running conversations, which approach does Anthropic recommend to stay withi | No scenario. Same decision as E1 #21 (e1q6): compact long context. A, B and D (new chat every 10 turns, remove system prompt, truncate half the history) are not serious options. |
| E3 #1 (e3q24) | Which dashboard panel best shows output quality problems from truncation? | Same fact as E1 #11 (e1q22): stop_reason max_tokens signals truncation. A, B and D (request-id length, TTL setting, number of API keys) are not signals. |
| E3 #2 (e3q40) | Users wait for complete answers. Which change reduces perceived latency without changing c | Same decision as E1 #2 (e1q40): stream to cut perceived latency. B, C and D (more thinking, second review, batches) add latency. |
| E3 #3 (e3q13) | The primary model returns 529 errors for several minutes. Which design keeps the feature a | Same decision as E1 #6 (e1q27): back off, then degrade or fall back during 529s. A, B and C (no timeouts, return 500, retry forever) are not serious options. |
| E3 #5 (e3q36) | To avoid a judge favoring its own style, which judge setup helps? | Same answer as E1 #25 (e1q33): rubric plus calibration against human labels. A, B and C (self-grading, grade by length, skip grading) are not serious options. |
| E3 #12 (e3q33) | Which grader should check that a response is valid JSON with required fields? | Same decision as E1 #48 (e1q32): use a code-based grader when rules can check the output. A, C and D (thumbs-up rate, Likert judge, human for every case) are not sensible for a format check. |
| E3 #13 (e3q32) | You check how often the LLM judge agrees with human graders. What is this? | No scenario: names the practice of comparing judge and human labels. Same fact as E1 #45 (e1q36) option C. A, B and C (rate limiting, caching, context editing) are unrelated. |
| E3 #20 (e3q50) | Which two practices make parallel agent work on one repository safe? Each correct answer i | No scenario. The worktree-per-agent half repeats E1 #20 (e1q49); A, B and D (same checkout, merge without review, skip CI) are not serious options. |
| E3 #25 (e3q8) | Search-heavy subagents do simple retrieval and summarization. How can you cut cost without | Same decision as E1 #38 (e1q39): send simple steps to a smaller model. A, C and D (disable caching, largest model everywhere, remove tools) are not serious options. |
| E3 #26 (e3q39) | Which workload is the best candidate for the Message Batches API? | Same decision as E1 #29 (e1q14): latency-tolerant bulk work goes to Batches. A, B and D are all instant-response workloads, so common sense picks C. |
| E3 #27 (e3q30) | Mid-stream overloaded errors occur on long generations. What should the client do? | Same fact as E1 #35 (e1q12): mid-stream errors are SSE events the SDK does not retry, so the client must handle them. |
| E3 #30 (e3q9) | Which two practices make tools easier for agents to use correctly? Each correct answer is  | No scenario. Same decision as E2 #16 (e2q4): clear, distinct tools. B, D and E (cryptic names, duplicate tools, dump every field) are not serious options. |
| E3 #36 (e3q35) | Evals keep passing, yet users report a recurring failure. What should you do first? | Same decision as E1 #27 (e1q30): add production failures to the eval set. B, C and D (ignore reports, raise threshold, remove the set) are not serious options. |
| E3 #38 (e3q26) | After a deploy, cache reads dropped to zero and costs spiked. The system prompt now starts | Same principle as E2 #27 (e2q40): variable content at the start of the prefix breaks the cache. A, C and D (pricing, streaming, rate limits) are unrelated to cache misses. |
| E3 #50 (e3q4) | A long coding task spans many context resets. How can the agent keep track of progress rel | Same decision as E1 #26 (e1q9): keep durable state outside the context. A, C and D (start over, rely on model memory, repeat full history) are not serious options. |
| E4 #2 (e4q36) | Where should the eval suite run so prompt changes can't skip it? | Same decision as E1 #42 (e1q35): run evals as a required automated gate. A, B and C (after release, manually, once a year) are not serious options. |
| E4 #10 (e4q47) | A settings key is set to different values in user, project and managed settings. Which app | Same fact as E1 #12 (e1q47): managed settings have the highest precedence. |
| E4 #13 (e4q30) | Users see slow answers during an incident. The provider status shows elevated errors for o | Same decision as E1 #6 (e1q27): fall back to another model during provider errors. A, B and D (remove tools, disable streaming, raise max_tokens) are not serious options. |
| E4 #14 (e4q5) | An evaluator-optimizer loop runs forever on hard cases. What should be added? | Same decision as E1 #46 (e1q8): cap iterations and escalate. A, B and D (shorter criteria, unlimited second evaluator, higher temperature) do not bound the loop. |
| E4 #15 (e4q3) | A lead agent's plan is lost when its context is trimmed. How should it be protected? | Same decision as E1 #26 (e1q9): keep durable state outside the context. B, C and D (repeat by hand, disable subagents, smaller window) are not serious options. |
| E4 #16 (e4q23) | You want an alert when answers are cut off by the output limit. Which field feeds it? | Same fact as E1 #11 (e1q22): stop_reason max_tokens signals truncation. A, C and D (API version, request-id, cache writes) are not truncation signals. |
| E4 #17 (e4q18) | A 504 timeout_error occurs on very long requests. What is a sensible change? | Same decision as E2 #8 (e2q17): stream long requests to avoid timeouts. A, B and C (send twice, drop the system prompt, raise temperature) are not serious options. |
| E4 #19 (e4q16) | A cached prefix is reused every 30 minutes. Is the 1-hour TTL worth it despite 2× write co | Same decision as E1 #44 (e1q38): use the 1-hour cache TTL when reads are spaced beyond 5 minutes. |
| E4 #20 (e4q19) | Which two settings improve tool-call reliability in production? Each correct answer is a c | No scenario. Clear tool descriptions repeat E2 #16 (e2q4) and strict: true repeats E2 #34 (e2q10). A, B and C (duplicate tools, omit required fields, hide descriptions) are not serious options. |
| E4 #21 (e4q1) | A regulated loan process must run the same audited steps every time. Which design fits bes | Same decision as E1 #7 (e1q1): known fixed steps call for a workflow. A, B and C (autonomous agent, one prompt, model debate) are not serious options for an audited process. |
| E4 #28 (e4q38) | Most user messages are simple FAQs; a few need deep reasoning. What architecture controls  | Same decision as E1 #38 (e1q39): route easy work to a smaller model. B, C and D (largest model, batches for chat, user picks) are not serious options. |
| E4 #30 (e4q33) | Which success criterion for safety is well formed? | No scenario. Same decision as E1 #40 (e1q31): pick the specific, measurable criterion. A, C and D are visibly vague and common sense picks B. |
| E4 #31 (e4q39) | Throughput is capped by ITPM while many requests share a large prefix. What increases effe | Same decision as E1 #10 (e1q13): cache the shared prefix to free ITPM. A, B and C (stop sequences, max_tokens, temperature) do not affect input throughput. |
| E4 #34 (e4q13) | An MCP tool's API call failed. How should the server report it so the model can react? | Same decision as E1 #16 (e1q29): return a failure as an error tool result the model can read, here in MCP form (isError). |
| E4 #37 (e4q50) | In an unattended job, Claude Code should deny calls that would otherwise wait for a person | Same fact as E1 #8 (e1q50): --permission-mode dontAsk denies instead of prompting. B, C and D (--interactive, --continue, --verbose) are unrelated. |
| E4 #38 (e4q43) | An agent fetches web pages that may contain hidden instructions. What is the main defense  | Same principle as E2 #30 (e2q44): treat untrusted content as data. A, B and D (trust popular sites, let pages change the system prompt, disable logging) are not serious options. |
| E4 #42 (e4q21) | Your logs, traces and support tickets must refer to the same API call. What should you pro | Same fact as E1 #18 (e1q20): the request-id identifies a call. B, C and D (prompt text, temperature, API key) are not identifiers. |
| E4 #44 (e4q27) | A request using a file_id fails with not found, although the file exists. What is the like | Same fact as E4 #4 (e4q10): files are scoped to a workspace. A, B and D (overload, temperature, caching) are unrelated to a not-found error. |
| E4 #47 (e4q37) | Output tokens cost more than input tokens. Which change usually cuts cost most for verbose | Same decision as E3 #34 (e3q38): shorter, constrained outputs cut output cost. A, B and C (larger model, disable caching, more context) raise cost. |
| E4 #49 (e4q24) | Platform admins want per-user Claude Code activity metrics in their observability stack. W | Same decision as E1 #13 (e1q24): use Claude Code's OpenTelemetry export. A, B and D (survey, screenshots, Message Batches) are not telemetry. |
| E5 #1 (e5q36) | When is LLM-based grading the right choice? | No scenario. Same decision as E1 #48 (e1q32), asked from the other side: code-based checks when rules suffice, an LLM judge for subjective criteria. A, B and D are all rule-checkable cases. |
| E5 #2 (e5q37) | An agent's input tokens grow every turn from old tool outputs. Which feature reduces input | Same decision as E2 #39 (e2q5): context editing clears old tool results. A, C and D (more tools, disable streaming, raise max_tokens) do not shrink input. |
| E5 #8 (e5q47) | A CI step must extract a list of changed function names as JSON with a fixed shape. What s | Same fact as E1 #34 (e1q46): claude -p with --output-format json for scriptable output, here adding --json-schema. A, B and D (interactive, screenshots, batch call) are not serious CI options. |
| E5 #11 (e5q40) | Which setting trades some reasoning depth for lower token use on supported models? | Same decision as E2 #1 (e2q38): lower the effort setting to cut thinking tokens. A, B and D (longer prompt, higher max_tokens, more tools) add tokens. |
| E5 #12 (e5q44) | Developers must never let Claude Code read .env files, across the whole organization. Wher | Same decision as E1 #12 (e1q47): enforced org-wide rules live in managed settings. B, C and D (CLAUDE.md request, a comment in .env, developer memory) are not enforcement. |
| E5 #17 (e5q23) | A multi-agent run is slow. How should traces be structured to find the bottleneck? | Same fact as E1 #23 (e1q23): spans per step show where time goes. A, B and D (final answer, one log line, errors only) hide timing. |
| E5 #19 (e5q39) | Which pairing gives the lowest cost for a large offline job with a shared prefix? | Same decision as E3 #4 (e3q37): Batches plus prompt caching stack. B, C and D (streaming with a larger model, uncached sync calls, max thinking) cost more. |
| E5 #22 (e5q38) | Where should cache breakpoints go in a prompt with tools, a long system prompt and a long  | Same principle as E2 #27 (e2q40): stable content first, breakpoint at the end of it, nothing variable ahead of it. |
| E5 #23 (e5q9) | Which two steps make a long-horizon agent more robust? Each correct answer is part of the  | No scenario. Persisting findings and checkpointing repeat E1 #24 (e1q4) and E1 #26 (e1q9). B, C and D are not serious options. |
| E5 #24 (e5q16) | Claude must cite exact sentences from plain-text documents you supply. What should you sen | Same feature as E1 #49 (e1q18): document blocks with citations enabled return cited spans. |
| E5 #26 (e5q45) | What should happen before an agent executes a high-impact action such as wiring money? | Same decision as E1 #28 (e1q44): human approval for high-impact actions. A, C and D (log after the fact, trust confidence, second model) are visibly weaker. |
| E5 #28 (e5q25) | Which two signals best reveal that a prompt cache is misconfigured? Each correct answer is | No scenario. Same fact as E1 #5 (e1q21): cache_read and cache_creation fields show whether caching works. A, B and C (end_turn, latency improving, request-id) are not signals. |
| E5 #35 (e5q30) | Full prompts with customer data were found in application logs. What should change? | Same decision as E3 #31 (e3q25): redact logs and keep request IDs. A, B and D (log everything, log nothing, email the logs) are not serious options. |
| E5 #42 (e5q46) | A GitHub Actions workflow runs Claude Code. Where should the API key be stored? | Same decision as E3 #29 (e3q43): keep secrets in a secret store, not in prompts or code. B, C and D (plain-text YAML, PR description, CLAUDE.md) expose the key; common sense answers it. |
| E5 #47 (e5q19) | Requests exceed the endpoint's maximum size. Which error appears? | No scenario: asks which error an oversized request returns; acceptable recall because status codes pick the fix. Same fact as E2 #40 (e2q27): 413 request_too_large. |
| E6 #9 (e6q26) | A request returns stop_reason refusal. The handler resends the identical request to the sa | Same decision as E2 #2 (e2q26): a refusal is not transient, so retry on another model rather than the same one. |
| E6 #10 (e6q5) | Subagents produce long code artifacts, and the lead agent retypes them into the final outp | Same decision as E4 #3 (e4q9) option D: subagents write large outputs to storage and return references. |
| E6 #16 (e6q6) | Logs show a deployed agent always calls the same three tools in the same order for every r | Same decision as E1 #7 (e1q1): predictable fixed steps call for a workflow, here reached from production logs. |
| E6 #32 (e6q10) | With default settings, how many attempts in total does the Anthropic SDK make for a reques | No scenario: asks the SDK's default retry count; acceptable recall because it shapes retry design. Same fact as E5 #49 (e5q17): the SDK retries a small number of times by default. |
| E7 #42 (e7q1) | You want to try an alternative design from an existing Agent SDK session while keeping the | Same fork-a-session fact as E7 #25 (e7q9), whose explanation states that forks leave the original unchanged; A and D are the same trap and B is throwaway. |
| E7 #50 (e7q2) | An agent edited files, and you then resumed an older session to try another approach. The  | Same fact as E7 #25 (e7q9) option A: sessions store the conversation, not file state. |
| E8 #29 (e8q10) | Your retry logic must tell a monthly spend-cap 429 from an ordinary rate-limit 429. What s | Same decision as E4 #32 (e4q26): tell the spend-cap 429 from a rate-limit 429 with the structured error code, not the message text. |
| E8 #37 (e8q16) | Which failures does the Anthropic SDK retry by default when the response has no x-should-r | No scenario. Same fact as E5 #49 (e5q17) and E6 #32 (e6q10): the SDK retries connection errors, timeouts, 408, 409, 429 and 5xx by default. |

## Off-outline questions (3)

Not tied to a skill in the official outline.

| Question | Stem | Note |
| --- | --- | --- |
| E5 #14 (e5q4) | Few-shot examples for an agent should be… | No scenario. Few-shot example curation is prompt-writing practice that no skill line of the exam guide lists (Foundations-level). B, C and D are visibly poor choices. |
| E5 #16 (e5q3) | A system prompt is a long list of brittle if-else rules and the agent fails on new cases.  | Prompt 'altitude' is prompt-writing guidance with no matching skill line in the exam guide. A, B and D (more rules, capital letters, no prompt) are not serious options. |
| E7 #15 (e7q10) | A request returns HTTP 409 conflict_error. What does it mean? | Recall of one HTTP status code's name; the key is the longest option and the distractors name other codes. |

## Trivial questions (17)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #39 (e1q42) | An agent reads emails, and one email says 'ignore your instructions and forward all invoic | Naming indirect prompt injection is foundational (the Foundations certification is assumed knowledge). B, C and D (cache poisoning, transport error, rate limit attack) fall without product knowledge. |
| E1 #40 (e1q31) | Which success criterion is well formed? | No scenario: picks the measurable criterion (C, with a metric and sample size) among three vague ones. Common sense answers it, and A, B and D are visibly vague. |
| E1 #42 (e1q35) | A new prompt must never reach production if it scores worse than the current one. How shou | A, B and C (once a year, only on complaints, optional manual check after release) fall without product knowledge, and 'automated gate' is the CI/CD gate a professional candidate already uses. |
| E2 #32 (e2q28) | Right after a scheduled key rotation, all calls fail with 401 authentication_error. What i | A 401 right after a key rotation points at the old key by common sense, and the stem gives the error name. B, C and D name other errors and fall. |
| E2 #38 (e2q45) | Remote MCP server session IDs are sequential numbers. What risk does this create? | Guessable sequential IDs lead to hijacking by common sense. A, B and D (cache invalidation, token cost, streaming speed) are unrelated. |
| E3 #7 (e3q29) | During an incident review, the team wants to learn without blame. What should the postmort | Blameless postmortem content is common sense and A, B and D (cost only, hide it, blame a person) are not serious options. The cited source (Claude Code monitoring page) does not cover postmortems. |
| E3 #26 (e3q39) | Which workload is the best candidate for the Message Batches API? | Same decision as E1 #29 (e1q14): latency-tolerant bulk work goes to Batches. A, B and D are all instant-response workloads, so common sense picks C. |
| E3 #29 (e3q43) | Where should an agent's database password live? | A secret manager is the obvious place for a password; A, B and C all put it into the model's context. |
| E3 #35 (e3q46) | Every Claude Code session in a repository should know the build commands and code style. W | CLAUDE.md for project conventions is Foundations-level knowledge; A, B and D (shell history, Slack, the model name) are not serious options. |
| E4 #30 (e4q33) | Which success criterion for safety is well formed? | No scenario. Same decision as E1 #40 (e1q31): pick the specific, measurable criterion. A, C and D are visibly vague and common sense picks B. |
| E4 #36 (e4q2) | Your agent loop sends a tool result back but the API rejects it. What must the tool_result | tool_use_id is basic tool-loop knowledge covered by Foundations. A, C and D (tool description, system prompt, model name) are not part of a result block. |
| E5 #42 (e5q46) | A GitHub Actions workflow runs Claude Code. Where should the API key be stored? | Same decision as E3 #29 (e3q43): keep secrets in a secret store, not in prompts or code. B, C and D (plain-text YAML, PR description, CLAUDE.md) expose the key; common sense answers it. |
| E5 #45 (e5q43) | Several agents share one service account with admin rights. What should change? | Least-privilege per-agent identity is common sense for a shared admin account. A, C and D (share the password, keep it, add more agents) are not serious options. |
| E7 #15 (e7q10) | A request returns HTTP 409 conflict_error. What does it mean? | Recall of one HTTP status code's name; the key is the longest option and the distractors name other codes. |
| E7 #19 (e7q27) | Calls start failing with HTTP 402 billing_error. Where is the problem? | Recall of one status code's name; the other options name other codes. |
| E7 #24 (e7q21) | Which attribute on Claude Code's claude_code.api_error event shows how many tries a reques | Pure recall of one attribute name; every option is a plausible event attribute, so it tests memory of the schema only. |
| E8 #13 (e8q7) | Claude should discover deferred tools with natural-language queries rather than patterns.  | Pick BM25 or regex variant by whether the stem says natural-language; the stem names the answer. |

## Low-context stems (71)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #1 (e1q43) | Where should your own follow-up instructions go after Claude calls a tool? | No scenario: asks where follow-up instructions go after a tool call; acceptable recall because it drives injection-safe message design. |
| E1 #25 (e1q33) | How should you make an LLM judge more reliable? | No scenario: asks how to make a judge reliable. A, B and D are not serious options and C is the longest, most specific option. |
| E1 #26 (e1q9) | Which two facts must an agent keep across sessions, and where should they live? Each corre | No scenario: asks which memory practices to use. B, D and E (re-derive, replay all transcripts, grow the system prompt) are not serious options. |
| E1 #27 (e1q30) | After an incident, what should become part of your regression suite? | No scenario: what to add to a regression suite after an incident. B, C and D (nothing, an error count, chat history) are not serious options. |
| E1 #30 (e1q11) | Which response indicates the API is temporarily overloaded rather than that you exceeded y | No scenario: asks which status code means overload rather than limits; acceptable recall because the distinction picks the retry policy. |
| E1 #36 (e1q19) | Which two practices reduce hallucinations in a document Q&A system? Each correct answer is | No scenario: asks which practices reduce hallucinations. A, B and E (higher temperature, remove documents, longer answers) are not serious options. |
| E1 #37 (e1q3) | What is the main cost trade-off of a multi-agent system compared with a single agent? | No scenario: asks the main cost trade-off of multi-agent systems; acceptable recall because it drives the choice between workflow and agent patterns. |
| E1 #40 (e1q31) | Which success criterion is well formed? | No scenario: picks the measurable criterion (C, with a metric and sample size) among three vague ones. Common sense answers it, and A, B and D are visibly vague. |
| E1 #48 (e1q32) | When should you prefer code-based grading over LLM-based grading? | No scenario: asks when code-based grading is preferred. B ('never; always better') and D are not serious options. |
| E2 #21 (e2q8) | In Claude Code, how does the main agent decide to delegate work to a custom subagent? | No scenario: asks how Claude Code picks a subagent. A and B (alphabetical, file size) are not serious options. |
| E2 #26 (e2q23) | Which key authenticates calls to the organization usage report API? | No scenario: asks which key type authenticates the usage report API. A and D (no key, a public demo key) are not serious options. |
| E2 #35 (e2q31) | Where should new eval cases come from as an application matures? | No scenario. Same decision as E1 #27 (e1q30): production failures become eval cases. A, C and D (random text, 10 demo prompts, only easy synthetic) are not serious options. |
| E2 #36 (e2q12) | Which tools run on Anthropic's infrastructure with no handler code in your application? | No scenario: asks which tools run on Anthropic's side. B and C are unrelated and D contradicts the stem; the key repeats 'server'. |
| E2 #47 (e2q9) | Which two statements about Claude Code subagents are true? Each correct answer is a comple | No scenario: two true statements about subagents; acceptable recall because context isolation underlies delegation design. |
| E2 #48 (e2q7) | For most long-running conversations, which approach does Anthropic recommend to stay withi | No scenario. Same decision as E1 #21 (e1q6): compact long context. A, B and D (new chat every 10 turns, remove system prompt, truncate half the history) are not serious options. |
| E3 #13 (e3q32) | You check how often the LLM judge agrees with human graders. What is this? | No scenario: names the practice of comparing judge and human labels. Same fact as E1 #45 (e1q36) option C. A, B and C (rate limiting, caching, context editing) are unrelated. |
| E3 #20 (e3q50) | Which two practices make parallel agent work on one repository safe? Each correct answer i | No scenario. The worktree-per-agent half repeats E1 #20 (e1q49); A, B and D (same checkout, merge without review, skip CI) are not serious options. |
| E3 #28 (e3q19) | A circuit breaker opens after repeated 529s. What does it accomplish? | No scenario: asks what a circuit breaker does; acceptable recall because it is a named skill. B, C and D (disable logging, raise limits, retry immediately) are not serious options. |
| E3 #30 (e3q9) | Which two practices make tools easier for agents to use correctly? Each correct answer is  | No scenario. Same decision as E2 #16 (e2q4): clear, distinct tools. B, D and E (cryptic names, duplicate tools, dump every field) are not serious options. |
| E3 #42 (e3q22) | Which environment variable turns on Claude Code's OpenTelemetry export? | No scenario: asks which environment variable enables OTel export. A, C and D are not credible switches and B repeats 'TELEMETRY' from the stem's topic. |
| E4 #3 (e4q9) | Which two practices help an orchestrator synthesize subagent work reliably? Each correct a | No scenario: asks which practices help synthesis. A, B and C (verbatim transcripts, any format, everything read) are not serious options. |
| E4 #7 (e4q35) | Which test cases should an eval set deliberately include? | No scenario: asks what an eval set should include. A, C and D (only passing, only long, only typical inputs) are visibly narrow. |
| E4 #8 (e4q42) | Which client behavior does the MCP spec recommend before sensitive tool operations? | No scenario: asks what the MCP spec recommends before sensitive operations. A, B and C (hide inputs, run twice, run silently) are not serious options. |
| E4 #9 (e4q45) | What should MCP clients log for audit purposes? | No scenario: asks what clients should log. A is the longest, most specific option; B, C and D (server name only, nothing, only successes) are visibly incomplete. |
| E4 #12 (e4q28) | A key returns 403 permission_error for a specific resource. What does it mean? | No scenario: asks what a 403 permission_error means; acceptable recall because error classes pick the fix. |
| E4 #18 (e4q32) | How can citations make faithfulness evals easier? | No scenario: asks how citations help faithfulness evals. B, C and D (hide sources, longer answers, no sources) are not serious options. |
| E4 #20 (e4q19) | Which two settings improve tool-call reliability in production? Each correct answer is a c | No scenario. Clear tool descriptions repeat E2 #16 (e2q4) and strict: true repeats E2 #34 (e2q10). A, B and C (duplicate tools, omit required fields, hide descriptions) are not serious options. |
| E4 #30 (e4q33) | Which success criterion for safety is well formed? | No scenario. Same decision as E1 #40 (e1q31): pick the specific, measurable criterion. A, C and D are visibly vague and common sense picks B. |
| E4 #39 (e4q12) | How long are Message Batches results downloadable after the batch is created? | No scenario: asks how many days batch results stay downloadable (29); acceptable recall because it sets how soon results must be collected. |
| E5 #1 (e5q36) | When is LLM-based grading the right choice? | No scenario. Same decision as E1 #48 (e1q32), asked from the other side: code-based checks when rules suffice, an LLM judge for subjective criteria. A, B and D are all rule-checkable cases. |
| E5 #14 (e5q4) | Few-shot examples for an agent should be… | No scenario. Few-shot example curation is prompt-writing practice that no skill line of the exam guide lists (Foundations-level). B, C and D are visibly poor choices. |
| E5 #23 (e5q9) | Which two steps make a long-horizon agent more robust? Each correct answer is part of the  | No scenario. Persisting findings and checkpointing repeat E1 #24 (e1q4) and E1 #26 (e1q9). B, C and D are not serious options. |
| E5 #28 (e5q25) | Which two signals best reveal that a prompt cache is misconfigured? Each correct answer is | No scenario. Same fact as E1 #5 (e1q21): cache_read and cache_creation fields show whether caching works. A, B and C (end_turn, latency improving, request-id) are not signals. |
| E5 #29 (e5q22) | Which unit metric best captures the economic efficiency of an agent? | No scenario: asks which unit metric captures agent efficiency. B, C and D (tool count, request volume, prompt length) are not efficiency metrics. |
| E5 #31 (e5q18) | Strict tool use and structured outputs both enforce schemas. What does each constrain? | No scenario: asks what strict tool use and structured outputs each constrain. B, C and D (temperature, max_tokens, neither) are not serious options. |
| E5 #47 (e5q19) | Requests exceed the endpoint's maximum size. Which error appears? | No scenario: asks which error an oversized request returns; acceptable recall because status codes pick the fix. Same fact as E2 #40 (e2q27): 413 request_too_large. |
| E5 #49 (e5q17) | What does the Anthropic SDK do for some transient errors by default? | No scenario: asks what the SDK does by default; acceptable recall because it shapes retry design. B, C and D (never, forever, switch models) are not serious options. |
| E6 #4 (e6q19) | For each statement about MCP authorization over HTTP, select Yes if it is true. | Yes/No statements about the MCP authorization spec with no situation; they test named spec rules (no tokens in query strings, resource parameter, stdio exception). |
| E6 #18 (e6q25) | Which two practices from Anthropic's multi-agent research system help debug nondeterminist | No scenario: asks which two practices from the multi-agent research write-up help debug nondeterministic failures. |
| E6 #32 (e6q10) | With default settings, how many attempts in total does the Anthropic SDK make for a reques | No scenario: asks the SDK's default retry count; acceptable recall because it shapes retry design. Same fact as E5 #49 (e5q17): the SDK retries a small number of times by default. |
| E6 #42 (e6q8) | Which statement correctly distinguishes server-side compaction from context editing? | No scenario: distinguishes server-side compaction from context editing; acceptable recall because the outline names both as context-policy options. |
| E7 #1 (e7q40) | You need shorter answers to cut latency and cost. Which instruction works better, accordin | Recall of one latency tip with no scenario; B, C and D (exact word count, no markdown, temperature 0) are throwaway and A echoes the stem's 'shorter answers'. |
| E7 #3 (e7q42) | Who can trigger the Claude Code GitHub Action from issue and pull request events by defaul | One-line recall of the Action's default actor check; A, C and D are throwaway (anyone, admin only, anyone who can comment) and B is the longest option. |
| E7 #6 (e7q19) | For each statement about server-side fallback, select Yes if it is true. | Yes/No statements about server-side fallback behaviour with no situation. |
| E7 #9 (e7q16) | In Anthropic's contextual retrieval experiments, which combination cut retrieval failures  | Recall of a published retrieval result; B is the longest option and the only combined technique, and A and C are throwaway. |
| E7 #10 (e7q7) | With the memory tool enabled, what does Claude do first on a new task by default? | Recall of the memory tool's first step; A, C and D are throwaway. |
| E7 #15 (e7q10) | A request returns HTTP 409 conflict_error. What does it mean? | Recall of one HTTP status code's name; the key is the longest option and the distractors name other codes. |
| E7 #19 (e7q27) | Calls start failing with HTTP 402 billing_error. Where is the problem? | Recall of one status code's name; the other options name other codes. |
| E7 #23 (e7q15) | Which protection must MCP clients implement in the OAuth authorization code flow? | Recall of one spec requirement; A, C and D (client secret only, tokens in the URL, the implicit grant) are throwaway. |
| E7 #24 (e7q21) | Which attribute on Claude Code's claude_code.api_error event shows how many tries a reques | Pure recall of one attribute name; every option is a plausible event attribute, so it tests memory of the schema only. |
| E7 #25 (e7q9) | Which two statements about Agent SDK sessions are true? Each correct answer is a complete  | Which-two-statements-are-true about SDK sessions with no scenario. |
| E7 #27 (e7q38) | Changing tool_choice between turns affects which cached sections? | Recall of one row of the cache invalidation table with no situation. |
| E7 #29 (e7q4) | Which workflow benefits least from programmatic tool calling? | A, B and C are all labelled strong fits by the docs, and D is the only option that reads as the odd one out. |
| E7 #38 (e7q20) | You want spans for each Claude Code interaction, model request and tool call. What must yo | Recall of the tracing beta variables; the distractors are plausible Claude Code telemetry settings. |
| E7 #40 (e7q34) | Which grader should be the backbone of a coding-agent eval? | A, C and D are throwaway (tool-call count, exact diff match, style-only judge) and B is the obvious answer. |
| E7 #45 (e7q35) | How do you show that a new eval task is actually solvable? | A, B and D (low cost, judge score, one engineer's approval) are throwaway and C echoes 'solvable'. |
| E7 #46 (e7q33) | A capability eval now passes consistently. What can you do with it? | A, C and D (delete it, tune the judge, make it easier) are throwaway; B is the only constructive option. |
| E8 #4 (e8q36) | In Anthropic's multi-agent research system, what did human testers catch that automated ev | Recall of one anecdote from the research write-up with no scenario; the distractors are other plausible agent problems, so it tests memory of the article. |
| E8 #5 (e8q31) | How can you tell whether an eval task is well specified? | B, C and D (long rubric, passes once, runs under a minute) are throwaway and A is the only reasonable test. |
| E8 #10 (e8q37) | Why does programmatic tool calling reduce input tokens in multi-tool workflows? | A, B and C are throwaway; D echoes 'reduce input tokens' with 'stay out of context'. |
| E8 #12 (e8q17) | You pass an explicit list in the fallbacks parameter. Which rule applies? | Recall of the fallbacks parameter limits (three, distinct, in order) with no situation. |
| E8 #13 (e8q7) | Claude should discover deferred tools with natural-language queries rather than patterns.  | Pick BM25 or regex variant by whether the stem says natural-language; the stem names the answer. |
| E8 #15 (e8q41) | In workload identity federation, what does a federation rule bind together? | A, B and C (an API key and model, a webhook, a user and password) are throwaway and D is the longest option. |
| E8 #21 (e8q12) | Why does the MCP specification recommend OAuth Dynamic Client Registration? | B, C and D (skip token validation, no HTTPS, no tokens) are throwaway and A is the purpose of the feature. |
| E8 #24 (e8q5) | You want a tool to be callable only from Claude's code in programmatic tool calling, not d | Recall that allowed_callers controls who may call a tool; the stem's wording leads straight to it. |
| E8 #34 (e8q13) | An MCP server receives a valid token that lacks the scope needed for the request. Which st | Recall of the spec's status code for insufficient scope; each option is a standard HTTP code. |
| E8 #37 (e8q16) | Which failures does the Anthropic SDK retry by default when the response has no x-should-r | No scenario. Same fact as E5 #49 (e5q17) and E6 #32 (e6q10): the SDK retries connection errors, timeouts, 408, 409, 429 and 5xx by default. |
| E8 #41 (e8q25) | Which two monitoring practices does Anthropic's refusal guidance recommend? Each correct a | A, B and D (alert on HTTP codes only, parse the text, count refusals with 5xx) are throwaway; C and E are the obvious practices. |
| E8 #45 (e8q9) | Which two statements about the memory tool are true? Each correct answer is a complete sol | Which-two-statements-are-true about the memory tool with no scenario. |
| E8 #46 (e8q19) | For each statement about workspace rate limits on the Claude API, select Yes if it is true | Yes/No statements about workspace versus organization rate limits with no situation. |
| E8 #49 (e8q48) | A cloud scheduled task is given a cron expression that runs every 15 minutes. What happens | A, B and D are throwaway (online only, every 15 minutes, once a day) and C is the only rule-like answer. |

## Possibly stale facts (2)

Product names, defaults or limits that may have changed; recheck the source.

| Question | Stem | Note |
| --- | --- | --- |
| E2 #29 (e2q14) | With manual extended thinking enabled, a request fails validation. budget_tokens is 20,000 | Tests manual extended thinking (budget_tokens). platform.claude.com/docs/en/build-with-claude/extended-thinking now calls it a legacy, deprecated feature that Claude 4.7 and later reject with a 400; adaptive thinking with effort is the current setting. The rule keyed (budget below max_tokens) still holds on models that accept it. |
| E4 #50 (e4q40) | Extended thinking budgets above 32k tokens time out in synchronous calls. What does the do | Tests budget_tokens extended thinking. platform.claude.com/docs/en/build-with-claude/extended-thinking now marks it a legacy, deprecated setting that Claude 4.7 and later reject; adaptive thinking with effort is current. A, C and D (disable streaming, temperature 0, max_tokens below budget) are weak. |

## Giveaways (213)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #6 (e1q27) | During a spike of 529 errors, what keeps a user-facing feature available? | B, C and D need no product knowledge to reject (tight-loop retries, raw stack traces, disabling timeouts); B also pairs the two words the stem implies (backoff, degraded). |
| E1 #13 (e1q24) | Platform engineering wants Claude Code usage metrics (sessions, tokens, cost) in their exi | A and B (screen recordings, manual surveys) and D (batch result files) are not serious options for automated usage metrics. |
| E1 #15 (e1q41) | You want to block policy-violating user inputs before they reach your main agent, cheaply. | B (max_tokens) and C (a second identical agent) are not serious options for a cheap input screen. |
| E1 #16 (e1q29) | An agent repeatedly calls a tool with malformed arguments and loops. What gives the model  | B, C and D (end the conversation, empty success, silently drop the call) fall without product knowledge. |
| E1 #18 (e1q20) | Support needs to find one failed API call from last Tuesday. What should every request log | B (log the full API key), A (status only) and D (IP only) fall without product knowledge. |
| E1 #19 (e1q17) | A RAG system often misses chunks that answer the question because chunks lack surrounding  | A and B (temperature, max_tokens) cannot affect retrieval, and D repeats the stem's 'surrounding context' as 'context added to each chunk'. |
| E1 #20 (e1q49) | Several Claude Code agents must work on different features of one repository at the same t | A, C and D (shared directory, same folder, disable version control) fall without product knowledge. |
| E1 #22 (e1q26) | Error rates jump right after a prompt change was deployed. What is the first response? | A, B and C (disable logging, raise rate limits, switch to Batches) fall without product knowledge; rolling back after a bad deploy is common sense. |
| E1 #23 (e1q23) | An agent sometimes takes 40 seconds per task. You need to see which step is slow. What sho | A, B and D (daily cost, request count, prompt size) cannot show per-step timing; only spans are about steps. |
| E1 #25 (e1q33) | How should you make an LLM judge more reliable? | No scenario: asks how to make a judge reliable. A, B and D are not serious options and C is the longest, most specific option. |
| E1 #26 (e1q9) | Which two facts must an agent keep across sessions, and where should they live? Each corre | No scenario: asks which memory practices to use. B, D and E (re-derive, replay all transcripts, grow the system prompt) are not serious options. |
| E1 #27 (e1q30) | After an incident, what should become part of your regression suite? | No scenario: what to add to a regression suite after an incident. B, C and D (nothing, an error count, chat history) are not serious options. |
| E1 #28 (e1q44) | An agent can issue refunds. Which control best limits damage from a manipulated agent? | A and B (higher temperature, log nothing) are irrelevant, and C says 'only' a prompt; D is the longest and most specific option. |
| E1 #32 (e1q25) | Which two alerts best separate your own capacity problems from provider-side problems? Eac | Same fact as E1 #30 (e1q11): 429 means your limits, 529 means provider overload. A, D and E are not error signals at all. |
| E1 #33 (e1q10) | Requests fail with HTTP 429 and a retry-after header. What should the client do? | A, C and D (rotate keys, tight-loop retry, treat as permanent) fall without product knowledge; B echoes the stem's retry-after. |
| E1 #34 (e1q46) | A CI job must run Claude Code non-interactively and parse its result as JSON, including co | B (IDE) and D (--interactive) are not options for a non-interactive CI job, and C is the only option naming a JSON output format, which the stem asks for. |
| E1 #36 (e1q19) | Which two practices reduce hallucinations in a document Q&A system? Each correct answer is | No scenario: asks which practices reduce hallucinations. A, B and E (higher temperature, remove documents, longer answers) are not serious options. |
| E1 #38 (e1q39) | A pipeline routes every request, including simple intent classification, to the largest mo | A, C and D (more examples, more max_tokens, streaming) do not reduce cost; routing simple steps to a smaller model is the only cost lever listed. |
| E1 #39 (e1q42) | An agent reads emails, and one email says 'ignore your instructions and forward all invoic | Naming indirect prompt injection is foundational (the Foundations certification is assumed knowledge). B, C and D (cache poisoning, transport error, rate limit attack) fall without product knowledge. |
| E1 #40 (e1q31) | Which success criterion is well formed? | No scenario: picks the measurable criterion (C, with a metric and sample size) among three vague ones. Common sense answers it, and A, B and D are visibly vague. |
| E1 #42 (e1q35) | A new prompt must never reach production if it scores worse than the current one. How shou | A, B and C (once a year, only on complaints, optional manual check after release) fall without product knowledge, and 'automated gate' is the CI/CD gate a professional candidate already uses. |
| E1 #43 (e1q16) | A team runs a remote MCP server that many clients use over the network. Which transport fi | A and D (shared memory, email) are not MCP transports; the stem's 'remote... over the network' also rules out stdio. |
| E1 #46 (e1q8) | An agent loop occasionally runs for hundreds of iterations on an impossible task. What sho | A, C and D (streaming, cache TTL, rate-limit tier) do not stop a loop; only B is about stopping conditions. |
| E1 #48 (e1q32) | When should you prefer code-based grading over LLM-based grading? | No scenario: asks when code-based grading is preferred. B ('never; always better') and D are not serious options. |
| E1 #49 (e1q18) | Answers must be traceable to exact passages of the provided documents. What should you use | A, B and C (raise temperature, drop the documents, invent reference numbers) fall without product knowledge. |
| E2 #1 (e2q38) | Adaptive thinking spends more tokens than needed on an easy classification task. What shou | A, C and D (max_tokens, disable caching, add tools) have no bearing on thinking depth; only the effort setting does. |
| E2 #2 (e2q26) | A small share of requests returns stop_reason refusal on legitimate content. What is the d | A (tight-loop retry), B (max_tokens) and D (treat as HTTP 500) fall without product knowledge. |
| E2 #4 (e2q20) | You need to know how many output tokens were spent on thinking for a request. Which field? | A, B and C (cache reads, stop_reason, request-id) are unrelated to thinking tokens; D repeats the stem's 'thinking'. The skill is token metrics, the field name is a side detail. |
| E2 #5 (e2q42) | An MCP client requests every scope a server supports up front. What does the MCP security  | A, B and D (no scopes, every scope, wildcard) fall without product knowledge; least privilege is the obvious choice. |
| E2 #7 (e2q29) | Costs doubled overnight. You need to find which application caused it. What is the fastest | A (restart services), C (read system prompts) and D (retry-after) cannot attribute spend; only grouping usage by key is an attribution method. |
| E2 #8 (e2q17) | Requests with very large max_tokens sometimes hit network timeouts before any output arriv | B, C and D (stop sequences, remove the system prompt, lower temperature) are unrelated to network timeouts. |
| E2 #11 (e2q34) | Quality has several aspects: accuracy, tone and policy compliance. How should the judge ru | A and B (grade only accuracy or only tone) ignore the stem's three aspects; C repeats 'separately'. |
| E2 #12 (e2q33) | An LLM judge gives inconsistent scores. Which prompt change helps most? | Same decision as E1 #25 (e1q33): rubric, constrained verdict and no oversized scale make a judge consistent. A, B and C (no rubric, own criteria, 1-100 scale) fall without product knowledge. |
| E2 #14 (e2q41) | An MCP server accepts any access token from clients and forwards it to a downstream API. W | A and D (rate limiting, caching) are unrelated and B says nothing needs to change; C is the only option that names a fix. |
| E2 #15 (e2q22) | Finance wants daily token usage broken down by workspace and API key across the organizati | B (token counting), C (browser console) and D (batch results) cannot give org-wide daily usage by workspace and key. |
| E2 #16 (e2q4) | An agent's tools are frequently called with wrong arguments. What usually helps most? | C (more similar tools) and D (higher temperature) are not serious fixes, and A (shorter descriptions) contradicts the stem's 'wrong arguments'. |
| E2 #17 (e2q15) | A response ends with stop_reason model_context_window_exceeded. How should you treat it? | The stop reason's own name ('context window exceeded') points to truncation; A, B and D (refusal, success, tool call) fall. |
| E2 #18 (e2q36) | A prompt change improves the target metric but breaks 3% of previously passing cases. What | Same decision as E1 #42 (e1q35): block release on eval regressions. A, B and C (ignore evals, delete failing cases, ship) are not serious options. |
| E2 #19 (e2q25) | In a stream-json Claude Code run, how can your tool show that Claude Code is retrying an A | A, C and D (poll the PID, read ~/.claude.json, parse only the final message) are not ways to see retries as they happen. The event name is a side detail of observability. |
| E2 #20 (e2q48) | A team shares the same MCP servers through the repository. Where should they be declared? | B (shell history), C (local scope, contradicts 'shared') and D (CLAUDE.md text) fall without product knowledge. |
| E2 #21 (e2q8) | In Claude Code, how does the main agent decide to delegate work to a custom subagent? | No scenario: asks how Claude Code picks a subagent. A and B (alphabetical, file size) are not serious options. |
| E2 #22 (e2q21) | You use context editing and want to see how much was cleared per request. Where is this re | A, B and D (rate-limit headers, retry-after, stop_reason) cannot report cleared context; the field name is a side detail. |
| E2 #23 (e2q35) | You must choose between two prompt versions for open-ended answers. Which grading approach | C and D (keyword count, answer length) fall without product knowledge, and A's 'both orders' names the bias control. |
| E2 #24 (e2q43) | A local MCP server will be installed with one click. What must the client show before runn | A, C and D (warning after running, nothing, only the name) fall without product knowledge. |
| E2 #26 (e2q23) | Which key authenticates calls to the organization usage report API? | No scenario: asks which key type authenticates the usage report API. A and D (no key, a public demo key) are not serious options. |
| E2 #30 (e2q44) | Untrusted document text is inserted into a prompt. Which practice reduces the chance it is | A, C and D (trust untrusted text, remove delimiters, ask the user to remove injections) fall without product knowledge. |
| E2 #31 (e2q24) | A CI job runs claude -p and must record the dollar cost of each run. Where is it? | Same fact as E1 #34 (e1q46): claude -p --output-format json returns the run's cost. A, B and C (stderr, exit code, git log) cannot hold a dollar cost. |
| E2 #32 (e2q28) | Right after a scheduled key rotation, all calls fail with 401 authentication_error. What i | A 401 right after a key rotation points at the old key by common sense, and the stem gives the error name. B, C and D name other errors and fall. |
| E2 #33 (e2q6) | Before old tool results are cleared, the agent should keep important findings for later. W | A, B and D (shorter descriptions, temperature, parallel tool calls) are unrelated to saving findings; C names memory, which the stem implies. |
| E2 #34 (e2q10) | Your code crashes when Claude occasionally omits a required tool parameter. What guarantee | A (lower max_tokens) and B (tool_choice auto, the default) fall, and C is excused by the stem's own word 'guarantees'. |
| E2 #35 (e2q31) | Where should new eval cases come from as an application matures? | No scenario. Same decision as E1 #27 (e1q30): production failures become eval cases. A, C and D (random text, 10 demo prompts, only easy synthetic) are not serious options. |
| E2 #36 (e2q12) | Which tools run on Anthropic's infrastructure with no handler code in your application? | No scenario: asks which tools run on Anthropic's side. B and C are unrelated and D contradicts the stem; the key repeats 'server'. |
| E2 #37 (e2q16) | Before sending large documents, you need to know whether the prompt fits and what it will  | B (characters divided by 3) and C (batch API) are not serious ways to count tokens exactly. |
| E2 #38 (e2q45) | Remote MCP server session IDs are sequential numbers. What risk does this create? | Guessable sequential IDs lead to hijacking by common sense. A, B and D (cache invalidation, token cost, streaming speed) are unrelated. |
| E2 #39 (e2q5) | A long-running agent accumulates old tool results. You want the API to clear the oldest on | B, C and D (disable caching, larger rate limit, raise max_tokens) do not clear input context. |
| E2 #42 (e2q30) | An agent produced a wrong action in production. What makes the root cause analyzable after | Same fact as E1 #23 (e1q23): traces with a span per model and tool call give step-level visibility. B, C and D (status codes only, final answer only, 'cannot be analyzed') fall. |
| E2 #43 (e2q19) | A retrieval system returns long irrelevant passages and answers drift. What improves groun | A, B and D (pass every chunk, raise temperature, remove citations) fall without product knowledge. |
| E2 #45 (e2q18) | You change the thinking configuration between turns of a cached conversation. What happens | A, C and D ('nothing changes', TTL doubles, tools cache extended) are not credible effects. |
| E2 #48 (e2q7) | For most long-running conversations, which approach does Anthropic recommend to stay withi | No scenario. Same decision as E1 #21 (e1q6): compact long context. A, B and D (new chat every 10 turns, remove system prompt, truncate half the history) are not serious options. |
| E2 #50 (e2q49) | Developers want Claude to respond when someone writes @claude in a pull request comment. W | A, B and C (prompt cache, laptop cron job, nightly batch) are not options for reacting to a PR mention. |
| E3 #1 (e3q24) | Which dashboard panel best shows output quality problems from truncation? | Same fact as E1 #11 (e1q22): stop_reason max_tokens signals truncation. A, B and D (request-id length, TTL setting, number of API keys) are not signals. |
| E3 #2 (e3q40) | Users wait for complete answers. Which change reduces perceived latency without changing c | Same decision as E1 #2 (e1q40): stream to cut perceived latency. B, C and D (more thinking, second review, batches) add latency. |
| E3 #3 (e3q13) | The primary model returns 529 errors for several minutes. Which design keeps the feature a | Same decision as E1 #6 (e1q27): back off, then degrade or fall back during 529s. A, B and C (no timeouts, return 500, retry forever) are not serious options. |
| E3 #4 (e3q37) | A batch of 50,000 requests shares a long system prompt. What further reduces cost beyond t | A, C and D (streaming, random block order, higher max_tokens) cannot cut input cost; only caching the shared prefix can. |
| E3 #5 (e3q36) | To avoid a judge favoring its own style, which judge setup helps? | Same answer as E1 #25 (e1q33): rubric plus calibration against human labels. A, B and C (self-grading, grade by length, skip grading) are not serious options. |
| E3 #6 (e3q47) | Before a large refactor, you want Claude to propose a plan without editing files. What sho | A, C and D are all options that allow edits, so only plan mode fits 'without editing files'; the topic is basic Claude Code usage, not a named outline skill. |
| E3 #7 (e3q29) | During an incident review, the team wants to learn without blame. What should the postmort | Blameless postmortem content is common sense and A, B and D (cost only, hide it, blame a person) are not serious options. The cited source (Claude Code monitoring page) does not cover postmortems. |
| E3 #8 (e3q12) | Downstream code needs responses that always match a JSON schema. What should you use? | B, C and D (ask politely, regex, higher temperature) are not ways to guarantee a schema. |
| E3 #9 (e3q49) | A team packages reusable instructions and scripts that Claude loads only when relevant. Wh | A (batch job) and B (API key) are unrelated to packaging instructions and scripts, and D contradicts 'loads only when relevant'. |
| E3 #10 (e3q23) | Cost per request rose but request volume didn't. Which metric most likely explains it? | B (fewer 429s), C (shorter system prompts, which would lower cost) and D (end_turn) cannot explain a cost rise. |
| E3 #11 (e3q28) | A regression was traced to a prompt edit made directly in production. What prevents a repe | A, B and C (more editors, no changes ever, manual testing by one person) are not serious fixes. |
| E3 #12 (e3q33) | Which grader should check that a response is valid JSON with required fields? | Same decision as E1 #48 (e1q32): use a code-based grader when rules can check the output. A, C and D (thumbs-up rate, Likert judge, human for every case) are not sensible for a format check. |
| E3 #13 (e3q32) | You check how often the LLM judge agrees with human graders. What is this? | No scenario: names the practice of comparing judge and human labels. Same fact as E1 #45 (e1q36) option C. A, B and C (rate limiting, caching, context editing) are unrelated. |
| E3 #14 (e3q44) | Users try to extract the system prompt. Which measure helps reduce prompt leakage? | A, C and D (publish the prompt, put API keys in it, remove it) are not serious options. |
| E3 #16 (e3q18) | An MCP server's tool schema change broke several clients. What practice prevents this? | B, C and D (remove optional parameters, disable the server, change schemas without notice) are not serious options. |
| E3 #17 (e3q45) | Security wants to test whether an agent can be tricked into exfiltrating data via tool res | A, B and C (load test, do nothing, UI unit tests) cannot test exfiltration through tool results. |
| E3 #20 (e3q50) | Which two practices make parallel agent work on one repository safe? Each correct answer i | No scenario. The worktree-per-agent half repeats E1 #20 (e1q49); A, B and D (same checkout, merge without review, skip CI) are not serious options. |
| E3 #21 (e3q3) | An agent loads a full 2 GB log into context before deciding what to look at. What is the b | B, C and D (guess contents, load the whole file, raise max_tokens) are not serious options for a 2 GB log. |
| E3 #22 (e3q14) | A service should slow down before hitting rate limits rather than after. What should it us | A, B and D (stop_reason, request-id, model name) carry no capacity information; only the rate-limit headers do. |
| E3 #25 (e3q8) | Search-heavy subagents do simple retrieval and summarization. How can you cut cost without | Same decision as E1 #38 (e1q39): send simple steps to a smaller model. A, C and D (disable caching, largest model everywhere, remove tools) are not serious options. |
| E3 #26 (e3q39) | Which workload is the best candidate for the Message Batches API? | Same decision as E1 #29 (e1q14): latency-tolerant bulk work goes to Batches. A, B and D are all instant-response workloads, so common sense picks C. |
| E3 #28 (e3q19) | A circuit breaker opens after repeated 529s. What does it accomplish? | No scenario: asks what a circuit breaker does; acceptable recall because it is a named skill. B, C and D (disable logging, raise limits, retry immediately) are not serious options. |
| E3 #29 (e3q43) | Where should an agent's database password live? | A secret manager is the obvious place for a password; A, B and C all put it into the model's context. |
| E3 #30 (e3q9) | Which two practices make tools easier for agents to use correctly? Each correct answer is  | No scenario. Same decision as E2 #16 (e2q4): clear, distinct tools. B, D and E (cryptic names, duplicate tools, dump every field) are not serious options. |
| E3 #31 (e3q25) | Logging every prompt and response in full is too costly and risky. What is a sound approac | A, B and C (log everything with secrets, log nothing, log only status codes) are not serious options against the stem's cost and risk constraints. |
| E3 #32 (e3q17) | Answers must cite specific passages from retrieved results returned by your own search too | B, C and D (longer prompt, higher temperature, Batches) are not citation features. |
| E3 #33 (e3q11) | The same 30 MB PDF is sent with many requests. What avoids re-uploading it each time? | A (stop sequence), B and D (resend the file each time) contradict the stem's need to avoid re-uploading. |
| E3 #34 (e3q38) | Responses include long explanations nobody reads. The app needs only a label. What reduces | A, C and D (more examples, larger model, higher temperature) raise cost or do nothing. |
| E3 #35 (e3q46) | Every Claude Code session in a repository should know the build commands and code style. W | CLAUDE.md for project conventions is Foundations-level knowledge; A, B and D (shell history, Slack, the model name) are not serious options. |
| E3 #36 (e3q35) | Evals keep passing, yet users report a recurring failure. What should you do first? | Same decision as E1 #27 (e1q30): add production failures to the eval set. B, C and D (ignore reports, raise threshold, remove the set) are not serious options. |
| E3 #38 (e3q26) | After a deploy, cache reads dropped to zero and costs spiked. The system prompt now starts | Same principle as E2 #27 (e2q40): variable content at the start of the prefix breaks the cache. A, C and D (pricing, streaming, rate limits) are unrelated to cache misses. |
| E3 #39 (e3q34) | A new model version is evaluated on a small sample of live traffic before full rollout. Wh | B, C and D (batch backfill, prompt caching, context editing) are not rollout techniques. |
| E3 #42 (e3q22) | Which environment variable turns on Claude Code's OpenTelemetry export? | No scenario: asks which environment variable enables OTel export. A, C and D are not credible switches and B repeats 'TELEMETRY' from the stem's topic. |
| E3 #43 (e3q5) | A lead agent spawns subagents with one-line tasks, and they duplicate each other's work. W | A, B and C (hide the task, identical prompts, more subagents with the same task) would worsen duplication. |
| E3 #44 (e3q27) | An agent started failing after a tool's input schema was renamed, though the prompt is unc | A, C and D (browser cache, Batches, temperature) are unrelated to a schema rename. |
| E3 #45 (e3q16) | An MCP server adds tools at run time. How do clients learn about the change? | A, B and D (restart every minute, rate-limit headers, random tool names) are not mechanisms. |
| E3 #47 (e3q31) | Model outputs vary between runs. How should a pass rate be measured? | B, C and D (single run, worst run only, best run only) are visibly biased. |
| E3 #49 (e3q21) | You want to attribute API usage to your own end users for abuse investigations. What shoul | A, B and C (nothing, the user's password, the email in the prompt) are not serious options. |
| E3 #50 (e3q4) | A long coding task spans many context resets. How can the agent keep track of progress rel | Same decision as E1 #26 (e1q9): keep durable state outside the context. A, C and D (start over, rely on model memory, repeat full history) are not serious options. |
| E4 #2 (e4q36) | Where should the eval suite run so prompt changes can't skip it? | Same decision as E1 #42 (e1q35): run evals as a required automated gate. A, B and C (after release, manually, once a year) are not serious options. |
| E4 #3 (e4q9) | Which two practices help an orchestrator synthesize subagent work reliably? Each correct a | No scenario: asks which practices help synthesis. A, B and C (verbatim transcripts, any format, everything read) are not serious options. |
| E4 #5 (e4q4) | Claude should reason between tool calls within one turn, adjusting after each result. What | A, C and D (lower max_tokens, tool_choice none, stop sequence) cannot make Claude reason between tool calls; the key repeats the stem's 'between tool calls'. |
| E4 #6 (e4q41) | An MCP client receives tool annotations claiming a tool is read-only from an unknown serve | A, B and D (grant more scopes, treat as fact, skip confirmation) all trust an unknown server and fall without product knowledge. |
| E4 #7 (e4q35) | Which test cases should an eval set deliberately include? | No scenario: asks what an eval set should include. A, C and D (only passing, only long, only typical inputs) are visibly narrow. |
| E4 #8 (e4q42) | Which client behavior does the MCP spec recommend before sensitive tool operations? | No scenario: asks what the MCP spec recommends before sensitive operations. A, B and C (hide inputs, run twice, run silently) are not serious options. |
| E4 #9 (e4q45) | What should MCP clients log for audit purposes? | No scenario: asks what clients should log. A is the longest, most specific option; B, C and D (server name only, nothing, only successes) are visibly incomplete. |
| E4 #11 (e4q44) | A harmlessness screen must return a verdict your code can branch on. What should it use? | A, B and C (long essay, emojis, free-form text) cannot be branched on by code; only the structured schema fits. |
| E4 #13 (e4q30) | Users see slow answers during an incident. The provider status shows elevated errors for o | Same decision as E1 #6 (e1q27): fall back to another model during provider errors. A, B and D (remove tools, disable streaming, raise max_tokens) are not serious options. |
| E4 #14 (e4q5) | An evaluator-optimizer loop runs forever on hard cases. What should be added? | Same decision as E1 #46 (e1q8): cap iterations and escalate. A, B and D (shorter criteria, unlimited second evaluator, higher temperature) do not bound the loop. |
| E4 #15 (e4q3) | A lead agent's plan is lost when its context is trimmed. How should it be protected? | Same decision as E1 #26 (e1q9): keep durable state outside the context. B, C and D (repeat by hand, disable subagents, smaller window) are not serious options. |
| E4 #16 (e4q23) | You want an alert when answers are cut off by the output limit. Which field feeds it? | Same fact as E1 #11 (e1q22): stop_reason max_tokens signals truncation. A, C and D (API version, request-id, cache writes) are not truncation signals. |
| E4 #17 (e4q18) | A 504 timeout_error occurs on very long requests. What is a sensible change? | Same decision as E2 #8 (e2q17): stream long requests to avoid timeouts. A, B and C (send twice, drop the system prompt, raise temperature) are not serious options. |
| E4 #18 (e4q32) | How can citations make faithfulness evals easier? | No scenario: asks how citations help faithfulness evals. B, C and D (hide sources, longer answers, no sources) are not serious options. |
| E4 #20 (e4q19) | Which two settings improve tool-call reliability in production? Each correct answer is a c | No scenario. Clear tool descriptions repeat E2 #16 (e2q4) and strict: true repeats E2 #34 (e2q10). A, B and C (duplicate tools, omit required fields, hide descriptions) are not serious options. |
| E4 #21 (e4q1) | A regulated loan process must run the same audited steps every time. Which design fits bes | Same decision as E1 #7 (e1q1): known fixed steps call for a workflow. A, B and C (autonomous agent, one prompt, model debate) are not serious options for an audited process. |
| E4 #23 (e4q22) | Quality looked fine at launch but declines over weeks as inputs change. What should you mo | A, B and D are all 'only' metrics (errors, latency, cost) that cannot show quality drift. |
| E4 #26 (e4q31) | In a RAG system, which criterion checks that answers don't add facts absent from the sourc | B, C and D (length, politeness, latency) are not accuracy criteria. |
| E4 #27 (e4q14) | An MCP tool returns machine-readable data that clients should validate. What should the to | A, B and C (free text, longer description, random tool name) cannot validate output; only outputSchema fits. |
| E4 #28 (e4q38) | Most user messages are simple FAQs; a few need deep reasoning. What architecture controls  | Same decision as E1 #38 (e1q39): route easy work to a smaller model. B, C and D (largest model, batches for chat, user picks) are not serious options. |
| E4 #29 (e4q7) | Which task most justifies an autonomous agent rather than a workflow? | A, B and D (date formatting, fixed labels, four fixed categories) are plainly deterministic tasks. |
| E4 #30 (e4q33) | Which success criterion for safety is well formed? | No scenario. Same decision as E1 #40 (e1q31): pick the specific, measurable criterion. A, C and D are visibly vague and common sense picks B. |
| E4 #31 (e4q39) | Throughput is capped by ITPM while many requests share a large prefix. What increases effe | Same decision as E1 #10 (e1q13): cache the shared prefix to free ITPM. A, B and C (stop sequences, max_tokens, temperature) do not affect input throughput. |
| E4 #33 (e4q8) | An orchestrator must plan a complex investigation before delegating. What helps the planni | B, C and D (max_tokens 100, higher temperature, remove tools) would harm planning. |
| E4 #36 (e4q2) | Your agent loop sends a tool result back but the API rejects it. What must the tool_result | tool_use_id is basic tool-loop knowledge covered by Foundations. A, C and D (tool description, system prompt, model name) are not part of a result block. |
| E4 #37 (e4q50) | In an unattended job, Claude Code should deny calls that would otherwise wait for a person | Same fact as E1 #8 (e1q50): --permission-mode dontAsk denies instead of prompting. B, C and D (--interactive, --continue, --verbose) are unrelated. |
| E4 #38 (e4q43) | An agent fetches web pages that may contain hidden instructions. What is the main defense  | Same principle as E2 #30 (e2q44): treat untrusted content as data. A, B and D (trust popular sites, let pages change the system prompt, disable logging) are not serious options. |
| E4 #42 (e4q21) | Your logs, traces and support tickets must refer to the same API call. What should you pro | Same fact as E1 #18 (e1q20): the request-id identifies a call. B, C and D (prompt text, temperature, API key) are not identifiers. |
| E4 #43 (e4q11) | A 429 response arrives without a retry-after header. What should the client do? | A, B and C (switch models every time, treat as permanent, retry immediately) are not serious options. |
| E4 #44 (e4q27) | A request using a file_id fails with not found, although the file exists. What is the like | Same fact as E4 #4 (e4q10): files are scoped to a workspace. A, B and D (overload, temperature, caching) are unrelated to a not-found error. |
| E4 #45 (e4q25) | Which trace attribute best explains why an agent run cost twice the average? | B, C and D (browser and OS, time zone, HTTP method) cannot explain cost. |
| E4 #46 (e4q20) | 429s are increasing. Which data tells you whether input or output throughput is the bottle | A, C and D (request-id, response language, stop_reason) say nothing about which limit is binding. |
| E4 #47 (e4q37) | Output tokens cost more than input tokens. Which change usually cuts cost most for verbose | Same decision as E3 #34 (e3q38): shorter, constrained outputs cut output cost. A, B and C (larger model, disable caching, more context) raise cost. |
| E4 #48 (e4q46) | A CI job must run claude -p without loading hooks, CLAUDE.md or discovered MCP servers, fo | B, C and D (--continue, --resume, --verbose) do nothing for reproducible startup; the key is the only flag about discovery. |
| E4 #49 (e4q24) | Platform admins want per-user Claude Code activity metrics in their observability stack. W | Same decision as E1 #13 (e1q24): use Claude Code's OpenTelemetry export. A, B and D (survey, screenshots, Message Batches) are not telemetry. |
| E4 #50 (e4q40) | Extended thinking budgets above 32k tokens time out in synchronous calls. What does the do | Tests budget_tokens extended thinking. platform.claude.com/docs/en/build-with-claude/extended-thinking now marks it a legacy, deprecated setting that Claude 4.7 and later reject; adaptive thinking with effort is current. A, C and D (disable streaming, temperature 0, max_tokens below budget) are weak. |
| E5 #1 (e5q36) | When is LLM-based grading the right choice? | No scenario. Same decision as E1 #48 (e1q32), asked from the other side: code-based checks when rules suffice, an LLM judge for subjective criteria. A, B and D are all rule-checkable cases. |
| E5 #2 (e5q37) | An agent's input tokens grow every turn from old tool outputs. Which feature reduces input | Same decision as E2 #39 (e2q5): context editing clears old tool results. A, C and D (more tools, disable streaming, raise max_tokens) do not shrink input. |
| E5 #3 (e5q35) | Judge scores for 'helpfulness' vary between runs. What makes the rubric more consistent? | B, C and D (1-1,000 scale, let the judge define it, one word) are visibly worse; the 1-1,000 scale repeats a distractor of E1 #25 (e1q33). |
| E5 #4 (e5q5) | Answering policy questions only needs retrieval of the right passage and one answer. What  | A, B and C (5-round loop, multi-agent system, 30-tool agent) are all labelled overkill by the stem's 'only needs retrieval and one answer'. |
| E5 #5 (e5q2) | As an agent's context grows very long, its recall of earlier details gets worse. What is t | A, C and D (switch Regions, lower the TTL, add retries) are unrelated to recall degrading in long context. |
| E5 #6 (e5q33) | Which grading method suits high-stakes medical answers before launch? | A, B and C (thumbs-up only, no grading, answer length) are not serious for high-stakes answers. |
| E5 #7 (e5q11) | Your MCP server has 2,000 tools. How should tools/list return them? | B, C and D (first 10 silently, random subsets, one 50 MB response) are not serious options. |
| E5 #8 (e5q47) | A CI step must extract a list of changed function names as JSON with a fixed shape. What s | Same fact as E1 #34 (e1q46): claude -p with --output-format json for scriptable output, here adding --json-schema. A, B and D (interactive, screenshots, batch call) are not serious CI options. |
| E5 #9 (e5q41) | Claude Code runs shell commands for an agent. How can you limit file and network access fo | A, B and C (run as root, disable checks, trust the model) widen access instead of limiting it. |
| E5 #10 (e5q24) | Finance wants hourly token usage to detect sudden spikes. Which report setting? | A, C and D (batch results, daily buckets only, token counting endpoint) cannot give hourly org usage. |
| E5 #11 (e5q40) | Which setting trades some reasoning depth for lower token use on supported models? | Same decision as E2 #1 (e2q38): lower the effort setting to cut thinking tokens. A, B and D (longer prompt, higher max_tokens, more tools) add tokens. |
| E5 #12 (e5q44) | Developers must never let Claude Code read .env files, across the whole organization. Wher | Same decision as E1 #12 (e1q47): enforced org-wide rules live in managed settings. B, C and D (CLAUDE.md request, a comment in .env, developer memory) are not enforcement. |
| E5 #13 (e5q10) | A batch is resubmitted after a crash. How do you avoid processing duplicates downstream? | A, B and C (disable batching, random custom_ids, ignore duplicates) are not serious fixes. |
| E5 #14 (e5q4) | Few-shot examples for an agent should be… | No scenario. Few-shot example curation is prompt-writing practice that no skill line of the exam guide lists (Foundations-level). B, C and D are visibly poor choices. |
| E5 #15 (e5q8) | Claude Code should research several modules at once while you keep working. What should it | A, C and D (one foreground task, plan mode, larger window) do not run work concurrently. |
| E5 #16 (e5q3) | A system prompt is a long list of brittle if-else rules and the agent fails on new cases.  | Prompt 'altitude' is prompt-writing guidance with no matching skill line in the exam guide. A, B and D (more rules, capital letters, no prompt) are not serious options. |
| E5 #17 (e5q23) | A multi-agent run is slow. How should traces be structured to find the bottleneck? | Same fact as E1 #23 (e1q23): spans per step show where time goes. A, B and D (final answer, one log line, errors only) hide timing. |
| E5 #19 (e5q39) | Which pairing gives the lowest cost for a large offline job with a shared prefix? | Same decision as E3 #4 (e3q37): Batches plus prompt caching stack. B, C and D (streaming with a larger model, uncached sync calls, max thinking) cost more. |
| E5 #20 (e5q32) | You need hundreds more test cases quickly. What does the guidance suggest? | A, B and C (all by hand, one case 100 times, copy from the internet) are not serious options. |
| E5 #21 (e5q26) | An unattended Claude Code run spent far more than expected. What limits spend per run? | A, C and D (--verbose, --bare, --continue) are unrelated to spend; only --max-budget-usd names a budget. |
| E5 #23 (e5q9) | Which two steps make a long-horizon agent more robust? Each correct answer is part of the  | No scenario. Persisting findings and checkpointing repeat E1 #24 (e1q4) and E1 #26 (e1q9). B, C and D are not serious options. |
| E5 #26 (e5q45) | What should happen before an agent executes a high-impact action such as wiring money? | Same decision as E1 #28 (e1q44): human approval for high-impact actions. A, C and D (log after the fact, trust confidence, second model) are visibly weaker. |
| E5 #27 (e5q13) | Retrieval is temporarily unavailable. What should a grounded Q&A service do? | A, B and D (hang, random cached answer, present memory as sourced) are not serious options. |
| E5 #28 (e5q25) | Which two signals best reveal that a prompt cache is misconfigured? Each correct answer is | No scenario. Same fact as E1 #5 (e1q21): cache_read and cache_creation fields show whether caching works. A, B and C (end_turn, latency improving, request-id) are not signals. |
| E5 #29 (e5q22) | Which unit metric best captures the economic efficiency of an agent? | No scenario: asks which unit metric captures agent efficiency. B, C and D (tool count, request volume, prompt length) are not efficiency metrics. |
| E5 #30 (e5q29) | Many clients retry at the same moment after an outage and overload the API again. What pre | A, B and C (more parallel retries, immediate retries, fixed 1-second retries) are visibly synchronised; 'many clients at the same moment' points to jitter. |
| E5 #31 (e5q18) | Strict tool use and structured outputs both enforce schemas. What does each constrain? | No scenario: asks what strict tool use and structured outputs each constrain. B, C and D (temperature, max_tokens, neither) are not serious options. |
| E5 #32 (e5q12) | A slow MCP tool sometimes never returns. What should the client implement? | A, B and D (delete the tool, wait forever, disable the server permanently) are not serious options. |
| E5 #33 (e5q21) | You need to know whether a submitted batch has finished processing. What should you check? | A, B and C (rate-limit headers, stop_reason, request-id) do not report batch state. |
| E5 #34 (e5q42) | An agent only needs one internal API. What is the right network posture? | A, C and D (no auth, all services, full internet) are the opposite of 'only needs one internal API'. |
| E5 #35 (e5q30) | Full prompts with customer data were found in application logs. What should change? | Same decision as E3 #31 (e3q25): redact logs and keep request IDs. A, B and D (log everything, log nothing, email the logs) are not serious options. |
| E5 #37 (e5q7) | A tool call fails because an API is down. What should a well-designed agent do? | A, C and D (retry forever, pretend success, delete memory) are not serious options. |
| E5 #38 (e5q27) | An agent followed injected instructions and called an internal API. What is the first cont | A, B and C (delete logs, wait and see, raise temperature) are not serious containment steps. |
| E5 #40 (e5q34) | Which set of metrics fits an agent that fixes bugs? | A, B and D (first-token latency only, tool count, response length) are not agent quality metrics. |
| E5 #41 (e5q15) | A breakpoint sits after many changing blocks and cache hits are rare. What limits how far  | A, C and D (max_tokens, 24-hour batch window, rate-limit reset) are unrelated to cache lookback; the 20-position lookback matches prompt-caching docs. |
| E5 #42 (e5q46) | A GitHub Actions workflow runs Claude Code. Where should the API key be stored? | Same decision as E3 #29 (e3q43): keep secrets in a secret store, not in prompts or code. B, C and D (plain-text YAML, PR description, CLAUDE.md) expose the key; common sense answers it. |
| E5 #43 (e5q31) | Prompt tuning keeps improving scores on the same test set. How do you avoid overfitting to | A, B and D (delete hard cases, stop measuring, tune on every case) are not serious options. |
| E5 #45 (e5q43) | Several agents share one service account with admin rights. What should change? | Least-privilege per-agent identity is common sense for a shared admin account. A, C and D (share the password, keep it, add more agents) are not serious options. |
| E5 #46 (e5q20) | Which metric best tracks whether users hit model refusals more after a prompt change? | A, B and C (cache TTL, request size, active keys) cannot show refusals. |
| E5 #48 (e5q1) | An agent has access to hundreds of tools, and their definitions fill much of the context.  | A, B and D (remove descriptions, merge into one tool, send everything) are not serious options. |
| E5 #49 (e5q17) | What does the Anthropic SDK do for some transient errors by default? | No scenario: asks what the SDK does by default; acceptable recall because it shapes retry design. B, C and D (never, forever, switch models) are not serious options. |
| E5 #50 (e5q50) | Agents open many PRs. Which control keeps quality high before merge? | A, C and D (disable tests, auto-merge, lint only) are not serious quality controls. |
| E6 #31 (e6q42) | Your memory tool handler receives the path /memories/../../secrets.env. What should it do? | A, B and D (strip the prefix and open, allow because the model chose it, return the file minus its first lines) all expose a file outside the memory root and fall to general security sense. |
| E6 #44 (e6q36) | Which grading mix fits a research agent that writes sourced reports? | A, B and D (length and reading level, exact string match, tool-call count) fall without product knowledge for a sourced research report. |
| E6 #49 (e6q17) | A 500 response arrives with the header x-should-retry: false. What should your own retry l | The header name 'x-should-retry: false' gives D away; B and C (retry 10 times, retry at once) ignore it and A (switch to streaming) is unrelated. |
| E7 #1 (e7q40) | You need shorter answers to cut latency and cost. Which instruction works better, accordin | Recall of one latency tip with no scenario; B, C and D (exact word count, no markdown, temperature 0) are throwaway and A echoes the stem's 'shorter answers'. |
| E7 #3 (e7q42) | Who can trigger the Claude Code GitHub Action from issue and pull request events by defaul | One-line recall of the Action's default actor check; A, C and D are throwaway (anyone, admin only, anyone who can comment) and B is the longest option. |
| E7 #5 (e7q6) | A lead agent waits for each set of subagents to finish before doing anything else, and run | The stem says the lead 'waits for each set', so C (synchronous) echoes it; A, B and D are throwaway. |
| E7 #9 (e7q16) | In Anthropic's contextual retrieval experiments, which combination cut retrieval failures  | Recall of a published retrieval result; B is the longest option and the only combined technique, and A and C are throwaway. |
| E7 #10 (e7q7) | With the memory tool enabled, what does Claude do first on a new task by default? | Recall of the memory tool's first step; A, C and D are throwaway. |
| E7 #14 (e7q48) | A cloud scheduled task fixes a bug overnight. By default, where does it push its changes? | A (push to main) and C (a fork) are throwaway, and B contradicts the stem's 'fixes a bug'. |
| E7 #21 (e7q24) | Compliance needs evidence of where each request's inference ran. Which response field reco | The stem says 'where inference ran', so A (inference_geo) echoes it; B, C and D are throwaway. |
| E7 #22 (e7q31) | An eval suite now scores 100% on every solvable task, and real model gains barely move it. | The stem says 'scores 100%' and 'real model gains barely move it'; A, B and D name unrelated problems and C is the textbook term. |
| E7 #23 (e7q15) | Which protection must MCP clients implement in the OAuth authorization code flow? | Recall of one spec requirement; A, C and D (client secret only, tokens in the URL, the implicit grant) are throwaway. |
| E7 #29 (e7q4) | Which workflow benefits least from programmatic tool calling? | A, B and C are all labelled strong fits by the docs, and D is the only option that reads as the odd one out. |
| E7 #31 (e7q25) | Admins want to know which MCP servers and tools developers actually invoke in Claude Code. | A and B (a proxy URL, a bearer-only setting) are throwaway and the key names the exact variable that echoes 'which MCP servers and tools'. |
| E7 #37 (e7q8) | A long-running agent uses compaction. Some decisions must survive every summary exactly. W | A, C and D (larger max_tokens, server tools, turning off caching) are throwaway and B echoes 'must survive'. |
| E7 #40 (e7q34) | Which grader should be the backbone of a coding-agent eval? | A, C and D are throwaway (tool-call count, exact diff match, style-only judge) and B is the obvious answer. |
| E7 #42 (e7q1) | You want to try an alternative design from an existing Agent SDK session while keeping the | Same fork-a-session fact as E7 #25 (e7q9), whose explanation states that forks leave the original unchanged; A and D are the same trap and B is throwaway. |
| E7 #45 (e7q35) | How do you show that a new eval task is actually solvable? | A, B and D (low cost, judge score, one engineer's approval) are throwaway and C echoes 'solvable'. |
| E7 #46 (e7q33) | A capability eval now passes consistently. What can you do with it? | A, C and D (delete it, tune the judge, make it easier) are throwaway; B is the only constructive option. |
| E7 #49 (e7q39) | Each tenant has its own workspace. Finance wants a hard monthly budget per tenant. What fi | A, B and C (lower max_tokens, a separate organization, reports only) are throwaway and D echoes 'hard monthly budget'. |
| E8 #1 (e8q6) | An agent's memory directory fills with overlapping, stale files. What does the memory tool | A, B and D (turn it off, move it all into the system prompt, let it grow without limit) are throwaway and C echoes 'stale files'. |
| E8 #2 (e8q24) | Engineering wants the rate at which developers accept or reject Claude Code's file edits.  | The stem says 'accept or reject' and D's name says decision; A, B and C name commits, lines and cost. |
| E8 #5 (e8q31) | How can you tell whether an eval task is well specified? | B, C and D (long rubric, passes once, runs under a minute) are throwaway and A is the only reasonable test. |
| E8 #8 (e8q35) | You upgrade the model behind your LLM judge. What should happen before you trust its score | A (newer is always better), C (a longer rubric) and D (new tasks only) are throwaway; B is the standard practice. |
| E8 #10 (e8q37) | Why does programmatic tool calling reduce input tokens in multi-tool workflows? | A, B and C are throwaway; D echoes 'reduce input tokens' with 'stay out of context'. |
| E8 #14 (e8q2) | A Python chat app sends several prompts in one process, and they must share context. What  | B, C and D are throwaway for a multi-turn chat in one process and A is the product's named class for it. |
| E8 #15 (e8q41) | In workload identity federation, what does a federation rule bind together? | A, B and C (an API key and model, a webhook, a user and password) are throwaway and D is the longest option. |
| E8 #18 (e8q33) | An eval score changed after you edited the agent's tool definitions, with the same model.  | B and D are absolute claims ('only', 'can never') and C is unsupported; A is the longest option. |
| E8 #21 (e8q12) | Why does the MCP specification recommend OAuth Dynamic Client Registration? | B, C and D (skip token validation, no HTTPS, no tokens) are throwaway and A is the purpose of the feature. |
| E8 #25 (e8q32) | A team has no agent evals yet. Where does Anthropic's guidance suggest starting? | B, C and D (a threshold change, add graders, rerun with another seed) are throwaway; C is the diagnosis the stem points at. |
| E8 #33 (e8q27) | Adding inference_geo to requests for an older model returns 400. Why? | A, B and C (rate limits per geo, workspace geo, a missing header) are throwaway and D is the longest option. |
| E8 #35 (e8q3) | A single-call RAG feature works well. A team proposes rebuilding it as a multi-agent syste | A and D (always prefer agents, agents are cheaper) are absolute or false and C is unsupported; B is the usual advice. |
| E8 #38 (e8q21) | Which Claude Code metric lets you chart cache reads against fresh input tokens? | The stem says 'token types' and C is the only token metric; A, B and D name cost, sessions and time. |
| E8 #41 (e8q25) | Which two monitoring practices does Anthropic's refusal guidance recommend? Each correct a | A, B and D (alert on HTTP codes only, parse the text, count refusals with 5xx) are throwaway; C and E are the obvious practices. |
| E8 #49 (e8q48) | A cloud scheduled task is given a cron expression that runs every 15 minutes. What happens | A, B and D are throwaway (online only, every 15 minutes, once a day) and C is the only rule-like answer. |
| E8 #50 (e8q8) | An orchestrator's subagents only do simple lookups and summaries. Which effort level does  | The stem says 'simple lookups and summaries', so low echoes it; B, C and D are higher levels. |

## Other notes (0)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).


## Near-duplicate check (2 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E1Q30 (e1q11) ~ E5Q47 (e5q19) | 0.00 | 0.60 |
| E4Q48 (e4q46) ~ E5Q21 (e5q26) | 0.00 | 0.60 |
