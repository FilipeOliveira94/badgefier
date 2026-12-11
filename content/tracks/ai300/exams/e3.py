from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 3"
CASE_NAME = "Tailwind Traders"
CASE = """
**Overview.** Tailwind Traders, a retailer, forecasts weekly demand per store and runs a product Q&A chatbot on its website.

**Existing environment.**
- Sales history is registered as an MLTable data asset in an Azure Machine Learning workspace.
- The data science team is small and doesn't want to manage any clusters.
- The chatbot uses a Foundry chat model deployment and an Azure AI Search index of product manuals.

**Requirements.**
- All Azure resources must be created from templates kept in the team's Git repository.
- The demand model must be found with the least custom code.
- Shoppers often type exact product codes such as TW-88231; the chatbot must find those manuals reliably.
- Before launch, the chatbot must be probed with simulated attacks to find unsafe behaviour.
- During the holiday season, chat traffic is high, steady and latency-sensitive.
- Training jobs must run without anyone creating or resizing compute.
"""

QS = [
# ---------------- case study (6)
Q('ws', 's', "Which compute should the demand training jobs use?",
  ["Serverless compute", "A compute instance per user", "An attached Kubernetes cluster", "A dedicated compute cluster"],
  "A", "Serverless compute is created and removed by the service; nobody manages clusters.", case=True, source=SERVERLESS,
  why=["No compute to manage.", "Dev VMs to manage.", "A cluster to run and patch.", "A cluster to size and manage."]),
Q('iac', 's', "Which command deploys the Bicep templates from the repository?",
  ["az deployment group create", "az ml job create", "az ml workspace provision-network", "az ml online-endpoint create"],
  "A", "Bicep files are deployed with az deployment group create.", case=True, source=FBICEP,
  why=["Deploys a Bicep file.", "Submits a training job.", "Provisions a managed network.", "Creates an endpoint from YAML."]),
Q('train', 's', "Which automated ML task type should Tailwind use for the demand model?",
  ["Forecasting", "Regression", "Classification", "Text classification"],
  "A", "AutoML has a dedicated forecasting task for time-series demand.", case=True, source=AUTOML,
  why=["Built for time series.", "Ignores time-series structure.", "Predicts categories.", "Text input only."]),
Q('rag', 's', "How should the chatbot's index be queried to meet the product-code requirement?",
  ["Hybrid search", "Vector search only", "Semantic ranker only", "Exhaustive KNN only"],
  "A", "The keyword part of hybrid search matches exact codes; vectors add meaning.", case=True, source=HYBRID,
  why=["Adds exact keyword matching.", "Can miss exact codes.", "Reranks; needs a query first.", "Still vector-only."]),
Q('geval', 's', "What should the team use to meet the pre-launch safety requirement?",
  ["The AI red teaming agent", "The fluency evaluator", "A metric alert on errors", "The model leaderboard"],
  "A", "The AI red teaming agent simulates attacks to find safety and security gaps before deployment.", case=True, source=OBS,
  why=["Simulated adversarial probing.", "Language quality only.", "Production monitoring.", "Public benchmarks only."]),
Q('models', 's', "Which deployment type suits the holiday chat traffic?",
  ["Provisioned throughput", "Global Batch", "Developer", "Data Zone Batch"],
  "A", "Provisioned deployments give reserved capacity and consistent latency for steady high volume.", case=True, source=PTU,
  why=["Reserved, predictable latency.", "Asynchronous; 24-hour target.", "Only for fine-tuned testing.", "Asynchronous; 24-hour target."]),

# ---------------- D1 workspace and compute (2)
Q('ws', 's', "Notebook VMs keep running after people go home. What is the simplest way to cut this cost?",
  ["Turn on idle shutdown for the VMs", "Replace them with GPU compute clusters", "Give users the Reader role only", "Store notebooks in a separate datastore"],
  "A", "Idle shutdown stops a compute instance after a period without activity.", source=COMPUTE,
  why=["Stops idle notebook VMs.", "Clusters cost more for this.", "Blocks their work.", "Storage doesn't stop the VM."]),
Q('ws', 's', "A user with only AzureML Data Scientist gets an authorization error when creating a compute cluster. Why?",
  ["The role excludes compute creation", "Compute clusters need the Owner role", "Clusters must be created from Bicep", "The workspace has no managed network"],
  "A", "AzureML Data Scientist excludes creating and deleting compute.", source=ROLES,
  why=["Excluded from the role.", "Compute Operator is enough.", "Not required.", "Unrelated to permissions."]),

# ---------------- D1 assets (3)
Q('assets', 's', "You want a scikit-learn training environment that Microsoft maintains and patches. What should you use?",
  ["A curated environment", "A custom conda environment", "A Docker build context", "A compute instance image"],
  "A", "Curated environments are prebuilt and maintained by Microsoft.", source=ENVS,
  why=["Maintained by Microsoft.", "You maintain it.", "You maintain it.", "Not a job environment."]),
Q('assets', 's', "Workspaces in West Europe and East US must use components from one registry with low latency. What should you do?",
  ["Add both regions to the registry", "Create one registry per workspace", "Copy components into each datastore", "Attach the registry as a compute target"],
  "A", "Registry assets are replicated to the regions listed for the registry.", source=REGISTRIES,
  why=["Replicates assets to both regions.", "Defeats a single source of truth.", "Components aren't stored this way.", "Registries aren't compute."]),
Q('assets', 's', "You need an environment from a base Docker image plus pinned Python packages. What do you supply?",
  ["A base image and a conda file", "A curated environment name only", "A requirements list in the job command", "A compute cluster with packages installed"],
  "A", "Custom environments combine a base image with a conda specification.", source=ENVS_HOW,
  why=["Image plus packages.", "No custom packages.", "Not reproducible or cached.", "Compute doesn't define software."]),

# ---------------- D1 IaC and network (2)
Q('iac', 's', "A federated credential must let only workflows on the main branch of one repo sign in. What does the credential restrict?",
  ["The subject: repo and branch", "The runner's public IP address", "The GitHub user who starts the run", "The workflow file name"],
  "A", "Federated credentials trust tokens whose subject names the repo and branch (or environment).", source=OIDC,
  why=["Subject identifies repo and ref.", "Not part of the trust.", "Not part of the trust.", "Not part of the trust."]),
Q('iac', 's', "Creating the first compute in a workspace with managed network isolation times out. What should you run first?",
  ["az ml workspace provision-network", "az ml compute connect-ssh", "az ml workspace sync-keys", "az ml environment create"],
  "A", "Provisioning the managed network ahead of time avoids the long first-compute delay.", source=MNET,
  why=["Provisions the network up front.", "Connects to a compute.", "Refreshes keys.", "Creates an environment."]),

# ---------------- D2 training (4)
Q('train', 's', "An AutoML classification job gets 50,000 rows and no validation settings. What does AutoML do?",
  ["Uses a 10% holdout", "Runs 10-fold cross-validation", "Runs 3-fold cross-validation", "Skips validation entirely"],
  "A", "Above 20,000 rows AutoML uses a train-validation split with 10% held out.", source=AUTOML,
  why=["Default above 20,000 rows.", "Used below 1,000 rows.", "Used from 1,000 to 20,000 rows.", "Validation always happens."]),
Q('train', 's', "A Bandit policy has slack_factor 0.1. The best run's AUC is 0.88 (maximize). Which runs are stopped?",
  ["Runs below 0.88 / 1.1, about 0.80", "Runs below 0.88 - 0.1, which is 0.78", "The worst 10% of runs", "Runs below the median AUC"],
  "A", "slack_factor is a ratio: the cut-off is best / (1 + slack_factor).", source=SWEEP,
  why=["Ratio-based cut-off.", "That's slack_amount.", "That's truncation selection.", "That's median stopping."]),
Q('train', 's', "You want to chart validation AUC for five finished jobs side by side without code. What should you do?",
  ["Select them in studio, then Compare", "Download each job's logs and merge them", "Re-run the jobs as one sweep", "Register each job's model first"],
  "A", "Studio's compare view charts metrics and parameters across selected jobs.", source=COMPARE,
  why=["Built-in side-by-side view.", "Manual and slow.", "Unnecessary rerun.", "Not needed to compare."]),
Q('train', 'm2', "Which two distribution types can an Azure Machine Learning command job use for distributed training? Each correct answer is a complete solution.",
  ["PyTorch", "MPI", "Hadoop MapReduce", "SQL elastic pool", "Azure Batch tasks"],
  "AB", "Command jobs support PyTorch, MPI and TensorFlow distribution.", source=DIST,
  why=["type: pytorch.", "type: mpi.", "Not supported.", "Not a training framework.", "Not a job distribution type."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "You must mark model churn version 7 as production without creating a new version. What can you change?",
  ["Its tags or description", "Its model files", "Its model type", "Its version number"],
  "A", "Registered models are immutable except description and tags.", source=MODELS,
  why=["Editable metadata.", "Needs a new version.", "Needs a new version.", "Versions don't change."]),
Q('reg', 's', "Which Responsible AI dashboard component finds data cohorts where the model makes the most errors?",
  ["Error analysis", "Fairness assessment", "Counterfactual what-if", "Causal analysis"],
  "A", "Error analysis identifies cohorts with high error rates.", source=RAI,
  why=["Finds error-heavy cohorts.", "Compares sensitive groups.", "Shows changes that flip outputs.", "Estimates treatment effects."]),
Q('reg', 's', "Why can't you build a Responsible AI dashboard for an MLflow model registered by AutoML?",
  ["AutoML MLflow models aren't supported", "The dashboard needs an online endpoint", "The model has more than 5,000 rows", "The dashboard needs a GPU cluster"],
  "A", "The dashboard doesn't support AutoML MLflow models.", source=RAI,
  why=["Documented limitation.", "Not a requirement.", "Data size is downsampled, not blocked.", "Not a requirement."]),

# ---------------- D2 deployment (4)
Q('deploy', 's', "Some scoring calls return HTTP 408. The model needs about 8 seconds per call. What should you change?",
  ["request_timeout_ms", "max_concurrent_requests_per_instance", "The endpoint's auth mode", "The mirror traffic share"],
  "A", "408 means execution exceeded request_timeout_ms.", source=TROUBLE,
  why=["Raises the per-request timeout.", "Concurrency, not timeout.", "Unrelated to timeouts.", "Unrelated to timeouts."]),
Q('deploy', 's', "Creating a deployment fails with OutOfQuota. What is a valid fix?",
  ["Request quota or pick another VM size", "Pin package versions in the conda file", "Fix the init() function of score.py", "Switch the endpoint to key authentication"],
  "A", "OutOfQuota means not enough VM, disk or endpoint quota.", source=TROUBLE,
  why=["Addresses quota.", "Fixes image builds.", "Fixes ResourceNotReady.", "Unrelated to quota."]),
Q('deploy', 's', "A deployment fails because the model can't be downloaded. Which logs should you read?",
  ["The storage-initializer container logs", "The inference server logs", "The Event Grid delivery logs", "The workspace activity log"],
  "A", "The storage initializer downloads code and model; its logs show download errors.", source=TROUBLE,
  why=["Shows model and code download.", "Shows scoring output.", "Not involved.", "Shows control-plane operations."]),
Q('deploy', 's', "Ten thousand images must be scored once a week; nobody waits for the results. Which endpoint type fits?",
  ["Batch endpoint", "Managed online endpoint", "Kubernetes online endpoint", "Local endpoint"],
  "A", "Batch endpoints run asynchronous scoring jobs over files on a cluster.", source=BATCH,
  why=["Async scoring of many files.", "Real-time, always on.", "Real-time, always on.", "For testing only."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "A model gets about 200 requests a day. How often should its monitor run?",
  ["Weekly", "Every hour", "Every minute", "Every request"],
  "A", "Low traffic needs a longer window to collect enough data; daily is for heavy traffic.", source=MON,
  why=["Enough data per window.", "Too little data per window.", "Too little data per window.", "Monitors run on schedules."]),
Q('mon', 's', "A deployment workflow must start whenever a new model version is registered. Which event should trigger it?",
  ["ModelRegistered", "RunCompleted", "ModelDeployed", "DatasetDriftDetected"],
  "A", "Event Grid publishes ModelRegistered when a model version is registered.", source=EVENTS,
  why=["Raised on registration.", "Raised when a run ends.", "Raised after deployment.", "Raised by drift monitors."]),
Q('mon', 'yn', "For each statement about model monitoring, select Yes if it is true.",
  ["Data drift can use the Population Stability Index.", "Out-of-bounds rate uses ranges from the reference data.", "Monitoring works with allow only approved outbound isolation."],
  "YYN", "PSI is a drift metric; out-of-bounds uses reference ranges; approved-outbound isn't supported.", source=MON,
  why=["PSI is supported.", "Ranges come from reference data.", "Listed as a limitation."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "A platform engineer must create projects and model deployments but shouldn't build agents. Which role fits best?",
  ["Foundry Account Owner", "Foundry User", "Foundry Agent Consumer", "Foundry Project Manager"],
  "A", "Account Owner creates resources and projects and manages models but can't build.", source=FRBAC,
  why=["Admin without build rights.", "Can't create projects.", "Can only call agents.", "Can't manage models."]),
Q('fdy', 's', "Public access to the Foundry resource is restricted. Azure AI Search must still reach it. What allows this?",
  ["The trusted services exception with managed identity", "A shared access signature from the resource", "A public IP rule for the search service", "The Foundry Agent Consumer role for search"],
  "A", "Azure AI Search is a trusted service that can reach a restricted Foundry resource with managed identity.", source=FPL,
  why=["Documented trusted-service path.", "Not used by Foundry.", "Search has no fixed IP.", "Not how service access works."]),
Q('fdy', 's', "You deployed agents without network injection and now need agent egress through your virtual network. What must you do?",
  ["Redeploy with a delegated subnet", "Add a subnet to the existing setup", "Enable a service endpoint on the resource", "Assign Foundry Owner to the agents"],
  "A", "Outbound injection can't be added to an existing deployment; you must redeploy.", source=FPL,
  why=["Required approach.", "Not supported after deployment.", "Not the agent egress path.", "Roles don't route traffic."]),
Q('fdy', 's', "Agents must read files in a storage account without keys. Which identity and role should you configure?",
  ["Grant Storage Blob Data Reader to Foundry", "Developer accounts with Storage Account Contributor", "Storage key saved in the agent instructions", "Foundry identity with Owner on the subscription"],
  "A", "Grant the Foundry managed identity a data role on the storage account.", source=FRBAC,
  why=["Least privilege, no keys.", "Wrong identity and too broad.", "Exposes a secret.", "Far too broad."]),

# ---------------- D3 model deployment (4)
Q('models', 's', "Developers need a chat model with the highest default quota and no residency rules. Which type should you deploy?",
  ["Global Standard", "Standard", "Regional Provisioned", "Data Zone Standard"],
  "A", "Global Standard has the highest default quota and processes in any region.", source=FDTYPES,
  why=["Highest default quota.", "Lower quota; geography-bound.", "Reserved, billed hourly.", "Zone-bound; lower quota."]),
Q('models', 's', "Data must be processed within the Azure geography of the resource, with pay-per-token billing. Which type fits?",
  ["Standard", "Global Standard", "Global Batch", "Global Provisioned"],
  "A", "Standard keeps processing within the geography and bills per token.", source=FDTYPES,
  why=["Geography-bound, per token.", "Any region.", "Any region, async.", "Any region, reserved."]),
Q('models', 's', "You are choosing a model for a code-review assistant. Which leaderboard view helps most?",
  ["The coding scenario ranking", "The safety attack success rate", "The cheapest model by cost", "The fastest model by latency"],
  "A", "Scenario leaderboards rank models for specific tasks such as coding.", source=FBENCH,
  why=["Task-specific ranking.", "Safety, not task quality.", "Cost alone ignores quality.", "Speed alone ignores quality."]),
Q('models', 's', "To save money, a team plans to delete its provisioned deployment each night and recreate it each morning. What is the risk?",
  ["Capacity may be gone by morning", "Billing continues while it is deleted", "Model versions reset to the default", "Reservations block the recreation"],
  "A", "Scaling provisioned capacity down and up is discouraged because capacity may not be available again.", source=PTU,
  why=["Documented risk.", "Billing stops at deletion.", "Not the main risk.", "Reservations don't block deployments."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "The chatbot invents product specifications. Which prompt change reduces this most?",
  ["Answer only from the manual text", "Raise the temperature for variety", "Remove the system message entirely", "Ask for longer and more detailed answers"],
  "A", "Grounding the model in supplied context and telling it to use only that context reduces fabrication.", source=PROMPT,
  why=["Grounds answers in sources.", "Increases randomness.", "Removes guidance.", "More room to invent."]),
Q('prompt', 's', "A prompt change must not reach production unless it passes quality checks. How should the workflow work?",
  ["Evaluate every pull request before merge", "Editors change production prompts directly", "Changes are tested after users complain", "Each developer keeps a private prompt copy"],
  "A", "Prompts as code: open a pull request, run automated evaluation, merge only when it passes.", source=PVER,
  why=["Gated by evaluation.", "No review or tests.", "Too late.", "No single source of truth."]),
Q('prompt', 's', "A multi-step reasoning task often gets the final answer wrong. Which technique should you try?",
  ["Ask for step-by-step reasoning", "Reduce the prompt to one short line", "Repeat the question three times", "Remove all examples from the prompt"],
  "A", "Breaking the task down and asking for step-by-step reasoning often improves accuracy.", source=PROMPT,
  why=["Encourages structured reasoning.", "Removes needed context.", "Adds noise, not reasoning.", "Removes useful guidance."]),

# ---------------- D4 evaluation (3)
Q('geval', 's', "You need a strict groundedness check without deploying a judge model. Which evaluator should you use?",
  ["Groundedness Pro", "Groundedness", "Relevance", "Similarity"],
  "A", "Groundedness Pro uses Azure AI Content Safety and needs no model deployment.", source=EVALS,
  why=["No deployment needed.", "Needs a judge deployment.", "Needs a judge deployment.", "Needs a judge deployment."]),
Q('geval', 's', "A violence evaluator returns a score of 5 with default settings. What is the result?",
  ["Fail; above the threshold of 3", "Pass, because 5 is below 7", "Pass, because 5 is the medium level", "Fail, because any score above 0 fails"],
  "A", "Safety scores pass at or below the default threshold of 3.", source=SAFETY,
  why=["Above threshold 3.", "The threshold is 3, not 7.", "Medium (4–5) fails.", "Scores up to 3 pass."]),
Q('geval', 's', "You already have 500 logged query and response pairs. Which cloud evaluation approach fits?",
  ["Evaluate the query-response dataset", "Send the queries to a target agent", "Run the AI red teaming agent", "Fine-tune a judge model first"],
  "A", "With existing pairs you evaluate the dataset directly; a target is for generating new responses.", source=CLOUDEVAL,
  why=["Scores existing pairs.", "Generates new responses.", "Adversarial testing.", "Not needed."]),

# ---------------- D4 observability (3)
Q('obs', 's', "Which metric shows latency for streaming requests on a provisioned deployment?",
  ["TimeToResponse", "TotalTokens", "ModelAvailabilityRate", "ProvisionedConsumedTokens"],
  "A", "TimeToResponse measures latency for streaming requests on PTU deployments.", source=FMON,
  why=["Latency metric.", "Token count.", "Server error share.", "Token count."]),
Q('obs', 's', "An operator must create diagnostic settings on the Foundry resource. Which role is enough?",
  ["Monitoring Contributor", "Monitoring Reader", "Foundry User", "Cost Management Reader"],
  "A", "Configuring diagnostic settings needs Monitoring Contributor or equivalent.", source=FMON,
  why=["Can configure monitoring.", "Read only.", "Project build role.", "Cost data only."]),
Q('obs', 's', "Token usage for a new agent shows in minutes, but the cost view is empty. What is the likely reason?",
  ["Cost lags by 8 to 24 hours", "Cost views need Foundry Owner", "Agents are never billed", "Tags must be added by hand first"],
  "A", "Usage appears quickly; cost lags by 8–24 hours.", source=COST,
  why=["Documented delay.", "Cost needs Azure cost roles.", "Agent usage is billed.", "Model charges are tagged automatically."]),

# ---------------- D5 RAG (3)
Q('rag', 's', "Long manuals are embedded as single vectors and some text is lost. What is the cause?",
  ["Input past the limit is cut", "Hybrid search drops long documents", "The semantic ranker deletes text", "RRF ignores long documents"],
  "A", "Embedding models cap input length (8,191 tokens for text-embedding-3-small); extra text is cut.", source=CHUNK,
  why=["Truncation at the model limit.", "Not how hybrid works.", "It reranks; nothing is deleted.", "RRF ranks results only."]),
Q('rag', 's', "You switch the index to a different embedding model. What else must you do?",
  ["Re-embed and re-index every document", "Only change the query vectorizer", "Only raise the k value", "Only enable the semantic ranker"],
  "A", "Query and document vectors must come from the same model, so documents must be re-embedded.", source=VQUERY,
  why=["Vectors must match.", "Documents stay on the old model.", "Doesn't fix mismatched vectors.", "Doesn't fix mismatched vectors."]),
Q('rag', 's', "A hybrid query includes orderby on a date field, and relevance looks random. Why?",
  ["The sort overrides relevance order", "Dates can't be used in hybrid search", "RRF needs a numeric field to sort", "The vector field lacks a filter"],
  "A", "orderby replaces relevance ordering, including BM25 and similarity.", source=HYBRID,
  why=["Sort wins over relevance.", "Dates are fine in filters.", "RRF doesn't need a sort.", "Filters don't set ranking."]),

# ---------------- D5 fine-tuning (3)
Q('ft', 's', "Which format should supervised fine-tuning data use for a chat model?",
  ["JSONL with a messages array per line", "CSV with prompt and answer columns", "Parquet with one column per role", "Plain text with one turn per line"],
  "A", "Chat fine-tuning uses JSONL lines with system, user and assistant messages.", source=FTHOW,
  why=["Required chat format.", "Not accepted.", "Not accepted.", "Not accepted."]),
Q('ft', 's', "A fine-tuning job produced several checkpoints. Which should you deploy?",
  ["The best one on validation", "Always the final checkpoint", "Always the first checkpoint", "The one with the largest file"],
  "A", "Compare checkpoints on validation and held-out tasks; the latest isn't always best.", source=FTHOW,
  why=["Chosen by evidence.", "May be overfitted.", "Usually undertrained.", "Size isn't quality."]),
Q('ft', 's', "You generate synthetic Q&A data in Foundry. How many examples can one job create?",
  ["Between 50 and 1,000", "Between 1 and 10", "Exactly 10,000", "Unlimited per job"],
  "A", "Data generation jobs create 50 to 1,000 examples.", source=SYNTH,
  why=["Documented range.", "Below the minimum.", "Above the maximum.", "There is a maximum."]),
]
