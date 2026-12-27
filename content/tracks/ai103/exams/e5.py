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
  ["prebuilt-healthInsuranceCard.us", "prebuilt-idDocument", "prebuilt-creditCard", "prebuilt-layout"],
  "A", "A prebuilt analyzer for one document type already has the right fields, such as member ID and plan, so nothing has to be trained.", case=True, source=CUPRE,
  why=["Prebuilt card fields.", "For passports, licences and other identity documents.", "For credit card statements, whatever the name suggests.", "Returns text and tables, not named card fields."]),
Q('rai', 's', "How should the self-harm requirement be configured in the assistant's guardrail?",
  ["Self-harm on input and output", "Violence on input and output", "Self-harm on input and output, annotate only", "Self-harm on tool call and tool response"],
  "A", "What patients type passes the user input point, and what the assistant replies passes the output point. Each harm category has its own control.", case=True, source=GUARD,
  why=["Covers both directions.", "A separate category; self-harm has its own control.", "Reports the content, but doesn't block it.", "Checks the traffic with tools, not what patients type or read."]),
Q('speech', 's', "Which training data should you use to improve dictation accuracy?",
  ["Audio recordings with human-made reference transcripts", "Plain text lists of drug names with no audio at all", "A set of SSML files with phoneme tags for each word", "Synthetic speech created with a neural voice for each term"],
  "A", "Audio with reference transcriptions improves recognition for specific speakers and audio conditions.", case=True, source=CSPEECH,
  why=["Targets accents and noise.", "Helps vocabulary, not acoustics.", "SSML is for speech output.", "Doesn't match real rooms or speakers."]),
Q('text', 's', "Which feature fits the extraction requirement for clinical notes?",
  ["Text Analytics for health", "Key phrase extraction", "Language detection", "Opinion mining"],
  "A", "Text Analytics for health is a core Language feature for medical entities.", case=True, source=LANG,
  why=["Medical entities.", "Generic phrases.", "Language only.", "Opinions only."]),

# ---------------- D1 plan (4)
Q('plan', 's', "A router step sorts millions of short messages a day into four intents. Every model you tried, from the cheapest to the strongest, reaches the same score on your own test set. What should you use?",
  ["A small language model", "A large model on provisioned units", "A reasoning model at low effort", "A large model with cached prompts"],
  "A", "When a small model passes your own tests, it does a narrow, high-volume task faster and for less money. The other choices make a large model faster or cheaper, but not as cheap.", source=FBENCH,
  why=["Cheap and fast for a narrow task.", "Gives steady latency, but reserves more capacity than the task needs.", "Still adds reasoning tokens to a task that doesn't need them.", "Caching needs long shared prompts; these messages are short."]),
Q('plan', 's', "Agents in several apps answer questions from the same HR documents. Sources must be managed in one place, and users may only get what they are allowed to open. What should you plan?",
  ["One shared Foundry IQ knowledge base", "One shared vector store for file search", "One fine-tuned model for all HR agents", "One shared memory store with an HR scope"],
  "A", "Several agents can share one knowledge base, which holds the sources and retrieval settings and can apply the permissions of the person who asks.", source=FIQ,
  why=["Shared, governed retrieval.", "Everyone gets answers from every uploaded file.", "The documents end up in the model, without any permissions.", "Memory keeps facts from chats; it isn't a document source."]),
Q('plan', 's', "A user uploads a CSV file and asks for averages and a chart. The agent must work this out without any function that you write. Which agent tool fits?",
  ["Code interpreter", "File search", "Azure Functions", "Fabric data agent"],
  "A", "Code interpreter lets the model write and run Python in a sandbox, for example to calculate statistics and draw charts from an uploaded file.", source=TOOLCAT,
  why=["Runs Python on data.", "Finds passages of text; it doesn't calculate.", "Runs code, but you have to write it.", "Answers from data in Microsoft Fabric, not from an uploaded file."]),
