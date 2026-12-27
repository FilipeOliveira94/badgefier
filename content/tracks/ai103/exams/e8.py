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
- Damage photos must be sorted into fixed categories, and photos that fit none of them must go to staff.
- Phone callers must be able to talk naturally and interrupt the agent.
- Shared tools must be defined once, with credentials managed centrally.
- The company must pay only for tokens used, while handling the December spike.
"""

QS = [
# ---------------- case study (4)
Q('vision', 's', "How should a custom Content Understanding image analyzer sort the damage photos?",
  ["A classify field with an extra Other category", "A classify field with confidence scores turned on", "A generate field that names the damage", "An extract field that reads the damage type"],
  "A", "A classify field picks one of the categories you define. An Other category catches the photos that fit none, and the app sends those to staff. Only document analyzers return confidence scores.", case=True, source=CUBEST, rev=2,
  why=["Fixed categories, and outliers stand out.", "Image analyzers don't return confidence scores.", "Writes free text, so the labels vary.", "Extract works for documents only."]),
Q('speech', 's', "Which capability best meets the phone requirement?",
  ["Voice Live with barge-in", "Batch transcription of recorded calls", "Text to speech with SSML pauses", "A custom speech model on its own"],
  "A", "Voice Live provides robust interruption and end-of-turn detection for live voice agents.", case=True, source=VOICE,
  why=["Natural, interruptible voice.", "Not live.", "Output speech only.", "Recognition only."]),
Q('agent', 's', "How should the shared tools be set up?",
  ["Put them in a toolbox and connect each agent to it", "Declare them as function tools in the code of each agent", "Add each tool to all three agents over one shared connection", "Write one agent skill and have all three agents load it"],
  "A", "A toolbox defines tools once with central credentials and exposes them through one MCP endpoint.", case=True, source=TOOLCAT,
  why=["Defined once, governed centrally.", "Defined three times, and your app has to run every call.", "Shares the credentials, but the tools are defined three times.", "A skill describes how to do a task; it doesn't hold tool credentials."]),
Q('plan', 's', "Which deployment type meets the cost and spike requirement?",
  ["Global Standard", "Global Provisioned with spillover", "Data Zone Provisioned", "Global Batch"],
  "A", "Global Standard is pay per token with the highest default quota. Provisioned types bill by the hour, and batch answers can take a day, too late for a caller.", case=True, source=FDTYPES,
  why=["Pay per token, high quota.", "Billed by the hour through the quiet months.", "Hourly billing.", "Priced per token, but answers can take 24 hours."]),

# ---------------- D1 plan (3)
Q('plan', 's', "A business team wants an FAQ agent without writing code or running containers. Which agent type fits?",
  ["A prompt agent", "A hosted agent container", "An Agent Framework workflow", "A LangGraph graph"],
  "A", "Prompt agents are configuration only: model, instructions and tools.", source=AGENTS,
  why=["No code to maintain.", "Needs code and a container.", "Needs code.", "Needs code."]),
Q('plan', 's', "Supplier forms share one fixed layout, and extraction must be deterministic. Marketing videos need written notes for each scene. Which services fit?",
  ["Document Intelligence for forms, Content Understanding for videos", "Content Understanding for both the forms and videos", "Azure Language for forms, Content Understanding for videos", "Document Intelligence for forms, Azure Speech for videos"],
  "A", "Document Intelligence uses trained models for deterministic extraction from structured forms. Content Understanding uses generative models and can describe video scenes.", source=DI,
  why=["Each tool fits its content.", "Handles both, but extracts form fields with generative models.", "Language works on text and doesn't read form layouts.", "Speech covers what is said, not what is shown."]),
Q('plan', 's', "Policy says agent prompts must not leave the Azure compliance boundary. Which tool needs review first?",
  ["Web search", "File search", "Code interpreter", "Function calling"],
  "A", "Web search may send data outside the Azure compliance boundary.", source=WEB,
  why=["Data may leave the boundary.", "Runs on your Foundry resources.", "Sandboxed in the service.", "Runs in your own app."]),

# ---------------- D1 setup (3)
Q('setup', 's', "A partner's orchestrator, built with another framework, must discover your agent, read what it can do and hand it tasks. Which protocol should your agent expose?",
  ["A2A", "Responses", "Invocations", "Activity"],
  "A", "With A2A, an agent card tells other agents what yours can do, whatever framework they use. Responses, Activity and Invocations connect apps and channels.", source=AGENTS,
  why=["Agent-to-agent.", "An OpenAI-compatible API for apps, without agent discovery.", "Lets your own apps send a custom payload.", "Connects an agent to Teams and Microsoft 365."]),
Q('setup', 's', "A prompt agent's definition is kept in your Git repo. Developers want to deploy it and then send it a test message, both from the terminal. Which tool should they use?",
  ["azd", "func", "bicep", "foundry local"],
  "A", "The Azure Developer CLI (azd) deploys a prompt agent from a definition in source control and can invoke it. The portal, the SDK and REST are the other ways to create one.", source=AGENTS,
  why=["Azure Developer CLI.", "Runs and deploys Azure Functions apps.", "Deploys Azure resources, but doesn't talk to an agent.", "Runs models on your own device."]),
Q('setup', 's', "A developer creates and runs agents but must also add a domain-restricted search connection. Which extra role is needed?",
  ["Foundry Project Manager", "Foundry Agent Consumer", "Search Index Data Contributor", "Azure AI Developer"],
  "A", "Creating the remote-tool connection needs Foundry Project Manager; running agents needs Foundry User.", source=WEB,
  why=["Creates the connection.", "Only calls agents.", "Writes documents to an Azure AI Search index.", "Made for Machine Learning workspaces and hubs, not for Foundry projects."]),

# ---------------- D1 ops (4)
Q('ops', 's', "Where in the Foundry portal do you ask for more TPM?",
  ["Manage, then Quota, then Request quota", "Playground, then Settings, then the Limits tab", "Agents, then Tools, then Capacity", "Models, then Catalog, then Upgrade"],
  "A", "In the project, select Manage, Quota, the TPM tab, then Request quota.", source=QUOTA,
  why=["Documented path.", "Not the quota page.", "Not the quota page.", "Not the quota page."]),
Q('ops', 's', "You start an indexer run with POST search.run and get HTTP 202. What does that tell you?",
  ["The run was accepted, not finished", "The run finished without errors", "Some documents failed to load", "The indexer was reset first"],
  "A", "202 only means that the run was accepted. Get Indexer Status shows whether it finished and which documents failed.", source=IXMON,
  why=["Accepted only.", "Check status for that.", "The run's status shows failures, not this code.", "Reset is a separate request."]),
Q('ops', 's', "Users report slow search. Which metric alert helps you catch this early?",
  ["Search Latency", "Search Queries Per Second", "Document processed count", "Throttled Queries"],
  "A", "Search Latency measures how long queries take. An alert on it warns you before many users complain.", source=SMON,
  why=["Query speed.", "Shows how many queries arrive, not how long they take.", "Indexing volume.", "Shows queries that were dropped, not slow ones."]),
Q('ops', 'm2', "Which two options lower the cost per request of a chat workload? Each correct answer is a complete solution.",
  ["Use prompt caching for repeated prefixes", "Route simple prompts with model router", "Stream each answer to the user as it is generated", "Lower the tokens-per-minute limit of the deployment", "Set the service tier to priority on each call"],
  "AB", "Model router sends simple prompts to cheaper models, and cached prefixes cost less than new input tokens. Quota limits and streaming don't change the price of a request.", source=COST,
  why=["Cheaper repeated input.", "Cheaper models for easy prompts.", "Feels faster, but uses the same tokens.", "Caps the traffic; each request costs the same.", "Faster answers at a higher price."]),

# ---------------- D1 rai (3)
Q('rai', 's', "Do guardrails filter prompts and completions of audio transcription models?",
  ["No, those are excluded", "Yes, with the same controls", "Yes, but only for French", "Only with a blocklist"],
  "A", "Guardrails cover Foundry Models sold by Azure except audio transcription prompts and completions.", source=GUARD,
  why=["Documented exclusion.", "Excluded.", "No such rule.", "Not how it works."]),
Q('rai', 's', "Writers of crime novels use your app. The guardrail stops scenes that it classifies as medium-severity violence. These should pass, but high-severity scenes must still be stopped. Which setting fits the violence control?",
  ["Blocking level Low", "Blocking level Medium", "Blocking level High", "Annotate only"],
  "A", "The blocking level says how strict the control is, not which severity it blocks. Low is the least strict and blocks only high-severity content. High is the strictest and blocks low, medium and high severity.", source=GUARD, rev=2,
  why=["Blocks high severity only.", "Blocks medium and high severity.", "Blocks low, medium and high severity.", "Marks the scenes, but stops none of them."]),
Q('rai', 'm2', "Which two tools should require human approval in a support agent? Each correct answer is a complete solution.",
  ["Issue a refund to a card", "Delete a customer account", "List the orders of a customer", "Calculate the amount of a refund", "Check if an account has open orders"],
  "AB", "Ask for approval before actions that can't easily be undone, such as deleting data or moving money. Lookups and calculations can run on their own.", source=MCP,
  why=["Moves money.", "Destroys data.", "Reads data and changes nothing.", "Returns a number; no money moves.", "Reads data and changes nothing."]),

# ---------------- D2 gen (5)
Q('gen', 's', "Which property gives the plain text of a Responses API result?",
  ["output_text", "choices[0].text", "message.content", "result.answer"],
  "A", "The Responses API exposes the text through output_text.", source=RESP,
  why=["Responses text.", "Legacy completions shape.", "Chat completions shape.", "Not a property."]),
Q('gen', 's', "Your company already runs an Azure AI Search index of product manuals. A prompt agent that staff use in Microsoft Teams should answer from that index. What should you do?",
  ["Attach the Foundry IQ tool to the agent", "Point Web Search at the index", "Write a function tool for the index", "Upload the manuals to the File Search tool"],
  "A", "The Foundry IQ tool connects an agent to an existing search index through a project connection. With a function tool, your code runs the search.", source=FILES,
  why=["Built-in retrieval tool.", "Web Search reads public web pages, not a search index.", "Your own app has to run the query, and in Teams there is none.", "Builds a second copy in a vector store and ignores the index."]),
Q('gen', 'yn', "For each statement about evaluators, select Yes if it is true.",
  ["Groundedness compares the response with the supplied context.", "Relevance checks whether the response answers the query.", "Coherence needs a ground_truth answer."],
  "YYN", "Groundedness uses context; relevance uses the query; coherence scores the text alone.", source=RAGEVAL,
  why=["Context faithfulness.", "Answers the question.", "No ground truth needed."]),
Q('gen', 's', "Before release you must check a chatbot for injected instructions in retrieved content. Which evaluator fits?",
  ["Indirect attack", "Fluency", "Similarity", "Retrieval"],
  "A", "The indirect attack evaluator targets instructions hidden in content the model reads.", source=SAFEEVAL,
  why=["Injected instructions.", "Language quality.", "Needs ground truth; not safety.", "Chunk relevance."]),
Q('gen', 's', "Your Python app keeps an agent's instructions and tools in its own code. Which Agent Framework class lets it use the Responses API on a Foundry project endpoint?",
  ["FoundryChatClient", "FoundryAgent", "FoundryEmbeddingClient", "OpenAIChatCompletionClient"],
  "A", "With FoundryChatClient, your app owns the agent and calls a model in the Foundry project. FoundryAgent is for agents that Foundry already manages.", source=SDK,
  why=["Agent Framework client.", "Connects to an agent that is already defined in Foundry.", "Creates vectors, not answers.", "Uses the Chat Completions API of an Azure OpenAI resource."]),

# ---------------- D2 agent (4)
Q('agent', 's', "Why can't a function calling tool go into a toolbox?",
  ["Your own app executes it", "It needs a user identity", "It isn't a built-in tool", "It has no OpenAPI schema"],
  "A", "The model only asks for the function; your app runs it and returns the result. A toolbox can only offer tools that run on the service side.", source=TOOLCAT,
  why=["Client-side execution.", "A toolbox can pass on the user's identity.", "It also accepts MCP servers and OpenAPI tools.", "A toolbox also takes tools without one, such as MCP servers."]),
Q('agent', 's', "A developer wants to edit an agent's function definition in the Foundry portal. What should you tell them?",
  ["Use the SDK or REST API", "Use the portal's tool editor for it", "Recreate the project to change it", "Ask an admin to unlock the portal"],
  "A", "The portal can run function agents but can't add or update function definitions.", source=FUNC,
  why=["Supported path.", "Not available for functions.", "Not needed.", "No such unlock."]),
Q('agent', 's', "An agent with the Web Search tool shows US prices to the customers of a UK shop. What should you change?",
  ["user_location with country GB", "search_context_size set to high", "The project region, moved to UK South", "market, set to en-GB in the tool"],
  "A", "user_location gives an approximate country, city and region. Without it, Web Search localizes results to the United States.", source=WEB,
  why=["Localizes results.", "More context, same region.", "Where the project runs doesn't localize results.", "A setting of the Bing grounding tool, not of Web Search."]),
Q('agent', 's', "Three agents of one project call the same MCP server. One of them may change data, and the other two may only read. The server decides this by Azure role. Which connection auth fits?",
  ["agentic-identity", "custom-keys", "user-entra-token", "project-managed-identity"],
  "A", "With agentic-identity, each agent signs in with its own Entra identity, so each one can get its own role. The project's managed identity is shared.", source=MCP,
  why=["Agent's own identity.", "Sends a stored key, which carries no Azure role.", "The role of the person who is chatting would count.", "All three agents would share one identity and its roles."]),

# ---------------- D2 multi (3)
Q('multi', 's', "A store assistant answers short questions. It has one tool for the stock and one for the opening hours. What does Agent Framework guidance suggest?",
  ["A single agent", "A graph workflow", "A handoff workflow", "Concurrent agents"],
  "A", "One agent is enough when a single model call, with or without tools, does the job. Workflows are for several agents or functions that must be coordinated.", source=MAF,
  why=["Simplest fit.", "For steps that must run in a fixed order.", "For passing control between specialists.", "For several agents that work on the same task at once."]),
Q('multi', 's', "Process managers who don't write code kept an approval workflow in the Foundry portal's visual designer, which has been retired. They want to go on editing the steps on a canvas. Where should the workflow move?",
  ["Azure Logic Apps", "Prompt flow", "Agent Framework", "An A2A endpoint"],
  "A", "Azure Logic Apps has a full visual designer and can call Foundry agents as steps. Agent Framework is the first choice for teams that work with YAML or code.", source=WORKFLOW,
  why=["A visual designer that can call Foundry agents.", "It has a canvas, but retires on 20 April 2027.", "Workflows are written in YAML or code.", "Lets one agent call another; it has no steps to edit."]),
Q('multi', 's', "You want to log every agent call and block some inputs without changing each agent's code. What Agent Framework feature fits?",
  ["Middleware", "Tool approval", "Session state", "OpenTelemetry tracing"],
  "A", "Middleware runs around each agent call, so it can log the call and stop an input before the model sees it. Tracing only observes.", source=MAF,
  why=["Cross-cutting logic.", "Pauses tool calls only, not every agent call.", "Keeps the data of one conversation.", "Records the calls, but can't block an input."]),

# ---------------- D2 tune (4)
Q('tune', 's', "Model router answered a request. How can you see which model it used?",
  ["Read the response's model field", "Read the router's model subset", "Read the response's usage field", "Read the model name in your request"],
  "A", "Each response's model field names the model that answered.", source=ROUTER,
  why=["Names the model.", "Lists the models it may use, not the one it used.", "Counts tokens and names no model.", "It names the router, not the model it picked."]),
Q('tune', 's', "Where does a Responses API result report the number of reasoning tokens?",
  ["output_tokens_details.reasoning_tokens", "input_tokens_details.cached_tokens", "usage.total_requests", "metadata.reasoning"],
  "A", "Responses reports reasoning tokens in output_tokens_details.", source=REASON,
  why=["Reasoning count.", "Cache hits.", "Not a field.", "Not a field."]),
Q('tune', 's', "A product description generator sometimes misses required facts. Which self-critique loop helps?",
  ["Critique against a checklist, then revise", "Score groundedness, then revise until it passes", "Score fluency, then revise until it passes", "Score coherence, then revise until it passes"],
  "A", "A checklist names each required fact, so the critique can say which one is missing. A groundedness score only judges the claims that are in the text.", source=EVALS,
  why=["Targets the missing facts.", "Finds claims without support, not facts left out.", "Rates grammar and style; a fact can still be missing.", "Rates the logical flow, not what was left out."]),
Q('tune', 's', "An app shows photos of damaged cars to a vision model. The model sees the damage, but writes a general description when adjusters need make, damage and severity. What should you improve first?",
  ["A task-specific system message", "The limit on output tokens", "The detail setting, from auto to high", "The image format, from JPEG to PNG"],
  "A", "A system message written for the task tells the model what to report and in which form. The other settings change the input or the length, not the focus.", source=VISION,
  why=["Sets clear expectations.", "Allows a longer answer, not a more useful one.", "Shows more of the image, which the model already reads well.", "Both are supported and show the same photo."]),

# ---------------- D3 vgen (3)
Q('vgen', 's', "A toy design agent has one tool, image generation. On some turns it only describes the toy in words. Every turn must give a picture. Which change is the most reliable?",
  ["Set tool_choice to required", "Tell it in the instructions to always draw", "Raise the agent's reasoning effort", "Set parallel_tool_calls to true"],
  "A", "With tool_choice at auto, the model decides whether it calls a tool. Required makes it call one, and image generation is the only one here. Instructions help, but the model can still skip the tool.", source=TOOLBP, rev=2,
  why=["Forces a tool call on every turn.", "Makes a call likelier, but doesn't force it.", "It plans longer, and still decides for itself.", "Allows several calls in one turn, but forces none."]),
Q('vgen', 's', "Marketing asks for a catalogue photo of a toy shelf with a smiling seven-year-old, in a realistic camera style. The request is blocked. Why?",
  ["Photorealistic images of minors are blocked", "Photorealistic people of any age are blocked", "Realistic photos need a reference image", "Catalogue photos need a transparent background"],
  "A", "By default, the service blocks photorealistic images of minors. Customers can request access to this capability.", source=IMG,
  why=["Documented default.", "Adults are allowed; only minors need approved access.", "A text prompt is enough.", "The background is an optional setting."]),
Q('vgen', 's', "A shop's app makes product pictures with a gpt-image model on a Global Standard deployment. During a campaign, many calls return HTTP 429. Which limit should you ask to raise?",
  ["Requests per minute (RPM)", "Tokens per minute (TPM)", "Images per request (n)", "Provisioned throughput units (PTUs)"],
  "A", "Standard quota for gpt-image models is counted in requests per minute, and the quota tables give them no TPM value. Chat models have both limits.", source=QLIMITS, rev=2,
  why=["The quota of gpt-image models.", "Chat models have this limit; the tables list none for gpt-image.", "A fixed range of 1 to 10, not a quota.", "They belong to provisioned deployments, not to Global Standard."]),

# ---------------- D3 vision (2)
Q('vision', 's', "Users upload photos of a bar chart and ask which month had the most sales. How should the request be built?",
  ["The image plus the question, with a task-specific system message", "The question, with the text that OCR finds in the photo", "The question, with an embedding of the image", "The question, with the image's file path in the text"],
  "A", "Multimodal requests combine text and image parts; a specific system message keeps answers focused.", source=VISION,
  why=["Image and question together.", "Gives the labels, but not the height of the bars.", "A chat model takes an image or its URL, not a vector.", "The model reads the path as text and never sees the chart."]),
Q('vision', 's', "A catalog needs each product's dominant colour as a free-text value from photos. Which field method fits?",
  ["Generate", "Extract", "Classify", "Segmentation"],
  "A", "Generate creates values such as descriptions; extract is documents only.", source=CU,
  why=["Free-form value.", "Documents only.", "Needs fixed categories.", "Not a field method."]),

# ---------------- D4 text (3)
Q('text', 'dd', "Complete the call that returns typed labels for a ticket.\n```python\nresponse = client.responses.{{1}}(\n    model=\"gpt-5-mini\",\n    input=ticket_text,\n    {{2}}=TicketLabels,\n)\nlabels = response.output_parsed\n```",
  [["parse", "create", "stream"], ["text_format", "response_format", "schema"]],
  "AA", "responses.parse with text_format returns a typed object in output_parsed.", source=STRUCT),
Q('text', 's', "Testers need call transcripts that read like real ones, but no customer's actual name or address may appear. Which Azure Language capability fits?",
  ["PII anonymization (preview)", "PII character masking", "PII entity masking", "Custom named entity recognition"],
  "A", "PII anonymization swaps detected names and addresses for made-up ones, so the text still reads naturally. Masking hides the values but breaks the text.", source=LANG,
  why=["Synthetic replacement.", "Leaves rows of asterisks in the text.", "Leaves labels such as [PERSON_1] in the text.", "Finds entities, but doesn't replace them."]),
Q('text', 's', "A support bot must work out what each user wants and then answer or hand over in a controlled way. You want a prebuilt agent from Azure Language. Which one fits?",
  ["Intent Routing agent", "Exact Question Answering agent", "Conversational language understanding", "Orchestration workflow"],
  "A", "The Intent Routing agent (preview) finds the user's intention and steers the conversation. The Exact Question Answering agent gives fixed answers to known questions.", source=LANG,
  why=["Routes intents.", "Answers fixed questions.", "A custom model that you train, not a prebuilt agent.", "A custom feature that connects your own projects."]),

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
Q('search', 's', "Skills return a street, a city and a postcode as separate outputs. The index stores them in one address field with three subfields. Which skill fits?",
  ["Shaper", "Text Merge", "Conditional", "Entity Recognition"],
  "A", "The Shaper skill builds a complex type from several inputs, so they fit one field with subfields. Text Merge returns plain text.", source=SKILLS,
  why=["Builds complex types.", "Joins the texts into one string without subfields.", "Picks a value or a default, depending on a condition.", "Finds places in text, but doesn't combine outputs."]),
Q('search', 's', "An indexed knowledge source fails to rerank results. What must its search index include?",
  ["A semantic configuration", "A vector profile", "A synonym map", "A scoring profile"],
  "A", "Reranking uses the semantic ranker, which reads the fields named in the index's semantic configuration. A scoring profile only changes the first ranking.", source=AGENTIC,
  why=["Needed for reranking.", "Sets how vector fields are searched.", "Query expansion.", "Boosts results in the first ranking."]),
Q('search', 's', "Product reviews arrive in nine languages. Shoppers type English keywords, and the index supports keyword search only. Which skill helps them find all the reviews?",
  ["Text Translation", "Language Detection", "Key Phrase Extraction", "Azure OpenAI Embedding"],
  "A", "The Text Translation skill can store an English version of each review during indexing, and English keywords then match it.", source=SKILLS,
  why=["Translates text.", "Returns the language code and leaves the text as it is.", "Returns phrases in the language of the review.", "Creates vectors, which keyword search doesn't use."]),
Q('search', 's', "How does Azure AI Search merge keyword and vector results in a hybrid query?",
  ["Reciprocal Rank Fusion", "Sum of raw scores", "Vector results only", "Alphabetical order"],
  "A", "Hybrid search merges result sets with Reciprocal Rank Fusion.", source=HYBRID,
  why=["RRF merge.", "Scores aren't comparable.", "Ignores keywords.", "Not relevance."]),

# ---------------- D5 docx (3)
Q('docx', 's', "A travel agency scans the travel documents of customers from many countries. It needs the name, number and expiry date as fields, without defining its own schema. Which Content Understanding analyzer fits?",
  ["prebuilt-idDocument.passport", "prebuilt-layout", "prebuilt-documentFieldSchema", "prebuilt-healthInsuranceCard.us"],
  "A", "prebuilt-idDocument.passport has a ready schema for passports from all over the world. The layout analyzer returns content without named fields.", source=CUPRE,
  why=["Passport fields.", "Returns text, tables and structure, but no passport fields.", "Proposes a schema; it isn't made to read passports.", "Reads US health insurance cards."]),
Q('docx', 's', "Signature detection in prebuilt-layout is needed. Which API version provides it?",
  ["2026-06-01-preview", "2025-11-01", "2024-11-30", "2023-07-31"],
  "A", "Signatures in prebuilt-layout are available only in 2026-06-01-preview.", source=CUPRE,
  why=["Preview version.", "GA without signatures.", "Document Intelligence version.", "Document Intelligence version."]),
Q('docx', 's', "An analyzer's response holds all the extracted text, but a guardrail on the model kept two generated fields from being filled. What should the app do?",
  ["Handle partial results and warnings", "Send the file again until both fields are filled", "Treat the call as failed and drop the result", "Switch the file to the prebuilt-read analyzer"],
  "A", "A guardrail can hold back generated fields and add a warning, while the extracted content stays usable. The app should keep the valid part and act on the warning.", source=CU,
  why=["Robust handling.", "The guardrail would act on the same content again.", "Throws away text that is still valid.", "Returns text only, so more fields would be missing."]),
]
