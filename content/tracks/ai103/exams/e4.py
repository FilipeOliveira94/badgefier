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
  ["Store OAuth settings in a project connection and reference it", "Paste the partner's access token into the instructions", "Add the token to server_url as a query string", "Give the partner the Foundry User role on the project"],
  "A", "MCP credentials belong in a project connection, referenced with project_connection_id.", case=True, source=MCP,
  why=["Credentials stay out of code.", "Exposes the secret to the model.", "Leaks the token in URLs and logs.", "Doesn't authenticate the agent to the partner."]),
Q('plan', 's', "Which deployment option meets the latency requirement?",
  ["Provisioned throughput", "Global Batch", "Developer", "Serverless pay-per-token only"],
  "A", "Provisioned deployments reserve capacity for predictable latency under steady load.", case=True, source=PTU,
  why=["Reserved capacity, steady latency.", "Asynchronous jobs.", "Testing fine-tuned models only.", "Shared capacity can vary."]),
Q('agent', 's', "How should the app show the sources of advisory answers?",
  ["Render the url_citation annotations from the web search tool", "Ask the model to invent a source list at the end of the answer", "Show the Bing home page link beside every answer", "Log the search query and show it to the user"],
  "A", "Web search responses carry url_citation annotations with the source URLs.", case=True, source=WEB,
  why=["Real sources from the tool.", "Invented sources mislead.", "Not a source.", "A query isn't a source."]),
Q('speech', 's', "Which Azure Speech capability meets the transcript requirement?",
  ["Language identification", "Pronunciation assessment", "Custom neural voice", "Text to speech avatar"],
  "A", "Language identification works with speech to text to tag the spoken language.", case=True, source=SPEECH,
  why=["Detects the spoken language.", "For language learners.", "Voice output.", "Video avatar output."]),

# ---------------- D1 plan (3)
Q('plan', 's', "A step converts prices with a fixed exchange-rate table. How should you implement it?",
  ["As a plain function", "As a reasoning agent", "As a group chat", "As a Sora prompt"],
  "A", "If a function can do the task, write the function instead of using an agent.", source=MAF,
  why=["Deterministic and cheap.", "Unneeded cost and risk.", "Unneeded orchestration.", "Video model."]),
Q('plan', 's', "Users ask about events that happened this morning. Which grounding source fits?",
  ["The web search tool", "A file search vector store", "A fine-tuned chat model", "Chat summary memory store"],
  "A", "Web search grounds answers in current public web content.", source=WEB,
  why=["Current public information.", "Only files you uploaded.", "Training data is older.", "Holds past chat topics."]),
Q('plan', 's', "An app must describe what is happening in photos users upload. Which model type should you choose?",
  ["A multimodal chat model", "A text embedding model", "A speech to text model", "An image generation model"],
  "A", "Multimodal models accept images with text and can describe them.", source=VISION,
  why=["Reads images and writes text.", "Produces vectors only.", "Audio input.", "Creates images, doesn't describe them."]),

# ---------------- D1 setup (3)
Q('setup', 's', "A lead must manage an existing project and its connections, but not create resources. Which role fits?",
  ["Foundry Project Manager", "Foundry Account Owner role", "Foundry Agent Consumer role", "Reader on the whole subscription"],
  "A", "Foundry Project Manager (formerly Azure AI Project Manager) manages a project and its connections.", source=SDK,
  why=["Manages project and connections.", "Creates resources; more than needed.", "Only calls agents.", "Read only."]),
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
  ["Failed requests still count toward the limits", "Retries are billed at twice the normal rate", "The service bans clients that retry quickly", "Retries go to a different deployment by default"],
  "A", "Unsuccessful requests count toward the per-minute limit, so instant retries add load.", source=QUOTA,
  why=["Retries add to the count.", "Not true.", "No such ban.", "No automatic rerouting."]),
Q('ops', 's', "Which response header shows how many tokens are left before throttling?",
  ["x-ratelimit-remaining-tokens", "x-ratelimit-limit-requests", "retry-after-ms", "x-ms-region"],
  "A", "x-ratelimit-remaining-tokens reports the tokens left in the current window.", source=QUOTA,
  why=["Remaining tokens.", "The request limit, not what is left.", "Only on 429 responses.", "Not a rate limit header."]),