Q('plan', 'm2', "A shop's agent has a file search tool and a memory store. Which two kinds of content belong in file search? Each correct answer is a complete solution.",
  ["The company's product catalog", "Policy manuals used by every user", "The delivery address that a customer prefers", "The steps a customer always wants for a return", "The topics that a customer asked about last week"],
  "AB", "Reference content that is the same for everyone belongs in retrieval. Memory keeps what the agent learned in chats: user profiles, chat summaries and routines.", source=MEMORY,
  why=["Shared reference data.", "Shared reference data.", "A lasting preference of one person, so it belongs in memory.", "A routine learned from one person's chats, so it belongs in memory.", "A chat summary of one person, so it belongs in memory."]),

# ---------------- D1 setup (3)
Q('setup', 's', "In standard setup, the project's identity can't create vector stores in your search service. Which roles does it need there?",
  ["Search Index Data Contributor and Search Service Contributor", "Search Index Data Reader only on the service", "Storage Blob Data Reader and Cosmos DB Operator", "Cognitive Services User and Reader on the service"],
  "A", "The project identity needs both search roles to create and write vector stores.", source=STDSETUP,
  why=["Manage indexes and write data.", "Read only.", "Wrong resources.", "Wrong roles for search."]),
Q('setup', 's', "Since a new version of an agent went live, customers complain about wrong answers; the version before it did well. What is the fastest fix?",
  ["Roll back to the prior version", "Trace the new version's wrong answers", "Raise the new version's reasoning effort", "Compare both versions in an evaluation run"],
  "A", "Every agent version is kept, so you can go back to the one that worked and look for the cause without time pressure.", source=AGENTS,
  why=["Restores the known-good version.", "Helps to find the cause; it fixes nothing yet.", "May help or not, and has to be tested first.", "Shows what got worse; customers still get the bad answers."]),
Q('setup', 's', "Your MCP server can only be reached through a private endpoint. Which agent setup is required?",
  ["Standard setup with your own VNet", "Standard setup with public networking", "Basic setup with a project connection", "Basic setup with an IP allow rule"],
  "A", "To reach a private MCP server, the agents must run in your virtual network, which only the standard setup with private networking offers.", source=MCP,
  why=["Reaches private endpoints.", "Your own storage and search, but no way into the network.", "The connection holds credentials; it opens no network path.", "It filters public traffic; the server has no public address."]),

# ---------------- D1 ops (4)
Q('ops', 's', "Your subscription has 240K TPM of a model in one region. You have two resources there. How can you split it?",
  ["Deployments in both resources whose total is at most 240K", "240K in each resource, as each one gets its own quota", "240K in one resource, as a quota can't be shared by two", "120K in each resource, as quota is divided equally per resource"],
  "A", "Quota is per subscription, region, model and deployment type, shared across resources.", source=QUOTA,
  why=["Shared regional quota.", "Quota belongs to the subscription, not to the resource.", "Deployments in several resources can share it.", "You choose the split; only the total is fixed."]),
Q('ops', 's', "During a regional peak, some calls get HTTP 429, though your deployment is well under its TPM and RPM limits. What should the client do?",
  ["Retry it later with backoff", "Send it again right away", "Lower max_output_tokens", "Ask for a higher TPM limit"],
  "A", "Standard deployments share a pool of capacity, so 429 can also come from high demand in the region. That passes, and retries with growing pauses get through.", source=QUOTA,
  why=["Recommended for transient throttling.", "Adds load at the worst moment, and failed calls count too.", "Your token count isn't the problem; the region is.", "Your limit isn't the problem; the region is short of capacity."]),
Q('ops', 's', "Token usage for a new agent shows quickly, but its cost isn't visible yet. When should cost data appear?",
  ["About 8 to 24 hours later", "Within 60 seconds", "At the end of the month", "Only after a budget is set"],
  "A", "Usage shows within minutes; cost appears 8 to 24 hours later.", source=COST,
  why=["Documented delay.", "Too soon.", "Too late.", "Budgets don't control cost data."]),
