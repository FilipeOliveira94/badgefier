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
  ["Serverless compute", "A managed online endpoint", "Foundry managed compute", "Serverless Spark compute"],
  "A", "Serverless compute is created, scaled and removed by the service, so nobody manages a cluster. Serverless Spark needs no cluster management either, but it runs only Spark code.", case=True, source=SERVERLESS,
  why=["No compute to manage.", "It serves predictions; no training job runs there.", "It hosts deployed models, not training jobs.", "It runs Spark jobs and notebooks, not automated ML jobs."]),
Q('iac', 's', "Which command deploys the Bicep templates from the repository?",
  ["az deployment group create", "az deployment group what-if", "az bicep build", "az deployment group validate"],
  "A", "Bicep files are deployed with az deployment group create. The validate and what-if commands are useful checks before it, but neither changes any resource.", case=True, source=FBICEP,
  why=["Deploys a Bicep file.", "Previews the changes without making them.", "Turns Bicep into JSON; it creates no resources.", "Checks that the template is valid; it creates nothing."]),
Q('train', 's', "Which automated ML task type should Tailwind use for the demand model?",
  ["Forecasting", "Regression", "Classification", "Text classification"],
  "A", "AutoML has a dedicated forecasting task for time-series demand.", case=True, source=AUTOML,
  why=["Built for time series.", "Ignores time-series structure.", "Predicts categories.", "Text input only."]),
Q('rag', 's', "How should the chatbot's index be queried to meet the product-code requirement?",
  ["Hybrid search", "Vector search only", "Semantic ranker only", "Exhaustive KNN only"],
  "A", "The keyword part of hybrid search matches exact codes; vectors add meaning.", case=True, source=HYBRID,
  why=["Adds exact keyword matching.", "Can miss exact codes.", "Reranks; needs a query first.", "Still vector-only."]),
Q('geval', 's', "What should the team use to meet the pre-launch safety requirement?",
  ["The AI red teaming agent", "The indirect attack evaluator", "Continuous evaluation of its chats", "Prompt Shields in its guardrail"],
  "A", "The AI red teaming agent simulates attacks to find safety and security gaps before deployment. Its scans report how many attacks succeed.", case=True, source=OBS,
  why=["Simulated adversarial probing.", "Scores the responses you give it; it makes no attacks.", "Scores real conversations, so only after launch.", "Blocks attacks at runtime; it doesn't send any."]),
Q('models', 's', "Which deployment type suits the holiday chat traffic?",
  ["Provisioned throughput", "Global Batch", "Global Standard", "Data Zone Standard"],
  "A", "Provisioned deployments give reserved capacity and more consistent latency, which suits steady high volume. Standard types are best effort, and batch answers within 24 hours.", case=True, source=PTU,
  why=["Reserved, predictable latency.", "Asynchronous; 24-hour target.", "The usual start, but latency can vary under high load.", "Shared capacity; latency can vary under high load."]),

# ---------------- D1 workspace and compute (2)
Q('ws', 's', "Notebook VMs keep running after people go home. What is the simplest way to cut this cost?",
  ["Turn on idle shutdown for the VMs", "Set the minimum nodes of each VM to 0", "Stop the kernel of each open notebook", "Lower idle_time_before_scale_down"],
  "A", "Idle shutdown stops a compute instance after a period without activity. Scaling down to zero nodes is the counterpart for compute clusters.", source=COMPUTE,
  why=["Stops idle notebook VMs.", "A compute cluster setting; an instance is one node.", "It ends the code, but the VM keeps running.", "A compute cluster setting, not one of instances."]),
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
  ["Add both regions to the registry", "Give both workspaces a private endpoint", "Give both the AzureML Registry User role", "Turn on geo-redundant storage for it"],
  "A", "Registry assets are replicated to every region in the registry's list, so each workspace reads a copy nearby.", source=REGISTRIES,
  why=["Replicates assets to both regions.", "It makes the path private; the assets stay in one region.", "It gives access, but moves no asset closer.", "A copy for disasters; workspaces don't read from it."]),
Q('assets', 's', "An environment must start from your company's Docker image and add Python packages with fixed versions. What do you put in its YAML definition?",
  ["A base image and a conda file", "A base image and an inference_config", "A build context and a conda file", "A base image and a requirements.txt file"],
  "A", "With image and conda_file, Azure Machine Learning builds the conda environment on top of your image. A requirements.txt would need a Dockerfile that installs it.", source=ENVS_HOW,
  why=["Image plus packages.", "It sets the routes of a scoring container, not packages.", "conda_file works only together with image, not with build.", "The YAML has no field for a requirements file."]),

