---
id: azure-ai-vision
title: Image, video and multimodal vision in Microsoft Foundry
platform: azure
summary: Image generation and mask-based editing with gpt-image models, video generation and remix with Sora, image understanding with multimodal chat models, Content Understanding for images and video, and the Image Analysis retirement.
verified: 2026-12
---
Vision work in Foundry splits into **generation** (images and videos from prompts and reference media) and **understanding** (captions, questions, extraction). Multimodal LLMs and **Content Understanding** now cover most scenarios that Azure Vision Image Analysis used to handle.

## Generating images
tags: azure.ai-vision-gen
> - Use a **`gpt-image`** series deployment; `dall-e-3` is retired.
> - `images/generations` takes `prompt`, `size`, `quality` (`low`, `medium`, `high`), `n` (1 to 10), `output_format` (`png` or `jpeg`) and `output_compression` (JPEG only).
> - `background: transparent` needs PNG output.
> - Output is base64 (`b64_json`); `response_format` isn't supported by these models.
> - Streaming with `partial_images` returns intermediate previews.

Some `gpt-image` models are limited access and need an approved application.

## Editing images and inpainting
tags: azure.ai-vision-gen
> - `images/edits` is **multipart form data** with one or more input images (up to 16) and a prompt.
> - For **inpainting**, add a **mask**: a PNG the **same size** as the input whose **transparent** pixels mark the area to change.
> - `input_fidelity` controls how closely the output keeps features of the input images, such as faces.
> - Several reference images can be combined (for example a product photo and a style image).

## Generating and editing video
tags: azure.ai-vision-gen
> - **Sora 2** (preview) supports text to video, image to video and **remix** of a generated video; output can include audio.
> - Video creation is **asynchronous**: create the job, poll its status, then download the content.
> - SDK: `client.videos.create(...)`, `client.videos.retrieve(id)`, `client.videos.download_content(id)`, `client.videos.remix(video_id=..., prompt=...)`.
> - An `input_reference` image must match the requested output size; input images with **human faces are rejected**.
> - Real people, copyrighted characters and copyrighted music can't be generated; jobs expire after 24 hours.

Remix makes targeted changes (colour palette, lighting) while keeping the rest of the generated video.

## Understanding images with multimodal models
tags: azure.ai-vision
> - Send images as content parts with a public URL or a base64 **data URL**; up to **10 images** per request, 20 MB each.
> - `detail`: `low` (a 512 by 512 version, fewer tokens), `high` (detailed tiles, more tokens), `auto` (default).
> - Use the system message to set the task: short captions, detailed descriptions, comparisons across images, or answers grounded only in what is visible.
> - **Alt text**: ask for a concise description of the purpose and content; extended descriptions for complex images such as charts; avoid "image of".
> - Set an output token limit, or long descriptions are cut off.

Private-endpoint or firewalled image URLs aren't fetched; send base64 instead.

## Content Understanding for images and video
tags: azure.ai-vision, azure.ai-content-understanding
> - Base analyzers `prebuilt-image` and `prebuilt-video` are the parents for custom analyzers; `prebuilt-imageSearch` and `prebuilt-videoSearch` give RAG-ready descriptions.
> - Video analysis splits content into **segments** with transcripts and descriptions per segment.
> - Custom fields use **generate** (free description) or **classify** (fixed categories) for visual characteristics such as damage type or colour.
> - Results come back as markdown or JSON that matches your field schema.

## Azure Vision Image Analysis retirement
tags: azure.ai-vision
> - The Image Analysis API (v3.2 and v4.0) retires on **25 September 2028**.
> - Replacements: **Document Intelligence Read** for OCR, the **Face** API for face scenarios, **GPT models** in Foundry and **Content Understanding** for other image analysis.
> - New solutions should start on multimodal models or Content Understanding.
