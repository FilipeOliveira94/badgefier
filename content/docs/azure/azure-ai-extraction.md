---
id: azure-ai-extraction
title: Retrieval pipelines and content extraction for Foundry agents
platform: azure
summary: Azure AI Search indexers and skillsets, image extraction with OCR and Text Merge, integrated vectorization and index projections, agentic retrieval with Foundry IQ knowledge bases, Content Understanding analyzers and Document Intelligence models.
verified: 2026-12
---
Grounding starts with ingestion: crack documents, enrich them with skills, chunk, embed and index. **Azure AI Search** (the engine under **Foundry IQ**) does this with indexers and skillsets; **Content Understanding** and **Document Intelligence** turn documents into clean markdown and fields.

## Indexers, skillsets and built-in skills
tags: azure.ai-search-ingest
> - An **indexer** pulls from a data source (Blob, SQL, Cosmos DB and others), runs a **skillset**, and writes to an **index**; schedule it for incremental runs.
> - Built-in skills (billed through an attached Foundry resource): **OCR**, **Image Analysis**, entity recognition, key phrases, language detection, **PII detection**, sentiment, text translation.
> - Model skills: **Azure OpenAI Embedding**, **GenAI Prompt** (chat completion during indexing, for example to verbalize images or summarize), **Azure Content Understanding** (layout and semantic chunking).
> - Utility skills: **Text Split**, **Text Merge**, **Shaper**, **Conditional**, **Document Extraction**.
> - **Custom skills**: **Web API** (your HTTP endpoint) or **AML** (a Foundry or Azure Machine Learning model).

## Images and OCR during indexing
tags: azure.ai-search-ingest
> - Set indexer `imageAction` to `generateNormalizedImages` (or `generateNormalizedImagePerPage` for PDFs) to extract images into `normalized_images`.
> - Run the **OCR** skill on `/document/normalized_images/*`, then **Text Merge** to insert OCR text into the document content at the right offset.
> - **Image Analysis** skill adds captions and tags; GenAI Prompt can write richer image descriptions.
> - Image extraction is billable, and OCR beyond the free 20 per indexer per day needs a billable Foundry resource attached to the skillset.

## Integrated vectorization and index projections
tags: azure.ai-search-ingest, azure.rag
> - Indexing side: **Text Split** (or Content Understanding) to chunk, then an **embedding skill** (Azure OpenAI Embedding, AML or Web API).
> - **Index projections** write chunks to a secondary index while the parent stays in the primary index.
> - Query side: a **vectorizer** in the vector profile turns query text into a vector with the **same** embedding model.
> - The **Import data** wizard in the portal builds this pipeline without code.
> - Query with **hybrid** search and the **semantic ranker** for the best grounding relevance.

## Agentic retrieval and Foundry IQ knowledge bases
tags: azure.ai-search-ingest, azure.ai-plan
> - A **knowledge base** orchestrates retrieval over one or more **knowledge sources** (indexed: a search index; remote: SharePoint, OneLake, web and others).
> - The app sends a **retrieve** action with the query and conversation history; an LLM can plan **subqueries**, run them in parallel and rerank with the semantic ranker.
> - Retrieval reasoning effort: **minimal** (no query planning), **low** (default), **medium**.
> - Output: merged content by default, or a written answer with **answer synthesis**; source references and an activity log are optional.
> - Permissions can be enforced at query time with the caller's Entra identity; several agents can share one knowledge base.

## Content Understanding analyzers
tags: azure.ai-content-understanding
> - **Azure Content Understanding in Foundry Tools** (GA API 2025-11-01) processes documents, images, audio and video with an **analyzer**.
> - Content extraction analyzers: `prebuilt-read` (OCR), `prebuilt-layout` (tables, sections, figures); they need no model deployment.
> - RAG analyzers: `prebuilt-documentSearch` (layout-aware **markdown**, figure descriptions, chunks), plus image, audio and video search analyzers.
> - Custom analyzers derive from `prebuilt-document`, `prebuilt-image`, `prebuilt-audio` or `prebuilt-video` with a **field schema**; methods **extract**, **classify**, **generate**.
> - `estimateFieldSourceAndConfidence` returns **confidence** (0 to 1) and **grounding** (source location) per field, for **document** analyzers only.

Custom analyzers use your own generative and embedding model deployments. Output is markdown for search and reasoning, or JSON for automation.

## Document Intelligence models
tags: azure.ai-content-understanding
> - **Azure Document Intelligence in Foundry Tools**: deterministic extraction from structured documents; GA API **v4.0 (2024-11-30)**.
> - `prebuilt-read` (printed and handwritten text), `prebuilt-layout` (text, tables, structure, markdown output), prebuilt invoice, receipt, ID, tax and mortgage models.
> - **Custom template** for fixed layouts, **custom neural** for varied layouts, **composed** models to combine several, and a **custom classifier** to route document types.
> - Choose Content Understanding for unstructured and multimodal content or generated fields; Document Intelligence for high-volume fixed forms.