Q('ops', 's', "You want an alert when search queries start being throttled. Which metric should the alert use?",
  ["Throttled search queries percentage", "Document processed count", "Skill execution invocation count", "Storage Usage"],
  "A", "Throttled search queries percentage is a recommended metric alert.", source=SMON,
  why=["Measures query throttling.", "Indexing volume.", "Skill calls.", "Index size."]),
Q('ops', 'm2', "A function app calls a Foundry deployment. Which two approaches avoid secrets in code? Each correct answer is a complete solution.",
  ["Use a managed identity with DefaultAzureCredential", "Keep any required key in Azure Key Vault", "Hard-code the key in a config file in Git", "Pass the key in the user prompt", "Email the key to each developer"],
  "AB", "Managed identities remove keys; when a key is unavoidable, Key Vault keeps it out of code.", source=VISION,
  why=["Keyless.", "Secret kept out of code.", "Secret in source control.", "Secret exposed to the model.", "Secret spread widely."]),

# ---------------- D1 rai (3)
Q('rai', 's', "A shopping assistant must never mention a list of competitor brand names. What should you add?",
  ["A custom blocklist", "A higher severity level", "A groundedness check", "An indirect attack shield"],
  "A", "Blocklists block specific terms on top of the built-in classifiers.", source=CSAFE,
  why=["Blocks listed terms.", "Harm severity, not brand names.", "Checks sources.", "Targets injected instructions."]),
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
  ["Call responses.cancel with its ID", "Delete the model deployment it runs on", "Set store to false and send it again", "Close the HTTP connection from the client"],
  "A", "responses.cancel stops a background response; cancel is idempotent.", source=RESP,
  why=["Cancels the queued task.", "Breaks every other caller.", "Starts another request.", "Background work continues."]),
Q('gen', 's', "Answers are accurate but often don't address what the user asked. Which evaluator shows this?",
  ["Relevance", "Groundedness", "Retrieval", "Fluency"],
  "A", "Relevance checks whether the response answers the query.", source=RAGEVAL,
  why=["Measures answering the query.", "Measures staying in context.", "Measures chunk relevance.", "Measures language quality."]),
Q('gen', 's', "Users need to check RAG answers against the source documents. What should you add to the prompt?",
  ["An instruction to cite the source of each claim", "An instruction to answer in a friendly tone", "A request to skip the retrieved text", "A higher top_p value"],
  "A", "Asking for citations lets users trace each claim to a retrieved document.", source=HYBRID,
  why=["Traceable answers.", "Tone doesn't add sources.", "Breaks grounding.", "Sampling, not sourcing."]),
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
  ["Publish the agent to Teams", "Export the agent's YAML", "Add Teams as an MCP server", "Copy the instructions to Teams"],
  "A", "Publishing gives a stable endpoint and can distribute the agent to Teams and Microsoft 365 Copilot.", source=AGENTS,
  why=["Supported distribution.", "Not a distribution path.", "Teams isn't a tool here.", "Doesn't run the agent."]),

# ---------------- D2 multi (3)
Q('multi', 's', "Several expert agents must discuss a plan in one shared conversation, with a manager choosing who speaks next. Which pattern fits?",
  ["Group chat", "Sequential order", "Concurrent run", "Handoff"],
  "A", "Group chat lets agents collaborate in a shared conversation.", source=ORCH,
  why=["Shared conversation.", "Fixed order, no discussion.", "Parallel, no discussion.", "One agent at a time."]),
Q('multi', 's', "In .NET Agent Framework, how do you require approval before a tool runs?",
  ["Wrap the AIFunction in ApprovalRequiredAIFunction", "Set the agent's temperature to zero for the tool", "Mark the tool as private in the project's settings page", "Add a Foundry guardrail with the annotate action"],
  "A", "ApprovalRequiredAIFunction makes the run return a ToolApprovalRequestContent first.", source=APPROVAL,
  why=["Built-in approval wrapper.", "Unrelated.", "No such setting.", "Annotate doesn't pause tools."]),