# ---------------- D1 IaC and network (2)
Q('iac', 's', "A federated credential in Azure is meant for releases of one GitHub repository. Now workflows started by any pull request can use it, too. Which part of the credential do you correct?",
  ["The subject: repo and branch", "The issuer: who signs the token", "The audience: who it is for", "The client ID: which app signs in"],
  "A", "A federated credential trusts tokens whose subject names a repository plus a branch, tag, environment or pull request. Issuer and audience are the same for all GitHub workflows.", source=OIDC,
  why=["Subject identifies repo and ref.", "Always GitHub's own token service.", "The same value for every GitHub workflow.", "It names the Azure identity, not the workflow."]),
Q('iac', 's', "Creating the first compute in a workspace with managed network isolation times out. What should you run first?",
  ["az ml workspace provision-network", "az network vnet create", "az ml workspace outbound-rule set", "az ml workspace diagnose"],
  "A", "The managed network is created together with the first compute, which can take about 30 minutes. Provisioning it ahead of time avoids that delay.", source=MNET,
  why=["Provisions the network up front.", "Creates a network of your own, not the managed one.", "Adds a rule; the network is still created later.", "Reports setup problems; it creates no network."]),

# ---------------- D2 training (4)
Q('train', 's', "An AutoML classification job gets 50,000 rows and no validation settings. What does AutoML do?",
  ["Uses a 10% holdout", "Runs 10-fold cross-validation", "Runs 3-fold cross-validation", "Skips validation entirely"],
  "A", "Above 20,000 rows AutoML uses a train-validation split with 10% held out.", source=AUTOML,
  why=["Default above 20,000 rows.", "Used below 1,000 rows.", "Used from 1,000 to 20,000 rows.", "Validation always happens."]),
Q('train', 's', "A Bandit policy has slack_factor 0.1. The best run's AUC is 0.88 (maximize). Which runs are stopped?",
  ["Runs below 0.88 / 1.1, about 0.80", "Runs below 0.88 - 0.1, which is 0.78", "The worst 10% of runs", "Runs below the median AUC"],
  "A", "slack_factor is a ratio: the cut-off is best / (1 + slack_factor).", source=SWEEP,
  why=["Ratio-based cut-off.", "That's slack_amount.", "That's truncation selection.", "That's median stopping."]),
Q('train', 's', "Five finished jobs logged their validation AUC. A manager who writes no code wants one chart with all five. What should they do?",
  ["Select them in studio, then Compare", "Load the runs with mlflow.search_runs()", "Add them to one Responsible AI dashboard", "Open the Metrics tab of each job"],
  "A", "The studio's compare view charts metrics and parameters of the selected jobs together.", source=COMPARE,
  why=["Built-in side-by-side view.", "It gives a table in Python, so it needs code.", "Each dashboard examines one model, not several jobs.", "Shows one job at a time."]),
