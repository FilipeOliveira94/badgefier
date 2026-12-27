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
  ["Set require_approval to always for the refund tool", "Add a task adherence control to its guardrail", "Set allowed_tools to the refund tool only", "Set tool_choice to required for the refund tool"],
  "A", "With approval required, each refund call pauses as an mcp_approval_request until the app sends an approval response. allowed_tools only limits the list of tools, and tool_choice only controls whether the model calls one.", case=True, source=MCP,
  why=["The call waits for an explicit approval.", "It flags calls that don't match the user's request; a requested refund passes.", "It limits which tools the agent sees; refunds still run at once.", "It forces the model to call a tool; it asks nobody for approval."]),
Q('search', 's', "Users search for a label that is printed inside a scanned diagram, and the manuals index finds nothing. What should the indexing pipeline do?",
  ["Extract images, run OCR, merge the text", "Set dataToExtract to contentAndMetadata", "Run Text Split and embed every page of the PDFs", "Extract images, run Image Analysis, merge the tags"],
  "A", "imageAction extracts images, the OCR skill reads them and Text Merge puts the OCR text back into the content.", case=True, source=IMGSEARCH,
  why=["Images become text the index can search.", "It is the default, and it reads only text that is stored as text.", "It cuts existing text into chunks; the label isn't in that text yet.", "Tags and captions describe the picture; they aren't its printed text."]),
Q('setup', 's', "How should the web app authenticate to the Foundry project?",
  ["Use DefaultAzureCredential with the app's managed identity", "Store the resource key in an App Service app setting", "Put the resource key in the agent instructions", "Use a shared access signature on the project"],
  "A", "A managed identity with DefaultAzureCredential gets Entra tokens, so no key is stored.", case=True, source=SDK,
  why=["Keyless and works in App Service.", "Still a stored key.", "Exposes the key to the model.", "Projects don't use SAS tokens."]),
Q('plan', 's', "Which capability meets the returning-customer requirement?",
  ["Foundry memory with the memory search tool", "A longer conversation history kept for each chat", "A file search vector store created for each customer", "A higher max_output_tokens setting on the agent"],
  "A", "Foundry memory keeps user profile details across sessions; conversation history ends with the chat.", case=True, source=MEMORY,
  why=["Long-term memory across sessions.", "Short-term only; lost in a new chat.", "Built for documents, not preferences.", "Affects answer length only."]),

# ---------------- D1 plan (3)
Q('plan', 's', "You compare models on the Foundry leaderboards for a step that sorts short emails into five categories, at high volume. Four of them reach the accuracy you need on your own data. Which should you deploy?",
  ["The smallest model that passes the tests", "The one with the highest quality index", "The one with the largest context window", "The reasoning model with the lowest effort"],
  "A", "When several models meet the quality bar on your own data, the smallest one is usually cheapest and fastest. A leaderboard's quality index averages general benchmarks, so it doesn't measure your task.", source=FBENCH,
  why=["Meets quality at lowest cost and latency.", "A general score; on your data all four are good enough, so it only costs more.", "Short emails use only a small part of any window.", "Made for multistep problems; it still adds tokens and time here."]),
Q('plan', 's', "Agents must answer from SharePoint, OneLake and an existing search index, and must respect each user's document permissions. What should you use?",
  ["A Foundry IQ knowledge base", "A file search vector store per agent", "The web search tool with domain filters", "A code interpreter session per user"],
  "A", "A knowledge base queries several knowledge sources and can enforce permissions at query time.", source=FIQ,
  why=["Multi-source, permission-aware retrieval.", "Only files you upload to the agent.", "Public web only.", "Runs code; doesn't retrieve documents."]),
Q('plan', 'm2', "You start a new app today. Which two tasks are better served by a Foundry Tool than by prompting a chat model? Each correct answer is a complete solution.",
  ["Transcribing a call recording to text", "Redacting PII with a fixed entity list", "Summarizing long support conversations", "Rating the sentiment of product reviews", "Extracting key phrases from survey answers"],
  "AB", "Speech to text and PII detection are core features that give fixed, repeatable output. Sentiment analysis, key phrase extraction and summarization retire from Azure Language in 2029, and Microsoft directs new projects to Foundry models for them.", source=LANG,
  why=["Azure Speech transcribes audio.", "Azure Language PII detection redacts reliably.", "A legacy Language feature; Microsoft sends new projects to Foundry models.", "A legacy Language feature; Microsoft sends new projects to Foundry models.", "A legacy Language feature; Microsoft sends new projects to Foundry models."]),