Q('ops', 's', "A script reads indexer status with a bearer token and gets 403. Which role should its identity have?",
  ["Search Service Contributor", "Search Index Data Reader", "Storage Blob Data Reader", "Foundry Agent Consumer role"],
  "A", "Get Indexer Status with Entra auth needs Search Service Contributor.", source=IXMON,
  why=["Allows indexer status.", "Query data only.", "Storage only.", "Agents only."]),

# ---------------- D1 rai (2)
Q('rai', 's', "A chat completion returns HTTP 200, but the text breaks off, and finish_reason is content_filter. What happened?",
  ["The output was filtered for safety", "The filter flagged the text but let it through", "The answer reached the output token limit", "The prompt was blocked before the model ran"],
  "A", "content_filter means that the filter cut the completion. The call itself succeeds, so the app must check finish_reason and handle this case.", source=VISION,
  why=["Safety filtering.", "Then the text is complete and finish_reason is stop.", "Then finish_reason is length.", "Then the call fails with HTTP 400."]),
Q('rai', 's', "An agent's tool returns text from an external website. Where should a guardrail scan that text for injected instructions?",
  ["At the tool response intervention point", "At the user input intervention point", "At the model deployment level only", "At the output after the agent has replied"],
  "A", "The tool response point (agents only, preview) scans what tools return before the model uses it.", source=GUARD,
  why=["Scans tool results.", "The text isn't user input.", "Misses agent tool traffic.", "Too late to stop the injection."]),

# ---------------- D2 gen (5)
Q('gen', 's', "Without previous_response_id, how can you continue a conversation in the Responses API?",
  ["Add earlier output items to the input", "Send the last response ID in the metadata", "Reuse the same prompt_cache_key on each call", "Set store to true on every call you make"],
  "A", "You can chain by hand: add the output items of earlier turns to the next input list. previous_response_id does this for you on the service side.", source=RESP,
  why=["Manual chaining.", "Metadata is only a label; the model doesn't see it.", "Speeds up repeated prompts; it carries no messages.", "Keeps each response, but links none of them."]),
Q('gen', 's', "Your release script should start evaluation runs in Microsoft Foundry and keep their results there. Which Python SDK should you use?",
  ["azure-ai-projects", "agent-framework", "azure-monitor-opentelemetry", "azure-ai-contentsafety"],
  "A", "The Foundry SDK (azure-ai-projects) runs evaluations in the project.", source=SDK,
  why=["Foundry SDK.", "Builds agents and workflows; it can use the project's SDK.", "Sends traces and metrics to Application Insights.", "Checks text and images for harmful content."]),
Q('gen', 's', "A streamed response stops, but the HTTP status was 200. Where should you look for the error?",
  ["In an error event inside the stream", "In the HTTP status code returned at the start", "In the response headers sent before the text", "In the model deployment's diagnostic logs"],
  "A", "Mid-stream errors can arrive as error events while the status stays 200.", source=RESP,
  why=["Errors arrive in the stream.", "It was already 200.", "Headers came before the error.", "The app must handle the event."]),
Q('gen', 's', "In a Responses API app, code interpreter writes an Excel report. Users who open the download link the next morning get an error, because the file is gone. What should the app do?",
  ["Save the file to storage when the response arrives", "Set store to true on the request", "Send previous_response_id in the morning", "Create the report in background mode"],
  "A", "The file lives in the tool's container, and the service deletes a container that isn't used, after 20 minutes in the Responses API. Download the file while the container is active.", source=RESP, rev=2,
  why=["Keeps a copy outside the container.", "Keeps the response, not the container with its files.", "Brings back the conversation; the container is already deleted.", "Helps with long runs, and the file still goes with its container."]),