Q('train', 'm2', "Which two values does an Azure Machine Learning command job accept as the type of its distribution? Each correct answer is a complete solution.",
  ["PyTorch", "MPI", "DeepSpeed", "InfiniBand", "NCCL"],
  "AB", "Command jobs accept the types pytorch, mpi, tensorflow and ray. DeepSpeed training is started with the PyTorch or MPI type.", source=DIST,
  why=["type: pytorch.", "type: mpi.", "A library that runs with the PyTorch or MPI type.", "The fast network between some GPU VMs.", "A communication backend that PyTorch uses between GPUs."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "You must mark model churn version 7 as production without creating a new version. What can you change?",
  ["Its tags or description", "Its name, to churn-production", "Its path, to a production folder", "Its version, to 7-production"],
  "A", "Registered models are immutable except description and tags.", source=MODELS,
  why=["Editable metadata.", "A new name means a new registered model.", "Other files need a new version.", "A version can't be changed after registration."]),
Q('reg', 's', "Which Responsible AI dashboard component finds data cohorts where the model makes the most errors?",
  ["Error analysis", "Fairness assessment", "Counterfactual what-if", "Causal analysis"],
  "A", "Error analysis identifies cohorts with high error rates.", source=RAI,
  why=["Finds error-heavy cohorts.", "Compares sensitive groups.", "Shows changes that flip outputs.", "Estimates treatment effects."]),
Q('reg', 's', "Why can't you build a Responsible AI dashboard for an MLflow model registered by AutoML?",
  ["AutoML MLflow models aren't supported", "The dashboard needs an online endpoint", "The model has more than 5,000 rows", "The dashboard needs a GPU cluster"],
  "A", "The dashboard doesn't support AutoML MLflow models.", source=RAI,
  why=["Documented limitation.", "Not a requirement.", "Data size is downsampled, not blocked.", "Not a requirement."]),

# ---------------- D2 deployment (4)
Q('deploy', 's', "Some scoring calls to a managed online deployment return HTTP 408. The logs show that the model needs about 8 seconds for these inputs. What should you change?",
  ["request_timeout_ms", "max_concurrent_requests_per_instance", "instance_count", "liveness_probe timeout"],
  "A", "408 means that a call ran longer than request_timeout_ms, which is 5 seconds by default. More instances or more concurrency don't make a single call faster.", source=TROUBLE,
  why=["Raises the per-request timeout.", "Concurrency, not timeout.", "More instances take more calls; each still needs 8 seconds.", "It covers health checks, not scoring calls."]),
Q('deploy', 's', "Creating a deployment fails. It needs 8 cores, and the subscription has only 4 left for this VM family. What is a valid fix?",
  ["Request quota or pick another VM size", "Buy an Azure reservation for that VM size", "Try it again at a quieter time of day", "Set the deployment's traffic to 0 first"],
  "A", "The error is OutOfQuota: a limit of your subscription is reached, here for cores. Retrying later is the advice for another error, missing capacity in the region.", source=TROUBLE,
  why=["Addresses quota.", "A price discount; it adds no quota.", "That can help when a region lacks capacity, not quota.", "Its VMs count against quota without traffic, too."]),
Q('deploy', 's', "A deployment fails because the model can't be downloaded. Which logs should you read?",
  ["The storage-initializer container logs", "The inference server logs", "The Event Grid delivery logs", "The workspace activity log"],
  "A", "The storage initializer downloads code and model; its logs show download errors.", source=TROUBLE,
  why=["Shows model and code download.", "Shows scoring output.", "Not involved.", "Shows control-plane operations."]),
Q('deploy', 's', "Every Sunday, ten thousand new product images land in Blob Storage, and your own model must score them. On other days the solution should cost no compute. Which endpoint type fits?",
  ["Batch endpoint", "Managed online endpoint", "Kubernetes online endpoint", "Serverless API endpoint"],
  "A", "A batch endpoint starts a job when it is invoked, and its cluster can scale to zero afterwards. Online endpoints can't scale to zero.", source=BATCH,
  why=["Async scoring of many files.", "Real-time, always on.", "Its deployments hold resources on the cluster all week.", "Serves models from the catalog, not your own model."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "A model gets about 200 requests a day. How often should its monitor run?",
  ["Weekly", "Every hour", "After each drift alert", "Every day"],
  "A", "Low traffic needs a longer window to collect enough data; daily is for heavy traffic.", source=MON,
  why=["Enough data per window.", "Too little data per window.", "The monitor itself raises the alerts.", "Fits heavy traffic; 200 rows say little."]),
Q('mon', 's', "Most training jobs of a team end without a useful model. A test workflow must start for each model version that a data scientist decides to keep in the workspace. Which event should trigger it?",
  ["ModelRegistered", "RunCompleted", "ModelDeployed", "RunStatusChanged"],
  "A", "Event Grid publishes ModelRegistered when a model version is registered. RunCompleted fires for every finished job, also for those without a model worth keeping.", source=EVENTS,
  why=["Raised on registration.", "Raised when a run ends.", "Raised after deployment.", "Raised when a job changes state, model or not."]),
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
  ["Grant Storage Blob Data Reader to Foundry", "Grant Storage Blob Data Reader to each user", "Grant Storage Blob Delegator to Foundry", "Grant Reader on the account to Foundry"],
  "A", "Give the Foundry managed identity a data role on the storage account. Reader sounds right, but it covers the account's settings, not its blobs.", source=FRBAC,
  why=["Least privilege, no keys.", "The agents read with Foundry's identity, not the user's.", "Only creates keys for SAS tokens; it reads no files.", "Shows the account's settings, not the files in it."]),

# ---------------- D3 model deployment (4)
Q('models', 's', "Developers need a chat model with the highest default quota and no residency rules. Which type should you deploy?",
  ["Global Standard", "Standard", "Regional Provisioned", "Data Zone Standard"],
  "A", "Global Standard has the highest default quota and processes in any region.", source=FDTYPES,
  why=["Highest default quota.", "Lower quota; geography-bound.", "Reserved, billed hourly.", "Zone-bound; lower quota."]),
Q('models', 's', "Data must be processed within the Azure geography of the resource, with pay-per-token billing. Which type fits?",
  ["Standard", "Global Standard", "Data Zone Standard", "Regional Provisioned"],
  "A", "Standard keeps processing within the geography and bills per token. Data Zone Standard bills the same way, but a data zone covers more than one geography.", source=FDTYPES,
  why=["Geography-bound, per token.", "Any region.", "Per token, but processed anywhere in the data zone.", "Stays in the geography, but bills reserved units."]),
Q('models', 's', "An assistant must find mistakes in developers' pull requests. Which leaderboard view should you start with when you choose its model?",
  ["The coding scenario ranking", "The quality index ranking", "The math scenario ranking", "The throughput ranking"],
  "A", "Scenario leaderboards rank models for one kind of task. The quality index averages reasoning, coding, math and knowledge.", source=FBENCH,
  why=["Task-specific ranking.", "An average over many kinds of task.", "A scenario ranking, but for another kind of task.", "Shows speed, not how well a model does this task."]),
Q('models', 's', "To save money, a team plans to delete its provisioned deployment each night and recreate it each morning. What is the risk?",
  ["Capacity may be gone by morning", "Billing continues while it is deleted", "Model versions reset to the default", "Reservations block the recreation"],
  "A", "Scaling provisioned capacity down and up is discouraged because capacity may not be available again.", source=PTU,
  why=["Documented risk.", "Billing stops at deletion.", "Not the main risk.", "Reservations don't block deployments."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "The chatbot gets the right pages of the manuals, yet it sometimes invents weights and sizes. Which prompt change reduces this most?",
  ["Answer only from the manual text", "Repeat the question at the end", "Describe its role as a product expert", "Add three sample answers to copy"],
  "A", "Grounding the model in supplied text and telling it to use only that text reduces invented facts.", source=PROMPT,
  why=["Grounds answers in sources.", "It keeps the question in focus, not the source.", "An expert role doesn't limit it to the manuals.", "It shows the style, not where facts must come from."]),
Q('prompt', 's', "A prompt change went live last week and made the answers worse. Users noticed it first. What should the workflow do so that such a change is found before it goes live?",
  ["Evaluate every pull request before merge", "Evaluate the main branch every night after merges", "Run continuous evaluation on live conversations", "Ask two colleagues to approve every pull request"],
  "A", "Prompts as code: open a pull request, run automated evaluation, and merge only when it passes. Continuous evaluation comes on top, after the release.", source=PVER,
  why=["Gated by evaluation.", "A bad change can reach production before the night.", "Scores what users already get.", "People read the text; nobody measures the answers."]),
Q('prompt', 's', "A small chat model must work out a price after two discounts and a tax. It answers with a single number, which is often wrong. Which prompt change helps most?",
  ["Ask for step-by-step reasoning", "Ask for the number as JSON", "Repeat the task at the end of the prompt", "Tell it that it is an accountant"],
  "A", "When the model writes out each step, the final number is more often right. Reasoning models do this on their own.", source=PROMPT,
  why=["Encourages structured reasoning.", "Changes the format of the number, not how it is found.", "The model already does the task, but too quickly.", "A role changes the tone more than the calculation."]),

# ---------------- D4 evaluation (3)
Q('geval', 's', "You need a strict groundedness check without deploying a judge model. Which evaluator should you use?",
  ["Groundedness Pro", "Groundedness", "Relevance", "Similarity"],
  "A", "Groundedness Pro uses Azure AI Content Safety and needs no model deployment.", source=EVALS,
  why=["No deployment needed.", "Needs a judge deployment.", "Needs a judge deployment.", "Needs a judge deployment."]),
Q('geval', 's', "A violence evaluator returns a score of 5 with default settings. What is the result?",
  ["Fail; above the threshold of 3", "Pass, because 5 is below 7", "Pass, because 5 is the medium level", "Fail, because any score above 0 fails"],
  "A", "Safety scores pass at or below the default threshold of 3.", source=SAFETY,
  why=["Above threshold 3.", "The threshold is 3, not 7.", "Medium (4–5) fails.", "Scores up to 3 pass."]),
Q('geval', 's', "A JSONL file holds 500 questions from last month with the answers that users got. You want to score exactly these answers. Which cloud evaluation approach fits?",
  ["Evaluate the query-response dataset", "Send the queries to a target agent", "Evaluate stored responses by their IDs", "Evaluate the traces of the agent"],
  "A", "With existing pairs you evaluate the dataset directly. A target would answer the questions again, and you would score those new answers.", source=CLOUDEVAL,
  why=["Scores existing pairs.", "Generates new responses.", "The file has the text of the answers, but no IDs.", "Needs traces in Application Insights, not a file."]),

# ---------------- D4 observability (3)
Q('obs', 's', "Users of a streaming chat wait too long before the first words appear. Its model runs on a provisioned deployment. Which metric shows this delay?",
  ["TimeToResponse", "NormalizedTimeBetweenTokens", "ProvisionedUtilization", "TokensCacheMatchRate"],
  "A", "TimeToResponse is the recommended latency measure for streaming requests: the time until the first response appears.", source=FMON,
  why=["Latency metric.", "Shows how fast the text flows once it has started.", "Shows how full the deployment is, not the waiting time.", "Shows how much of the prompts came from the cache."]),
Q('obs', 's', "An operator must create diagnostic settings on the Foundry resource. Which role is enough?",
  ["Monitoring Contributor", "Monitoring Reader", "Foundry User", "Cost Management Reader"],
  "A", "Configuring diagnostic settings needs Monitoring Contributor or equivalent.", source=FMON,
  why=["Can configure monitoring.", "Read only.", "Project build role.", "Cost data only."]),
Q('obs', 's', "Token usage for a new agent shows in minutes, but the cost view is empty. What is the likely reason?",
  ["Cost lags by 8 to 24 hours", "Cost views need Foundry Owner", "Agents are never billed", "Tags must be added by hand first"],
  "A", "Usage appears quickly; cost lags by 8–24 hours.", source=COST,
  why=["Documented delay.", "Cost needs Azure cost roles.", "Agent usage is billed.", "Model charges are tagged automatically."]),

# ---------------- D5 RAG (3)
Q('rag', 's', "Each manual is embedded as one vector. Searches find topics from the first chapters, but never from the last ones. What is the cause?",
  ["Input past the limit is cut", "Quantization removes the last values", "HNSW searches only a part of each vector", "The value of k is too low for long texts"],
  "A", "Embedding models cap the input length, 8,191 tokens for text-embedding-3-small, and the rest is cut. Chunking keeps every part of a manual searchable.", source=CHUNK,
  why=["Truncation at the model limit.", "It makes every value smaller; no chapter is lost.", "It skips some vectors, never a part of one.", "k limits the number of results, not the text read."]),
Q('rag', 's', "You point the index's vectorizer to another embedding model with the same number of dimensions. Queries still run, but the results make no sense. What must you do?",
  ["Re-embed and re-index every document", "Re-embed only the documents added from now on", "Rebuild the HNSW graph from the stored vectors", "Change the similarity metric to dotProduct"],
  "A", "Query and document vectors must come from the same model, even when their length is the same. So every document must be embedded again.", source=VQUERY,
  why=["Vectors must match.", "Older vectors still come from the old model.", "The graph would hold the same old vectors.", "Vectors of two models can't be compared by any metric."]),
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
  ["The best one on validation", "Always the final checkpoint", "Always the first checkpoint", "The one with the lowest training loss"],
  "A", "Compare checkpoints on validation metrics and held-out tasks. The latest one, or the one with the lowest training loss, may be overfitted.", source=FTHOW,
  why=["Chosen by evidence.", "May be overfitted.", "Usually undertrained.", "It may just have memorized the training data."]),
Q('ft', 's', "You generate synthetic Q&A data in Foundry. How many examples can one job create?",
  ["Between 50 and 1,000", "Between 1 and 10", "Exactly 10,000", "Unlimited per job"],
  "A", "Data generation jobs create 50 to 1,000 examples.", source=SYNTH,
  why=["Documented range.", "Below the minimum.", "Above the maximum.", "There is a maximum."]),
]
