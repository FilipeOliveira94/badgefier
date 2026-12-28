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
Q('setup', 's', "Branch staff connect through the bank's virtual network. What should you configure for the Foundry resource?",
  ["Private endpoint, public access off", "Private endpoint, public access from chosen IPs", "Agents in a private subnet, public access on", "Entra ID only, keys off, public access on"],
  "A", "A private endpoint gives the virtual network a private path to the resource, and turning off public access closes the internet path. Allowing chosen IP addresses still leaves a public endpoint.", case=True, source=FPL,
  why=["Private access only.", "The chosen addresses still reach it over the internet.", "It secures what agents call, not who can reach the resource.", "It controls who signs in; the endpoint stays on the internet."]),
Q('multi', 's', "Which orchestration pattern fits the loan process?",
  ["Sequential", "Concurrent", "Group chat manager", "Magentic"],
  "A", "Sequential runs agents one after another, each using the previous output.", case=True, source=ORCH,
  why=["Fixed order, chained output.", "Parallel, no chaining.", "Dynamic turn-taking.", "Manager plans dynamically."]),
Q('rai', 's', "The assistant's guardrail has only the default controls. Which control should you add for the personal data requirement?",
  ["Personally identifiable information on output", "Indirect attacks on tool response", "Protected material for text on output", "Personally identifiable information on user input"],
  "A", "The control for personally identifiable information (preview) looks for data such as names and account numbers. Set on output, it checks each response before staff see it.", case=True, source=GUARD,
  why=["Scans responses for personal data.", "Finds instructions hidden in retrieved content.", "Finds known lyrics, articles and other published text.", "The requirement is about responses; this one reads what staff type."]),

# ---------------- D1 plan (4)
Q('plan', 's', "Model X leads the quality leaderboard. Your app summarizes insurance claims in Portuguese. What should you do before you adopt Model X?",
  ["Evaluate it on your own data", "Evaluate it on a public Portuguese dataset", "Fine-tune it on past claims", "Deploy it behind model router"],
  "A", "Leaderboards score models on public datasets. Only a test with your own claims shows how the model does on this language and this kind of text. A public dataset in Portuguese covers the language, but not your claims.", source=FBENCH,
  why=["Confirms fit for your task.", "Tests the language, but public text doesn't show how it does on the app's own claims.", "A gain isn't guaranteed, and without a tested baseline you can't see one.", "The router picks a model for each prompt; it doesn't show how well Model X does."]),
Q('plan', 's', "An assistant should learn how each user likes their weekly report built and reuse those steps. Which memory type fits?",
  ["Procedural memory", "User profile memory", "Chat summary memory", "Vector store memory"],
  "A", "Procedural memory holds reusable how-to routines inferred from past interactions.", source=MEMORY,
  why=["Reusable routines.", "Preferences and personal context.", "Summaries of past topics.", "Not a memory type."]),
Q('plan', 's', "Your team already has a LangGraph agent in Python and wants Foundry to run and scale it. What should you use?",
  ["A hosted agent", "A prompt agent only", "A model router", "A prompt flow"],
  "A", "Hosted agents run your own code and frameworks as containers on Agent Service.", source=HOSTED,
  why=["Runs your existing code.", "Configuration only, no custom code.", "Routes model calls.", "Retiring designer."]),
Q('plan', 's', "Callers must talk to an agent by phone with low latency, and it must answer in the company's custom voice. You want one managed API for the whole conversation. Which service should you plan for?",
  ["Voice Live", "Speech SDK with a chat model", "LLM Speech", "GPT Realtime API"],
  "A", "Voice Live joins speech recognition, a generative model and text to speech in one API, and it supports custom voices. The GPT Realtime API is similar for live speech, but it uses the model's own voices.", source=VOICE,
  why=["Built for voice agents.", "Can use a custom voice, but you connect and run the parts yourself.", "Transcribes or translates audio files; it holds no conversation.", "Handles live speech, but speaks with the built-in voices of the model."]),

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
  ["A diagnostic setting", "An activity log export", "Search traffic analytics", "A data collection rule"],
  "A", "Resource logs aren't collected by default; a diagnostic setting on the search service sends them to a workspace. The activity log only records management operations.", source=SMON,
  why=["Routes logs to a destination.", "Covers management operations, not queries and indexing.", "Sends clicks of users from your app to Application Insights.", "Used for machines, clusters and platform metrics, not for resource logs."]),