Q('gen', 's', "An app uses the Anthropic SDK with a Claude deployment in Foundry. Which endpoint shape applies?",
  ["https://<resource>.services.ai.azure.com/anthropic", "https://<resource>.openai.azure.com/openai/v1", "https://<resource>.cognitiveservices.azure.com/", "https://<resource>.search.windows.net/anthropic"],
  "A", "The Anthropic SDK uses the /anthropic path on the services endpoint.", source=SDK,
  why=["Anthropic SDK endpoint.", "OpenAI SDK endpoint.", "Foundry Tools endpoint.", "Search service."]),

# ---------------- D2 agent (5)
Q('agent', 'dd', "Complete the code that approves a pending MCP tool call.\n```python\ninput_list.append(McpApprovalResponse(\n    type=\"{{1}}\",\n    approve=True,\n    {{2}}=item.id,\n))\n```",
  [["mcp_approval_response", "mcp_approval_request", "function_call_output"], ["approval_request_id", "call_id", "response_id"]],
  "AA", "An mcp_approval_response item references the request with approval_request_id.", source=MCP),
Q('agent', 's', "A read-only search tool should run freely, while other MCP tools need approval. How should you set require_approval?",
  ["{\"never\": [\"search\"]}", "\"never\", with allowed_tools set to [\"search\"]", "\"always\", with allowed_tools set to [\"search\"]", "{\"always\": [\"search\"]}"],
  "A", "A never list exempts the named tools, and the rest still need approval. allowed_tools is a different setting: it limits which tools the agent sees.", source=MCP,
  why=["Only search skips approval.", "Search runs freely, but the other tools are gone.", "The agent sees only search, and even that needs approval.", "The reverse: only search would need approval."]),
Q('agent', 's', "An agent without background mode calls an MCP tool that works for three minutes. The call fails, although the server finishes its work. What explains it?",
  ["MCP calls time out after 100 seconds", "The approval of the call ran out", "The tool returned too many tokens", "The server only allows streamed calls"],
  "A", "MCP tool calls in a normal run time out after 100 seconds. For longer work, run the agent in background mode and poll for the result.", source=MCP,
  why=["Documented timeout.", "A call that waits for approval hasn't reached the server.", "Three minutes of work says nothing about the size of the result.", "The server took the call and finished it."]),
Q('agent', 's', "Staff keep documents in the team sites of Microsoft 365. An agent must answer from them, and each person may only get what they can open there. Which built-in tool fits?",
  ["SharePoint", "File search", "Web search", "Fabric data agent"],
  "A", "The SharePoint tool retrieves content at the time of the question and passes on the user's identity, so SharePoint permissions still apply.", source=TOOLCAT,
  why=["SharePoint content.", "Works on files that you upload to a vector store.", "Finds public pages, not internal sites.", "Uses the person's permissions, but on data in Microsoft Fabric."]),
Q('agent', 's', "Security policy forbids web search in every Foundry account of a subscription. What should you do?",
  ["Register the OpenAI.BlockedTools.web_search feature", "Remove the Foundry User role from all developers", "Delete every Bing Custom Search resource", "Set a guardrail that blocks the word web"],
  "A", "Registering the blocked-tools feature disables web search for all accounts in the subscription.", source=WEB,
  why=["Subscription-wide control.", "Stops all development.", "General web search doesn't need Bing resources.", "Doesn't disable the tool."]),

# ---------------- D2 multi (3)
Q('multi', 's', "When is splitting one agent into several agents most justified?",
  ["When roles need different tools or permissions", "When the steps always run in the same order", "When more users work with it at the same time", "When one of its tools often returns errors"],
  "A", "More agents add cost, latency and coordination. That pays off when roles really differ, for example when only one of them may use a payment tool.", source=MAF,
  why=["Clear separation of duties.", "A workflow or plain code does that without more agents.", "More capacity helps here; one agent serves many users.", "The tool needs a fix; a second agent gets the same errors."]),
Q('multi', 'yn', "For each statement about Microsoft Agent Framework, select Yes if it is true.",
  ["Context providers can supply memory to an agent.", "It is installed in Python with pip install agent-framework.", "It is available only for .NET."],
  "YYN", "Context providers give agents memory; the Python package is agent-framework; it supports .NET, Python and Go (preview).", source=MAF,
  why=["Context providers handle memory.", "Correct package.", "Python and Go too."]),