Q('multi', 's', "You must keep a portal-built Foundry workflow running after the designer retires. What should you do?",
  ["Export its YAML and deploy it as a hosted agent", "Keep running it in the designer after retirement", "Rebuild it as a prompt flow with the same node graph", "Convert it into a single prompt agent's instructions"],
  "A", "YAML workflow definitions still run when deployed as a hosted agent.", source=WORKFLOW,
  why=["Supported after retirement.", "Designer runs aren't supported.", "Prompt flow is retiring.", "Loses the workflow logic."]),

# ---------------- D2 tune (4)
Q('tune', 's', "A refund flow uses an LLM to read the request, but refund limits are fixed company rules. How should you design it?",
  ["Code checks the limits; the LLM reads the request", "The LLM decides the limits from the policy text", "A second LLM votes on each refund amount before payout", "The limits go in the user message each time"],
  "A", "Hybrid designs let deterministic rules handle fixed logic and use the model for judgement.", source=MAF,
  why=["Rules stay exact.", "Model may err on fixed rules.", "Still probabilistic.", "Still left to the model."]),
Q('tune', 's', "A non-reasoning model fails multistep arithmetic word problems. Which prompt change helps?",
  ["Ask it to work through the steps first", "Ask it to answer in one word", "Raise temperature to 2", "Remove the examples"],
  "A", "Chain-of-thought style prompting helps non-reasoning models on multistep tasks.", source=PROMPT,
  why=["Step-by-step reasoning.", "Removes reasoning.", "Adds randomness.", "Examples help, not hurt."]),
Q('tune', 's', "User emails are pasted into the prompt, and the model obeys instructions inside them. What helps?",
  ["Delimit the email as data", "Raise the model's temperature for emails", "Put the email in the system message", "Remove the system message completely"],
  "A", "Delimiting untrusted content separates data from instructions.", source=PROMPT,
  why=["Separates data from instructions.", "Unrelated.", "Gives the email more authority.", "Removes the rules."]),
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
Q('vgen', 's', "An image-to-video request fails because the reference image is 1024 by 1024 and the video is 720 by 1280. What should you do?",
  ["Resize the image to 720 by 1280", "Raise the video length to 20 seconds", "Change the generation quality to low", "Send the image as a mask instead"],
  "A", "The input_reference image must match the requested output size.", source=VIDEO,
  why=["Sizes must match.", "Length isn't the issue.", "Not a video setting.", "Masks aren't used here."]),

# ---------------- D3 vision (3)
Q('vision', 's', "An animated GIF is sent to a multimodal model. What does the model see?",
  ["Only the first frame", "Every frame in order", "The middle frame of the GIF", "A summary of all frames"],
  "A", "GIF input is processed as the first frame only.", source=VISION,
  why=["Documented behaviour.", "Not supported.", "Not how it works.", "Not how it works."]),
Q('vision', 's', "A report contains a complex chart. What should accessibility output include besides short alt text?",
  ["An extended description of the chart's data and trends", "The chart's colour palette as hex codes", "A copy of the chart in a larger size", "A link to the image file name"],
  "A", "Complex images need a short alt text plus an extended description.", source=VISION,
  why=["Conveys the information.", "Not useful to screen readers.", "Doesn't help non-visual users.", "No description."]),
Q('vision', 's', "An app used Image Analysis for face detection. Which replacement does Microsoft name for face scenarios?",
  ["Azure Face API", "Content Understanding", "Document Intelligence Read", "Azure Translator"],
  "A", "The migration guide says the Face API covers all Image Analysis face scenarios.", source=VMIG,
  why=["Named for face scenarios.", "Named for other scenarios.", "Named for OCR.", "Text translation."]),

# ---------------- D4 text (3)
Q('text', 's', "An agent should call Azure Language features such as PII detection as tools. What can you connect?",
  ["The Azure Language MCP server", "The Translator document translation API", "A Content Safety custom blocklist", "A speech custom recognition endpoint"],
  "A", "Azure Language offers an MCP server (preview) in the Foundry tool catalog.", source=LANG,
  why=["Exposes Language features as tools.", "Translation only.", "Blocks terms.", "Speech recognition."]),
Q('text', 's', "You must find your own entity types, such as internal product codes and plan names, in support tickets. Which Language feature fits?",
  ["Custom NER", "Prebuilt NER", "Key phrase extraction", "Language detection"],
  "A", "Custom named entity recognition learns your own entity categories.", source=LANG,
  why=["Your own entity types.", "Fixed categories only.", "Not typed entities.", "Detects language."]),
