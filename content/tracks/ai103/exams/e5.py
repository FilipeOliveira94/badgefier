from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 5"
CASE_NAME = "Lamna Healthcare"
CASE = """
**Overview.** Lamna Healthcare runs clinics and is building a patient intake assistant and a clinical notes pipeline.

**Existing environment.**
- Patients photograph their US health insurance cards at check-in.
- Doctors dictate notes in noisy exam rooms; many have strong accents.
- Notes are stored as text after transcription.

**Requirements.**
- Card fields such as member ID and plan must be captured without training a model.
- The assistant must block self-harm content in what patients type and in what it replies.
- Dictation accuracy for these doctors in these rooms must improve.
- Medications, dosages and diagnoses must be extracted from the transcribed notes.
"""

QS = [
# ---------------- case study (4)
Q('docx', 's', "Which analyzer should capture the insurance card fields?",
  ["prebuilt-healthInsuranceCard.us", "prebuilt-documentSearch", "prebuilt-imageSearch", "prebuilt-layout"],
  "A", "A domain-specific prebuilt analyzer extracts card fields with no training.", case=True, source=CUPRE,
  why=["Prebuilt card fields.", "RAG markdown, not card fields.", "Image description only.", "Layout without card fields."]),
Q('rai', 's', "How should the self-harm requirement be configured in the assistant's guardrail?",
  ["Self-harm on input and output", "Self-harm risk on tool call only", "Protected material on output only", "Indirect attacks on user input only"],
  "A", "Content risks can be scanned at the user input and output intervention points.", case=True, source=GUARD,
  why=["Covers both directions.", "Misses patient and reply text.", "Wrong risk.", "Wrong risk."]),
Q('speech', 's', "Which training data should you use to improve dictation accuracy?",
  ["Audio recordings with human-made reference transcripts", "Plain text lists of drug names with no audio at all", "A set of SSML files with phoneme tags for each word", "Synthetic speech created with a neural voice for each term"],
  "A", "Audio with reference transcriptions improves recognition for specific speakers and audio conditions.", case=True, source=CSPEECH,
  why=["Targets accents and noise.", "Helps vocabulary, not acoustics.", "SSML is for speech output.", "Doesn't match real rooms or speakers."]),
Q('text', 's', "Which feature fits the extraction requirement for clinical notes?",
  ["Text Analytics for health", "Key phrase extraction", "Language detection", "Opinion mining"],
  "A", "Text Analytics for health is a core Language feature for medical entities.", case=True, source=LANG,
  why=["Medical entities.", "Generic phrases.", "Language only.", "Opinions only."]),

# ---------------- D1 plan (4)
Q('plan', 's', "A router step picks one of four intents for millions of short messages a day. Quality tests pass with a small model. What should you use?",
  ["A small language model", "A large reasoning model", "A video generation model", "A speech synthesis voice"],
  "A", "Small models suit narrow, high-volume tasks when they pass your evaluations.", source=FBENCH,
  why=["Cheap and fast for a narrow task.", "Costly overkill.", "Wrong modality.", "Wrong modality."]),
Q('plan', 's', "Several agents in different apps need the same governed retrieval over HR content. What should you plan?",
  ["One shared Foundry IQ knowledge base", "A separate file search store per agent", "A copy of the documents in each prompt", "A fine-tuned model per agent"],
  "A", "Several agents can share one knowledge base.", source=FIQ,
  why=["Shared, governed retrieval.", "Duplicates and drifts.", "Exceeds context and leaks.", "Costly and stale."]),
Q('plan', 's', "A data assistant must load an uploaded CSV, compute statistics and draw a chart. Which agent tool fits?",
  ["Code interpreter", "File search", "Web search", "Memory search"],
  "A", "Code interpreter runs Python in a sandbox for calculations and charts.", source=TOOLCAT,
  why=["Runs Python on data.", "Retrieves text passages.", "Public web.", "Recalls user facts."]),
Q('plan', 'm2', "Which two kinds of content belong in retrieval tools rather than in agent memory? Each correct answer is a complete solution.",
  ["The company's product catalog", "Policy manuals used by every user", "A user's preferred language", "A user's usual report format", "A summary of the user's last chat"],
  "AB", "Shared reference content belongs in retrieval; per-user facts belong in memory.", source=MEMORY,
  why=["Shared reference data.", "Shared reference data.", "User profile memory.", "Procedural memory.", "Chat summary memory."]),

# ---------------- D1 setup (3)
Q('setup', 's', "In standard setup, the project's identity can't create vector stores in your search service. Which roles does it need there?",
  ["Search Index Data Contributor and Search Service Contributor", "Search Index Data Reader only on the service", "Storage Blob Data Reader and Cosmos DB Operator", "Cognitive Services User and Reader on the service"],
  "A", "The project identity needs both search roles to create and write vector stores.", source=STDSETUP,
  why=["Manage indexes and write data.", "Read only.", "Wrong resources.", "Wrong roles for search."]),
Q('setup', 's', "A new agent version answers worse than the previous one. What is the fastest fix?",
  ["Roll back to the prior version", "Delete the project and start again", "Lower the deployment's TPM quota", "Change the guardrail to annotate only"],
  "A", "Agent versions are snapshotted automatically, so you can compare and roll back.", source=AGENTS,
  why=["Restores the known-good version.", "Destroys everything.", "Unrelated.", "Unrelated to quality."]),
Q('setup', 's', "Your MCP server has only a private endpoint in your virtual network. Which agent setup is required?",
  ["Standard setup with your own VNet", "Basic setup with a public IP allow list", "Basic setup with a custom domain name", "Any setup, with require_approval set"],
  "A", "Private MCP endpoints require standard setup with private networking (BYO VNet).", source=MCP,
  why=["Reaches private endpoints.", "Basic can't reach private servers.", "Doesn't add private access.", "Approval isn't networking."]),

# ---------------- D1 ops (4)
Q('ops', 's', "Your subscription has 240K TPM of a model in one region. You have two resources there. How can you split it?",
  ["Deployments in both resources whose total is at most 240K", "240K in each resource, since quota is per resource", "Only one deployment per region per subscription", "Any amount, as quota is checked monthly"],
  "A", "Quota is per subscription, region, model and deployment type, shared across resources.", source=QUOTA,
  why=["Shared regional quota.", "Quota isn't per resource.", "Several deployments are allowed.", "Checked per deployment, not monthly."]),
Q('ops', 's', "429 errors appear during a regional peak, though your deployment is under its TPM. What should the client do?",
  ["Retry it later with backoff", "Delete and recreate the deployment", "Raise max_output_tokens on each call", "Switch every call to streaming mode"],
  "A", "System capacity throttling is transient; retry with backoff.", source=QUOTA,
  why=["Recommended for transient throttling.", "Unneeded disruption.", "More tokens, more throttling.", "Doesn't avoid throttling."]),
Q('ops', 's', "Token usage for a new agent shows quickly, but its cost isn't visible yet. When should cost data appear?",
  ["About 8 to 24 hours later", "Within 60 seconds", "At the end of the month", "Only after a budget is set"],
  "A", "Usage shows within minutes; cost appears 8 to 24 hours later.", source=COST,
  why=["Documented delay.", "Too soon.", "Too late.", "Budgets don't control cost data."]),
Q('ops', 's', "A script reads indexer status with a bearer token and gets 403. Which role should its identity have?",
  ["Search Service Contributor", "Search Index Data Reader", "Storage Blob Data Reader", "Foundry Agent Consumer role"],
  "A", "Get Indexer Status with Entra auth needs Search Service Contributor.", source=IXMON,
  why=["Allows indexer status.", "Query data only.", "Storage only.", "Agents only."]),

# ---------------- D1 rai (2)
Q('rai', 's', "A chat completion ends with finish_reason set to content_filter. What does this mean?",
  ["The output was filtered for safety", "The model ran out of output tokens for it", "A tool call is waiting for human approval", "The prompt was too long for the model to read"],
  "A", "content_filter means the completion was filtered; handle it in the app.", source=VISION,
  why=["Safety filtering.", "That is length.", "That is an approval request.", "That is a request error."]),
Q('rai', 's', "An agent's tool returns text from an external website. Where should a guardrail scan that text for injected instructions?",
  ["At the tool response intervention point", "At the user input intervention point", "At the model deployment level only", "At the output after the agent has replied"],
  "A", "The tool response point (agents only, preview) scans what tools return before the model uses it.", source=GUARD,
  why=["Scans tool results.", "The text isn't user input.", "Misses agent tool traffic.", "Too late to stop the injection."]),

# ---------------- D2 gen (5)
Q('gen', 's', "Without previous_response_id, how can you continue a conversation in the Responses API?",
  ["Add earlier output items to the input", "Send the response ID in the instructions field", "Reuse the same request ID header on each call", "Set temperature to 0 so the model remembers"],
  "A", "You can chain manually by adding earlier output items to the next input list.", source=RESP,
  why=["Manual chaining.", "Instructions don't load history.", "Request IDs don't carry context.", "Temperature isn't memory."]),
Q('gen', 's', "You want evaluation runs scheduled from code and stored in the project. Which SDK should you use?",
  ["azure-ai-projects", "azure-storage-blob", "azure-search-documents", "azure-ai-translation-text"],
  "A", "The Foundry SDK (azure-ai-projects) runs evaluations in the project.", source=SDK,
  why=["Foundry SDK.", "Storage SDK.", "Search SDK.", "Translator SDK."]),
Q('gen', 's', "A streamed response stops, but the HTTP status was 200. Where should you look for the error?",
  ["In an error event inside the stream", "In the HTTP status code returned at the start", "In the response headers sent before the text", "In the model deployment's diagnostic logs"],
  "A", "Mid-stream errors can arrive as error events while the status stays 200.", source=RESP,
  why=["Errors arrive in the stream.", "It was already 200.", "Headers came before the error.", "The app must handle the event."]),
Q('gen', 's', "Which Responses API tool lets the model run Python with an automatic container?",
  ["code_interpreter", "image_generation", "function", "web_search_preview"],
  "A", "code_interpreter with container type auto runs Python in a managed container.", source=RESP,
  why=["Runs code.", "Creates images.", "Your code runs it.", "Searches the web; runs no code."]),
Q('gen', 's', "An app uses the Anthropic SDK with a Claude deployment in Foundry. Which endpoint shape applies?",
  ["https://<resource>.services.ai.azure.com/anthropic", "https://<resource>.openai.azure.com/openai/v1", "https://<resource>.cognitiveservices.azure.com/", "https://<resource>.search.windows.net/anthropic"],
  "A", "The Anthropic SDK uses the /anthropic path on the services endpoint.", source=SDK,
  why=["Anthropic SDK endpoint.", "OpenAI SDK endpoint.", "Foundry Tools endpoint.", "Search service."]),

# ---------------- D2 agent (5)
Q('agent', 'dd', "Complete the code that approves a pending MCP tool call.\n```python\ninput_list.append(McpApprovalResponse(\n    type=\"{{1}}\",\n    approve=True,\n    {{2}}=item.id,\n))\n```",
  [["mcp_approval_response", "mcp_approval_request", "function_call_output"], ["approval_request_id", "call_id", "response_id"]],
  "AA", "An mcp_approval_response item references the request with approval_request_id.", source=MCP),
Q('agent', 's', "A read-only search tool should run freely, while other MCP tools need approval. How should you set require_approval?",
  ["{\"never\": [\"search\"]}", "\"never\" for the whole server", "\"always\" for the whole server", "{\"always\": [\"search\"]}"],
  "A", "A never list exempts named tools; the rest still need approval.", source=MCP,
  why=["Only search skips approval.", "Removes all approvals.", "Search would need approval too.", "Only search would need approval."]),
Q('agent', 's', "A non-streaming MCP call that runs for three minutes fails. What explains it?",
  ["MCP calls time out after 100 seconds", "MCP calls are limited to ten output tokens", "The server_label value is too long for it", "Approval requests expire after 30 seconds"],
  "A", "Non-streaming MCP tool calls time out after 100 seconds; long work needs background mode.", source=MCP,
  why=["Documented timeout.", "No such limit.", "Not a timing issue.", "No such rule."]),
Q('agent', 's', "Staff documents live in SharePoint. Which built-in tool connects an agent to them directly?",
  ["SharePoint", "Code interpreter", "Image generation", "Computer use"],
  "A", "The SharePoint tool grounds agents in SharePoint content.", source=TOOLCAT,
  why=["SharePoint content.", "Runs code.", "Creates images.", "Operates a computer UI."]),
Q('agent', 's', "Security policy forbids web search in every Foundry account of a subscription. What should you do?",
  ["Register the OpenAI.BlockedTools.web_search feature", "Remove the Foundry User role from all developers", "Delete every Bing Custom Search resource", "Set a guardrail that blocks the word web"],
  "A", "Registering the blocked-tools feature disables web search for all accounts in the subscription.", source=WEB,
  why=["Subscription-wide control.", "Stops all development.", "General web search doesn't need Bing resources.", "Doesn't disable the tool."]),

# ---------------- D2 multi (3)
Q('multi', 's', "When is splitting one agent into several agents most justified?",
  ["When roles need different tools or permissions", "Whenever the prompt exceeds 200 words", "Whenever more than one user is online at the same time", "When the model is a reasoning model"],
  "A", "Multi-agent designs add cost and latency; split when roles, tools or permissions differ.", source=MAF,
  why=["Clear separation of duties.", "Length alone isn't a reason.", "Users don't need more agents.", "Model type isn't a reason."]),
Q('multi', 'yn', "For each statement about Microsoft Agent Framework, select Yes if it is true.",
  ["Context providers can supply memory to an agent.", "It is installed in Python with pip install agent-framework.", "It is available only for .NET."],
  "YYN", "Context providers give agents memory; the Python package is agent-framework; it supports .NET, Python and Go (preview).", source=MAF,
  why=["Context providers handle memory.", "Correct package.", "Python and Go too."]),
Q('multi', 's', "An Agent Framework agent works locally and should run on Foundry with its own Entra identity. What should you deploy?",
  ["A hosted agent container", "A prompt agent copy", "A Foundry portal workflow", "A model router endpoint"],
  "A", "Hosted agents run your framework code as a container with a dedicated agent identity.", source=HOSTED,
  why=["Runs your code with identity.", "Loses the code.", "Retiring and not code.", "Routes model calls only."]),

# ---------------- D2 tune (4)
Q('tune', 's', "Which parameter caps total output, including reasoning, for a reasoning model in the Responses API?",
  ["max_output_tokens", "max_tokens", "max_completion_tokens", "stop"],
  "A", "Responses uses max_output_tokens; chat completions uses max_completion_tokens.", source=REASON,
  why=["Responses API cap.", "Unsupported on reasoning models.", "Chat completions name.", "Stops on text, not a cap."]),
Q('tune', 's', "Quality from a reasoning model drops after a prompt change. What should you try first?",
  ["Restate the goal, limits and output contract", "Raise reasoning_effort to its highest setting", "Add temperature and top_p values to the request", "Double the maximum output token cap on each call"],
  "A", "Guidance says to fix the prompt's goal, constraints and output contract before tuning reasoning_effort.", source=REASON,
  why=["Fixes the root cause.", "A tuning knob, not the first fix.", "Unsupported on reasoning models.", "Doesn't fix the prompt."]),
Q('tune', 's', "Legal review needs the best possible model on every request, whatever the cost. Which routing mode fits?",
  ["Quality", "Balanced", "Cost", "Random"],
  "A", "Quality mode picks the highest-quality model and ignores cost.", source=ROUTER,
  why=["Highest quality.", "Trades some quality for cost.", "Favours cost.", "Not a mode."]),
Q('tune', 's', "Agent replies feel slow. Which tool shows how much time each model call and tool call took?",
  ["Agent tracing", "Cost analysis view", "Quota page", "Model catalog page"],
  "A", "Traces show each step with timing, so you can break down latency.", source=TRACE,
  why=["Per-step timing.", "Spend only.", "Limits only.", "Model info only."]),

# ---------------- D3 vgen (3)
Q('vgen', 's', "Users want to see a rough preview while an image is still generating. What should you enable?",
  ["Streaming with partial_images", "A higher n value", "output_compression at 50", "input_fidelity set to high"],
  "A", "Streaming with partial_images returns intermediate images.", source=IMG,
  why=["Intermediate previews.", "More final images.", "Smaller JPEGs.", "Applies to edits."]),
Q('vgen', 's', "output_compression seems to have no effect. What is the likely reason?",
  ["The output format is PNG", "The quality is set to low", "The prompt is too short", "n is greater than 1"],
  "A", "output_compression applies to JPEG output only.", source=IMG,
  why=["Only JPEG is compressed.", "Unrelated.", "Unrelated.", "Unrelated."]),
Q('vgen', 's', "A nightly job creates videos and downloads them two days later, but they are gone. Why?",
  ["Video jobs expire after 24 hours", "Videos are deleted after 1 hour", "Downloads need a separate Sora Pro plan", "Remix replaced the originals"],
  "A", "Video generation jobs expire after 24 hours; download promptly.", source=VIDEO,
  why=["Documented expiry.", "Wrong duration.", "No such plan.", "Remix creates a new video."]),

# ---------------- D3 vision (3)
Q('vision', 's', "You don't set detail when sending an image. What does the model use?",
  ["auto", "low", "high", "original"],
  "A", "auto is the default; the model picks low or high from the image size.", source=VISION,
  why=["Default.", "Must be set.", "Must be set.", "Not a value."]),
Q('vision', 's', "A photo library needs a one-paragraph description of each image for search. Which analyzer fits?",
  ["prebuilt-imageSearch", "prebuilt-documentSearch", "prebuilt-audioSearch", "prebuilt-read"],
  "A", "prebuilt-imageSearch gives image descriptions and insights for retrieval.", source=CUPRE,
  why=["Image descriptions.", "Documents.", "Audio.", "Document OCR."]),
Q('vision', 's', "Each scene of a cooking video needs a free-text description of what the chef is doing. Which analyzer setup fits?",
  ["From prebuilt-video with a generate field", "Based on prebuilt-document with an extract field", "Based on prebuilt-image with a classify field", "Based on prebuilt-audio with no fields at all"],
  "A", "Video analyzers derive from prebuilt-video; generate creates free-form values such as scene descriptions.", source=CU,
  why=["Video plus free text.", "Wrong media; extract is documents only.", "Single images, fixed labels.", "Audio only."]),

# ---------------- D4 text (2)
Q('text', 's', "You call the Translator text API without choosing a model. Which model translates?",
  ["Neural machine translation", "A GPT model in your project", "A custom speech model", "A model router deployment"],
  "A", "NMT is the default; an LLM is optional.", source=TRANSL,
  why=["Default engine.", "Only when selected.", "Speech recognition.", "Not used by Translator."]),
Q('text', 's', "Your strict schema uses minLength on a string, and the request fails. What should you do?",
  ["Remove minLength and check length in code", "Set strict to false but keep the minLength rule", "Move the minLength rule into the system message", "Wrap the string in an anyOf at the schema root"],
  "A", "minLength isn't supported in structured outputs; validate it in your code.", source=STRUCT,
  why=["Supported approach.", "Loses schema guarantees.", "Not enforced.", "Root anyOf isn't allowed."]),

# ---------------- D4 speech (2)
Q('speech', 's', "Which Speech option uses the LLM-powered model for transcribing recorded files?",
  ["Fast transcription with enhanced mode", "Batch transcription with diarization", "Real-time recognition with phrase lists", "Text to speech with SSML"],
  "A", "Azure LLM Speech runs through enhanced mode on the fast transcription endpoint.", source=SPEECH,
  why=["LLM Speech.", "Not LLM Speech.", "Not LLM Speech.", "Output speech."]),
Q('speech', 's', "Whisper transcripts feed a chat app. What should you know about content filtering?",
  ["It isn't applied to Whisper", "It always blocks transcripts with profanity", "It runs only on the audio waveform itself", "It needs a separate Whisper guardrail"],
  "A", "Content filtering isn't applied to prompts and completions of audio models such as Whisper; scan the text yourself.", source=AUDIO,
  why=["Documented behaviour.", "Not applied.", "Not applied.", "No such guardrail."]),

# ---------------- D5 search (4)
Q('search', 's', "What should an app send to a knowledge base retrieve action for a follow-up question?",
  ["The query and the conversation history", "Only the latest user message", "A pre-computed query vector for the index", "The index's admin key"],
  "A", "Retrieve takes a query and conversation history so the planner can resolve follow-ups.", source=AGENTIC,
  why=["Context for follow-ups.", "Loses context.", "The service plans queries.", "Not part of the call."]),
Q('search', 's', "Some documents fail during indexing because the embedding model throttles. What does Microsoft suggest?",
  ["Run the indexer on a schedule, such as every 5 minutes", "Set the built-in retry count to 50 in the indexer", "Remove the embedding skill from the skillset", "Lower the index's replica count to 1"],
  "A", "Indexer retries aren't configurable; a frequent schedule picks up throttled documents.", source=IVEC,
  why=["Catches throttled documents.", "Retry logic can't be configured.", "Loses vectors.", "Unrelated."]),
Q('search', 's', "You want structure-aware chunks that keep headings with their paragraphs. Which skill fits?",
  ["Azure Content Understanding", "Text Split by pages", "Language Detection", "Entity Linking"],
  "A", "The Content Understanding skill does layout-aware semantic chunking.", source=SKILLS,
  why=["Semantic chunking.", "Fixed-size chunks.", "No chunking.", "No chunking."]),
Q('search', 'm2', "Which two settings must an indexer have to extract images from documents? Each correct answer is a complete solution.",
  ["imageAction set to generateNormalizedImages", "dataToExtract set to contentAndMetadata", "parsingMode set to jsonArray", "imageAction set to none", "dataToExtract set to storageMetadata"],
  "AB", "Image extraction needs an imageAction that generates images and dataToExtract contentAndMetadata with default parsing.", source=IMGSEARCH,
  why=["Generates images.", "Required content setting.", "Must be default.", "Disables images.", "No content extracted."]),

# ---------------- D5 docx (2)
Q('docx', 's', "Call recordings must yield topics, sentiment and key insights. Which analyzer fits?",
  ["prebuilt-callCenter", "prebuilt-videoSearch", "prebuilt-documentFields", "prebuilt-contract"],
  "A", "prebuilt-callCenter extracts topics, sentiment and insights from call recordings.", source=CUPRE,
  why=["Call recordings.", "Video.", "Document fields.", "Contracts."]),
Q('docx', 's', "Which analyzers can be set as baseAnalyzerId for a custom analyzer?",
  ["prebuilt-document, image, audio and video", "Any prebuilt analyzer in the analyzer catalog", "Only prebuilt-read and prebuilt-layout", "Only domain analyzers like invoice"],
  "A", "Only the four base analyzers can be parents for custom analyzers.", source=CUPRE,
  why=["The four bases.", "Not every analyzer.", "Not bases.", "Not bases."]),
]