# ---------------- D1 rai (2)
Q('rai', 's', "A coding assistant helps to write a product that you sell. Legal fears that it repeats code from public repositories without anyone checking the licence. Which guardrail risk should you enable?",
  ["Protected material for code", "Protected material for text", "Indirect attacks", "Task adherence"],
  "A", "Protected material for code flags output that matches code in known GitHub repositories. The control for text covers other published content.", source=GUARD,
  why=["Detects matching code.", "Covers lyrics, articles, recipes and web content, not code.", "Finds instructions hidden in documents or tool results.", "Checks whether tool calls fit the user's request."]),
Q('rai', 's', "A reporter has a copy of an image and wants to check on their own that it came from Azure OpenAI. What should you point to?",
  ["Its signed C2PA Content Credentials", "The request ID of the generation call", "The resource logs of the deployment", "The prompt that your app saved with it"],
  "A", "The image carries a manifest signed with a certificate that traces back to Azure OpenAI, and anyone can read it with a public tool such as Content Credentials Verify.", source=C2PA,
  why=["Cryptographic provenance.", "Only you hold it, and the file doesn't carry it.", "The reporter can't read them, and they aren't tied to the file.", "It describes the image, but proves nothing about its origin."]),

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
  ["strict=True on the FunctionTool", "A JSON schema in the text.format setting", "A \"required\" list in the function's schema", "tool_choice=\"required\" on the request"],
  "A", "Strict mode makes the arguments follow the parameter schema. A required list describes the same rule, but without strict mode the model can still leave a field out.", source=FUNC,
  why=["Schema-adherent arguments.", "Shapes the final answer, not the arguments of a call.", "Tells the model which fields to fill, but doesn't enforce it.", "Forces a tool call; the arguments can still break the schema."]),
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
Q('tune', 's', "Answers have the right facts, but don't look like your house style, although the prompt already describes that style in words. What should you add to the prompt first?",
  ["A few examples of the layout", "An instruction to cite the sources", "A request to think step by step", "Grounding text with more details"],
  "A", "Few-shot examples show the model the exact layout that a description leaves open.", source=PROMPT,
  why=["Shows the target format.", "Supports facts, and those are right.", "Helps with reasoning, not with layout.", "Supports facts, and those are right."]),
Q('tune', 's', "Model router runs in its default mode for a tool that tags millions of short messages a day. Testers say that tags could be up to 5% worse without any harm. Which routing mode should you choose?",
  ["Cost", "Quality", "Balanced", "Balanced, over all models"],
  "A", "Cost mode accepts a wider quality range (for example 5-6%) than Balanced (for example 1-2%) and picks the most cost-effective model in it.", source=ROUTER,
  why=["Cheapest within a wider band.", "Picks the best model and ignores cost.", "This is the default; it allows only a small quality difference.", "The pool is larger, but the narrow quality range stays."]),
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
Q('vgen', 's', "Designers want many quick drafts before they choose one image to refine. Which setting cuts the cost and time of each draft?",
  ["quality set to low", "partial_images set to 3", "n set to 10", "output_compression set to 50"],
  "A", "Low quality generates each image faster and with fewer tokens. Compression only shrinks the file, and partial images only show progress.", source=IMG,
  why=["Faster, cheaper drafts.", "Shows previews earlier; the full image is still made.", "Returns ten images in one call, and each one costs the same.", "Makes the JPEG file smaller after the image is made."]),
Q('vgen', 's', "A story app draws each page with a gpt-image deployment, through the image generations API. The fox in the story looks different on each page. Which change does most to keep it the same?",
  ["Send a picture of the fox to the edits API for each page", "Send the same seed value with the request for each page", "Repeat the same description of the fox in each prompt", "Set quality to high in the request for each page"],
  "A", "The generations API draws every picture from text alone. The edits API also takes input images, so an approved picture of the fox can guide each new page.", source=IMGREF, rev=2,
  why=["The model sees the fox that it has to draw.", "The image API of gpt-image models has no seed parameter.", "Helps a little, but the model still draws a new fox from text.", "Renders finer detail, of a fox that is still new each time."]),

