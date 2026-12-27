---
id: aws-ai-prompting
title: Prompt engineering for foundation models
platform: aws
summary: Prompt parts, zero-shot, few-shot and chain-of-thought prompting, templates, best practices, and prompt risks such as injection, jailbreaking, poisoning and exposure.
verified: 2026-12
---
Prompt engineering is the cheapest way to change a foundation model's behaviour: no training, instant iteration.

## Parts of a prompt
tags: prompting
> - **Instruction**: the task. **Context**: background or role. **Input data**: the text to work on. **Output format**: the shape of the answer.
> - **Negative prompts** say what to leave out (common for image models). Name only the thing: "text, watermark", not "no text".
> - A **system prompt** sets persistent role and rules for a conversation.

Models do not remember earlier API calls; a chat application resends earlier turns as part of each prompt.

## Prompting techniques
tags: prompting
> - **Zero-shot**: instruction only, no examples. **One-shot** (single-shot): one example. **Few-shot**: several examples showing the pattern (in-context learning).
> - **Chain-of-thought**: ask the model to reason step by step before answering; helps multi-step problems.
> - **Prompt templates**: reusable prompts with placeholders filled at run time.

Other named techniques: self-refine (critique and improve its own answer), least-to-most (solve sub-problems in order), generated knowledge (list facts first, then answer).

## Best practices
tags: prompting
> - Be **specific and concise**: state the task, audience, length and format.
> - Give context and examples; put instructions before or clearly separated from the data (for example with tags).
> - **Experiment** and iterate; keep versions; add **guardrails** for safety.

Benefits: better response quality, faster discovery of what a model can do, and control without fine-tuning.

## Prompt risks
tags: prompting, aws.ai-security
> - **Prompt injection** (hijacking): input that overrides the developer's instructions; can be **indirect** through documents or web pages the model reads.
> - **Jailbreaking**: tricks that bypass a model's safety rules.
> - **Poisoning**: malicious data planted in training or retrieval sources. **Exposure** (leakage): revealing the system prompt or sensitive data.

Mitigations: validate and sanitise input, separate trusted instructions from untrusted content, least-privilege tools, the **prompt attack** filter in Amazon Bedrock Guardrails, output filtering, and regular security testing. Under the shared responsibility model, protecting the application from prompt injection is the customer's job.
