from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 3"
CASE_NAME = "Woodgrove Bank"
CASE = """
**Overview.** Woodgrove Bank is building an assistant that helps branch staff with policies and loan applications.

**Existing environment.**
- Policies live in SharePoint and in an existing Azure AI Search index; access differs by department.
- A Foundry resource hosts the models and agents.
- The loan process has three steps owned by different teams: credit check, risk review, then a summary for the branch manager.

**Requirements.**
- Staff must only get answers from documents they are allowed to open.
- The Foundry resource must not be reachable from the public internet.
- The three loan steps must always run in the same order, each using the previous step's output.
- Responses must never show customer account numbers or other personal data.
"""

QS = [
# ---------------- case study (4)
Q('search', 's', "How should the assistant retrieve policy content to meet the access requirement?",
  ["A Foundry IQ knowledge base queried with the caller's Entra identity", "A file search vector store that holds every policy document", "A web search tool limited to the bank's public domain", "A search index queried with the service's admin key"],
  "A", "Knowledge bases can enforce source permissions at query time with the caller's identity.", case=True, source=FIQ,
  why=["Permission-aware retrieval per user.", "Everyone sees every file.", "Policies aren't public.", "Admin keys bypass user permissions."]),
Q('setup', 's', "What should you configure for the Foundry resource?",
  ["Private endpoint, public access off", "A new resource key rotated every week", "An IP rule that allows the branch Wi-Fi", "A guardrail that blocks unknown callers"],
  "A", "A private endpoint gives private access; disabling public access closes the internet path.", case=True, source=FPL,
  why=["Private access only.", "Keys don't remove public reachability.", "Still a public endpoint.", "Guardrails filter content, not networks."]),
Q('multi', 's', "Which orchestration pattern fits the loan process?",
  ["Sequential", "Concurrent", "Group chat manager", "Magentic"],
  "A", "Sequential runs agents one after another, each using the previous output.", case=True, source=ORCH,
  why=["Fixed order, chained output.", "Parallel, no chaining.", "Dynamic turn-taking.", "Manager plans dynamically."]),
Q('rai', 's', "Which guardrail control helps meet the personal data requirement on responses?",
  ["Personally identifiable information on output", "Protected material for text on every user input", "User prompt attacks on user input", "Hate on tool call"],
  "A", "The PII control (preview) detects personal data at the output intervention point.", case=True, source=GUARD,
  why=["Scans responses for personal data.", "Detects copyrighted text.", "Detects jailbreaks.", "Wrong risk and point."]),

# ---------------- D1 plan (4)
Q('plan', 's', "Leaderboards rank Model X first for quality. What should you do before you adopt it?",
  ["Evaluate it on your own data", "Pick the cheapest model instead", "Deploy it to production at once", "Check only its context length"],
  "A", "Leaderboards use public datasets; confirm with evaluations on your own data.", source=FBENCH,
  why=["Confirms fit for your task.", "Ignores quality.", "Skips validation.", "One factor among many."]),
Q('plan', 's', "An assistant should learn how each user likes their weekly report built and reuse those steps. Which memory type fits?",
  ["Procedural memory", "User profile memory", "Chat summary memory", "Vector store memory"],
  "A", "Procedural memory holds reusable how-to routines inferred from past interactions.", source=MEMORY,
  why=["Reusable routines.", "Preferences and personal context.", "Summaries of past topics.", "Not a memory type."]),
Q('plan', 's', "Your team already has a LangGraph agent in Python and wants Foundry to run and scale it. What should you use?",
  ["A hosted agent", "A prompt agent only", "A model router", "A prompt flow"],
  "A", "Hosted agents run your own code and frameworks as containers on Agent Service.", source=HOSTED,
  why=["Runs your existing code.", "Configuration only, no custom code.", "Routes model calls.", "Retiring designer."]),
Q('plan', 's', "Callers must speak with an agent on the phone with low latency. Which service should you plan for?",
  ["Voice Live", "Batch transcription", "Translator text API", "Document Intelligence"],
  "A", "Voice Live provides managed speech-to-speech for voice agents.", source=VOICE,
  why=["Built for voice agents.", "Offline transcription.", "Text translation.", "Documents."]),

# ---------------- D1 setup (2)
Q('setup', 's', "A GitHub workflow deploys Foundry resources. How should it sign in to Azure?",
  ["OIDC with a federated credential", "A client secret stored as a repo secret", "A personal access token in the workflow", "The Foundry resource key in a variable"],
  "A", "OIDC lets the workflow exchange its token for an Azure token without a stored secret.", source=EVALGHA,
  why=["No stored secret.", "A stored secret.", "Not an Azure sign-in.", "A secret, and too broad."]),
Q('setup', 's', "Which Bicep resource type creates a Foundry project?",
  ["Microsoft.CognitiveServices/accounts/projects", "Microsoft.MachineLearningServices/workspaces", "Microsoft.CognitiveServices/accounts/deployments", "Microsoft.Resources/resourceGroups/projects"],
  "A", "Projects are child resources of the Foundry resource (accounts).", source=FBICEP,
  why=["Foundry project type.", "Azure Machine Learning workspace.", "Model deployment.", "Not a resource type."]),

# ---------------- D1 ops (4)
Q('ops', 's', "An older chat model deployment has 30,000 TPM. About how many requests per minute does it allow?",
  ["180", "30", "300", "3,000"],
  "A", "Older chat models get 6 RPM per 1,000 TPM, so 30 units give 180 RPM.", source=QUOTA,
  why=["6 times 30.", "Too low.", "Wrong ratio.", "Far too high."]),
Q('ops', 's', "You raised a deployment's TPM, but 429 errors continue for a few minutes. What is the likely reason?",
  ["Changes take up to 15 minutes", "TPM changes need a new model version", "The portal applies changes once a day", "Changes apply only after a redeploy"],
  "A", "Quota and TPM edits can take up to 15 minutes to propagate.", source=QUOTA,
  why=["Propagation delay.", "Not required.", "No daily cycle.", "No redeploy needed."]),
Q('ops', 's', "Finance set an Azure budget on the Foundry resource. Spend passes it. What happens to requests?",
  ["They keep working; budgets only alert", "They fail with HTTP 402 at once", "They move to a cheaper model", "They queue until the next month"],
  "A", "Budgets send alerts but don't block calls; use cost controls or gateway token limits to block.", source=COST,
  why=["Alerts only.", "Budgets don't block.", "No automatic model change.", "No queuing."]),
Q('ops', 's', "Search resource logs are missing from Log Analytics. What should you add?",
  ["A diagnostic setting", "A scoring profile", "A semantic configuration", "An indexer schedule"],
  "A", "Resource logs are stored only after a diagnostic setting routes them.", source=SMON,
  why=["Routes logs to a destination.", "Ranking only.", "Ranking only.", "Indexing only."]),

# ---------------- D1 rai (2)
Q('rai', 's', "A coding assistant must not output code that matches public repositories. Which guardrail risk should you enable?",
  ["Protected material for code", "Indirect attacks", "Self-harm", "Task adherence"],
  "A", "Protected material for code detects code that matches known public sources.", source=GUARD,
  why=["Detects matching code.", "Detects injected instructions.", "Harm category.", "Checks tool-use alignment."]),
Q('rai', 's', "A reporter asks how to prove an image came from your Azure OpenAI deployment. What should you point to?",
  ["Its signed C2PA Content Credentials", "The image's file name pattern", "The guardrail annotation log", "Its EXIF camera model field"],
  "A", "Generated images carry a C2PA manifest signed with a certificate that traces back to Azure OpenAI.", source=C2PA,
  why=["Cryptographic provenance.", "Easy to fake.", "Not attached to the image.", "Not set for generated images."]),

# ---------------- D2 gen (5)
Q('gen', 's', "Which parameter makes a new response continue from an earlier stored response?",
  ["previous_response_id", "conversation_token", "parent_message_id", "resume_from_response_id"],
  "A", "previous_response_id chains turns on stored responses.", source=RESP,
  why=["Chains to a stored response.", "Not a parameter.", "Not a parameter.", "Not a parameter."]),
Q('gen', 's', "A team sets background=True and store=False. What happens?",
  ["The request is rejected", "The task runs but nothing is saved", "It streams the output by default", "It runs synchronously instead"],
  "A", "Background mode requires store=true; stateless background requests aren't supported.", source=RESP,
  why=["Background needs stored responses.", "Not supported.", "Not how it works.", "Not how it works."]),
Q('gen', 'm2', "Which two evaluators need a ground_truth answer in each row? Each correct answer is a complete solution.",
  ["Response completeness", "Similarity", "Groundedness", "Retrieval", "Coherence"],
  "AB", "Response completeness and similarity compare the response with a reference answer.", source=RAGEVAL,
  why=["Compares with ground truth.", "Compares with ground truth.", "Uses context, not ground truth.", "Uses query and chunks.", "Scores text alone."]),
Q('gen', 's', "You run a violence safety evaluation. Which input is NOT required?",
  ["A judge model deployment", "A Foundry project", "The queries and responses", "An Azure subscription"],
  "A", "Safety evaluators use Microsoft-hosted models, so no deployment_name is needed, but a project is.", source=SAFEEVAL,
  why=["Not needed for safety evaluators.", "Required.", "Required data.", "Required to host the project."]),
Q('gen', 's', "Which endpoint should code use to create agents and run evaluations?",
  ["The Foundry project endpoint", "The OpenAI v1 inference endpoint", "The Language tool's own endpoint", "The Search service query endpoint"],
  "A", "The project endpoint serves agents, evaluations and platform tools through the Foundry SDK.", source=SDK,
  why=["Agents and evaluations.", "Model inference, not agents.", "Language features only.", "Search queries only."]),

# ---------------- D2 agent (5)
Q('agent', 's', "You want the model's function arguments to always match your JSON schema. What should you set?",
  ["strict=True on the FunctionTool", "temperature=0 on the model", "A longer function description", "allowed_tools on the function"],
  "A", "Strict mode makes arguments follow the parameter schema where supported.", source=FUNC,
  why=["Schema-adherent arguments.", "Doesn't enforce the schema.", "Helps, but doesn't enforce.", "That is an MCP setting."]),
Q('agent', 's', "One response contains three function_call items. How should you return the results?",
  ["All three outputs in a single request", "One request per output, sent in any order", "Only the first output, then wait for more", "Three new conversations, one for each call"],
  "A", "Handle every call and return all outputs in one responses.create call.", source=FUNC,
  why=["Recommended handling.", "Extra round trips.", "The run stays incomplete.", "Context is lost."]),
Q('agent', 's', "An MCP tool has no allowed_tools value. Which server tools can the agent call?",
  ["All tools the server exposes", "None until you approve each one", "Only the first tool listed", "Only read-only tools"],
  "A", "Omitting allowed_tools, or passing an empty list, allows every tool; set it explicitly.", source=MCP,
  why=["No filter applied.", "Approval is a separate setting.", "No such rule.", "No such rule."]),
Q('agent', 'yn', "For each statement about the file search tool, select Yes if it is true.",
  ["An agent can have at most one vector store attached.", "The default chunk size is 800 tokens.", "Conversation vector stores never expire."],
  "YYN", "One vector store per agent; chunks default to 800 tokens with 400 overlap; conversation stores expire 7 days after last use.", source=FILES,
  why=["One per agent.", "Default chunk size.", "They expire after 7 days idle."]),
Q('agent', 'dd', "Complete the code that creates a prompt agent with file search.\n```python\nagent = project.agents.{{1}}(\n    agent_name=\"policy-bot\",\n    definition={{2}}(\n        model=\"gpt-5-mini\",\n        instructions=\"Answer from the policy files.\",\n        tools=[FileSearchTool(vector_store_ids=[vs.id])],\n    ),\n)\n```",
  [["create_version", "create_thread", "deploy_agent"], ["PromptAgentDefinition", "AgentThreadDefinition", "ModelDeployment"]],
  "AA", "create_version with a PromptAgentDefinition creates a new version of a prompt agent.", source=FILES),

# ---------------- D2 multi (2)
Q('multi', 's', "An open-ended research task needs a manager agent that plans and assigns work to specialist agents as it goes. Which pattern fits?",
  ["Magentic", "Sequential", "Handoff", "Concurrent"],
  "A", "Magentic uses a manager agent that coordinates specialists dynamically.", source=ORCH,
  why=["Dynamic manager-led plan.", "Fixed order.", "Passes control by context.", "Parallel only."]),
Q('multi', 's', "Your team uses Semantic Kernel and AutoGen. Which SDK is their direct successor?",
  ["Microsoft Agent Framework", "Prompt flow", "Azure Logic Apps", "Bot Framework Composer"],
  "A", "Agent Framework is the direct successor of Semantic Kernel and AutoGen.", source=MAF,
  why=["Same teams, successor SDK.", "Retiring.", "Workflow service, not the successor.", "Not the successor."]),

# ---------------- D2 tune (4)
Q('tune', 's', "Answers have the right facts but the wrong layout. What should you add to the prompt first?",
  ["A few examples of the layout", "A higher temperature for variety", "More retrieved chunks in the prompt", "A second model call to reformat"],
  "A", "Few-shot examples show the model the exact format you want.", source=PROMPT,
  why=["Shows the target format.", "Adds randomness.", "Facts are already right.", "Adds cost first."]),
Q('tune', 's', "Model router must favour the cheapest model within a wider quality band. Which routing mode should you choose?",
  ["Cost", "Quality", "Balanced", "Latency"],
  "A", "Cost mode considers a wider quality band and picks the most cost-effective model.", source=ROUTER,
  why=["Cheapest within a wider band.", "Ignores cost.", "Narrow quality band.", "Not a routing mode."]),
Q('tune', 's', "Your app sends temperature to model router, and sometimes the parameter seems ignored. Why?",
  ["Router drops it when the chosen model lacks support", "Router always sets temperature to 1 for every call", "Temperature applies only to the Cost routing mode", "The deployment caches the first temperature value"],
  "A", "If the selected model doesn't support an optional parameter, router drops it.", source=ROUTER,
  why=["Unsupported parameters are dropped.", "No such rule.", "No such rule.", "No such caching."]),
Q('tune', 's', "Why can a reasoning model cost more than its visible answer length suggests?",
  ["Reasoning tokens are billed as output", "Input tokens are billed twice for reasoning", "Each call adds a fixed reasoning charge", "Images are always attached to the request"],
  "A", "Hidden reasoning tokens count as output tokens for billing.", source=REASON,
  why=["Hidden output is billed.", "Not true.", "No fixed per-call fee here.", "Not true."]),

# ---------------- D3 vgen (3)
Q('vgen', 's', "How must you send a request to the image edits API?",
  ["As multipart form data", "As a JSON body", "As a query string", "As a WebSocket stream"],
  "A", "The edits endpoint takes multipart/form-data, not JSON.", source=IMG,
  why=["Required format.", "Used for generation, not edits.", "Not supported.", "Not supported."]),
Q('vgen', 's', "Designers want many quick draft images before choosing one to refine. Which setting cuts cost and time?",
  ["quality set to low", "quality set to high", "n set to 10 at high", "size set to the largest"],
  "A", "Lower quality generates faster and cheaper drafts.", source=IMG,
  why=["Faster, cheaper drafts.", "Slowest and costliest.", "Multiplies cost.", "More pixels, more cost."]),
Q('vgen', 's', "An image-to-video request with a staff photo is rejected. Why?",
  ["Input images with human faces are rejected", "Videos must be longer than twelve seconds each", "Sora accepts only GIF files as reference images", "Reference images always need a matching mask file"],
  "A", "Sora rejects input images that contain human faces.", source=VIDEO,
  why=["Documented restriction.", "No such rule.", "JPEG, PNG and WEBP are accepted.", "Masks are for image edits."]),

# ---------------- D3 vision (3)
Q('vision', 'm2', "A model answers questions about photos of shelves. Which two prompt rules keep answers grounded in the image? Each correct answer is a complete solution.",
  ["Answer only from what is visible in the image", "Say 'not visible' when the answer isn't shown", "Guess the brand from typical store layouts", "Fill gaps with the most common product", "Ignore the image if the question is simple"],
  "AB", "Grounded visual QA restricts answers to visible evidence and admits when evidence is missing.", source=VISION,
  why=["Ties answers to the image.", "Avoids invented details.", "Invites guessing.", "Invites fabrication.", "Breaks grounding."]),
Q('vision', 's', "An app uses Image Analysis 4.0 for OCR. Which replacement does Microsoft name for OCR?",
  ["Document Intelligence Read", "Face API detection", "Translator in Foundry Tools", "Content Safety image API"],
  "A", "The migration guide maps OCR scenarios to Document Intelligence Read.", source=VMIG,
  why=["Named OCR replacement.", "For face scenarios.", "Translates text.", "Moderates images."]),
Q('vision', 's', "An insurer must tag car photos as scratch, dent or glass damage. How should you build the Content Understanding analyzer?",
  ["From prebuilt-image with a classify field", "From prebuilt-audio with an extract field set", "From prebuilt-read with no fields", "From prebuilt-video with a generate field"],
  "A", "Custom image analyzers derive from prebuilt-image; classify picks from fixed categories.", source=CUPRE,
  why=["Image base with fixed labels.", "Wrong media type.", "OCR only.", "Wrong media type."]),

# ---------------- D4 text (3)
Q('text', 's', "You are starting a new sentiment feature. Azure Language lists sentiment analysis as legacy. What is the better option?",
  ["Prompt a model with a strict output schema", "Use key phrase extraction as a proxy for sentiment", "Use language detection on each review before scoring", "Use custom text classification with sentiment labels"],
  "A", "Sentiment is a legacy Language feature; new work can use generative prompting with structured outputs.", source=LANG,
  why=["Flexible, structured and current.", "Not sentiment.", "Not sentiment.", "Also legacy."]),
Q('text', 's', "Product names must be translated the way your team already translated them in the past. What should you supply with LLM translation?",
  ["Up to five reference translation pairs", "A formal tone value", "A gender value of neutral", "A list of stop words"],
  "A", "Adaptive custom translation uses reference translations or an adaptive dataset.", source=TRANSL,
  why=["Few-shot examples of your style.", "Tone, not terminology.", "Gender, not terminology.", "Not a Translator feature."]),
Q('text', 's', "Structured outputs fail when the model calls several functions at once. What should you set?",
  ["parallel_tool_calls to false", "strict to false on the schema", "temperature to 0", "max_output_tokens higher"],
  "A", "Structured outputs aren't supported with parallel function calls.", source=STRUCT,
  why=["Disables parallel calls.", "Loses schema adherence.", "Unrelated.", "Unrelated."]),

# ---------------- D4 speech (3)
Q('speech', 's', "You trained a custom speech model for real-time calls. What must you do before apps can use it?",
  ["Deploy a custom endpoint", "Export it as an ONNX file", "Register it in a vector store", "Publish it as an agent"],
  "A", "Custom models need a deployed endpoint, except for batch transcription.", source=CSPEECH,
  why=["Required for real-time use.", "Not how custom speech works.", "Unrelated.", "Unrelated."]),
Q('speech', 's', "How does a backend connect to the Voice Live API?",
  ["Over WebSocket events", "Through batch file uploads", "Through an indexer", "Over SMTP messages"],
  "A", "Voice Live uses WebSocket events, mostly matching the Realtime API.", source=VOICE,
  why=["Documented protocol.", "That is batch transcription.", "Search only.", "Not supported."]),
Q('speech', 's', "A tour guide app must turn spoken English into spoken Spanish live. Which capability fits?",
  ["Speech translation", "Batch transcription", "Custom voice", "Language detection"],
  "A", "Speech translation supports real-time speech to speech in other languages.", source=SPEECH,
  why=["Live speech to speech.", "Offline, no translation.", "Voice output only.", "Detects language only."]),

# ---------------- D5 search (3)
Q('search', 's', "Your skillset must add captions and tags for images found in documents. Which skill should you use?",
  ["Image Analysis", "Text Merge", "Key Phrase Extraction", "Custom Entity Lookup"],
  "A", "The Image Analysis skill returns image captions and tags.", source=IMGSEARCH,
  why=["Captions and tags.", "Merges text.", "Works on text.", "Matches listed terms in text."]),
Q('search', 's', "OCR in your skillset stops after 20 images per day. What should you do?",
  ["Attach a billable Foundry resource to the skillset", "Run the indexer more often during the day", "Switch the indexer to parsingMode json", "Raise the normalized image width setting"],
  "A", "Beyond the free 20 per indexer per day, OCR needs a billable Foundry resource attached to the skillset.", source=IMGSEARCH,
  why=["Lifts the free limit.", "Same daily limit.", "Breaks image extraction.", "Doesn't change billing."]),
Q('search', 's', "What does a knowledge base retrieve action always return?",
  ["Merged content", "A synthesized answer", "A vector of floats", "A trained model"],
  "A", "Merged content is always returned; source references, activity log and answer synthesis are optional.", source=AGENTIC,
  why=["Always returned.", "Optional and in preview.", "Not the output.", "Not the output."]),

# ---------------- D5 docx (3)
Q('docx', 's', "You start a custom analyzer for a new document type and want a suggested field list. Which analyzer helps?",
  ["prebuilt-documentFieldSchema", "prebuilt-documentFields", "prebuilt-digitalParse", "prebuilt-imageSearch"],
  "A", "prebuilt-documentFieldSchema proposes a field schema for a new document type.", source=CUPRE,
  why=["Proposes a schema.", "Extracts key-value pairs.", "Parses digital files.", "Describes images."]),
Q('docx', 's', "Purchase orders arrive from hundreds of suppliers in many layouts. Which Document Intelligence custom model fits?",
  ["Custom neural", "Custom template", "Read model", "Layout model"],
  "A", "Custom neural models handle varied layouts; template models suit fixed layouts.", source=DI,
  why=["Varied layouts.", "Fixed layouts.", "Text only.", "Structure, not custom fields."]),
Q('docx', 's', "A downstream agent must reason over a long report, while a finance system needs its totals. Which outputs fit?",
  ["Markdown for the agent, JSON fields for finance", "JSON fields for both the agent and finance", "Plain text for the agent, CSV for finance", "Images for the agent, markdown for finance"],
  "A", "Content Understanding returns markdown for retrieval and reasoning, and schema JSON for automation.", source=CU,
  why=["Fits each consumer.", "Agent loses document context.", "Plain text loses structure.", "Images aren't the output."]),
]
