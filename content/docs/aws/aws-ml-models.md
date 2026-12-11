---
id: aws-ml-models
title: Choosing models and AI services on AWS
platform: aws
summary: Managed AI services, SageMaker AI built-in algorithms and JumpStart, Bedrock foundation models, RAG patterns and the cost, latency and accuracy trade-offs between them.
verified: 2026-12
---
Start with the least custom option that meets the requirement: a managed AI service, then a foundation model with prompting or RAG, then a fine-tuned model, and only then a model you train yourself.

## Managed AI services
tags: aws.ml-select
> - **Textract**: text, forms and tables from scanned documents.
> - **Rekognition**: objects, faces, text and moderation labels in images and video.
> - **Comprehend**: entities, sentiment, key phrases, PII, custom classification; **Comprehend Medical** for clinical text.
> - **Transcribe** (speech to text), **Translate**, **Polly** (text to speech), **Lex** (chatbots), **Personalize** (recommendations).

These need no ML expertise and no training infrastructure. Choose them when the task matches their built-in capability and accuracy is acceptable; customize (for example Comprehend custom classifiers) before building your own model.

## SageMaker AI built-in algorithms
tags: aws.ml-select, ml-algorithms
> - Tabular classification and regression: **XGBoost**, LightGBM, CatBoost, Linear Learner, AutoGluon-Tabular, k-NN, Factorization Machines (sparse data).
> - Time series: **DeepAR**. Anomaly detection: **Random Cut Forest**; suspicious IP use: **IP Insights**.
> - Clustering: **k-means**; dimensionality reduction: **PCA**; topics: LDA, NTM.
> - Text: **BlazingText** (Word2vec, text classification), Seq2Seq; images: classification, object detection, semantic segmentation.

**SageMaker JumpStart** adds pre-trained open models and solution templates you can fine-tune and deploy. Use a framework container (PyTorch, TensorFlow, scikit-learn, Hugging Face) with your own script when no built-in algorithm fits.

## Choosing a foundation model in Bedrock
tags: aws.ml-select
> - Match **modality** (text, image, embeddings, multimodal), **context window** and supported languages to the task.
> - Compare **quality** with Bedrock evaluations on your own prompts, not on general benchmarks only.
> - Weigh **latency** (time to first token, tokens per second) and **price per token**; smaller models are faster and cheaper.
> - Check feature support: tool use, structured output, prompt caching, batch inference, fine-tuning, Regions and service tiers.

Interpretability matters for regulated decisions: a gradient-boosted tree with SHAP explanations may be preferred over an LLM for credit scoring even if both are accurate.

## Build, buy or customize
tags: aws.ml-select
> - **Prompt engineering** first: cheapest, instant to change.
> - **RAG** when answers must come from private or frequently changing documents.
> - **Fine-tuning** when the model must learn a style, format or narrow task that prompting cannot fix.
> - **Train your own** when the problem is tabular or highly specific and no pre-trained model fits.

| Requirement | Usual choice |
| --- | --- |
| Facts change daily | RAG (update the knowledge base, not the model) |
| Consistent tone or output schema | Fine-tuning or strong system prompt with examples |
| Lower cost at similar quality for one task | Distillation into a smaller model |
| Strict latency on simple classification | Small custom model on a SageMaker AI endpoint |

## RAG architecture patterns
tags: aws.ml-select, aws.ml-kb
> - **Managed RAG**: Bedrock Knowledge Bases handle parsing, chunking, embedding, storage and retrieval (`RetrieveAndGenerate` or `Retrieve`).
> - **Hybrid search** combines keyword and vector matching; good for product codes and names.
> - **Reranking** reorders retrieved chunks with a reranker model for higher relevance.
> - **GraphRAG** (Neptune Analytics) follows relationships between entities across documents.

Agentic RAG lets an agent decide when to retrieve and from which source. Structured data can be queried with natural-language-to-SQL instead of embeddings.

## Trade-offs: accuracy, latency and cost
tags: aws.ml-select, aws.ml-cost
> - Bigger models and longer prompts raise accuracy but also latency and token cost.
> - More training data or epochs improve accuracy until overfitting, at higher training cost.
> - **Ensembles** (bagging, boosting, stacking) improve accuracy; a cascade (cheap model first, large model only when unsure) cuts cost.
> - Routing simple requests to a smaller model is often the largest saving for GenAI apps.
