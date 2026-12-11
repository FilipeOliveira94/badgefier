---
id: azure-ai-language-speech
title: Text analysis, translation and speech in Foundry Tools
platform: azure
summary: Azure Language in Foundry Tools (core and legacy features), LLM text analysis with structured outputs, Azure Translator with NMT or LLM models, Azure Speech recognition, custom speech, text to speech, Voice Live and OpenAI audio models.
verified: 2026-12
---
Text and speech features come from two places: **Foundry Tools** (Azure Language, Translator and Speech, with fixed APIs) and **generative models** (prompted for extraction, summaries, tone and translation). Pick the tool for deterministic, high-volume tasks and the model for flexible, domain-specific output.

## Azure Language in Foundry Tools
tags: azure.ai-language
> - Core (recommended for new work): **PII detection** (redaction), **language detection**, **named entity recognition** (prebuilt and custom NER), **Text Analytics for health**.
> - Legacy (supported for existing apps): sentiment and opinion mining, key phrases, summarization, CLU, custom text classification, question answering, entity linking.
> - An **Azure Language MCP server** (preview) exposes these features as agent tools.
> - Use Foundry or the SDK; most core features can be tried without code in the Foundry portal.

For new sentiment, summary or topic extraction, prompt a model with a strict output schema.

## Text analysis with language models
tags: azure.ai-language
> - Ask for **structured outputs** (JSON Schema, `strict: true`) when code consumes entities, topics or labels.
> - Put the label set, definitions and edge cases in the instructions; add a few examples for consistency.
> - Detect sentiment, tone, safety issues and sensitive content in the same call, but keep PII redaction deterministic (Azure Language PII) when compliance depends on it.
> - Customize for domain tasks (compliance summaries, clause extraction) with instructions, examples and retrieved reference text; fine-tune only if that fails.

## Azure Translator in Foundry Tools
tags: azure.ai-language
> - Text translation API **2026-06-06** (GA): default **neural machine translation (NMT)** or an optional **LLM** deployment (needs a Foundry resource).
> - LLM translation adds **tone** (formal, informal, neutral), **gender** (male, female, neutral) and **adaptive custom translation** with up to five reference translation pairs or an adaptive dataset.
> - Limits per request: NMT 1,000 elements of up to 50,000 characters; LLM 50 elements of up to 5,000 characters.
> - Billing: NMT per source character, LLM per input and output token.
> - Document translation keeps file formatting for whole documents.

## Speech to text and custom speech
tags: azure.ai-speech
> - **Real-time** transcription for streaming audio; **fast transcription** for files when you need results quickly (includes **LLM Speech** for transcribe and translate); **batch transcription** for large volumes asynchronously.
> - **Custom speech** improves accuracy for domain terms or noisy audio: train with plain text, structured text, pronunciations, or audio with human transcripts.
> - Measure with **word error rate (WER)** against human transcripts before and after training.
> - A custom model needs a deployed **custom endpoint**, except for batch transcription.
> - **Language identification** works alone or with transcription and translation.

## Text to speech, translation and Voice Live
tags: azure.ai-speech
> - **Neural voices** with **SSML** for pitch, rate, volume and pronunciation; **custom voice** is limited access.
> - **Speech translation**: real-time speech to text or speech to speech in other languages.
> - **Voice Live**: one managed speech-to-speech API over **WebSocket** that combines recognition, a generative model and synthesis, with noise suppression, echo cancellation, interruption and end-of-turn detection, function calling and avatars.
> - Voice Live accepts phrase lists, custom speech and custom voice.

Choose Voice Live instead of chaining speech to text, an LLM and text to speech yourself when latency matters.

## Audio with OpenAI models in Foundry
tags: azure.ai-speech
> - **Realtime API**: low-latency, two-way audio conversations.
> - **Audio completions**: audio in or out through chat completions, so the model reasons over speech directly.
> - **Audio API** (`/audio`): transcription, translation and text to speech.
> - Content filtering isn't applied to audio transcription models such as Whisper.