# ---------------- D1 setup (2)
Q('setup', 's', "A developer must build and test agents in one Foundry project. Which role assignment is the minimum?",
  ["Foundry User on the project", "Foundry Project Manager on the project", "Foundry Agent Consumer on the project", "Azure AI Developer on the project"],
  "A", "Foundry User (formerly Azure AI User) is the least-privilege role for building and testing agents. Azure AI Developer sounds right, but it belongs to Azure Machine Learning and hubs.", source=SDK,
  why=["Build and develop in the project.", "It works, but it can also publish agents and assign roles.", "Can only call agents.", "Made for Azure Machine Learning workspaces and hubs, not for Foundry projects."]),
Q('setup', 's', "Your agents must keep conversation history in your own subscription for data sovereignty. Which setup should you use?",
  ["Standard setup with your own Cosmos DB", "Basic setup with Microsoft-managed storage", "Basic setup with a longer retention", "Standard setup with only your own storage"],
  "A", "Standard setup stores conversations and agent metadata in your Azure Cosmos DB for NoSQL account.", source=STDSETUP,
  why=["Conversations stay in your Cosmos DB.", "Data lives in Microsoft-managed resources.", "Basic setup has no BYO thread storage.", "Storage holds files; Cosmos DB holds conversations."]),

# ---------------- D1 ops (4)
Q('ops', 's', "A deployment with 600 RPM returns HTTP 429, although the app sends only 300 short requests per minute. Most of them leave in the first five seconds of each minute. Why?",
  ["RPM is enforced over windows of one or ten seconds", "max_output_tokens is reserved in full for each request", "The limit is shared by all deployments of the model", "Above 250 RPM, a deployment needs provisioned units"],
  "A", "Rate limits are checked over short windows, so a burst can exceed the per-second share of the RPM.", source=QUOTA,
  why=["Bursts exceed the short-window limit.", "Only the actual input and output tokens count.", "Each deployment enforces the limit that was assigned to it.", "Standard deployments get their RPM from the assigned TPM."]),
Q('ops', 's', "At peak, your code gets HTTP 429 with the header retry-after-ms: 2000. What should it do?",
  ["Wait that long, then retry with capped backoff", "Retry at once, as failed calls aren't counted", "Wait one full minute, until the RPM window resets", "Request more TPM quota, then resend the call"],
  "A", "Honour retry-after-ms, then back off with jitter for a limited number of retries; failed calls still count.", source=QUOTA,
  why=["Recommended retry pattern.", "Failed calls do count and make throttling worse.", "The service checks short windows and says how long to wait.", "Up to 15 minutes to apply after an approval; two seconds are enough."]),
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
  ["Indirect attacks", "User prompt attacks", "Spotlighting", "Task adherence"],
  "A", "Indirect attacks are instructions embedded in content the model reads, such as web pages or tool results. User prompt attacks come from the person who types.", source=GUARD,
  why=["Covers injected instructions in content.", "Covers jailbreaks typed by the user.", "Marks documents as less trusted for models; it doesn't apply to agents.", "Checks whether tool calls match the user's request, not what a page says."]),
Q('rai', 'yn', "For each statement about Foundry guardrails, select Yes if it is true.",
  ["The tool call intervention point applies to agents only.", "On a hosted agent, the agent's guardrail replaces the guardrail of its model deployment.", "Agents can use the annotate-only action."],
  "YNN", "Tool call and tool response points are agent-only, and annotate alone is for models. A hosted agent's guardrail works at the agent boundary, while the model deployment's guardrail still checks each model call. On a prompt agent without the Copilot harness, the agent's guardrail does replace the model's.", source=GUARD, rev=2,
  why=["Tool points exist only for agents.", "Both apply: one at the agent boundary, one on the model calls.", "Agents use annotate and block."]),

# ---------------- D2 gen (5)
Q('gen', 's', "You chain turns with previous_response_id. A new privacy rule makes you set store=false. What changes?",
  ["The app must resend the context itself", "The app must delete each response after use", "The app must pass a conversation ID instead", "The app must run its calls in background mode"],
  "A", "With store=false nothing is stored to chain from, so the app carries context forward.", source=RESP,
  why=["Stateless mode needs app-side history.", "Nothing is stored, so there is nothing to delete.", "A conversation also keeps its items in the service.", "Background mode requires store=true."]),
