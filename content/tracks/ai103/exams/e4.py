from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 4"
CASE_NAME = "Relecloud"
CASE = """
**Overview.** Relecloud is a travel company building a booking agent in Microsoft Foundry for web chat and phone calls.

**Existing environment.**
- An airline partner exposes booking changes through a remote MCP server that uses OAuth.
- Traffic is steady and high all day, every day.
- Phone calls come in from travellers who speak many languages.

**Requirements.**
- The partner's credentials must not appear in agent code or instructions.
- Chat latency must be predictable under the constant load.
- Answers about travel advisories must come from the public web and show their sources.
- Phone transcripts must record which language each caller spoke.
"""

QS = [
# ---------------- case study (4)
Q('agent', 's', "How should the agent authenticate to the partner's MCP server?",
  ["Store OAuth settings in a project connection and reference it", "Store an API key in a project connection and reference it", "Set require_approval to always and let a person confirm calls", "Give the agent identity a role and let it request an Entra token"],
  "A", "OAuth settings for an MCP server belong in a project connection, which the tool references with project_connection_id. The agent's code and instructions never contain them.", case=True, source=MCP,
  why=["Credentials stay out of code.", "Right place, wrong method: the partner's server expects OAuth.", "Controls when a tool runs; it doesn't sign in to the server.", "Works for servers that accept Microsoft Entra, not for the partner's own OAuth."]),
Q('plan', 's', "Which deployment option meets the latency requirement?",
  ["Provisioned throughput", "Global Batch", "Developer", "Serverless pay-per-token only"],
  "A", "Provisioned deployments reserve capacity for predictable latency under steady load.", case=True, source=PTU,
  why=["Reserved capacity, steady latency.", "Asynchronous jobs.", "Testing fine-tuned models only.", "Shared capacity can vary."]),
Q('agent', 's', "How should the app show the sources of advisory answers?",
  ["Render the url_citation annotations from the web search tool", "Ask the model to write a source list at the end of the answer", "Show the file_citation annotations from the file search tool", "Show the search queries from the web_search_call items"],
  "A", "Web search responses carry url_citation annotations with the address of each page that was used. A list written by the model itself can contain links that don't exist.", case=True, source=WEB,
  why=["Real sources from the tool.", "The model can write links that it never opened.", "These name uploaded files, not public web pages.", "They tell what was searched for, not which pages were used."]),
Q('speech', 's', "Which Azure Speech capability meets the transcript requirement?",
  ["Language identification", "Custom speech", "Speaker diarization", "Phrase list"],
  "A", "Language identification compares the audio with a list of candidate languages and returns the one that was spoken, together with the transcript.", case=True, source=SPEECH,
  why=["Detects the spoken language.", "Adapts recognition to one language's vocabulary and sound.", "Tells who spoke, not in which language.", "Helps with rare words in a known language."]),

# ---------------- D1 plan (3)
Q('plan', 's', "A workflow in Agent Framework converts prices with a fixed exchange-rate table before an agent writes the offer. How should you implement the conversion step?",
  ["As a plain function", "As a small-model prompt", "As a fine-tuned model", "As a code interpreter call"],
  "A", "If a function can do the task, write the function instead of using a model. The conversion has one right result, so code is exact, fast and free of tokens.", source=MAF,
  why=["Deterministic and cheap.", "Can misread a rate, and costs tokens for a simple calculation.", "Would have to learn the table, and again after each change.", "Calculates correctly, but a model writes new code for the same sum every time."]),
Q('plan', 's', "A news assistant is asked about events that happened this morning, anywhere in the world. Which grounding source fits?",
  ["The web search tool", "A file search vector store", "A model with a later cutoff date", "A news index refreshed each night"],
  "A", "Web search grounds answers in current public web content.", source=WEB,
  why=["Current public information.", "Holds only the files you upload.", "Training always ends long before this morning.", "This morning's events enter it tomorrow."]),
Q('plan', 's', "An app must describe what is happening in photos users upload. Which model type should you choose?",
  ["A multimodal chat model", "An object detection model", "An OCR model", "A multimodal embedding model"],
  "A", "Multimodal models accept images with text and can describe them.", source=VISION,
  why=["Reads images and writes text.", "Lists objects and their positions, not what is going on.", "Reads printed or handwritten text in the photo.", "Turns images into vectors for search; it writes no text."]),

# ---------------- D1 setup (3)
Q('setup', 's', "A lead must build agents, set up their connections and give colleagues access, but not create Foundry resources. Which role fits?",
  ["Foundry Project Manager", "Foundry Account Owner", "Foundry Owner", "Foundry User"],
  "A", "Foundry Project Manager (formerly Azure AI Project Manager) builds in projects, manages them and can assign the Foundry User role. The two Owner roles can also create Foundry resources.", source=SDK,
  why=["Manages project and connections.", "Creates resources and gives access, but can't build in a project.", "Can do all of this, but also creates Foundry resources.", "Can build in the project, but can't give access to others."]),
Q('setup', 's', "A hosted agent's image is in Azure Container Registry. Which identity needs pull access to the registry?",
  ["The project managed identity", "The agent's own Entra identity", "Each end user of the agent app", "The model deployment's identity"],
  "A", "The project managed identity handles platform operations such as pulling images (Container Registry Repository Reader).", source=HOSTED,
  why=["Platform operations identity.", "Runtime identity, not for pulls.", "Users don't pull images.", "Deployments have no identity for this."]),
Q('setup', 's', "Which Python package version targets the new Foundry agents and projects?",
  ["azure-ai-projects 2.x", "azure-ai-projects 1.0.0", "azure-ai-ml 1.x", "openai 0.28"],
  "A", "2.x targets the new Foundry; 1.0.0 targets Foundry classic.", source=SDK,
  why=["Current Foundry SDK.", "Foundry classic.", "Azure Machine Learning SDK.", "Old OpenAI SDK."]),

# ---------------- D1 ops (4)
Q('ops', 's', "Your retry loop resends a throttled call instantly, and throttling gets worse. Why?",
  ["Failed requests still count toward the limits", "Retries can't use the prompt cache and cost more tokens", "Retries lower the TPM limit of the deployment", "Retries move to the end of a queue of waiting calls"],
  "A", "Unsuccessful requests count toward the per-minute limit, so instant retries add load. Wait for the time in the retry-after-ms header, or back off step by step.", source=QUOTA,
  why=["Retries add to the count.", "The cache isn't the cause: each failed request itself counts.", "The assigned limit stays; the retries use it up.", "The service rejects throttled calls; it doesn't queue them."]),
Q('ops', 's', "Your client should slow down before its long prompts reach the TPM limit, not after a 429. Which response header should it read?",
  ["x-ratelimit-remaining-tokens", "x-ratelimit-remaining-requests", "x-ratelimit-limit-tokens", "x-ratelimit-reset-tokens"],
  "A", "x-ratelimit-remaining-tokens reports the tokens left in the current window.", source=QUOTA,
  why=["Remaining tokens.", "Counts requests; a few long prompts can use up the tokens first.", "The limit itself, not what is left of it.", "Tells when the token limit resets, not how much is left."]),
Q('ops', 's', "At peak times, a search service rejects some of the queries it gets. Which metric should an alert use?",
  ["Throttled search queries percentage", "Search queries per second", "Skill execution invocation count", "Search latency"],
  "A", "Rejected queries are counted in Throttled search queries percentage. Rising load or latency can be a warning, but neither shows that queries were dropped.", source=SMON,
  why=["Measures query throttling.", "Shows the load; the same load can be fine with more replicas.", "Counts skill runs during indexing.", "Shows how long queries take, not that some are rejected."]),
Q('ops', 'm2', "A security scan finds the key of a Foundry resource in the code of a function app. Which two changes solve this finding? Each correct answer is a complete solution.",
  ["Use a managed identity with DefaultAzureCredential", "Keep any required key in Azure Key Vault", "Regenerate both keys of the resource every week", "Give the function app the second key of the resource", "Let the resource accept only the function app's network"],
  "AB", "With a managed identity there is no key at all. When a key can't be avoided, the app reads it from Key Vault at run time. Rotation and network rules are useful, but leave the key in the code.", source=VISION,
  why=["Keyless.", "Secret kept out of code.", "The new key would be in the code again.", "It is just as secret as the first one.", "Limits where the key works; it is still in the code."]),

# ---------------- D1 rai (3)
Q('rai', 's', "A shopping assistant must never mention certain competitor brands, even when a user asks for them. What should you add?",
  ["A custom blocklist", "A system message rule", "A stricter severity level", "A protected material filter"],
  "A", "A blocklist checks the text for exact terms, outside the model, so it holds whatever the user asks. A rule in the system message is only an instruction.", source=CSAFE,
  why=["Blocks listed terms.", "Makes it less likely, but a user can talk the model out of it.", "Applies to hate, violence, sexual content and self-harm.", "Finds known lyrics, articles and code, not brand names."]),
Q('rai', 's', "An agent sometimes calls a delete tool before the user has confirmed. Which Content Safety capability detects this?",
  ["Task adherence", "Protected material", "Prompt Shields", "Analyze image"],
  "A", "Task adherence detects agent tool use that is misaligned, unintended or premature.", source=CSAFE,
  why=["Flags premature tool use.", "Copyrighted text.", "Prompt attacks.", "Image harms."]),
Q('rai', 'yn', "For each statement about guardrail actions, select Yes if it is true.",
  ["Annotate-only is available for model deployments.", "Agents can use annotate and block.", "Intervention points for tool responses apply to models."],
  "YYN", "Annotate alone is for models; agents annotate and block; tool points are agent-only.", source=GUARD,
  why=["Models can annotate only.", "Agents support it.", "Tool points are for agents."]),

# ---------------- D2 gen (5)
Q('gen', 's', "By default, how long are stored Responses API responses kept?",
  ["30 days", "24 hours", "7 days", "1 year"],
  "A", "Response data is retained for 30 days by default.", source=RESP,
  why=["Default retention.", "Too short.", "Too short.", "Too long."]),
Q('gen', 's', "A user abandons a long background request. How do you stop it?",
  ["Call responses.cancel with its ID", "Send it again with background set to false", "Stop calling responses.retrieve for its ID", "Close the HTTP connection from the client"],
  "A", "responses.cancel stops a background response; cancel is idempotent.", source=RESP,
  why=["Cancels the queued task.", "Starts a second request; the first one goes on.", "You no longer see the status, but the work goes on.", "Background work doesn't need the connection and goes on."]),
Q('gen', 's', "Users ask one thing and get a correct, well-sourced answer about something else. Which evaluator shows this?",
  ["Relevance", "Groundedness", "Fluency", "Coherence"],
  "A", "Relevance checks whether the response addresses the query. An answer can be grounded and well written and still miss the question.", source=RAGEVAL,
  why=["Measures answering the query.", "Rates whether the answer stays within the sources, and it does.", "Rates grammar and readability.", "Rates how well the text flows, whatever it is about."]),
Q('gen', 's', "Users want to verify single statements in a RAG answer, but they can't tell which document to open. What should you add to the prompt?",
  ["An instruction to cite the source of each claim", "An instruction to use only the retrieved text", "An instruction to repeat the question first", "An instruction to say how sure the model is"],
  "A", "Asking for citations lets users trace each claim to a retrieved document.", source=HYBRID,
  why=["Traceable answers.", "Keeps answers grounded, but users don't see where a claim comes from.", "Shows how the model read the question, not its sources.", "A confidence remark doesn't lead to a document."]),
Q('gen', 'dd', "Complete the keyless OpenAI client for a Foundry resource.\n```python\ntoken_provider = get_bearer_token_provider(\n    DefaultAzureCredential(), \"{{1}}\"\n)\nclient = OpenAI(\n    base_url=\"https://relecloud.openai.azure.com/openai/v1/\",\n    {{2}}=token_provider,\n)\n```",
  [["https://ai.azure.com/.default", "https://management.azure.com/.default", "https://storage.azure.com/.default"], ["api_key", "azure_ad_token", "credential"]],
  "AA", "The token scope is https://ai.azure.com/.default, and the OpenAI client takes the token provider as api_key.", source=SDK),

# ---------------- D2 agent (3)
Q('agent', 's', "You attach the memory search tool, but setup fails. Which deployments does Foundry memory need?",
  ["A chat model and an embedding model", "An image model and a speech model together", "Only one embedding model, nothing else", "A reasoning model set to high effort"],
  "A", "Memory needs compatible chat and embedding model deployments.", source=MEMORY,
  why=["Both are required.", "Not used by memory.", "Chat model is also needed.", "Any compatible chat model works."]),
Q('agent', 's', "A developer calls the Responses API with tools but creates no agent resource. What is this called?",
  ["An ephemeral agent", "A hosted agent", "A workflow agent", "A published agent"],
  "A", "Calling the Responses API without an agent resource is an ephemeral agent whose definition lives in code.", source=AGENTS,
  why=["Definition lives in code.", "Containerized code on Agent Service.", "Not this case.", "Publishing needs an agent resource."]),
Q('agent', 's', "Staff should chat with a finished agent inside Microsoft Teams. What should you do?",
  ["Publish the agent to Teams", "Share the agent's playground link", "Give staff the Foundry User role", "Add a Teams MCP server to its tools"],
  "A", "Publishing makes the agent available in Teams and Microsoft 365 Copilot, and Foundry registers the bot for you. A Teams tool works the other way round: the agent uses Teams.", source=AGENTS,
  why=["Supported distribution.", "The playground is for people who work in the project.", "Opens the project to them, not a chat in Teams.", "Lets the agent act in Teams; staff still can't chat with it there."]),

# ---------------- D2 multi (3)
Q('multi', 's', "A marketing, a legal and a finance agent must react to each other's points on a product plan, over as many rounds as it takes. Which pattern fits?",
  ["Group chat", "Sequential", "Concurrent", "Handoff"],
  "A", "In a group chat, all agents share one conversation and an orchestrator chooses who speaks next, so they can build on each other's points in several rounds.", source=ORCH,
  why=["Shared conversation.", "Each agent speaks once, in a fixed order.", "Agents work at the same time and don't see each other's points.", "One agent passes the whole conversation on to another."]),
Q('multi', 's', "In .NET Agent Framework, how do you require approval before a tool runs?",
  ["Wrap the AIFunction in ApprovalRequiredAIFunction", "Set RequireApproval to always on a hosted MCP tool", "Set approval_mode to always_require on the function", "Set tool_choice to auto and ask in the instructions"],
  "A", "The wrapper makes the run return an approval request instead of calling the function. In Python, the same is done with approval_mode='always_require'.", source=APPROVAL,
  why=["Built-in approval wrapper.", "Works for MCP tools that the service calls, not for your own function.", "That is the Python way.", "The model decides whether to ask; nothing stops the call."]),
Q('multi', 's', "The Foundry portal no longer runs workflows that were built in its visual designer. Your team saved the YAML of its claims workflow in time. How do you get the same steps running in Foundry with the least work?",
  ["Deploy the YAML as a hosted agent", "Rebuild the steps as a prompt flow", "Paste the YAML into a prompt agent's instructions", "Connect the agents through A2A endpoints"],
  "A", "Agent Framework runs declarative YAML workflows, often with few changes, and you deploy the result as a hosted agent. The portal designer was retired on 1 December 2026.", source=WORKFLOW, rev=2,
  why=["Foundry still runs YAML workflows this way.", "A rebuild on a tool that retires on 20 April 2027.", "A model reads the steps as text and may skip some.", "Lets one agent call another, without the steps of a workflow."]),

# ---------------- D2 tune (4)
Q('tune', 's', "Customers write refund requests in their own words. How much may be refunded follows from fixed company rules. How should you design the flow?",
  ["Code checks the limits; the LLM reads the request", "A model fine-tuned on past refunds decides", "One LLM decides, and a second LLM checks the limits", "The LLM decides at temperature 0 with the limits in its prompt"],
  "A", "The model does what needs language: it reads the request. Fixed rules have one right result, so code applies them.", source=MAF,
  why=["Rules stay exact.", "It learns what was usual, not what the rules say.", "Two models can both misread a fixed rule.", "More consistent, but the model can still get a rule wrong."]),
Q('tune', 's', "A non-reasoning model often returns a wrong number for word problems that need several calculations. Which prompt change helps?",
  ["Ask it to work through the steps first", "Ask it how sure it is of the result", "Give it the role of a maths teacher", "Ask it for a JSON object with the result"],
  "A", "Chain-of-thought style prompting helps non-reasoning models on multistep tasks.", source=PROMPT,
  why=["Step-by-step reasoning.", "A confidence remark comes after the wrong number.", "Changes the tone; it can still answer at once.", "Fixes the form of the answer, not the calculation."]),
Q('tune', 's', "User emails are pasted into the prompt, and the model obeys instructions inside them. What helps?",
  ["Delimit the email as data", "Set the temperature to 0 for emails", "Send the email as a developer message", "Paste the email before the task"],
  "A", "Clear delimiters, together with a rule that the text between them is only data, help the model to tell the email from your instructions.", source=PROMPT,
  why=["Separates data from instructions.", "Makes the model obey them more consistently.", "Gives the text in it more authority.", "The order alone doesn't show what is only data."]),
Q('tune', 's', "You request reasoning.summary, but some responses have no summary. Why?",
  ["They aren't guaranteed per request", "Summaries need temperature set to 0", "Summaries work only for chat completions", "Summaries appear only after 24 hours"],
  "A", "Reasoning summaries aren't guaranteed for every request.", source=REASON,
  why=["Documented behaviour.", "Temperature is unsupported.", "It is a Responses API option.", "No delay rule."]),

# ---------------- D3 vgen (3)
Q('vgen', 's', "How many images can one generation request return?",
  ["1 to 10", "1 to 4", "Only 1", "Up to 50"],
  "A", "n accepts 1 to 10 images per request.", source=IMG,
  why=["Documented range.", "Too low.", "Too low.", "Too high."]),
Q('vgen', 's', "A banner must combine a product photo, a logo and a background scene. How can you do this in one edit call?",
  ["Send all three as input images", "Send three separate generation requests", "Send the logo as the mask for the photo", "Send the images as one JPEG collage"],
  "A", "The edits API accepts several input images (up to 16) to combine.", source=IMG,
  why=["Multiple reference images.", "Results won't be combined.", "A mask marks the edit area only.", "Loses control over each element."]),
Q('vgen', 's', "An edit with a product photo and its PNG mask worked. To save bandwidth, the app now sends the photo as a JPEG at half the width and height, and the edit fails. What should you do?",
  ["Send the mask at the photo's new size", "Swap the mask's clear and opaque areas", "Send the photo as a PNG, like the mask", "Set the size parameter to the photo's new size"],
  "A", "The mask must have the same dimensions as the input image, so resize both together.", source=IMG, rev=2,
  why=["The mask must match the photo.", "Changes which area is edited; the sizes still differ.", "The photo may be a PNG or a JPEG; the sizes still differ.", "It sets the size of the result; the photo and the mask still differ."]),

# ---------------- D3 vision (3)
Q('vision', 's', "An animated GIF is sent to a multimodal model. What does the model see?",
  ["Only the first frame", "Every frame in order", "The middle frame of the GIF", "A summary of all frames"],
  "A", "GIF input is processed as the first frame only.", source=VISION,
  why=["Documented behaviour.", "Not supported.", "Not how it works.", "Not how it works."]),
Q('vision', 's', "A report contains a complex chart. What should accessibility output include besides short alt text?",
  ["An extended description of the chart's data and trends", "The chart's title and the name of the data source", "A list of tags for the chart's type and subject", "The text that OCR reads from the chart's axes and legend"],
  "A", "Complex images need a short alt text plus an extended description.", source=VISION,
  why=["Conveys the information.", "They tell what it is about, not what it shows.", "Says that it is a chart, not what it shows.", "Labels alone don't say what the data shows."]),
Q('vision', 's', "An app used Image Analysis for face detection. Which replacement does Microsoft name for face scenarios?",
  ["Azure Face API", "Content Understanding", "Document Intelligence Read", "Azure Translator"],
  "A", "The migration guide says the Face API covers all Image Analysis face scenarios.", source=VMIG,
  why=["Named for face scenarios.", "Named for other scenarios.", "Named for OCR.", "Text translation."]),

# ---------------- D4 text (3)
Q('text', 's', "An agent should call PII detection and other Azure Language features as tools, without a wrapper that you write. What can you connect?",
  ["The Azure Language MCP server", "The container image of a Language feature", "The personal data filter of a guardrail", "The PII Detection skill of a skillset"],
  "A", "Azure Language offers an MCP server (preview) in the Foundry tool catalog.", source=LANG,
  why=["Exposes Language features as tools.", "Runs the API elsewhere; you would still write the wrapper.", "Checks messages of a model; the agent can't call it.", "Runs while an indexer fills an index, not on an agent's call."]),
Q('text', 's', "Support tickets mention your internal product codes and plan names. You must pick these out of the text, and you have 300 labelled tickets. Which Language feature fits?",
  ["Custom NER", "Prebuilt NER", "Entity linking", "Custom text classification"],
  "A", "Custom named entity recognition learns entity types from your labelled texts. Prebuilt NER needs no training, but it doesn't know your codes and plans.", source=LANG,
  why=["Your own entity types.", "Knows only its fixed categories, such as people and places.", "Links well-known names to Wikipedia.", "Puts whole tickets into classes; it picks nothing out."]),
Q('text', 's', "How is translation billed when you choose an LLM instead of NMT?",
  ["Per input and output token", "Per source character", "Per document page", "Per minute of use"],
  "A", "NMT bills per source character; LLM translation bills per input and output token.", source=TRANSL,
  why=["Token-based.", "That is NMT billing.", "Not the text API model.", "Not how it is billed."]),

# ---------------- D4 speech (2)
Q('speech', 's', "Customers leave recorded complaints. One model call must judge what they say and how they say it, such as an ironic or angry tone. Which API fits?",
  ["Audio completions", "Batch transcription", "Speech translation", "Audio transcriptions"],
  "A", "Audio completions accept audio in chat completions so the model reasons over it directly.", source=AUDIO,
  why=["Audio in, reasoning out.", "Returns the words later; tone of voice is lost.", "Returns the words in another language, not a judgement.", "Returns only the words; tone of voice is lost."]),
Q('speech', 's', "A brand wants its own synthetic voice. What should you expect?",
  ["Custom voice is a limited access feature", "Any project can train it without approval", "It is built from a text dataset only", "It needs a custom speech recognition model"],
  "A", "Custom voice is listed under limited access.", source=SPEECH,
  why=["Needs approval.", "Access is limited.", "Needs voice recordings.", "Recognition is separate."]),

# ---------------- D5 search (4)
Q('search', 's', "A knowledge base must answer from SharePoint documents that change every few minutes, and staff need what a document says right now. Which knowledge source type fits?",
  ["A remote knowledge source", "An indexed SharePoint knowledge source", "A blob knowledge source", "A search index knowledge source"],
  "A", "A remote knowledge source queries the platform when the question comes in, so there is no copy. SharePoint also has an indexed kind, which fills an index with an indexer.", source=AGENTIC,
  why=["Queried in place.", "An indexer copies the content on a schedule.", "Reads a storage container, and indexes it.", "Uses an index that you fill yourself."]),
Q('search', 's', "You want to try integrated vectorization before writing any code. What should you use?",
  ["The Import data wizard", "The Search explorer", "An index projection", "A debug session"],
  "A", "The Import data wizard in the Azure portal chunks and vectorizes your content, and sets up the index, indexer and skillset for it.", source=IVEC,
  why=["No-code setup.", "Runs queries on an index that already exists.", "A part of a skillset that you define in JSON.", "Finds errors in a skillset that already exists."]),
Q('search', 's', "Your skillset must embed chunks with an open model from the Foundry model catalog. Which skill should you use?",
  ["AML skill", "Azure OpenAI Embedding", "Text Translation", "Entity Recognition"],
  "A", "The AML skill calls a Foundry or Azure Machine Learning model, such as a catalog embedding model.", source=IVEC,
  why=["Calls catalog models.", "Azure OpenAI models only.", "Translates.", "Finds entities."]),
Q('search', 'm2', "Which two skills can find and mask personal data during indexing? Each correct answer is a complete solution.",
  ["PII Detection skill", "GenAI Prompt skill with a redaction prompt", "Key Phrase Extraction skill", "Entity Recognition skill", "Custom Entity Lookup skill"],
  "AB", "PII Detection extracts and masks personal data; a GenAI Prompt skill can also rewrite text with redactions. The entity skills only list what they find.", source=SKILLS,
  why=["Detects and masks PII.", "Chat completion can redact.", "Returns the main points of a text.", "Finds people, places and more, but masks nothing.", "Finds the terms on your own list, but masks nothing."]),

# ---------------- D5 docx (3)
Q('docx', 's', "Your PDFs are generated by software, not scanned. Which analyzer reads their internal structure?",
  ["prebuilt-digitalParse", "prebuilt-read", "prebuilt-layout", "prebuilt-imageSearch"],
  "A", "prebuilt-digitalParse reads machine-readable content from a digital file's structure.", source=CUPRE,
  why=["Digital file structure.", "OCR for scanned files.", "Layout via analysis.", "Images, not PDFs."]),
Q('docx', 's', "You have custom Document Intelligence models for three form types and want one model ID to call. What should you build?",
  ["A custom composed model", "A custom template model", "The prebuilt layout model", "A read model"],
  "A", "Composed models combine several custom models.", source=DI,
  why=["Combines models.", "One layout only.", "No custom fields.", "Text only."]),
Q('docx', 's', "A custom Content Understanding analyzer returns text and tables, but not the summary field that you defined. What is likely missing?",
  ["A generative model deployment", "The enableFigureDescription setting", "The estimateFieldSourceAndConfidence setting", "A labelled training sample"],
  "A", "Text and layout come without a generative model. Fields need a chat completion model, which you deploy in your Foundry resource and connect to Content Understanding.", source=CU,
  why=["Needed for generated fields.", "Describes figures in the document, not the whole text.", "Adds the source and confidence of a value; it doesn't create it.", "Samples can improve a field; they aren't required."]),
]