# ---------------- D3 vision (3)
Q('vision', 'm2', "A model answers questions about photos of shelves. Testers found product names in its answers that aren't on the photo. Which two prompt rules prevent this? Each correct answer is a complete solution.",
  ["Answer only from what is visible in the image", "Say 'not visible' when the answer isn't shown", "Use the shop's product list for unreadable labels", "Add a confidence from 0 to 1 to every answer", "Return every answer in the same JSON format"],
  "AB", "Limiting answers to what is visible, with a set reply for everything else, leaves the model no reason to fill gaps. A confidence value or a format doesn't stop an invented name.", source=VISION,
  why=["Ties answers to the image.", "Avoids invented details.", "It picks a likely product, not one that can be seen.", "The model still names products that aren't there.", "It fixes the form of the answer, not its content."]),
Q('vision', 's', "An app uses Image Analysis 4.0 to read printed text in photos, and the API retires in 2028. Which replacement does Microsoft name for this feature?",
  ["Document Intelligence Read", "Content Understanding image analyzer", "A vision-enabled chat model", "Face API"],
  "A", "The migration guide has one suggestion per feature. For OCR and Read it is the Read model of Document Intelligence.", source=VMIG,
  why=["Named OCR replacement.", "Named for describing images; it isn't optimized for reading text.", "Can read text, but the guide names a dedicated OCR service.", "Named for the face features."]),
Q('vision', 's', "An insurer must tag car photos as scratch, dent or glass damage. How should you build the Content Understanding analyzer?",
  ["From prebuilt-image with a classify field", "From prebuilt-document with a classify field", "From prebuilt-image with a generate field", "From prebuilt-documentSearch with no fields"],
  "A", "Custom analyzers for photos derive from prebuilt-image. A classify field picks one value from the categories you list, and a generate field writes free text.", source=CUPRE,
  why=["Image base with fixed labels.", "The fixed labels fit, but this base is for documents.", "It writes free text, so labels can vary.", "It prepares documents for retrieval and returns no label."]),

# ---------------- D4 text (3)
Q('text', 's', "You are starting a new sentiment feature. Azure Language lists sentiment analysis as legacy. What is the better option?",
  ["Prompt a model with a strict output schema", "Use key phrase extraction as a proxy for sentiment", "Use language detection on each review before scoring", "Use custom text classification with sentiment labels"],
  "A", "Sentiment is a legacy Language feature; new work can use generative prompting with structured outputs.", source=LANG,
  why=["Flexible, structured and current.", "Not sentiment.", "Not sentiment.", "Also legacy."]),
Q('text', 's', "An LLM translates your product texts with Azure Translator, but it doesn't word them the way your team did in earlier translations. What should you supply with the request?",
  ["Up to five reference translation pairs", "A tone value of formal", "A gender value of neutral", "A custom model's category ID"],
  "A", "Adaptive custom translation shows the LLM up to five pairs of source and translation, or a dataset of them, and it follows their wording and style.", source=TRANSL,
  why=["Few-shot examples of your style.", "Sets how formal the text is, not its wording.", "Sets grammatical gender, not the wording.", "Selects a trained NMT model, not the LLM."]),
Q('text', 's', "An agent uses strict structured outputs. Arguments fit the schema when a question needs one tool, but not when it needs the stock and the price tool together. What should you set?",
  ["parallel_tool_calls to false", "strict to false on the schema", "text.format to json_object", "tool_choice to required"],
  "A", "Structured outputs aren't supported with parallel function calls.", source=STRUCT,
  why=["Disables parallel calls.", "The calls work, but arguments may break the schema.", "JSON mode returns valid JSON, but doesn't enforce a schema.", "It forces a call, and the model can still make several."]),

# ---------------- D4 speech (3)
Q('speech', 's', "You trained a custom speech model for real-time calls. What must you do before apps can use it?",
  ["Deploy a custom endpoint", "Export it as an ONNX file", "Register it in a vector store", "Publish it as an agent"],
  "A", "Custom models need a deployed endpoint, except for batch transcription.", source=CSPEECH,
  why=["Required for real-time use.", "Not how custom speech works.", "Unrelated.", "Unrelated."]),