Q('gen', 's', "A report takes up to 20 minutes to generate. Users close the browser in the meantime and want to find the finished report later. What should you use?",
  ["background=True, then poll the response status", "stream=True, then join the text of the events", "store=False, then retrieve the response by its ID", "Priority processing, then wait for the response"],
  "A", "Background mode returns a response ID at once and works on without an open connection; the app polls while the status is queued or in progress. It requires store=true.", source=RESP,
  why=["Built for long-running tasks.", "The stream ends when the connection closes.", "A response that isn't stored can't be retrieved.", "Lower latency per token, but the call still has to stay open."]),
Q('gen', 's', "Which endpoint should an app use for embeddings in a Foundry resource?",
  ["https://<resource>.openai.azure.com/openai/v1", "https://<resource>.services.ai.azure.com/api/projects/<project>", "https://<resource>.cognitiveservices.azure.com/language", "https://<resource>.search.windows.net/indexes/docs"],
  "A", "The OpenAI v1 endpoint serves embeddings; the project endpoint doesn't route embedding requests.", source=SDK,
  why=["Handles embeddings and chat.", "Project endpoint doesn't route embeddings.", "A Language tool endpoint.", "A search service, not a model."]),
Q('gen', 's', "A RAG app finds the right chunks, but some answers contain prices that no document states. Which evaluator measures this?",
  ["Groundedness", "Relevance", "Retrieval", "Response completeness"],
  "A", "Groundedness checks whether the response stays within the supplied context. Response completeness is its counterpart: it looks for what is missing.", source=RAGEVAL,
  why=["Detects claims not in the context.", "Rates how well the answer fits the question.", "Rates the retrieved chunks, not the answer.", "Looks for expected facts that are missing, not for extra ones."]),
Q('gen', 'm2', "Which two changes help a RAG app answer only from your documents? Each correct answer is a complete solution.",
  ["Tell the model to answer only from the sources", "Use hybrid search with the semantic ranker", "Add a groundedness evaluator to the tests", "Turn on Prompt Shields for documents", "Fine-tune the model on the same documents"],
  "AB", "Grounding instructions and better retrieval both reduce fabrication.", source=HYBRID,
  why=["Constrains the model to the context.", "Better chunks reach the prompt.", "It measures the problem and changes no answer.", "It looks for hidden instructions, not for invented facts.", "Training shapes behaviour; it doesn't replace retrieval of facts."]),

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
Q('agent', 's', "Ten agents use the same six tools, and each team keeps its own copy of the settings and secrets. Last month one changed API broke four agents. What should you create?",
  ["A toolbox exposed through one MCP endpoint", "A Foundry IQ knowledge base with six sources", "A project connection for each of the six tools", "A shared skill that describes the six tools"],
  "A", "A toolbox defines tools once, keeps their credentials and exposes them through a single MCP-compatible endpoint, so a changed API is fixed in one place.", source=TOOLCAT,
  why=["Central, reusable tool set.", "It retrieves content for answers; it doesn't call other tools.", "It holds credentials; every agent still defines the tools itself.", "A skill says how to do a task; it doesn't connect to the tools."]),
Q('agent', 'dd', "Complete the MCP tool definition so every call asks for approval and only one tool is exposed.\n```python\ntool = MCPTool(\n    server_label=\"orders\",\n    server_url=\"https://mcp.tailwind.example/mcp\",\n    {{1}}=\"always\",\n    {{2}}=[\"get_order\"],\n)\n```",
  [["require_approval", "approval_mode", "needs_consent"], ["allowed_tools", "tool_filter", "enabled_tools"]],
  "AA", "require_approval controls approvals; allowed_tools limits which server tools the agent can call.", source=MCP),

# ---------------- D2 multi (3)
Q('multi', 's', "An emailed order is extracted, checked against stock and posted to the ERP. Auditors found orders that were posted without the stock check. What should you build in Agent Framework?",
  ["A workflow with explicit steps", "A handoff between three agents", "A group chat with a manager agent", "An agent with three tools and strict instructions"],
  "A", "Well-defined steps in a set order suit a workflow, where the code and not the model decides what runs next.", source=MAF,
  why=["Explicit order and control.", "Agents pass control when they think it is right.", "The manager picks who speaks next; no order is fixed.", "The model still decides which tools to call, and when."]),
Q('multi', 's', "A triage agent must pass billing questions to a billing agent and technical ones to a support agent. Which pattern fits?",
  ["Handoff", "Concurrent", "Sequential", "Magentic"],
  "A", "Handoff transfers control to another agent based on context.", source=ORCH,
  why=["Routes control by context.", "Runs all agents in parallel.", "Runs agents in a fixed order.", "A manager plans an open-ended task."]),
