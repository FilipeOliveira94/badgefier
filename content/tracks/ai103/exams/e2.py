from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 2"
CASE_NAME = "Proseware Legal"
CASE = """
**Overview.** Proseware Legal is building a contract assistant for its lawyers in Microsoft Foundry.

**Existing environment.**
- Contracts arrive as scanned and digital PDFs.
- The firm's matter system accepts contract data only as JSON with fixed fields: parties, start date and governing law.
- All client data is subject to EU data residency rules.

**Requirements.**
- Each extracted value must show the contract region it came from, so lawyers can check it.
- Model prompts and responses must be processed only inside the EU.
- Compliance staff must be able to review every tool call the assistant makes, with arguments and timing.
- During a chat, lawyers must be able to upload a few contracts and ask questions about them.
"""

QS = [
# ---------------- case study (4)
Q('docx', 's', "How should Proseware extract contract data for the matter system?",
  ["A custom prebuilt-document analyzer with fields and source estimation", "A chat model prompt that returns free text for each contract file", "The prebuilt-read analyzer with its default text output for each page", "A search index with a vector field and a semantic configuration"],
  "A", "A custom document analyzer returns schema fields, and estimateFieldSourceAndConfidence adds the source region of each value.", case=True, source=CU,
  why=["Fixed fields plus grounding per value.", "Free text doesn't meet the JSON contract.", "Text only, no fields.", "Indexes retrieve; they don't extract fields."]),
Q('plan', 's', "Which deployment type should the assistant's chat model use?",
  ["Data Zone Standard", "Global Standard", "Global Batch", "Developer tier"],
  "A", "Data Zone deployments keep processing inside the EU data zone; Global types may process anywhere.", case=True, source=FDTYPES,
  why=["Processing stays in the EU zone.", "Any region may process data.", "Global processing, async jobs.", "Only for testing fine-tuned models."]),
Q('rai', 's', "What meets the compliance review requirement?",
  ["Agent tracing stored in Application Insights", "A guardrail set to annotate and block", "Azure Monitor token usage metrics", "A weekly export of agent instructions"],
  "A", "Tracing records each model call and tool call with arguments and timing.", case=True, source=TRACE,
  why=["Full call tree with tool arguments.", "Filters content; no audit trail.", "Counts tokens only.", "Doesn't show runtime calls."]),
Q('agent', 's', "Which tool should the assistant use for contracts uploaded during a chat?",
  ["File search with a vector store", "Web search with a site filter", "A Foundry IQ knowledge base", "The SharePoint tool on the firm's site"],
  "A", "File search indexes uploaded files in a vector store so the agent can retrieve from them.", case=True, source=FILES,
  why=["Built for uploaded files.", "Public web only.", "For existing enterprise indexes.", "For SharePoint sites, not uploads."]),

# ---------------- D1 plan (3)
Q('plan', 's', "An agent must plan a multistep tax calculation and explain each decision. Which model type fits best?",
  ["A reasoning model", "A small language model", "An embedding model", "An image generation model"],
  "A", "Reasoning models spend extra tokens thinking through multistep problems.", source=REASON,
  why=["Built for multistep reasoning.", "May struggle with complex planning.", "Produces vectors, not answers.", "Produces images."]),
Q('plan', 's', "An agent may search only three government websites for current rules. What should you configure?",
  ["Grounding with Bing Custom Search", "General web search with Web IQ", "File search over saved web pages", "A code interpreter that fetches pages"],
  "A", "Domain-restricted search uses Grounding with Bing Custom Search and a custom search connection.", source=WEB,
  why=["Restricts results to chosen domains.", "Searches the whole web.", "Saved pages go stale.", "Not a search tool."]),
Q('plan', 's', "You must extract the same 20 fields from thousands of delivery notes each day with repeatable output. What should you choose?",
  ["Content Understanding analyzer", "Multimodal chat prompt per page", "A reasoning model with a long prompt", "An image generation model with edits"],
  "A", "Content Understanding analyzers apply a fixed schema at scale and return confidence and grounding.", source=CU,
  why=["Repeatable schema-based extraction.", "Less consistent at scale.", "Costly and less repeatable.", "Creates images; doesn't extract."]),

# ---------------- D1 setup (3)
Q('setup', 's', "A platform engineer must create new Foundry projects but doesn't build agents. Which role should you assign on the resource?",
  ["Foundry Account Owner", "Foundry User", "Foundry Agent Consumer", "Cognitive Services Usages Reader"],
  "A", "Foundry Account Owner (formerly Azure AI Account Owner) creates projects and resources.", source=SDK,
  why=["Creates projects and resources.", "Builds in projects; can't create them.", "Only calls agents.", "Reads quota usage only."]),
Q('setup', 's', "Standard agent setup fails because Cosmos DB throughput is too low. What is the minimum total throughput?",
  ["3000 RU/s", "400 RU/s", "1000 RU/s", "10000 RU/s"],
  "A", "Standard setup needs at least 3000 RU/s in total for the agent containers.", source=STDSETUP,
  why=["Documented minimum.", "Too low.", "Per-container figure, not total.", "More than required."]),
Q('setup', 's', "You want an existing project to use your own storage and search for agents instead of Microsoft-managed ones. What must you do?",
  ["Create a new project with the new capability settings", "Edit the capability host of the existing project", "Change the project's managed identity to user-assigned", "Move the project to a new resource group"],
  "A", "Capability settings can't be changed on an existing project; delete and recreate it.", source=STDSETUP,
  why=["Settings are fixed after creation.", "Not changeable in place.", "Identity type doesn't switch setup.", "Location doesn't change setup."]),

# ---------------- D1 ops (4)
Q('ops', 's', "A developer sets max_output_tokens to 4,000 and fears it reserves TPM on every call. How are tokens counted against TPM?",
  ["By actual input and output tokens", "By the max_output_tokens value set", "By the model's full context window", "By a flat amount charged per request"],
  "A", "Rate limits use the tokens actually processed; a high output limit doesn't reserve quota.", source=QUOTA,
  why=["Real usage counts.", "Not reserved in advance.", "Not counted.", "Not how TPM works."]),
Q('ops', 's', "A Standard deployment returns 429 errors, and x-ratelimit-limit-tokens is lower than the TPM you configured. What is happening?",
  ["A temporary rate limit adjustment on shared capacity", "The deployment was moved to provisioned throughput", "Your quota request was rejected by the reviewers", "The model version was retired and auto-upgraded"],
  "A", "Shared Standard capacity can temporarily lower a deployment's effective limit; retry with backoff or use PTU.", source=QUOTA,
  why=["Effective limit lowered for a while.", "PTU has its own utilization limit.", "Rejection wouldn't change the header.", "Upgrades don't lower limits."]),
Q('ops', 'm2', "A batch of 50,000 documents keeps hitting 429 errors. Which two actions help? Each correct answer is a complete solution.",
  ["Use a Global Batch deployment for the job", "Spread requests across several deployments", "Retry each failed call at once without delay", "Raise temperature to shorten the answers", "Send all documents in one burst"],
  "AB", "Batch deployments use separate quota for offline work; spreading load raises total capacity.", source=QUOTA,
  why=["Offline work with its own quota.", "More capacity overall.", "Failed calls still count.", "Temperature doesn't cut tokens.", "Bursts trigger throttling."]),
Q('ops', 's', "Which Azure Monitor metric shows how many documents each indexer has processed?",
  ["Document processed count", "Search Latency", "Throttled search queries percentage", "Storage Usage"],
  "A", "Document processed count can be split by indexer name.", source=IXMON,
  why=["Indexer throughput, split by indexer.", "Query latency.", "Query throttling.", "Index size."]),

# ---------------- D1 rai (2)
Q('rai', 's', "You must block jailbreak attempts in user text before it reaches any model or a ticket queue. Which API should you call?",
  ["Prompt Shields", "Protected material detection", "Groundedness detection", "Analyze image"],
  "A", "Prompt Shields detects user prompt attacks such as jailbreaks.", source=CSAFE,
  why=["Detects jailbreak attempts.", "Finds known copyrighted text.", "Checks answers against sources.", "Images, not text."]),
Q('rai', 'yn', "For each statement about guardrails, select Yes if it is true.",
  ["Model deployments get Microsoft.DefaultV2 unless you assign another guardrail.", "An agent without its own guardrail inherits its model deployment's guardrail.", "Guardrails apply to every agent registered in the Foundry Control Plane."],
  "YYN", "DefaultV2 is the model default; agents inherit from their model; guardrails apply only to Foundry Agent Service agents.", source=GUARD,
  why=["Default for models.", "Inheritance when none is assigned.", "Only Agent Service agents are covered."]),

# ---------------- D2 gen (5)
Q('gen', 's', "A user asks you to erase a stored response that contains their address. What should you do?",
  ["Delete the response by its ID", "Wait until the end of the working day", "Set temperature to zero", "Start a new deployment"],
  "A", "Stored responses are kept 30 days by default and can be deleted by ID.", source=RESP,
  why=["Removes it now.", "Retention is 30 days, not one day.", "Unrelated.", "Old data stays."]),
Q('gen', 's', "Your UI shows text as it is generated with the Responses API. Which events carry the new text?",
  ["response.output_text.delta", "response.created", "response.completed", "response.in_progress"],
  "A", "Streaming sends output_text.delta events with each chunk of text.", source=RESP,
  why=["Carries text chunks.", "Start event only.", "End event only.", "Status event only."]),
Q('gen', 's', "You want to check whether retrieved chunks are relevant to each query, and you have no ground truth. Which evaluator fits?",
  ["Retrieval", "Response completeness", "Similarity", "F1 score"],
  "A", "The retrieval evaluator scores chunk relevance without ground truth.", source=RAGEVAL,
  why=["No ground truth needed.", "Needs ground truth.", "Needs ground truth.", "Needs ground truth."]),
Q('gen', 's', "What must you supply to run AI-assisted quality evaluators such as relevance and coherence?",
  ["A judge model deployment", "A provisioned throughput unit", "A content safety resource key", "A labelled image dataset per row"],
  "A", "AI-assisted evaluators use a model deployment as judge.", source=EVALS,
  why=["The judge model is required.", "Not required.", "Not required for quality evaluators.", "Text evaluation needs no images."]),
Q('gen', 's', "Which call gives you an OpenAI client already pointed at your Foundry project?",
  ["project.get_openai_client()", "OpenAI(api_key=os.environ[\"KEY\"])", "AzureKeyCredential(project_key)", "project.agents.create_version()"],
  "A", "AIProjectClient.get_openai_client returns an authenticated OpenAI client for the project.", source=SDK,
  why=["Returns a project-bound client.", "Not pointed at Foundry, and uses a key.", "A credential, not a client.", "Creates agents."]),

# ---------------- D2 agent (4)
Q('agent', 'dd', "Complete the call that returns a function's result to the agent.\n```python\nresponse = openai.responses.create(\n    conversation=conversation.id,\n    input=[{\"type\": \"{{1}}\", \"{{2}}\": item.call_id, \"output\": result}],\n)\n```",
  [["function_call_output", "function_call", "tool_result"], ["call_id", "response_id", "item_id"]],
  "AA", "A function_call_output item with the call_id of the function_call returns the result in the same conversation.", source=FUNC),
Q('agent', 's', "An MCP server runs only on a developer's laptop. How can a Foundry agent use it?",
  ["Host it somewhere that gives a remote endpoint", "Point server_url at http://localhost", "Upload the server code to file search", "Add the laptop to the project as a user"],
  "A", "Agent Service accepts only remote MCP endpoints; self-host a local server, for example on Container Apps.", source=MCP,
  why=["Only remote endpoints work.", "The service can't reach your laptop.", "File search stores documents.", "Users don't host tools."]),
Q('agent', 's', "Memories from one customer must never show up for another. How should you set the memory search tool's scope?",
  ["{{$userId}}", "A fixed string", "The agent name", "The model name"],
  "A", "Setting scope to {{$userId}} resolves the scope from each caller's identity.", source=MEMORY,
  why=["One scope per caller.", "All users would share memories.", "Shared by every user.", "Shared by every user."]),
Q('agent', 's', "An agent often picks the wrong tool or passes bad arguments. Which evaluator measures this?",
  ["Tool call accuracy", "Intent resolution", "Fluency", "Groundedness"],
  "A", "Tool call accuracy checks tool choice and arguments.", source=EVALS,
  why=["Scores tool choice and arguments.", "Scores understanding of the request.", "Language quality only.", "Context faithfulness."]),

# ---------------- D2 multi (3)
Q('multi', 's', "Three reviewer agents must check one draft for legal, brand and tone issues at the same time. Which pattern fits?",
  ["Concurrent", "Sequential order", "Handoff routing", "Group chat manager"],
  "A", "Concurrent orchestration runs agents in parallel on the same input.", source=ORCH,
  why=["Parallel reviews.", "One after another, slower.", "Passes control to one agent.", "Shared turn-by-turn chat."]),
Q('multi', 's', "A team plans a new multi-agent process in the Foundry portal workflow designer. What should you advise?",
  ["Use Agent Framework, as the designer is retiring", "Use the designer, since it is generally available", "Use prompt flow, since it replaces the designer", "Use group chat in the designer for every step"],
  "A", "Foundry workflows retire on 1 December 2026; Microsoft recommends Agent Framework for new work.", source=WORKFLOW,
  why=["Supported path forward.", "It is preview and retiring.", "Prompt flow is retiring too.", "Still the retiring designer."]),
Q('multi', 's', "An Agent Framework run returns user_input_requests for a payment tool. How do you continue after a manager approves?",
  ["Send to_function_approval_response(True) on the same session", "Call the payment tool yourself and start a new session", "Remove the approval mode and run the whole agent again from scratch", "Add the approval text to the agent instructions"],
  "A", "Wrap the approval response in a user message and run the agent again with the same session.", source=APPROVAL,
  why=["Resumes the paused call.", "Loses the agent's context.", "Removes the safeguard.", "Doesn't answer the pending request."]),

# ---------------- D2 tune (4)
Q('tune', 's', "A reasoning model gives shallow answers to hard planning questions. Which setting should you raise?",
  ["reasoning_effort", "temperature", "frequency_penalty", "top_p"],
  "A", "reasoning_effort controls how much the model reasons before answering.", source=REASON,
  why=["More reasoning for harder tasks.", "Unsupported on reasoning models.", "Unsupported on reasoning models.", "Unsupported on reasoning models."]),
Q('tune', 's', "Which message role works like a system message for reasoning models?",
  ["developer", "assistant reply", "tool output", "function"],
  "A", "Developer messages are functionally the same as system messages for reasoning models.", source=REASON,
  why=["Equivalent to system.", "Model replies.", "Tool results.", "Legacy tool role."]),
Q('tune', 's', "You add a self-critique loop: draft, score, revise. What stops it from running forever?",
  ["A score threshold plus a maximum round count", "A higher temperature setting on each round", "Streaming each new draft to the user", "A longer system message with stricter rules"],
  "A", "Stop when the evaluator score passes, with a cap on rounds to bound cost.", source=EVALS,
  why=["Measurable stop plus a cap.", "Makes output vary more.", "Delivery only.", "No stop condition."]),
Q('tune', 's', "Model router fails on a 300K-token prompt that one model in the pool could handle. Why?",
  ["The effective context window is the pool's smallest", "Router supports text up to 8K tokens only", "Long prompts need the Quality routing mode", "Router only accepts audio for long input"],
  "A", "With router, the context window is the smallest in the pool unless the request lands on a larger model; use a large-context subset.", source=ROUTER,
  why=["Smallest window limits the pool.", "No such limit.", "Mode doesn't change windows.", "Audio isn't supported."]),

# ---------------- D3 vgen (3)
Q('vgen', 's', "An edit must keep a model's face exactly as in the input photo. Which parameter helps?",
  ["input_fidelity", "output_compression", "partial_images", "background"],
  "A", "input_fidelity controls how closely features such as faces in the input are preserved.", source=IMG,
  why=["Preserves input features.", "JPEG compression only.", "Streaming previews.", "Transparent or opaque background."]),
Q('vgen', 's', "You request background=transparent with output_format=jpeg and get an error. What should you change?",
  ["Use png output", "Lower the quality", "Set n to 2", "Add a mask file"],
  "A", "Transparent backgrounds need PNG output.", source=IMG,
  why=["PNG supports transparency.", "Not the cause.", "Not the cause.", "Masks are for edits."]),
Q('vgen', 's', "A generated video is good, but the client wants warmer lighting. What is the most direct option?",
  ["Remix the video with a prompt for warm light", "Generate a new video from scratch with seed 0", "Run an image edit on every exported frame", "Ask a chat model to describe warm lighting"],
  "A", "Remix makes targeted changes to an existing generated video.", source=VIDEO,
  why=["Targeted change, rest kept.", "Loses the approved video.", "Impractical and inconsistent.", "Doesn't change the video."]),

# ---------------- D3 vision (3)
Q('vision', 's', "You caption 100,000 product photos and only need short captions. How can you cut token cost?",
  ["Set detail to low", "Set detail to high", "Send each image twice", "Use the largest model"],
  "A", "Low detail processes a 512 by 512 version with fewer tokens.", source=VISION,
  why=["Fewer tokens per image.", "More tokens.", "Doubles cost.", "Raises cost."]),
Q('vision', 's', "A request with 14 images fails. What is the limit per chat request?",
  ["Ten images", "Four images", "Sixteen images", "Fifty images"],
  "A", "Chat requests accept up to 10 images.", source=VISION,
  why=["Documented limit.", "Too low.", "That is the image edit input limit.", "Too high."]),
Q('vision', 's', "A news site needs alt text for photos. What should the system message ask the model to produce?",
  ["A short description of the content and its purpose", "A list of every object with pixel positions", "A long story inspired by the photo", "The photo's file name and size in bytes"],
  "A", "Good alt text is concise and conveys content and purpose; complex images can get a separate extended description.", source=VISION,
  why=["Concise and useful to screen readers.", "Too detailed for alt text.", "Not descriptive alt text.", "Useless to readers."]),

# ---------------- D4 text (3)
Q('text', 's', "A compliance process must remove personal data from text the same way every time. What should you use?",
  ["Azure Language PII detection", "A chat prompt that asks for redaction", "Azure Translator with a formal tone", "The sentiment analysis feature"],
  "A", "PII detection is a core Language feature with deterministic redaction.", source=LANG,
  why=["Deterministic redaction.", "May vary between calls.", "Translates; doesn't redact.", "Scores opinion only."]),
Q('text', 's', "You use client.responses.parse with a Pydantic model. Where is the typed result?",
  ["response.output_parsed", "response.output_text", "response.choices[0].message", "response.usage"],
  "A", "responses.parse returns the parsed object in output_parsed.", source=STRUCT,
  why=["Typed object.", "Raw text.", "Chat completions shape.", "Token counts."]),
Q('text', 's', "You translate 400 short strings in one call with an LLM model and the request fails. What should you do?",
  ["Split them into calls of at most 50", "Switch the tone to neutral and retry", "Add a gender setting to each element", "Send them as one long string instead"],
  "A", "LLM translation accepts at most 50 elements of up to 5,000 characters each.", source=TRANSL,
  why=["Respects the LLM element limit.", "Tone doesn't change limits.", "Gender doesn't change limits.", "May exceed the size limit."]),

# ---------------- D4 speech (3)
Q('speech', 's', "Voicemail files must be transcribed within seconds after upload. Which mode fits?",
  ["Fast transcription", "Batch transcription", "Speech translation API", "Pronunciation assessment"],
  "A", "Fast transcription handles pre-recorded files quickly; batch is asynchronous for large volumes.", source=SPEECH,
  why=["Quick results for files.", "Slower, for large volumes.", "Translates speech.", "For language learners."]),
Q('speech', 's', "A synthetic voice reads a product name wrongly. How should you fix the pronunciation?",
  ["Use SSML to set the pronunciation", "Retrain a custom speech model", "Lower the speaking volume a little", "Switch to batch synthesis"],
  "A", "SSML adjusts pronunciation, pitch, rate and volume of neural voices.", source=SPEECH,
  why=["Controls pronunciation.", "Custom speech is for recognition.", "Doesn't fix pronunciation.", "Doesn't fix pronunciation."]),
Q('speech', 's', "A call centre must transcribe 200,000 archived calls overnight. Which mode fits?",
  ["Batch transcription", "Real-time transcription", "Voice Live API", "Fast transcription"],
  "A", "Batch transcription processes large volumes asynchronously.", source=SPEECH,
  why=["Large asynchronous volumes.", "For live streams.", "For live conversation.", "For quick single files."]),

# ---------------- D5 search (4)
Q('search', 's', "During indexing you want a model to write a rich description of each diagram. Which skill should you use?",
  ["GenAI Prompt", "Text Split", "Shaper", "Language Detection"],
  "A", "The GenAI Prompt skill calls a chat model during indexing, for example to verbalize images.", source=SKILLS,
  why=["Chat completion inside the skillset.", "Chunks text.", "Builds complex types.", "Detects language."]),
Q('search', 's', "You need each PDF page rendered as one image for OCR. Which imageAction should you set?",
  ["generateNormalizedImagePerPage", "generateNormalizedImages", "none", "extractPageText"],
  "A", "generateNormalizedImagePerPage renders each PDF page as an image.", source=IMGSEARCH,
  why=["One image per PDF page.", "Extracts embedded images only.", "No image processing.", "Not a valid value."]),
Q('search', 's', "A knowledge base must skip LLM query planning to keep latency low. Which retrieval reasoning effort should you set?",
  ["minimal", "low", "medium", "high"],
  "A", "Minimal effort skips query planning and sends the query straight to knowledge sources.", source=AGENTIC,
  why=["No query planning.", "Default; plans subqueries.", "Plans more subqueries.", "Not a valid level."]),
Q('search', 'm2', "Which two skills can chunk content in an integrated vectorization skillset? Each correct answer is a complete solution.",
  ["Text Split", "Azure Content Understanding", "Text Merge", "Shaper", "Language Detection"],
  "AB", "Integrated vectorization chunks with the Text Split skill or the Azure Content Understanding skill.", source=IVEC,
  why=["Splits text into pages or sentences.", "Layout-aware semantic chunking.", "Combines text; doesn't chunk.", "Builds complex types.", "Detects language only."]),

# ---------------- D5 docx (2)
Q('docx', 's', "You need tables and sections from PDFs and have no model deployments yet. Which analyzer works?",
  ["prebuilt-layout", "prebuilt-documentSearch", "prebuilt-invoice", "prebuilt-callCenter"],
  "A", "Content extraction analyzers such as prebuilt-layout need no language or embedding model.", source=CUPRE,
  why=["No model deployment needed.", "Uses models for descriptions.", "Field analyzer that uses models.", "Audio insights."]),
Q('docx', 's', "An analyzer must label each document as lease, loan or invoice and send it to the right analyzer. Which field method should you use?",
  ["Classify", "Extract", "Generate", "Segmentation"],
  "A", "Classify picks from fixed categories and can route content to another analyzer.", source=CU,
  why=["Fixed categories with routing.", "Pulls values as written.", "Free-form values.", "Not a field method."]),
]