Q('speech', 's', "A backend service passes phone audio to the Voice Live API. How does it connect?",
  ["Over WebSocket events", "Over WebRTC data channels", "Over webhook callbacks", "Over server-sent events"],
  "A", "Voice Live uses WebSocket events for server-to-server connections, and they mostly match those of the Realtime API. WebRTC is for client-side apps.", source=VOICE,
  why=["Documented protocol.", "Meant for browsers and mobile apps, not for a server.", "Voice Live has no webhook for audio.", "They only flow from the server to the client; audio must go both ways."]),
Q('speech', 's', "A tour guide app must turn spoken English into spoken Spanish live. Which capability fits?",
  ["Speech translation", "Video translation", "LLM Speech", "Multilingual voices"],
  "A", "Speech translation turns live speech in one language into speech in another. LLM Speech also translates, but only recorded files, and into text.", source=SPEECH,
  why=["Live speech to speech.", "Dubs recorded videos; it isn't live.", "It can translate, but takes audio files and returns text.", "They speak Spanish text, but translate nothing."]),

# ---------------- D5 search (3)
Q('search', 's', "Manuals contain photos of parts without any printed text. A search for \"red valve\" should find the page that shows one. Which skill should your skillset use?",
  ["Image Analysis", "Text Merge", "OCR", "Document Layout"],
  "A", "The Image Analysis skill writes captions and tags for a picture, and those can be searched as text. OCR only finds text that is printed in it.", source=IMGSEARCH,
  why=["Captions and tags.", "Puts text from images back into the document; there is none yet.", "Reads printed text, and these photos have none.", "Finds headings, tables and sections, not what a photo shows."]),
Q('search', 's', "OCR in your skillset stops after 20 images per day. What should you do?",
  ["Attach a billable Foundry resource to the skillset", "Reset the indexer and run it again later that day", "Lower the indexer batch size to 20 documents", "Move the search service to a higher pricing tier"],
  "A", "Beyond the free 20 per indexer per day, OCR needs a billable Foundry resource attached to the skillset.", source=IMGSEARCH,
  why=["Lifts the free limit.", "It starts over with the same images and the same limit.", "It changes how many documents go in one batch, not the limit.", "The tier changes storage and throughput, not the free OCR amount."]),
Q('search', 's', "A knowledge base keeps its default output mode. What does a retrieve action return?",
  ["Merged content", "A synthesized answer", "A list of subqueries", "Links to the sources only"],
  "A", "By default, a knowledge base extracts data: it merges the best passages from its sources. With answer synthesis turned on, it returns a written answer instead. Source references and an activity log are optional.", source=AGENTIC,
  why=["Passages from the sources, without a written answer.", "Only when answer synthesis is turned on.", "The service runs these itself, before it merges the results.", "References can be added, but the content is the result."]),

# ---------------- D5 docx (3)
Q('docx', 's', "You start a custom analyzer for a new document type and want a suggested field list. Which analyzer helps?",
  ["prebuilt-documentFieldSchema", "prebuilt-documentFields", "prebuilt-digitalParse", "prebuilt-imageSearch"],
  "A", "prebuilt-documentFieldSchema proposes a field schema for a new document type.", source=CUPRE,
  why=["Proposes a schema.", "Extracts key-value pairs.", "Parses digital files.", "Describes images."]),
Q('docx', 's', "You need the same 12 fields from purchase orders of hundreds of suppliers, each with its own layout, and you have labelled samples from 40 of them. Which Document Intelligence model fits?",
  ["Custom neural", "Composed templates", "Custom classifier", "Layout model"],
  "A", "Custom neural models learn fields across different layouts, so they also handle suppliers they haven't seen. Template models rely on the layout they were trained on.", source=DI,
  why=["Varied layouts.", "One template per supplier; most suppliers have no samples to train one.", "Tells which type a document is; it extracts no fields.", "Returns text, tables and structure, not your 12 fields."]),
Q('docx', 's', "A downstream agent must reason over a long report, while a finance system needs its totals. Which outputs fit?",
  ["Markdown for the agent, JSON fields for finance", "JSON fields for both the agent and finance", "Plain text for the agent, CSV for finance", "Images for the agent, markdown for finance"],
  "A", "Content Understanding returns markdown for retrieval and reasoning, and schema JSON for automation.", source=CU,
  why=["Fits each consumer.", "Agent loses document context.", "Plain text loses structure.", "Images aren't the output."]),
]