Q('multi', 's', "In Agent Framework (Python), how do you make a tool wait for a person's approval?",
  ["Decorate it with @tool(approval_mode=\"always_require\")", "Set require_approval=\"always\" on the function tool", "Set tool_choice=\"required\" on the agent run", "Wrap it in an ApprovalRequiredAIFunction instance"],
  "A", "approval_mode='always_require' makes the run return user_input_requests instead of calling the tool. .NET wraps the function in ApprovalRequiredAIFunction, and MCP tools in Foundry use require_approval.", source=APPROVAL,
  why=["Built-in approval gate.", "A setting of the Foundry MCP tool, not of a Python function.", "It forces the model to call a tool; nobody approves it.", "That is the .NET way."]),

# ---------------- D2 tune (4)
Q('tune', 's', "You send temperature=0.2 to a reasoning model deployment and get an error. Why?",
  ["Reasoning models don't support temperature", "Temperature must be sent together with top_p", "Temperature works only with reasoning_effort high", "Temperature is only read in the Responses API"],
  "A", "Reasoning models reject temperature, top_p and penalties; tune reasoning_effort instead.", source=REASON,
  why=["Unsupported parameter.", "Both are unsupported on these models.", "No effort level turns it on.", "The parameter is unsupported in both APIs."]),
Q('tune', 's', "Answers from a reasoning model are cut off, and usage shows many reasoning tokens. What should you raise?",
  ["max_completion_tokens", "presence_penalty", "top_p", "max_tokens"],
  "A", "The completion cap covers reasoning plus visible output, so reasoning can use it up.", source=REASON,
  why=["Cap includes reasoning tokens.", "Unsupported on reasoning models.", "Unsupported on reasoning models.", "Not supported on reasoning models."]),
Q('tune', 's', "Easy and hard requests arrive at one endpoint. Cost must drop, but answers may lose at most 1-2% of quality. What should you deploy?",
  ["Model router in Balanced mode", "One small model with priority processing", "Model router in Cost mode", "Model router in Quality mode"],
  "A", "Model router chooses a model per request. Balanced picks the cheapest one within a small quality range (for example 1-2%), and Cost accepts a wider one.", source=ROUTER,
  why=["Per-request choice, cost-aware.", "Priority costs more and makes the model faster, not better.", "It accepts a wider quality loss, for example 5-6%.", "It picks the best model and ignores cost."]),
Q('tune', 's', "A non-reasoning model returns different labels for the same ticket on each call. What should you change first?",
  ["Lower the temperature", "Raise the top_p value", "Turn on prompt caching", "Set a strict JSON schema"],
  "A", "A lower temperature makes output more focused and repeatable. A schema limits which labels are possible, not which one the model picks.", source=PROMPT,
  why=["Reduces randomness.", "It lets in less likely words, so answers vary more.", "It reuses the work on the prompt; the answer is generated anew.", "Only valid labels come back, but the choice can still change."]),

# ---------------- D3 vgen (3)
Q('vgen', 's', "You need to replace only the sky in a product photo. What should you send to the edits API with the image?",
  ["A PNG mask with transparent pixels over the sky", "A JPEG mask with black pixels over the product", "A second prompt that lists the sky's pixels", "A smaller copy of the photo at 256 by 256"],
  "A", "The mask must be a PNG the same size as the input; transparent pixels mark the area to edit.", source=IMG,
  why=["Transparent area = edit area.", "Mask must be PNG with transparency.", "Prompts can't address pixels.", "Mask must match the input size."]),
Q('vgen', 's', "An app requests response_format=url from a gpt-image deployment and fails. What should it do?",
  ["Read the base64 image data instead", "Switch the deployment to dall-e-3", "Request output_format=webp", "Set n to zero and send the request again"],
  "A", "gpt-image models return b64_json only; response_format isn't supported.", source=IMG,
  why=["Output is base64.", "dall-e-3 is retired.", "WEBP isn't supported.", "n must be at least 1."]),
Q('vgen', 's', "An agent runs on a GPT-5 series deployment, the only deployment in its project. You add the image generation tool. Chat answers still work, but every request for a harmless picture fails. What should you do?",
  ["Deploy an image model in the same project", "Switch the agent itself to an image model", "Set tool_choice to required for the image tool", "Set the quality of the image tool to low"],
  "A", "The tool needs two deployments in one project: a chat model that runs the agent, and an image model that makes the picture.", source=IMGTOOL, rev=2,
  why=["The tool needs a model that draws.", "The agent still needs a chat model to run the conversation.", "Forces the call, which fails for the same reason.", "Makes pictures faster, but there is no model to make them."]),

