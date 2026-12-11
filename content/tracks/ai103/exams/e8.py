from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 8"
CASE_NAME = "Wingtip Toys"
CASE = """
**Overview.** Wingtip Toys sells toys online and is moving customer service to Foundry agents.

**Existing environment.**
- Customers attach photos of damaged toys to return requests.
- Phone support runs in English and French.
- Three agents (returns, shipping and product questions) all need the same order lookup and shipment tracking tools.
- Traffic is low most of the year and spikes in December.

**Requirements.**
- Damage photos must be sorted into fixed categories, with a confidence value used to send unsure cases to staff.
- Phone callers must be able to talk naturally and interrupt the agent.
- Shared tools must be defined once, with credentials managed centrally.
- The company must pay only for tokens used, while handling the December spike.
"""

QS = [
# ---------------- case study (4)
Q('vision', 's', "How should the damage photos be sorted?",
  ["A custom analyzer based on prebuilt-image with a classify field and confidence", "A chat model asked to describe each photo in free text", "An image generation model that redraws each damaged toy", "The prebuilt-read analyzer applied to each photo"],
  "A", "Classify picks from fixed categories, and confidence scores support routing unsure cases.", case=True, source=CU,
  why=["Fixed categories plus confidence.", "No fixed labels or confidence.", "Creates images.", "Reads text only."]),
Q('speech', 's', "Which capability best meets the phone requirement?",
  ["Voice Live with barge-in", "Batch transcription of recorded calls", "Text to speech with SSML pauses", "A custom speech model on its own"],
  "A", "Voice Live provides robust interruption and end-of-turn detection for live voice agents.", case=True, source=VOICE,
  why=["Natural, interruptible voice.", "Not live.", "Output speech only.", "Recognition only."]),
Q('agent', 's', "How should the shared tools be set up?",
  ["Put them in a toolbox and connect each agent to it", "Copy the tool definitions into all three agents", "Give each agent its own API keys in the instructions", "Merge the three agents into one large agent"],
  "A", "A toolbox defines tools once with central credentials and exposes them through one MCP endpoint.", case=True, source=TOOLCAT,
  why=["Defined once, governed centrally.", "Duplicates config and secrets.", "Exposes secrets.", "Loses role separation."]),
Q('plan', 's', "Which deployment type meets the cost and spike requirement?",
  ["Global Standard", "Regional Provisioned", "Data Zone Provisioned", "Developer"],
  "A", "Global Standard is pay per token with the highest default quota; provisioned bills hourly.", case=True, source=FDTYPES,
  why=["Pay per token, high quota.", "Hourly billing.", "Hourly billing.", "Only for fine-tuned model testing."]),

# ---------------- D1 plan (3)
Q('plan', 's', "A business team wants an FAQ agent without writing code or running containers. Which agent type fits?",
  ["A prompt agent", "A hosted agent container", "An Agent Framework workflow", "A LangGraph graph"],
  "A", "Prompt agents are configuration only: model, instructions and tools.", source=AGENTS,
  why=["No code to maintain.", "Needs code and a container.", "Needs code.", "Needs code."]),
Q('plan', 's', "Supplier forms are fixed and high volume, while marketing videos need free-text scene notes. Which services fit?",
  ["Document Intelligence for forms, Content Understanding for videos", "Content Understanding for forms, Document Intelligence for video", "Document Intelligence for both the forms and videos", "A chat model for forms, Speech for the videos"],
  "A", "Document Intelligence suits deterministic structured forms; Content Understanding handles multimodal content.", source=DI,
  why=["Each tool fits its content.", "Document Intelligence doesn't analyze video.", "Doesn't handle video.", "Speech gives no scene notes."]),
Q('plan', 's', "Policy says agent prompts must not leave the Azure compliance boundary. Which tool needs review first?",
  ["Web search", "File search", "Code interpreter", "Function calling"],
  "A", "Web search may send data outside the Azure compliance boundary.", source=WEB,
  why=["Data may leave the boundary.", "Runs on your Foundry resources.", "Sandboxed in the service.", "Runs in your own app."]),

# ---------------- D1 setup (3)
Q('setup', 's', "Which protocol lets other agents call your published agent as an agent?",
  ["A2A", "SMTP", "FTPS", "SNMP"],
  "A", "Published agents can expose A2A as well as Responses and Activity protocols.", source=AGENTS,
  why=["Agent-to-agent.", "Email.", "File transfer.", "Network management."]),
Q('setup', 's', "Your team wants to create prompt agents from a command-line deployment tool. Which tool is listed?",
  ["azd", "kubectl", "terraform plan", "dotnet test"],
  "A", "Prompt agents can be created in the portal, the SDK, REST or azd.", source=AGENTS,
  why=["Azure Developer CLI.", "Kubernetes.", "Planning only.", "Runs tests."]),
Q('setup', 's', "A developer creates and runs agents but must also add a domain-restricted search connection. Which extra role is needed?",
  ["Foundry Project Manager", "Foundry Agent Consumer", "Search Index Data Reader", "Storage Blob Data Reader"],
  "A", "Creating the remote-tool connection needs Foundry Project Manager; running agents needs Foundry User.", source=WEB,
  why=["Creates the connection.", "Only calls agents.", "Search data only.", "Storage only."]),

# ---------------- D1 ops (4)
Q('ops', 's', "Where in the Foundry portal do you ask for more TPM?",
  ["Manage, then Quota, then Request quota", "Playground, then Settings, then the Limits tab", "Agents, then Tools, then Capacity", "Models, then Catalog, then Upgrade"],
  "A", "In the project, select Manage, Quota, the TPM tab, then Request quota.", source=QUOTA,
  why=["Documented path.", "Not the quota page.", "Not the quota page.", "Not the quota page."]),
Q('ops', 's', "You start an indexer run with POST search.run and get HTTP 202. What does that tell you?",
  ["The run was accepted, not finished", "The run finished without errors", "The index was rebuilt from scratch again", "The indexer is disabled"],
  "A", "202 means the request was accepted; check status for completion.", source=IXMON,
  why=["Accepted only.", "Check status for that.", "Not implied.", "Not implied."]),
Q('ops', 's', "Users report slow search. Which metric alert helps you catch this early?",
  ["Search Latency", "Storage Usage", "Document processed count", "Skill execution count"],
  "A", "Search Latency is a recommended alert for query performance.", source=SMON,
  why=["Query speed.", "Index size.", "Indexing volume.", "Skill calls."]),
Q('ops', 'm2', "Which two options lower the cost per request of a chat workload? Each correct answer is a complete solution.",
  ["Use prompt caching for repeated prefixes", "Route simple prompts with model router", "Raise max output tokens on each call", "Switch every call to the largest model", "Add more few-shot examples to every prompt"],
  "AB", "Prompt caching and model router both lower cost per request.", source=COST,
  why=["Cheaper repeated input.", "Cheaper models for easy prompts.", "More output, more cost.", "Higher cost.", "More input tokens."]),

# ---------------- D1 rai (3)
Q('rai', 's', "Do guardrails filter prompts and completions of audio transcription models?",
  ["No, those are excluded", "Yes, with the same controls", "Yes, but only for French", "Only with a blocklist"],
  "A", "Guardrails cover Foundry Models sold by Azure except audio transcription prompts and completions.", source=GUARD,
  why=["Documented exclusion.", "Excluded.", "No such rule.", "Not how it works."]),
Q('rai', 's', "A new harmful meme trend appears in text and images on your forum. Which Content Safety feature lets you define it quickly?",
  ["Custom categories (rapid)", "Protected material detection", "Groundedness detection", "Prompt Shields"],
  "A", "Custom categories (rapid) define emerging harmful patterns for text and images.", source=CSAFE,
  why=["Fast custom patterns.", "Known copyrighted text.", "Source faithfulness.", "Prompt attacks."]),
Q('rai', 'm2', "Which two tools should require human approval in a support agent? Each correct answer is a complete solution.",
  ["Issue a refund to a card", "Delete a customer account", "Look up an order status", "Search the help centre", "Read the shipping policy"],
  "AB", "Approve side-effecting actions; keep read-only lookups automatic.", source=MCP,
  why=["Moves money.", "Destroys data.", "Read only.", "Read only.", "Read only."]),

# ---------------- D2 gen (5)
Q('gen', 's', "Which property gives the plain text of a Responses API result?",
  ["output_text", "choices[0].text", "message.content", "result.answer"],
  "A", "The Responses API exposes the text through output_text.", source=RESP,
  why=["Responses text.", "Legacy completions shape.", "Chat completions shape.", "Not a property."]),
Q('gen', 's', "An agent should answer from an existing Azure AI Search index. What is the simplest approach?",
  ["Attach the Foundry IQ tool to the agent", "Write a retrieval loop in the client app", "Copy the index into the instructions", "Upload the index files to code interpreter"],
  "A", "The Foundry IQ tool connects agents to existing search indexes.", source=FILES,
  why=["Built-in retrieval tool.", "More code to maintain.", "Far too large.", "Not a retrieval tool."]),
Q('gen', 'yn', "For each statement about evaluators, select Yes if it is true.",
  ["Groundedness compares the response with the supplied context.", "Relevance checks whether the response answers the query.", "Coherence needs a ground_truth answer."],
  "YYN", "Groundedness uses context; relevance uses the query; coherence scores the text alone.", source=RAGEVAL,
  why=["Context faithfulness.", "Answers the question.", "No ground truth needed."]),
Q('gen', 's', "Before release you must check a chatbot for injected instructions in retrieved content. Which evaluator fits?",
  ["Indirect attack", "Fluency", "Similarity", "Retrieval"],
  "A", "The indirect attack evaluator targets instructions hidden in content the model reads.", source=SAFEEVAL,
  why=["Injected instructions.", "Language quality.", "Needs ground truth; not safety.", "Chunk relevance."]),
Q('gen', 's', "Which Agent Framework client uses the Responses API on a Foundry project endpoint?",
  ["FoundryChatClient", "SpeechRecognizer", "SearchIndexerClient", "BlobServiceClient"],
  "A", "Agent Framework uses FoundryChatClient for the Responses API on the project endpoint.", source=SDK,
  why=["Agent Framework client.", "Speech SDK.", "Search SDK.", "Storage SDK."]),

# ---------------- D2 agent (4)
Q('agent', 's', "Why can't a function calling tool go into a toolbox?",
  ["Your own app executes it", "Functions need a provisioned deployment", "Toolboxes only accept image tools", "Functions must use the Bing connection"],
  "A", "Function calling runs on the client, so it can't be exposed from a toolbox.", source=TOOLCAT,
  why=["Client-side execution.", "No such rule.", "Not true.", "Not true."]),
Q('agent', 's', "A developer wants to edit an agent's function definition in the Foundry portal. What should you tell them?",
  ["Use the SDK or REST API", "Use the portal's tool editor for it", "Recreate the project to change it", "Ask an admin to unlock the portal"],
  "A", "The portal can run function agents but can't add or update function definitions.", source=FUNC,
  why=["Supported path.", "Not available for functions.", "Not needed.", "No such unlock."]),
Q('agent', 's', "Web search results for a UK shop show US prices. What should you set?",
  ["user_location with country GB", "search_context_size set to high", "allowed_tools set to the search tool", "temperature set to zero for search"],
  "A", "user_location gives approximate country, city and region for localized results.", source=WEB,
  why=["Localizes results.", "More context, same region.", "MCP setting.", "Unrelated."]),
Q('agent', 's', "An MCP server must authenticate as the agent itself rather than as the project or the user. Which connection auth fits?",
  ["agentic-identity", "custom-keys", "user-entra-token", "project-managed-identity"],
  "A", "Agentic identity uses the agent's own Entra identity.", source=MCP,
  why=["Agent's own identity.", "Shared key headers.", "Acts as the user.", "Uses the project's identity, not the agent's."]),

# ---------------- D2 multi (3)
Q('multi', 's', "A task needs one model call with two tools and no fixed steps. What does Agent Framework guidance suggest?",
  ["A single agent", "A graph workflow", "A group chat", "Five agents"],
  "A", "Agents suit tasks that need a single LLM call, possibly with tools.", source=MAF,
  why=["Simplest fit.", "For explicit steps.", "Unneeded orchestration.", "Unneeded cost."]),
Q('multi', 's', "Which is a listed migration option for a retiring Foundry portal workflow?",
  ["Azure Logic Apps", "Prompt flow", "Bot Framework v3 bots", "Azure Batch"],
  "A", "Migration options are Agent Framework, Azure Logic Apps or A2A endpoints.", source=WORKFLOW,
  why=["Listed option.", "Also retiring.", "Not listed.", "Not listed."]),
Q('multi', 's', "You want to log every agent call and block some inputs without changing each agent's code. What Agent Framework feature fits?",
  ["Middleware", "Model router", "Vector store", "Guardrail blocklist"],
  "A", "Middleware adds cross-cutting logic around agent calls.", source=MAF,
  why=["Cross-cutting logic.", "Routes model calls.", "Stores documents.", "Foundry content filter, not code hooks."]),

# ---------------- D2 tune (4)
Q('tune', 's', "Model router answered a request. How can you see which model it used?",
  ["Read the response's model field", "Check the router's quota page", "Look at the guardrail log", "Ask the model about it in a follow-up"],
  "A", "Each response's model field names the model that answered.", source=ROUTER,
  why=["Names the model.", "Capacity only.", "Safety only.", "Unreliable."]),
Q('tune', 's', "Where does a Responses API result report the number of reasoning tokens?",
  ["output_tokens_details.reasoning_tokens", "input_tokens_details.cached_tokens", "usage.total_requests", "metadata.reasoning"],
  "A", "Responses reports reasoning tokens in output_tokens_details.", source=REASON,
  why=["Reasoning count.", "Cache hits.", "Not a field.", "Not a field."]),
Q('tune', 's', "A product description generator sometimes misses required facts. Which self-critique loop helps?",
  ["Critique against a checklist, then revise", "Generate three drafts and pick the longest one", "Raise temperature on each new attempt to vary it", "Shorten the prompt a little on each new attempt"],
  "A", "A critique against explicit criteria followed by revision fixes missing items.", source=EVALS,
  why=["Targets the missing facts.", "Length isn't quality.", "Adds randomness.", "Removes guidance."]),
Q('tune', 's', "A vision app gives vague answers. What should you improve first?",
  ["A task-specific system message", "Send the image at a lower detail", "Remove the user's question text", "Use a GIF file instead of a PNG file"],
  "A", "A task-specific system message avoids unhelpful responses.", source=VISION,
  why=["Sets clear expectations.", "Less information.", "Loses intent.", "First frame only."]),

# ---------------- D3 vgen (3)
Q('vgen', 's', "Which SDK call applies a targeted change to an existing Sora video?",
  ["client.videos.remix", "client.videos.retrieve", "client.images.edit", "client.videos.list"],
  "A", "videos.remix creates a new version of a completed video with targeted changes.", source=VIDEO,
  why=["Edits a video.", "Gets status.", "Images only.", "Lists videos."]),
Q('vgen', 's', "A prompt asks for a photorealistic picture of a child at a toy shelf and is blocked. Why?",
  ["Photorealistic images of minors are blocked", "Toy brands can't appear in any generated image", "The default size is too small for people", "The quality setting must be low"],
  "A", "Photorealistic images of minors are blocked by default.", source=IMG,
  why=["Documented default.", "Not the reason.", "Not the reason.", "Not the reason."]),
Q('vgen', 's', "You don't set quality on a gpt-image-1 request. Which quality is used?",
  ["high", "low", "medium", "auto"],
  "A", "The default quality is high (gpt-image-1-mini defaults to medium).", source=IMG,
  why=["Default.", "Must be set.", "Mini's default.", "Not documented as default here."]),

# ---------------- D3 vision (2)
Q('vision', 's', "Users upload photos of a bar chart and ask which month had the most sales. How should the request be built?",
  ["The image plus the question, with a task-specific system message", "The image alone, with no question or system message", "The question alone, with the image file name", "The image sent to an image generation model"],
  "A", "Multimodal requests combine text and image parts; a specific system message keeps answers focused.", source=VISION,
  why=["Image and question together.", "No question to answer.", "The model can't see the chart.", "Creates images."]),
Q('vision', 's', "A catalog needs each product's dominant colour as a free-text value from photos. Which field method fits?",
  ["Generate", "Extract", "Classify", "Segmentation"],
  "A", "Generate creates values such as descriptions; extract is documents only.", source=CU,
  why=["Free-form value.", "Documents only.", "Needs fixed categories.", "Not a field method."]),

# ---------------- D4 text (3)
Q('text', 'dd', "Complete the call that returns typed labels for a ticket.\n```python\nresponse = client.responses.{{1}}(\n    model=\"gpt-5-mini\",\n    input=ticket_text,\n    {{2}}=TicketLabels,\n)\nlabels = response.output_parsed\n```",
  [["parse", "create", "stream"], ["text_format", "response_format", "schema"]],
  "AA", "responses.parse with text_format returns a typed object in output_parsed.", source=STRUCT),
Q('text', 's', "Test data must keep its realism but replace real names with synthetic ones. Which Language PII capability fits?",
  ["PII anonymization (preview)", "Language detection", "Entity linking", "Key phrase extraction"],
  "A", "PII anonymization replaces detected PII with synthetic values.", source=LANG,
  why=["Synthetic replacement.", "Language only.", "Links entities.", "Phrases only."]),
Q('text', 's', "A bot must route user questions to the right intent with a prebuilt agent from Azure Language. Which one fits?",
  ["Intent Routing agent", "Exact Question Answering agent", "Text Analytics for health", "Custom text classification"],
  "A", "Azure Language offers an Intent Routing agent (preview).", source=LANG,
  why=["Routes intents.", "Answers fixed questions.", "Medical entities.", "Legacy classifier."]),

# ---------------- D4 speech (2)
Q('speech', 's', "How is the Voice Live pricing tier chosen?",
  ["By the model you choose", "By a tier you pick at signup", "By the length of each call", "By the caller's own region"],
  "A", "Pro, Standard and Lite tiers follow from the model you choose.", source=VOICE,
  why=["Model sets the tier.", "You don't pick it.", "Not the rule.", "Not the rule."]),
Q('speech', 's', "A custom speech model was trained for product names. Which scenarios can use it?",
  ["Real-time, batch and speech translation", "Only batch transcription", "Only text to speech", "Only pronunciation scoring"],
  "A", "Custom speech applies to real-time speech to text, speech translation and batch transcription.", source=CSPEECH,
  why=["All three.", "Too narrow.", "Speech output.", "Different feature."]),

# ---------------- D5 search (4)
Q('search', 's', "Skill outputs must be mapped into one complex field with nested properties. Which skill fits?",
  ["Shaper", "Text Split", "OCR", "Entity Linking"],
  "A", "The Shaper skill maps output to a complex type.", source=SKILLS,
  why=["Builds complex types.", "Chunks text.", "Reads images.", "Links entities."]),
Q('search', 's', "An indexed knowledge source fails to rerank results. What must its search index include?",
  ["A semantic configuration", "A suggester", "A synonym map", "A CORS rule"],
  "A", "Indexed knowledge sources need a search index with a semantic configuration for reranking.", source=AGENTIC,
  why=["Needed for reranking.", "Autocomplete.", "Query expansion.", "Browser access."]),
Q('search', 's', "Product reviews in many languages should be searchable in English. Which skill can help during indexing?",
  ["Text Translation", "Language Detection only", "Text Merge", "Conditional"],
  "A", "The Text Translation skill translates text during enrichment.", source=SKILLS,
  why=["Translates text.", "Doesn't translate.", "Combines text.", "Applies conditions."]),
Q('search', 's', "How does Azure AI Search merge keyword and vector results in a hybrid query?",
  ["Reciprocal Rank Fusion", "Sum of raw scores", "Vector results only", "Alphabetical order"],
  "A", "Hybrid search merges result sets with Reciprocal Rank Fusion.", source=HYBRID,
  why=["RRF merge.", "Scores aren't comparable.", "Ignores keywords.", "Not relevance."]),

# ---------------- D5 docx (3)
Q('docx', 's', "Which Content Understanding analyzer extracts fields from passports?",
  ["prebuilt-idDocument.passport", "prebuilt-contract", "prebuilt-receipt.hotel", "prebuilt-callCenter"],
  "A", "Identity analyzers include prebuilt-idDocument.passport.", source=CUPRE,
  why=["Passport fields.", "Contracts.", "Hotel receipts.", "Call audio."]),
Q('docx', 's', "Signature detection in prebuilt-layout is needed. Which API version provides it?",
  ["2026-06-01-preview", "2025-11-01", "2024-11-30", "2023-07-31"],
  "A", "Signatures in prebuilt-layout are available only in 2026-06-01-preview.", source=CUPRE,
  why=["Preview version.", "GA without signatures.", "Document Intelligence version.", "Document Intelligence version."]),
Q('docx', 's', "An analyzer returns results with warnings and some empty fields. What should the app do?",
  ["Handle partial results and warnings", "Treat the whole call as a full failure", "Retry until every single field has a value", "Ignore warnings; they are informational"],
  "A", "Results may come back with warnings and partial fields; handle them explicitly.", source=CU,
  why=["Robust handling.", "Wastes valid fields.", "May never succeed.", "May hide problems."]),
]