Q('multi', 's', "An Agent Framework agent works locally and should run on Foundry with its own Entra identity. What should you deploy?",
  ["A hosted agent container", "A prompt agent copy", "A Foundry portal workflow", "A model router endpoint"],
  "A", "Hosted agents run your framework code as a container with a dedicated agent identity.", source=HOSTED,
  why=["Runs your code with identity.", "Loses the code.", "Retired on 1 December 2026, and it never ran your own code.", "Routes model calls only."]),

# ---------------- D2 tune (4)
Q('tune', 's', "Which parameter caps total output, including reasoning, for a reasoning model in the Responses API?",
  ["max_output_tokens", "max_tokens", "max_completion_tokens", "stop"],
  "A", "Responses uses max_output_tokens; chat completions uses max_completion_tokens.", source=REASON,
  why=["Responses API cap.", "Unsupported on reasoning models.", "Chat completions name.", "Stops on text, not a cap."]),
Q('tune', 's', "Quality from a reasoning model drops after a prompt change. What should you try first?",
  ["Restate the goal, limits and output contract", "Raise reasoning_effort to its highest setting", "Add few-shot examples of the steps it should take", "Ask it to think step by step in the new prompt"],
  "A", "Reasoning models work best with a clear goal, firm limits and an explicit output contract. Fix those first, and only then tune reasoning_effort.", source=REASON,
  why=["Fixes the root cause.", "Costs more on every call, while the prompt stays unclear.", "These models work better with a goal than with set steps.", "These models reason on their own; they don't need each step."]),
Q('tune', 's', "Contract reviews run through model router. Lawyers noticed that some went to a cheaper model that was almost as good, but they want the best model on every contract. Which routing mode fits?",
  ["Quality", "Balanced", "Cost", "Balanced, over fewer models"],
  "A", "Quality mode picks the highest-rated model for each request and ignores cost.", source=ROUTER,
  why=["Highest quality.", "This is what they have now: cheapest within a small quality range.", "Accepts an even larger quality difference.", "It still picks a cheaper model when it is nearly as good."]),
Q('tune', 's', "Replies of an agent with six tools feel slow. What shows how long each model call and each tool call took within one reply?",
  ["Agent tracing", "Azure Monitor metrics", "Continuous evaluation", "Agent Monitoring Dashboard"],
  "A", "A trace shows the steps of one run with their start and duration, so you see which call is slow. The dashboard and metrics only show totals.", source=TRACE,
  why=["Per-step timing.", "Measure the model deployment; tool calls don't appear.", "Scores the quality of sampled answers, not their speed.", "Shows the latency of whole runs, not of each step."]),

# ---------------- D3 vgen (3)
Q('vgen', 's', "Users want to see a rough preview while an image is still generating. What should you enable?",
  ["Streaming with partial_images", "A higher value for the n parameter", "Background mode with regular polling", "A low value for the quality parameter"],
  "A", "With streaming on, partial_images sets how many intermediate images arrive before the final one.", source=IMG,
  why=["Intermediate previews.", "Returns more finished images.", "You get the status, and the image only at the end.", "The image is ready sooner, but there is no preview."]),
Q('vgen', 's', "output_compression seems to have no effect. What is the likely reason?",
  ["The output format is PNG", "The quality is set to low", "The prompt is too short", "n is greater than 1"],
  "A", "output_compression applies to JPEG output only.", source=IMG,
  why=["Only JPEG is compressed.", "Unrelated.", "Unrelated.", "Unrelated."]),