# ---------------- D3 vision (3)
Q('vision', 's', "A model describes photos of machine parts well, but it often gets the small serial numbers on them wrong. The request leaves detail at its default. Which value should you set?",
  ["high", "low", "low, with larger photos", "auto"],
  "A", "High detail looks at detailed tiles of the image, which helps with small text. Low always works on a 512 by 512 version, whatever the size of the photo.", source=VISION,
  why=["Detailed tiles help small text.", "A 512 by 512 version loses fine text.", "The model still gets a 512 by 512 version.", "This is the default, so nothing changes."]),
Q('vision', 's', "Your image URLs sit behind a private endpoint, and the model can't load them. What should you do?",
  ["Send each image as a base64 data URL", "Add a SAS token to each image URL", "Peer the storage network with the model's network", "Give the model's identity a Storage Blob Data role"],
  "A", "Image URLs must be publicly reachable; private endpoints and firewalls aren't supported, whatever the permissions. A base64 data URL carries the image in the request itself.", source=VISION,
  why=["Image travels inside the request.", "A token gives permission, but the network still blocks the call.", "URLs behind a private endpoint fail even from a peered network.", "A role gives permission, but the network still blocks the call."]),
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
  ["Azure Translator with an LLM model and a formal tone", "Azure Translator with the default model and a formal tone", "Azure Translator with a dynamic dictionary of formal words", "Azure Translator with document translation and a glossary"],
  "A", "The Translator API supports tone variants when an LLM model is selected.", source=TRANSL,
  why=["Tone control with LLM translation.", "The default model is NMT; tone needs an LLM model.", "It fixes single terms, not the tone of the text.", "A glossary fixes single terms; it doesn't set a tone."]),

# ---------------- D4 speech (3)
Q('speech', 's', "Transcripts of a pharmacy hotline miss drug names. What should you try first?",
  ["Train a custom speech model with domain text", "Use the fast transcription API instead", "Set several candidate languages for the audio", "Turn on diarization for the two speakers"],
  "A", "Custom speech with plain text of domain terms improves recognition of jargon.", source=CSPEECH,
  why=["Adds domain vocabulary.", "Results come sooner; the vocabulary is the same.", "It finds the spoken language; the words stay unknown.", "It tells who spoke, not what was said."]),
Q('speech', 's', "How do you decide whether a custom speech model improved accuracy?",
  ["Compare word error rate on human transcripts", "Compare word error rate on the training files", "Compare the average confidence of both models", "Compare the transcripts of both models"],
  "A", "WER against human-labelled transcripts is the measure for speech recognition quality.", source=CSPEECH,
  why=["Standard accuracy metric.", "The model already knows them; the test needs other audio.", "Confidence is the model's own estimate, not its accuracy.", "It shows where they differ, not which one is right."]),
Q('speech', 's', "A support line chains speech to text, a chat model and a neural voice. Callers complain about long pauses and street noise, and the agent keeps talking when they interrupt. What should replace the three parts?",
  ["Voice Live API", "Fast transcription API", "Audio completions API", "LLM Speech API"],
  "A", "Voice Live combines recognition, a generative model and synthesis in one managed speech-to-speech API.", source=VOICE,
  why=["One low-latency voice pipeline.", "Turns recorded files into text; it holds no conversation.", "Answers one audio prompt at a time, not a live call.", "Transcribes or translates recorded files."]),

# ---------------- D5 search (3)
Q('search', 's', "An index was filled with text-embedding-3-small. The app embeds each question with text-embedding-3-large, cut to the same 1,536 dimensions, and gets unrelated chunks. What does the query side need?",
  ["A vectorizer with the same embedding model", "A semantic configuration for the chunks", "An exhaustive KNN search instead of HNSW", "A higher weight for the vector query"],
  "A", "Query vectors must come from the same model that embedded the content. The same number of dimensions isn't enough: each model places meaning differently.", source=IVEC,
  why=["Vectors must be comparable.", "It reorders the results that the wrong vectors found.", "It scans every vector, but the vectors still don't compare.", "Weights matter when results are merged; the matches stay wrong."]),
Q('search', 's', "Chunks must go to their own index while each parent document stays in the primary index. What should you configure?",
  ["Index projections", "Output field mappings", "A knowledge store", "A Shaper skill"],
  "A", "Index projections write chunks to a secondary index linked to the parent document.", source=IVEC,
  why=["Parent and child indexing.", "Map skill output to fields of the indexer's one target index.", "Writes enriched content to Azure Storage, not to an index.", "Changes the structure of the data; it doesn't write an index."]),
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