Q('text', 's', "How is translation billed when you choose an LLM instead of NMT?",
  ["Per input and output token", "Per source character", "Per document page", "Per minute of use"],
  "A", "NMT bills per source character; LLM translation bills per input and output token.", source=TRANSL,
  why=["Token-based.", "That is NMT billing.", "Not the text API model.", "Not how it is billed."]),

# ---------------- D4 speech (2)
Q('speech', 's', "An agent must reason over a customer's spoken complaint without a separate transcription step. Which API fits?",
  ["Audio completions", "Batch transcription", "Text to speech", "Document translation"],
  "A", "Audio completions accept audio in chat completions so the model reasons over it directly.", source=AUDIO,
  why=["Audio in, reasoning out.", "Transcription step only.", "Output speech only.", "Text documents."]),
Q('speech', 's', "A brand wants its own synthetic voice. What should you expect?",
  ["Custom voice is a limited access feature", "Any project can train it without approval", "It is built from a text dataset only", "It needs a custom speech recognition model"],
  "A", "Custom voice is listed under limited access.", source=SPEECH,
  why=["Needs approval.", "Access is limited.", "Needs voice recordings.", "Recognition is separate."]),

# ---------------- D5 search (4)
Q('search', 's', "A knowledge base must use SharePoint content without copying it into a search index. Which knowledge source type fits?",
  ["A remote knowledge source", "An indexed knowledge source", "A file search vector store", "A semantic configuration"],
  "A", "Remote knowledge sources retrieve content from the external platform at query time.", source=AGENTIC,
  why=["Queried in place.", "Needs a search index.", "Agent upload store.", "Ranking setting only."]),
Q('search', 's', "You want to try integrated vectorization before writing any code. What should you use?",
  ["The Import data wizard", "The Text Merge skill", "A custom Web API skill you host", "A synonym map"],
  "A", "The Import data wizard in the Azure portal builds an integrated vectorization pipeline.", source=IVEC,
  why=["No-code setup.", "One skill, not a pipeline.", "Needs code.", "Query expansion."]),
Q('search', 's', "Your skillset must embed chunks with an open model from the Foundry model catalog. Which skill should you use?",
  ["AML skill", "Azure OpenAI Embedding", "Text Translation", "Entity Recognition"],
  "A", "The AML skill calls a Foundry or Azure Machine Learning model, such as a catalog embedding model.", source=IVEC,
  why=["Calls catalog models.", "Azure OpenAI models only.", "Translates.", "Finds entities."]),
Q('search', 'm2', "Which two skills can find and mask personal data during indexing? Each correct answer is a complete solution.",
  ["PII Detection skill", "GenAI Prompt skill with a redaction prompt", "Language Detection skill", "Text Split skill", "Shaper skill"],
  "AB", "PII Detection extracts and masks personal data; a GenAI Prompt skill can also rewrite text with redactions.", source=SKILLS,
  why=["Detects and masks PII.", "Chat completion can redact.", "Language only.", "Chunks text.", "Shapes output."]),

# ---------------- D5 docx (3)
Q('docx', 's', "Your PDFs are generated by software, not scanned. Which analyzer reads their internal structure?",
  ["prebuilt-digitalParse", "prebuilt-read", "prebuilt-layout", "prebuilt-imageSearch"],
  "A", "prebuilt-digitalParse reads machine-readable content from a digital file's structure.", source=CUPRE,
  why=["Digital file structure.", "OCR for scanned files.", "Layout via analysis.", "Images, not PDFs."]),
Q('docx', 's', "You have custom Document Intelligence models for three form types and want one model ID to call. What should you build?",
  ["A custom composed model", "A custom template model", "The prebuilt layout model", "A read model"],
  "A", "Composed models combine several custom models.", source=DI,
  why=["Combines models.", "One layout only.", "No custom fields.", "Text only."]),
Q('docx', 's', "A custom Content Understanding analyzer returns no generated summary field. What is likely missing?",
  ["A generative model deployment", "A semantic ranker", "A Bing connection", "A vector index"],
  "A", "Field extraction and generation use your own Foundry LLM deployments.", source=CU,
  why=["Needed for generated fields.", "Search ranking.", "Web search.", "Search storage."]),
]