Q('vgen', 's', "An agent draws a report cover with the image generation tool, and a script must save the cover as a file. How does the response hand over the picture?",
  ["As base64 data in the tool call's output item", "As a file citation in the message's annotations", "As a download URL in the message's content", "As a Markdown image in output_text"],
  "A", "The picture is base64 data in the result field of an image_generation_call output item. Decode it, then write the file. If there is no such item, the tool wasn't called.", source=IMGTOOL, rev=2,
  why=["The script decodes it and writes the file.", "That is how code interpreter returns its files.", "The tool returns the data itself, not a link.", "output_text holds only the agent's written answer."]),

# ---------------- D3 vision (3)
Q('vision', 's', "You don't set detail when sending an image. What does the model use?",
  ["auto", "low", "high", "original"],
  "A", "auto is the default; the model picks low or high from the image size.", source=VISION,
  why=["Default.", "Must be set.", "Must be set.", "Not a value."]),
Q('vision', 's', "A photo library needs a one-paragraph description of each image for search, without a field schema of its own. Which analyzer fits?",
  ["prebuilt-imageSearch", "prebuilt-documentSearch", "prebuilt-image", "prebuilt-videoSearch"],
  "A", "prebuilt-imageSearch gives image descriptions and insights for retrieval.", source=CUPRE,
  why=["Image descriptions.", "Describes figures inside documents, not single photos.", "A base for custom analyzers; you would add the field yourself.", "Describes the segments of a video."]),
Q('vision', 's', "Each scene of a cooking video needs a free-text description of what the chef is doing. Which analyzer setup fits?",
  ["From prebuilt-video with a generate field", "From prebuilt-video with a classify field", "From prebuilt-video with an extract field", "From prebuilt-image with a generate field"],
  "A", "Custom video analyzers derive from prebuilt-video, and a generate field writes free text for each segment. A classify field is limited to the categories you list.", source=CU,
  why=["Video plus free text.", "It picks from fixed labels instead of writing text.", "Extract works only in document analyzers.", "It writes text, but takes single images."]),

# ---------------- D4 text (2)
Q('text', 's', "You call the Translator text API without choosing a model. Which model translates?",
  ["Neural machine translation", "A GPT model in your Foundry resource", "A Custom Translator model", "LLM Speech in translate mode"],
  "A", "Without a deployment name, Translator uses general neural machine translation (NMT). An LLM or a custom model has to be named in the request.", source=TRANSL,
  why=["Default engine.", "Used only when the request names its deployment.", "Used only when the request names its category ID.", "A Speech model for audio, not for text."]),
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
Q('search', 's', "A knowledge base plans its queries with a chat model. A user asks \"And in Germany?\" after a question about parental leave. What should the app send to the retrieve action?",
  ["The query and the conversation history", "The latest question on its own", "The question and the last answer's ID", "The question turned into a vector"],
  "A", "With the earlier messages, the planner can turn a short follow-up into complete queries. This needs a chat model and at least low reasoning effort; minimal effort takes no messages.", source=AGENTIC,
  why=["Context for follow-ups.", "The planner can't know that it is about parental leave.", "The retrieve action doesn't look up earlier responses.", "It still says nothing about parental leave."]),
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
Q('docx', 's', "Recordings of a support hotline must yield topics, sentiment and key insights as ready-made fields. Which analyzer fits?",
  ["prebuilt-callCenter", "prebuilt-videoSearch", "prebuilt-audio", "prebuilt-audioSearch"],
  "A", "prebuilt-callCenter extracts topics, sentiment and insights from call recordings.", source=CUPRE,
  why=["Call recordings.", "Describes the segments of a video.", "A base for custom analyzers; you would define the fields.", "Returns a transcript and a summary for search, but no sentiment."]),
Q('docx', 's', "Which analyzers can be set as baseAnalyzerId for a custom analyzer?",
  ["prebuilt-document, image, audio and video", "Any prebuilt analyzer in the analyzer catalog", "Only prebuilt-read and prebuilt-layout", "Only domain analyzers like invoice"],
  "A", "Only the four base analyzers can be parents for custom analyzers.", source=CUPRE,
  why=["The four bases.", "Not every analyzer.", "Not bases.", "Not bases."]),
]
