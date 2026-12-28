---
id: azure-ai-vision
title: Image, video and multimodal vision in Microsoft Foundry
platform: azure
summary: Image generation and mask-based editing with gpt-image models, what the Sora 2 retirement means for video generation, image understanding with multimodal chat models, Content Understanding for images and video, and the Image Analysis retirement.
verified: 2026-12
---
Vision work in Foundry splits into **generation** (images and videos from prompts and reference media) and **understanding** (captions, questions, extraction). Multimodal LLMs and **Content Understanding** now cover most scenarios that Azure Vision Image Analysis used to handle.

## Generating images
tags: azure.ai-vision-gen
> - Use a current **`gpt-image`** model; `dall-e-3` and `gpt-image-1` are retired. Quota is counted in **requests per minute**.
> - `images/generations` takes `prompt`, `size`, `quality` (`low`, `medium`, `high`), `n` (1 to 10), `output_format` (`png` or `jpeg`) and `output_compression` (JPEG only).
> - `gpt-image-2` and later take custom sizes: both edges a **multiple of 16**, at most 3,840 pixels, ratio at most **3:1**.
> - Output is base64 (`b64_json`); `response_format` isn't supported by these models.
> - Streaming with `partial_images` returns intermediate previews.
> - Agents draw with the **image generation tool**: it needs a chat model and an image model in the same project, and returns base64 in the `result` of an **`image_generation_call`** item.

A complex prompt can take up to 60 seconds, so set the client's timeout above that. If the image deployment isn't named after its model, send its name in the `x-ms-oai-image-generation-deployment` header. A transparent background needs PNG output, and not every model supports it. Models retire within about a year: check the retirement schedule before you choose one.

## Editing images and inpainting
tags: azure.ai-vision-gen
> - `images/edits` is **multipart form data** with one or more input images (up to 16) and a prompt.
> - A mask is optional: without one, the prompt alone directs the edit. For **inpainting**, add a **mask**: a PNG the **same size** as the input whose **transparent** pixels mark the area to change.
> - `input_fidelity` controls how closely the output keeps features of the input images, such as faces.
> - Several reference images can be combined (for example a product photo and a style image). With a mask, put the picture to change **first**: the mask applies to the first image.
> - To keep a character or product the same across pictures, send a reference picture of it with each edit request. The image API of `gpt-image` models has no `seed` parameter.

## Generating and editing video
tags: azure.ai-vision-gen
> - **Sora 2**, the video model in Azure OpenAI, was **retired in 2026** (its last version on 2 November), and Microsoft's retirement page names no replacement.
> - The exam's skills outline still lists generating and editing videos, so know the pattern: video creation is **asynchronous** (create a job, poll its status, download the result).
> - **Remix** changed one aspect of a generated video, such as its lighting, and kept the rest.
> - Results of a job expire, so download them soon.

Check the model catalog and the retirement schedule before you plan a video feature.

## Understanding images with multimodal models
tags: azure.ai-vision
> - Send images as content parts with a public URL or a base64 **data URL**; the number of images per request is limited (the vision guide says 10, the quotas page 50 for GPT-4o and GPT-4.1), 20 MB each. Send larger sets in batches.
> - `detail`: `low` (a 512 by 512 version, fewer tokens), `high` (detailed tiles, more tokens), `auto` (default).
> - Use the system message to set the task: short captions, detailed descriptions, comparisons across images, or answers grounded only in what is visible.
> - **Alt text**: ask for a concise description of the purpose and content; extended descriptions for complex images such as charts; avoid "image of".
> - Set an output token limit, or long descriptions are cut off.

Private-endpoint or firewalled image URLs aren't fetched; send base64 instead.

## Content Understanding for images and video
tags: azure.ai-vision, azure.ai-content-understanding
> - Base analyzers `prebuilt-image` and `prebuilt-video` are the parents for custom analyzers; `prebuilt-imageSearch` and `prebuilt-videoSearch` give RAG-ready descriptions.
> - Video analysis splits content into **segments** with transcripts and descriptions per segment.
> - Custom fields use **generate** (free description) or **classify** (fixed categories) for visual characteristics such as damage type or colour. Add an **Other** category to catch outliers: image analyzers return **no confidence scores**.
> - Results come back as markdown or JSON that matches your field schema.

## Azure Vision Image Analysis retirement
tags: azure.ai-vision
> - The Image Analysis API (v3.2 and v4.0) retires on **25 September 2028**.
> - Replacements: **Document Intelligence Read** for OCR, the **Face** API for face scenarios, **GPT models** in Foundry and **Content Understanding** for other image analysis.
> - New solutions should start on multimodal models or Content Understanding.
