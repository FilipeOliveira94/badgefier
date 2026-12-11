from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 1"
CASE_NAME = "Tailwind Traders"
CASE = """
**Overview.** Tailwind Traders sells outdoor gear online and is building a customer support agent in Microsoft Foundry.

**Existing environment.**
- Product manuals are PDF files in Blob Storage; many pages are scanned diagrams with printed labels.
- An internal MCP server exposes order lookup and refund tools.
- The support web app runs on Azure App Service.

**Requirements.**
- Refunds must never be issued without a staff member confirming the call.
- Answers about products must use text from the manuals, including text printed inside diagrams.
- The web app must not store any API key for Foundry.
- Returning customers should not have to repeat their preferred language and shoe size in every new chat.
"""

QS = [
# ---------------- case study (4)
Q('rai', 's', "How should the agent's refund tool be configured to meet the refund requirement?",
  ["Set require_approval to always for the refund tool", "Lower the temperature of the agent's model", "Add a rule about refunds to the agent instructions", "Assign the Foundry Agent Consumer role to the staff"],
  "A", "With approval required, each refund call pauses as an mcp_approval_request until the app sends an approval response.", case=True, source=MCP,
  why=["The call waits for an explicit approval.", "Randomness has nothing to do with consent.", "Instructions can be ignored; no hard stop.", "A role lets people call agents, not approve tools."]),
Q('search', 's', "The manuals index must include the text printed inside the scanned diagrams. What should the indexing pipeline do?",
  ["Extract images, run OCR, merge the text", "Index the PDF metadata and skip the image content", "Run the Key Phrase Extraction skill on each PDF file", "Raise the vector dimensions of the embedding field"],
  "A", "imageAction extracts images, the OCR skill reads them and Text Merge puts the OCR text back into the content.", case=True, source=IMGSEARCH,
  why=["Images become text the index can search.", "Diagram text would be lost.", "Key phrases need text that OCR hasn't produced.", "Vectors can't contain text that was never extracted."]),
Q('setup', 's', "How should the web app authenticate to the Foundry project?",
  ["Use DefaultAzureCredential with the app's managed identity", "Store the resource key in an App Service app setting", "Put the resource key in the agent instructions", "Use a shared access signature on the project"],
  "A", "A managed identity with DefaultAzureCredential gets Entra tokens, so no key is stored.", case=True, source=SDK,
  why=["Keyless and works in App Service.", "Still a stored key.", "Exposes the key to the model.", "Projects don't use SAS tokens."]),
Q('plan', 's', "Which capability meets the returning-customer requirement?",
  ["Foundry memory with the memory search tool", "A longer conversation history kept for each chat", "A file search vector store created for each customer", "A higher max_output_tokens setting on the agent"],
  "A", "Foundry memory keeps user profile details across sessions; conversation history ends with the chat.", case=True, source=MEMORY,
  why=["Long-term memory across sessions.", "Short-term only; lost in a new chat.", "Built for documents, not preferences.", "Affects answer length only."]),

# ---------------- D1 plan (3)
Q('plan', 's', "A classifier labels short support emails into five fixed categories at high volume. Quality tests pass with several models. Which should you choose?",
  ["The smallest model that passes the tests", "The largest reasoning model available", "The model with the longest context window", "A video generation model for the attachments"],
  "A", "When several models meet the quality bar, the smallest one is usually cheapest and fastest.", source=FBENCH,
  why=["Meets quality at lowest cost and latency.", "Extra cost and latency for no gain.", "Context length isn't the constraint here.", "The task is text classification."]),
Q('plan', 's', "Agents must answer from SharePoint, OneLake and an existing search index, and must respect each user's document permissions. What should you use?",
  ["A Foundry IQ knowledge base", "A file search vector store per agent", "The web search tool with domain filters", "A code interpreter session per user"],
  "A", "A knowledge base queries several knowledge sources and can enforce permissions at query time.", source=FIQ,
  why=["Multi-source, permission-aware retrieval.", "Only files you upload to the agent.", "Public web only.", "Runs code; doesn't retrieve documents."]),
Q('plan', 'm2', "Which two tasks are better served by a Foundry Tool than by prompting a chat model? Each correct answer is a complete solution.",
  ["Transcribing a call recording to text", "Redacting PII with a fixed entity list", "Writing a friendly product description", "Brainstorming names for a new campaign", "Drafting a reply to a customer complaint"],
  "AB", "Speech and Language tools give fixed, repeatable outputs for transcription and PII redaction; creative writing suits a chat model.", source=LANG,
  why=["Azure Speech transcribes audio.", "Azure Language PII detection redacts reliably.", "Open-ended writing suits an LLM.", "Creative work suits an LLM.", "Free-form writing suits an LLM."]),

# ---------------- D1 setup (2)
Q('setup', 's', "A developer must build and test agents in one Foundry project. Which role assignment is the minimum?",
  ["Foundry User on the project", "Foundry Account Owner on the resource", "Owner on the whole resource group", "Foundry Agent Consumer on the project"],
  "A", "Foundry User (formerly Azure AI User) is the day-to-day development role on a project.", source=SDK,
  why=["Build and develop in the project.", "Creates resources; not needed to build.", "Far broader than needed.", "Can only call agents."]),
Q('setup', 's', "Your agents must keep conversation history in your own subscription for data sovereignty. Which setup should you use?",
  ["Standard setup with your own Cosmos DB", "Basic setup with Microsoft-managed storage", "Basic setup with a longer retention", "Standard setup with only your own storage"],
  "A", "Standard setup stores conversations and agent metadata in your Azure Cosmos DB for NoSQL account.", source=STDSETUP,
  why=["Conversations stay in your Cosmos DB.", "Data lives in Microsoft-managed resources.", "Basic setup has no BYO thread storage.", "Storage holds files; Cosmos DB holds conversations."]),

# ---------------- D1 ops (4)
Q('ops', 's', "A deployment with 600 RPM returns HTTP 429 although the app sends only 300 requests per minute. Requests arrive in bursts. Why?",
  ["RPM is enforced over windows of one or ten seconds", "The tokens per minute quota resets every hour", "Each request counts twice when it is streamed", "The deployment is in a different Azure region"],
  "A", "Rate limits are checked over short windows, so a burst can exceed the per-second share of the RPM.", source=QUOTA,
  why=["Bursts exceed the short-window limit.", "TPM is per minute, not hourly.", "Streaming doesn't double-count.", "Region doesn't explain bursts."]),
Q('ops', 's', "Your code receives HTTP 429 with a retry-after-ms header. What should it do?",
  ["Wait that long, then retry with capped backoff", "Retry at once in a tight loop until it succeeds", "Raise max_output_tokens and resend the same call", "Report the request to the user as a hard failure"],
  "A", "Honour retry-after-ms, then back off with jitter for a limited number of retries; failed calls still count.", source=QUOTA,
  why=["Recommended retry pattern.", "Failed calls count and make throttling worse.", "Output length doesn't reset throttling.", "A short wait usually succeeds."]),
Q('ops', 's', "Who can submit a request for more TPM quota in the Foundry portal?",
  ["A user with the Quota Request Operator role", "Any user with Reader on the whole subscription", "Any user with Foundry User on one of the projects", "Only the Microsoft account team for the tenant"],
  "A", "Requesting quota needs a permission such as the Quota Request Operator role.", source=QUOTA,
  why=["Role that permits quota requests.", "Read-only.", "Development role, not quota.", "Customers request it themselves."]),
Q('ops', 's', "An indexer run shows status Success, yet some documents are missing from the index. What explains this?",
  ["Errors stayed below the Max failed items setting", "The index has no semantic configuration", "The indexer ran on a schedule instead of on demand", "The vectorizer used a different model name"],
  "A", "A run can succeed with document errors when the error count stays under Max failed items; check the run's errors.", source=IXMON,
  why=["Errors under the limit still report Success.", "Semantic config affects ranking only.", "Schedules don't drop documents.", "Vectorizers act at query time."]),

# ---------------- D1 rai (2)
Q('rai', 's', "An agent reads web pages that may hide instructions such as 'ignore your rules'. Which guardrail risk targets this?",
  ["Indirect attacks", "User prompt attacks", "Protected material", "Self-harm"],
  "A", "Indirect attacks are instructions embedded in content the model reads, such as documents or tool results.", source=GUARD,
  why=["Covers injected instructions in content.", "Covers jailbreaks typed by the user.", "Covers copyrighted text or code.", "A harm category, not injection."]),
Q('rai', 'yn', "For each statement about Foundry guardrails, select Yes if it is true.",
  ["The tool call intervention point applies to agents only.", "An agent's own guardrail fully overrides its model's guardrail.", "Agents can use the annotate-only action."],
  "YYN", "Tool call and tool response points are agent-only; an agent guardrail replaces the model's; annotate alone is for models.", source=GUARD,
  why=["Tool points exist only for agents.", "Agent guardrail takes full precedence.", "Agents use annotate and block."]),

# ---------------- D2 gen (5)
Q('gen', 's', "You chain turns with previous_response_id. A new privacy rule makes you set store=false. What changes?",
  ["The app must resend the context itself", "The service still keeps history for 30 days", "previous_response_id works only with streaming", "Each response is deleted after one hour instead"],
  "A", "With store=false nothing is stored to chain from, so the app carries context forward.", source=RESP,
  why=["Stateless mode needs app-side history.", "store=false means it isn't stored for chaining.", "Streaming is unrelated.", "No such rule."]),
Q('gen', 's', "A report agent's task takes several minutes and the HTTP call times out. What should you use?",
  ["background=True, then poll the response status", "stream=True with a shorter max_output_tokens", "store=false so the response returns faster", "A second deployment of the same model"],
  "A", "Background mode queues the task; poll while it is queued or in progress. It requires store=true.", source=RESP,
  why=["Built for long-running tasks.", "Shorter output changes the result.", "Background needs stored responses.", "Doesn't shorten the task."]),
Q('gen', 's', "Which endpoint should an app use for embeddings in a Foundry resource?",
  ["https://<resource>.openai.azure.com/openai/v1", "https://<resource>.services.ai.azure.com/api/projects/<project>", "https://<resource>.cognitiveservices.azure.com/language", "https://<resource>.search.windows.net/indexes/docs"],
  "A", "The OpenAI v1 endpoint serves embeddings; the project endpoint doesn't route embedding requests.", source=SDK,
  why=["Handles embeddings and chat.", "Project endpoint doesn't route embeddings.", "A Language tool endpoint.", "A search service, not a model."]),
Q('gen', 's', "A RAG app answers well but sometimes adds facts that aren't in the retrieved chunks. Which evaluator measures this?",
  ["Groundedness", "Fluency score", "Coherence score", "Similarity score"],
  "A", "Groundedness checks whether the response stays within the supplied context.", source=RAGEVAL,
  why=["Detects claims not in the context.", "Language quality only.", "Logical flow only.", "Compares with a ground-truth answer."]),
Q('gen', 'm2', "Which two changes help a RAG app answer only from your documents? Each correct answer is a complete solution.",
  ["Tell the model to answer only from the sources", "Use hybrid search with the semantic ranker", "Raise the temperature to 1.5", "Remove the citations from the prompt", "Use a different embedding model for queries"],
  "AB", "Grounding instructions and better retrieval both reduce fabrication.", source=HYBRID,
  why=["Constrains the model to the context.", "Better chunks reach the prompt.", "More randomness, more invention.", "Citations help, not hurt.", "Query and index vectors must match."]),

# ---------------- D2 agent (5)
Q('agent', 's', "An agent returns a function_call item for get_stock. What must happen next?",
  ["Your app runs the function and returns its output", "The service runs the function in a sandbox", "The model runs the function on the next turn", "Foundry calls the function's OpenAPI endpoint"],
  "A", "Function tools run in your client; you send a function_call_output with the same call_id.", source=FUNC,
  why=["Client-side execution.", "That is code interpreter, not functions.", "Models don't execute code.", "That is the OpenAPI tool."]),
Q('agent', 's', "Your function needs about 15 minutes to finish a warehouse query. What should you do?",
  ["Start the job and return a status at once", "Increase the run expiry setting to 30 minutes", "Return the output later in a new conversation", "Call the function twice in parallel to save time"],
  "A", "Runs expire 10 minutes after creation, so slow work should run asynchronously and be polled separately.", source=FUNC,
  why=["Avoids the 10-minute expiry.", "The expiry isn't configurable here.", "Outputs must go to the same conversation.", "Doesn't shorten the work."]),
Q('agent', 's', "Users upload a few contracts in a chat and ask questions about them. Which tool fits?",
  ["File search", "Web search", "Code interpreter", "Browser automation"],
  "A", "File search parses, chunks and indexes uploaded files in a vector store for retrieval.", source=FILES,
  why=["Built for uploaded documents.", "Public web only.", "Runs code; not built for document Q&A.", "Drives web pages."]),
Q('agent', 's', "You want ten agents to share one curated set of tools with central credentials. What should you create?",
  ["A toolbox exposed through one MCP endpoint", "A copy of each tool defined inside every agent", "One project connection for each agent version", "A Bicep module that lists the tools for each agent"],
  "A", "A toolbox defines tools once and exposes them through a single MCP-compatible endpoint with central governance.", source=TOOLCAT,
  why=["Central, reusable tool set.", "Duplicates configuration.", "Connections hold credentials, not tool sets.", "Infrastructure, not tool sharing."]),
Q('agent', 'dd', "Complete the MCP tool definition so every call asks for approval and only one tool is exposed.\n```python\ntool = MCPTool(\n    server_label=\"orders\",\n    server_url=\"https://mcp.tailwind.example/mcp\",\n    {{1}}=\"always\",\n    {{2}}=[\"get_order\"],\n)\n```",
  [["require_approval", "approval_mode", "needs_consent"], ["allowed_tools", "tool_filter", "enabled_tools"]],
  "AA", "require_approval controls approvals; allowed_tools limits which server tools the agent can call.", source=MCP),

# ---------------- D2 multi (3)
Q('multi', 's', "A process has fixed steps: extract an order, validate it, then post it to the ERP. What should you build?",
  ["A workflow with explicit steps", "One agent with every tool", "A group chat of agents", "An agent that plans its own steps freely"],
  "A", "Well-defined steps with explicit order suit a workflow rather than an open-ended agent.", source=MAF,
  why=["Explicit order and control.", "Order wouldn't be guaranteed.", "For open collaboration.", "Planning adds risk to fixed steps."]),
Q('multi', 's', "A triage agent must pass billing questions to a billing agent and technical ones to a support agent. Which pattern fits?",
  ["Handoff", "Concurrent", "Sequential", "Magentic"],
  "A", "Handoff transfers control to another agent based on context.", source=ORCH,
  why=["Routes control by context.", "Runs all agents in parallel.", "Runs agents in a fixed order.", "A manager plans an open-ended task."]),
Q('multi', 's', "In Agent Framework (Python), how do you make a tool wait for a person's approval?",
  ["Decorate it with @tool(approval_mode=\"always_require\")", "Add \"ask before you act\" to the agent instructions", "Set the agent's temperature to zero for that tool", "Register the tool on a separate model deployment"],
  "A", "approval_mode='always_require' makes the run return user_input_requests instead of calling the tool.", source=APPROVAL,
  why=["Built-in approval gate.", "Not enforced.", "Unrelated to approvals.", "Deployments don't gate tools."]),

# ---------------- D2 tune (4)
Q('tune', 's', "You send temperature=0.2 to a reasoning model deployment and get an error. Why?",
  ["Reasoning models don't support temperature", "Temperature must be set between 1 and 2 only", "Temperature needs a developer message", "Only streaming calls accept temperature"],
  "A", "Reasoning models reject temperature, top_p and penalties; tune reasoning_effort instead.", source=REASON,
  why=["Unsupported parameter.", "Wrong range.", "Message roles are unrelated.", "Streaming doesn't change support."]),
Q('tune', 's', "Answers from a reasoning model are cut off, and usage shows many reasoning tokens. What should you raise?",
  ["max_completion_tokens", "presence_penalty", "top_p", "max_tokens"],
  "A", "The completion cap covers reasoning plus visible output, so reasoning can use it up.", source=REASON,
  why=["Cap includes reasoning tokens.", "Unsupported on reasoning models.", "Unsupported on reasoning models.", "Not supported on reasoning models."]),
Q('tune', 's', "Easy and hard requests arrive at one endpoint and you want cost to drop without losing much quality. What should you deploy?",
  ["Model router in Balanced mode", "The largest model in Global Standard", "A fine-tuned small model for all traffic", "Two deployments picked at random"],
  "A", "Model router chooses a model per request; Balanced picks the cheapest one within a small quality range.", source=ROUTER,
  why=["Per-request choice, cost-aware.", "Overpays for easy requests.", "May fail hard requests.", "Random choice ignores difficulty."]),
Q('tune', 's', "A non-reasoning model returns different labels for the same ticket on each call. What should you change first?",
  ["Lower the temperature", "Raise the max output", "Add more tools to the agent", "Turn on streaming"],
  "A", "Lower temperature makes output more deterministic.", source=PROMPT,
  why=["Reduces randomness.", "Length isn't the issue.", "Tools don't stabilise labels.", "Delivery mode only."]),

# ---------------- D3 vgen (3)
Q('vgen', 's', "You need to replace only the sky in a product photo. What should you send to the edits API with the image?",
  ["A PNG mask with transparent pixels over the sky", "A JPEG mask with black pixels over the product", "A second prompt that lists the sky's pixels", "A smaller copy of the photo at 256 by 256"],
  "A", "The mask must be a PNG the same size as the input; transparent pixels mark the area to edit.", source=IMG,
  why=["Transparent area = edit area.", "Mask must be PNG with transparency.", "Prompts can't address pixels.", "Mask must match the input size."]),
Q('vgen', 's', "An app requests response_format=url from a gpt-image deployment and fails. What should it do?",
  ["Read the base64 image data instead", "Switch the deployment to dall-e-3", "Request output_format=webp", "Set n to zero and send the request again"],
  "A", "gpt-image models return b64_json only; response_format isn't supported.", source=IMG,
  why=["Output is base64.", "dall-e-3 is retired.", "WEBP isn't supported.", "n must be at least 1."]),
Q('vgen', 's', "How does an app get a finished Sora video?",
  ["Create a job, poll its status, then download it", "Wait on one HTTP call for the video bytes", "Stream partial frames over a WebSocket", "Read it from the agent's file search store"],
  "A", "Video generation is asynchronous: create, poll until done, then download the content.", source=VIDEO,
  why=["Async job pattern.", "Generation takes minutes.", "Not how the API delivers video.", "Unrelated tool."]),

# ---------------- D3 vision (3)
Q('vision', 's', "A model must read small serial numbers printed on photos of parts. Which detail setting should you use?",
  ["high", "low", "none", "thumb"],
  "A", "High detail looks at detailed tiles of the image, which helps with small text.", source=VISION,
  why=["Detailed tiles help small text.", "A 512 by 512 version loses fine text.", "Not a valid value.", "Not a valid value."]),
Q('vision', 's', "Your image URLs sit behind a private endpoint, and the model can't load them. What should you do?",
  ["Send each image as a base64 data URL", "Raise the detail setting to high", "Add the images to a vector store", "Split each image into four smaller files"],
  "A", "Private or firewalled URLs aren't supported; base64 data URLs avoid fetching.", source=VISION,
  why=["Image travels inside the request.", "Detail doesn't fix access.", "Vector stores hold documents.", "Still unreachable."]),
Q('vision', 's', "Which analyzer gives per-segment transcripts and descriptions of a training video for a RAG index?",
  ["prebuilt-videoSearch", "prebuilt-layout", "prebuilt-read", "prebuilt-documentSearch"],
  "A", "prebuilt-videoSearch returns transcripts and descriptions per auto-segmented section.", source=CUPRE,
  why=["Video RAG analyzer.", "Document layout only.", "Document OCR only.", "Documents, not video."]),

# ---------------- D4 text (3)
Q('text', 's', "Code must parse a model's extracted entities without errors. What should you request?",
  ["Structured outputs with a strict JSON schema", "JSON mode with a sample object in the system prompt", "A higher temperature for richer entities", "Markdown tables with one row per entity"],
  "A", "Structured outputs enforce the schema; JSON mode only guarantees valid JSON.", source=STRUCT,
  why=["Output follows the schema.", "Schema adherence isn't guaranteed.", "More randomness.", "Harder to parse reliably."]),
Q('text', 's', "Your schema has an optional middle_name field and strict mode rejects it. How should you declare it?",
  ["Required, with type string or null", "Optional, with a default value of empty", "Removed and parsed from free text", "Inside a pattern property"],
  "A", "Strict schemas need every field required; use a union with null for optional values.", source=STRUCT,
  why=["Supported way to allow absence.", "Optional fields aren't allowed.", "Loses structure.", "patternProperties isn't supported."]),
Q('text', 's', "Marketing copy must be translated into German in a formal tone. What should you use?",
  ["Azure Translator with an LLM model and a formal tone", "Azure Translator NMT with a custom dictionary only", "Azure Language sentiment analysis on the output", "Azure Speech translation with a neural voice"],
  "A", "The Translator API supports tone variants when an LLM model is selected.", source=TRANSL,
  why=["Tone control with LLM translation.", "NMT has no tone control.", "Sentiment doesn't translate.", "For speech, not text."]),

# ---------------- D4 speech (3)
Q('speech', 's', "Transcripts of a pharmacy hotline miss drug names. What should you try first?",
  ["Train a custom speech model with domain text", "Switch to a different neural voice", "Lower the audio sample rate", "Use batch transcription instead of real-time mode"],
  "A", "Custom speech with plain text of domain terms improves recognition of jargon.", source=CSPEECH,
  why=["Adds domain vocabulary.", "Voices are for speech output.", "Hurts accuracy.", "Mode doesn't add vocabulary."]),
Q('speech', 's', "How do you decide whether a custom speech model improved accuracy?",
  ["Compare word error rate on human transcripts", "Compare the number of words in each output", "Compare the audio length before and after", "Compare the token usage of each transcription run"],
  "A", "WER against human-labelled transcripts is the measure for speech recognition quality.", source=CSPEECH,
  why=["Standard accuracy metric.", "Length isn't accuracy.", "Unrelated.", "Not an accuracy measure."]),
Q('speech', 's', "A voice agent needs low latency, noise suppression and barge-in, without chaining separate services. What should you use?",
  ["Voice Live API", "Batch transcription", "Custom neural voice", "Document translation"],
  "A", "Voice Live combines recognition, a generative model and synthesis in one managed speech-to-speech API.", source=VOICE,
  why=["One low-latency voice pipeline.", "Asynchronous, not live.", "Only voice output.", "Text documents."]),

# ---------------- D5 search (3)
Q('search', 's', "Your index has vector fields built with text-embedding-3-small. What must the query side use?",
  ["A vectorizer with the same embedding model", "A vectorizer with any newer embedding model", "The semantic ranker instead of vectors", "A scoring profile on the vector field"],
  "A", "Query vectors must come from the same model that embedded the content.", source=IVEC,
  why=["Vectors must be comparable.", "Different models give incomparable vectors.", "Reranking still needs a matching query vector.", "Scoring profiles don't embed queries."]),
Q('search', 's', "Chunks must go to their own index while each parent document stays in the primary index. What should you configure?",
  ["Index projections", "A synonym map", "A custom scoring profile", "A suggester"],
  "A", "Index projections write chunks to a secondary index linked to the parent document.", source=IVEC,
  why=["Parent and child indexing.", "Query expansion only.", "Ranking only.", "Autocomplete only."]),
Q('search', 's', "Which skill lets an indexer call your own HTTP endpoint to enrich documents?",
  ["Custom Web API skill", "Document Extraction skill", "Shaper skill", "Conditional skill"],
  "A", "The Web API custom skill calls an HTTP endpoint you host.", source=SKILLS,
  why=["Calls your endpoint.", "Combines text fields.", "Builds complex types.", "Applies a condition."]),

# ---------------- D5 docx (3)
Q('docx', 's', "You need layout-aware markdown with figure descriptions and chunks from PDFs for a RAG index. Which analyzer should you use?",
  ["prebuilt-documentSearch", "prebuilt-read", "prebuilt-receipt", "prebuilt-audioSearch"],
  "A", "prebuilt-documentSearch is the recommended analyzer for RAG document ingestion.", source=CUPRE,
  why=["Markdown, figures and chunks.", "Text only, no layout.", "Receipt fields only.", "Audio input."]),
Q('docx', 's', "A custom Content Understanding analyzer must return a confidence and source location for each field. What should you enable?",
  ["estimateFieldSourceAndConfidence", "enableSegment", "returnDetails", "enableOcr"],
  "A", "estimateFieldSourceAndConfidence adds confidence scores and grounding per field.", source=CU,
  why=["Confidence plus source.", "Splits content into segments.", "Not this setting.", "Not this setting."]),
Q('docx', 's', "Forms from one supplier always use the same fixed layout. Which Document Intelligence custom model fits best?",
  ["Custom template", "Custom neural", "Custom classifier", "General document"],
  "A", "Custom template models suit static layouts; neural models suit varied layouts.", source=DI,
  why=["Built for fixed layouts.", "For varied layouts.", "Routes document types.", "Deprecated general model."]),
]
