from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 8"
CASE_NAME = "Proseware Legal"
CASE = """
**Overview.** Proseware Legal classifies incoming legal documents and is building a contract review agent.

**Existing environment.**
- 40,000 labelled documents (text and document type) are registered as an MLTable data asset.
- Infrastructure is deployed with Bicep from GitHub Actions. The team already has a user-assigned managed identity for automation.
- The contract agent will use a fine-tuned chat model in a Foundry resource in Germany West Central.
- A test set of 300 contracts lists the issues a lawyer expects the agent to find in each one.

**Requirements.**
- The document classifier must be built with the least custom code.
- GitHub workflows must sign in to Azure without any stored secret, using the existing identity.
- Fine-tuning data and training must stay in the resource's region.
- Each new fine-tuned model must be tried for a day before any production deployment, at the lowest cost.
- Operations must be alerted when the agent's model deployment starts returning server errors.
- Releases must show whether the agent finds every issue the lawyer expected.
"""

QS = [
# ---------------- case study (6)
Q('train', 's', "Which approach builds the document classifier with the least custom code?",
  ["AutoML text classification", "A custom PyTorch training script", "A sweep over a hand-written model", "A distributed MPI training job"],
  "A", "AutoML supports NLP text classification and searches models for you.", case=True, source=AUTOML,
  why=["Least code.", "Most code.", "Still hand-written.", "Most complex."]),
Q('iac', 's', "How should the workflows sign in to Azure?",
  ["OIDC with a federated credential", "A client secret for the managed identity in GitHub", "An Azure storage SAS token in GitHub secrets", "A personal account's password in GitHub secrets"],
  "A", "A user-assigned managed identity can hold a federated credential for GitHub OIDC.", case=True, source=GHA,
  why=["No stored secret.", "Managed identities have no client secrets.", "Not an Azure sign-in.", "Insecure and stored."]),
Q('ft', 's', "Which training type meets the data location requirement?",
  ["Standard", "Global", "Developer", "Global Batch"],
  "A", "Standard training runs in the resource's region with data residency.", case=True, source=FTC,
  why=["In-region with residency.", "Data copied elsewhere.", "No residency guarantee.", "Not a training type."]),
Q('ft', 's', "Which deployment should be used for the one-day trial of each fine-tuned model?",
  ["Developer", "Standard", "Global Standard", "Provisioned"],
  "A", "Developer deployments last 24 hours with no hosting fee.", case=True, source=FTC,
  why=["Cheapest; lasts a day.", "Adds hosting charges.", "Production deployment.", "Reserved capacity billing."]),
Q('obs', 's', "Which metric should the alert use?",
  ["ModelAvailabilityRate", "TotalTokens", "TokensCacheMatchRate", "NormalizedTimeBetweenTokens"],
  "A", "ModelAvailabilityRate drops when server errors (HTTP 500 and above) occur.", case=True, source=FMON,
  why=["Tracks server errors.", "Token volume.", "Cache hits.", "Generation speed."]),
Q('geval', 's', "Which evaluator measures the release requirement?",
  ["Response completeness", "Groundedness", "Fluency", "Relevance"],
  "A", "Response completeness checks coverage of the expected ground truth.", case=True, source=RAGEVAL,
  why=["Recall of expected issues.", "No invention; not coverage.", "Language quality.", "On-topic, not complete."]),

# ---------------- D1 workspace and compute (3)
Q('ws', 's', "Can a user with only AzureML Data Scientist create an online endpoint in the workspace?",
  ["Yes, the role allows it", "No, it needs Compute Operator", "No, it needs Owner", "Only with a registry role"],
  "A", "Data Scientist can do everything except create or delete compute and change the workspace.", source=ROLES,
  why=["Allowed.", "Compute only.", "Not needed.", "Unrelated."]),
Q('ws', 's', "Which storage service can you register as an Azure Machine Learning datastore?",
  ["ADLS Gen2", "Azure Key Vault", "Azure Container Registry", "Application Insights"],
  "A", "Datastores reference Blob, ADLS Gen2 or Azure Files storage.", source=DATA,
  why=["Supported storage.", "Secret store.", "Image store.", "Telemetry store."]),
Q('ws', 's', "Several users need their own notebook environment. What should you create?",
  ["A compute instance each", "One shared compute instance", "One serverless job per user", "One batch endpoint per user"],
  "A", "Compute instances are single-user development VMs.", source=COMPUTE,
  why=["Single-user design.", "Instances aren't shared.", "Jobs aren't notebooks.", "Scoring only."]),

# ---------------- D1 assets (3)
Q('assets', 's', "A pipeline should keep using component version 2 even after version 3 is registered. How should it reference the component?",
  ["By name and version 2", "By name only", "By label latest", "By its code folder"],
  "A", "Pinning a version keeps pipelines stable when new versions arrive.", source=COMPONENT,
  why=["Fixed version.", "Resolves to a default.", "Moves to version 3.", "Not a registered reference."]),
Q('assets', 's', "Who can create a new registry resource?",
  ["A Contributor or Owner", "Any AzureML Registry User", "Any AzureML Data Scientist", "Any workspace Reader"],
  "A", "Registry User manages assets only; use Contributor or Owner for the registry itself.", source=ROLES,
  why=["Can create registries.", "Assets only.", "Workspace role.", "Read only."]),
Q('assets', 's', "A team edits a conda file for environment train-env version 4 and re-registers it. What do jobs that pinned version 4 get?",
  ["The original version 4", "The edited packages", "A build failure", "The newest version"],
  "A", "Environment versions are immutable; the change becomes a new version.", source=ENVS,
  why=["Version 4 never changes.", "That's a new version.", "Nothing breaks.", "Pinned jobs don't move."]),

# ---------------- D1 IaC and network (2)
Q('iac', 's', "A Bicep deployment is run twice with the same parameters. What is the result?",
  ["Resources match the template", "Resources are duplicated", "Run two deletes resources", "The second run always fails"],
  "A", "Template deployments are idempotent.", source=BICEP_WS,
  why=["Idempotent.", "Not how ARM works.", "Not in incremental mode.", "Not true."]),
Q('iac', 's', "Where should each user clone a Git repo on a shared compute file system?",
  ["Into their own user directory", "Into the workspace root", "Into the datastore container", "Into the environment folder"],
  "A", "Clone into your user directory so others' working branches don't collide.", source=GIT,
  why=["Avoids collisions.", "Shared; collisions.", "Not for code.", "Not for code."]),

# ---------------- D2 training (4)
Q('train', 's', "Bayesian sampling isn't improving results. Which change may help it converge?",
  ["Fewer concurrent trials", "More concurrent trials", "Switch to grid sampling", "Remove the primary metric"],
  "A", "Bayesian sampling learns from finished trials; fewer concurrent trials help it converge.", source=SWEEP,
  why=["More finished trials to learn from.", "Less to learn from.", "Exhaustive, not adaptive.", "Required."]),
Q('train', 's', "You want quasi-random sampling that fills the search space more evenly. What should you use?",
  ["Random with the sobol rule", "Grid sampling with a seed", "Bayesian sampling with a seed", "Median stopping"],
  "A", "Sobol is a rule on random sampling for better space filling.", source=SWEEP,
  why=["Quasi-random.", "Exhaustive.", "Adaptive, not Sobol.", "A termination policy."]),
Q('train', 's', "A sweep sets max_total_trials 50 and timeout 1,200 seconds. When does it stop?",
  ["At the first limit hit", "Only after all 50 trials", "Only when the timeout ends", "When the best trial finishes"],
  "A", "The sweep stops at the first limit reached.", source=SWEEP,
  why=["First limit wins.", "Timeout may come first.", "Trials may finish first.", "Not a rule."]),
Q('train', 'm2', "Which two features aren't available in AutoML distributed training mode? Each correct answer is a complete solution.",
  ["Cross-validation", "Ensemble models", "LightGBM", "Classification", "Regression"],
  "AB", "Distributed mode doesn't support cross-validation, ensembles, ONNX or code generation.", source=AUTOML,
  why=["Not supported.", "Not supported.", "The distributed algorithm.", "Supported.", "Supported."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "A pickled model was trained without MLflow. Which type should you register it as?",
  ["custom_model", "mlflow_model", "triton_model", "uri_file"],
  "A", "Models in formats Azure Machine Learning doesn't treat specially are custom.", source=MODELS,
  why=["Generic type.", "Needs an MLmodel file.", "Needs Triton layout.", "A data type."]),
Q('reg', 's', "Which dashboard component shows that some document types are under-represented in the data?",
  ["Data analysis", "Counterfactual what-if", "Causal analysis", "Model interpretability"],
  "A", "Data analysis explores distributions and over- or under-representation.", source=RAI,
  why=["Shows representation.", "Shows changes that flip outputs.", "Estimates treatment effects.", "Feature importance."]),
Q('reg', 's', "A custom MLflow model fails in the Responsible AI dashboard. Which methods must it provide?",
  ["predict and predict_proba", "fit and transform", "init and run", "load and save"],
  "A", "Models must implement predict() and predict_proba(), or be wrapped to do so.", source=RAI,
  why=["Required interface.", "Training methods.", "Scoring script hooks.", "Not required."]),

# ---------------- D2 deployment (4)
Q('deploy', 's', "Which traffic setting disables traffic to all deployments without deleting them?",
  ["blue=0 green=0", "blue=50 green=50", "blue=100", "green=-1"],
  "A", "Traffic can total 0 (disabled) or 100.", source=ROLLOUT,
  why=["Totals 0.", "Splits traffic.", "Sends all to blue.", "Not valid."]),
Q('deploy', 's', "Which permission does a client need to fetch an aml_token for an endpoint?",
  ["The token action", "The endpoint score action", "Storage Blob Data Reader", "No permission at all"],
  "A", "Fetching an aml_token is a control-plane action needing the token permission.", source=AUTH,
  why=["Control-plane token action.", "Used for aad_token invoke.", "Unrelated.", "Control plane needs RBAC."]),
Q('deploy', 's', "Each mini-batch of a batch deployment needs about 90 seconds. Which setting must change?",
  ["retry_settings timeout", "mini_batch_size", "max_retries", "output_file_name"],
  "A", "The default per-mini-batch timeout is 30 seconds; raise it.", source=BATCH_YAML,
  why=["Default is 30 s.", "Changes batch size.", "Retries, not time.", "Output name."]),
Q('deploy', 's', "What must be installed to deploy to a local endpoint?",
  ["Docker", "Kubernetes", "Spark", "Terraform"],
  "A", "Local endpoints run the container in local Docker.", source=TROUBLE,
  why=["Required.", "Not needed.", "Not needed.", "Not needed."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "Monitoring must read data without stored credentials. What should you configure?",
  ["A user-assigned identity", "A SAS token on the default datastore", "An account key in the monitor YAML", "Anonymous access to the storage"],
  "A", "Credential-less monitoring uses a user-assigned identity with systemDatastoresAuthMode set to identity.", source=MON,
  why=["Credential-less access.", "A stored credential.", "A stored credential.", "Insecure."]),
Q('mon', 'm2', "Which two metrics belong to the data quality signal? Each correct answer is a complete solution.",
  ["Null value rate", "Out-of-bounds rate", "Population Stability Index", "Jensen-Shannon distance", "Accuracy"],
  "AB", "Data quality covers null value, data type error and out-of-bounds rates.", source=MON,
  why=["Data quality metric.", "Data quality metric.", "Drift metric.", "Drift metric.", "Performance metric."]),
Q('mon', 's', "The service desk must be told whenever a model is deployed to an endpoint. Which event fits?",
  ["ModelDeployed", "ModelRegistered", "RunCompleted", "RunStatusChanged"],
  "A", "ModelDeployed fires when a model is deployed to an endpoint.", source=EVENTS,
  why=["Deployment event.", "Registration event.", "Job event.", "Job event."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "Which address range should you avoid for the virtual network used with Foundry private endpoints?",
  ["172.17.0.0/16", "10.0.0.0/16", "192.168.0.0/16", "10.10.0.0/24"],
  "A", "172.17.0.0/16 is used by Docker bridge networking.", source=FPL,
  why=["Docker bridge range.", "Fine.", "Fine.", "Fine."]),
Q('fdy', 's', "A developer with Foundry User can't create a model deployment. Why?",
  ["Foundry User can't manage models", "Model deployments need a hub", "The project lacks a private endpoint", "Deployments need a GitHub workflow"],
  "A", "Model management needs Foundry Account Owner, Foundry Owner or Contributor.", source=FRBAC,
  why=["Not in the role.", "Not true.", "Not related.", "Not required."]),
Q('fdy', 's', "Which role can do everything: create resources, build, manage models and publish agents?",
  ["Foundry Owner", "Foundry User", "Foundry Account Owner", "Foundry Project Manager"],
  "A", "Foundry Owner combines administration, model management and build permissions.", source=FRBAC,
  why=["All permissions.", "Build only.", "Can't build or publish.", "Can't manage models."]),
Q('fdy', 'yn', "For each statement about a Foundry private endpoint, select Yes if it is true.",
  ["Inside the virtual network, the Foundry hostname resolves to a private IP.", "Clients must change their connection string to use the private endpoint.", "Enabling public access later removes existing private endpoints."],
  "YNN", "Private DNS maps the same name to the private IP; the connection string doesn't change; enabling public access keeps private endpoints.", source=FPL,
  why=["Private DNS zone answer.", "Same connection string.", "Private endpoints stay."]),

# ---------------- D3 model deployment (5)
Q('models', 's', "Why choose provisioned over standard for a customer-facing chat app with steady load?",
  ["More consistent latency", "Lower price at low volume", "No need for quota", "Automatic model upgrades"],
  "A", "Provisioned gives guaranteed throughput and steadier latency than best-effort standard.", source=FDTYPES,
  why=["Reserved capacity.", "Standard is cheaper at low volume.", "Quota still applies.", "Unrelated."]),
Q('models', 's', "A Global Batch job is submitted at 09:00. When will it finish?",
  ["Within about a day", "Exactly 24 hours later", "Within one hour", "Only at midnight UTC"],
  "A", "Batch targets 24 hours but jobs can take longer.", source=FDTYPES,
  why=["A 24-hour target, not a guarantee.", "Not fixed.", "Not the target.", "No fixed time."]),
Q('models', 's', "How should you read a model's quality index on the leaderboard?",
  ["0 to 1; higher is better", "0 to 1; lower is better", "1 to 5; 3 passes", "0 to 7; 3 passes"],
  "A", "The quality index ranges from 0 to 1, higher being better.", source=FBENCH,
  why=["Documented scale.", "Reversed.", "Evaluator scale.", "Safety scale."]),
Q('models', 's', "A gpt-4o deployment on 2024-08-06 moved to 2024-11-20 by itself. Which policy was set?",
  ["Upgrade once a new default ships", "Opt out of automatic version upgrades", "Pinned to version 2024-08-06", "Provisioned upgrade policy"],
  "A", "That policy moves deployments to the new default version automatically.", source=FVERS,
  why=["Moves to the new default.", "Would have stayed put.", "Would have stayed put.", "Not a policy."]),
Q('models', 's', "An EU team needs pay-per-token billing with processing kept in the EU data zone. Which type fits?",
  ["Data Zone Standard", "Data Zone Provisioned", "Global Standard", "Developer"],
  "A", "Data Zone Standard is pay-per-token within the data zone.", source=FDTYPES,
  why=["EU zone, per token.", "Reserved PTUs.", "Any region.", "Fine-tuned testing only."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "Long prompts sometimes make the model ignore the main instruction. What can help?",
  ["Repeat it at the end", "Remove the system message", "Raise the temperature", "Add unrelated examples"],
  "A", "Models can weigh the end of a prompt more; repeating the instruction there helps.", source=PROMPT,
  why=["Counters recency effects.", "Removes guidance.", "More randomness.", "Adds noise."]),
Q('prompt', 's', "Two engineers test different prompt ideas at the same time. How should they work in Git?",
  ["A branch per idea, then a PR", "Both of them edit main directly", "Email prompt files to each other", "Keep the prompts out of Git"],
  "A", "Branches isolate experiments; pull requests review and merge the winner.", source=PVER,
  why=["Isolated and reviewed.", "Conflicts, no review.", "No history.", "No version control."]),
Q('prompt', 's', "A prompt asks the model to classify a clause with no examples. What technique is this?",
  ["Zero-shot prompting", "Few-shot prompting", "Fine-tuning", "Chain of thought"],
  "A", "A task with no examples in the prompt is zero-shot.", source=PROMPT,
  why=["No examples.", "Needs examples.", "Changes weights.", "Asks for reasoning steps."]),

# ---------------- D4 evaluation (3)
Q('geval', 's', "Your safety policy is stricter than the default. How can a risk evaluator fail more answers?",
  ["Lower its threshold", "Raise its threshold", "Add a ground truth column", "Use a bigger judge model"],
  "A", "Answers pass at or below the threshold; a lower threshold fails more of them.", source=SAFETY,
  why=["Stricter pass mark.", "More lenient.", "Not used.", "No judge deployment used."]),
Q('geval', 's', "Lawyers want answers scored on weighted criteria such as accuracy 50%, tone 20%, format 30%. Which evaluator fits?",
  ["Rubric", "BLEU", "Violence", "Retrieval"],
  "A", "The rubric evaluator scores against weighted custom criteria, normalised to 0–1.", source=EVALS,
  why=["Weighted criteria.", "Word overlap.", "Safety.", "Chunk relevance."]),
Q('geval', 's', "Running six quality evaluators makes six judge calls per row. Which option reduces this?",
  ["A composite evaluator", "A smaller dataset", "A safety evaluator", "The BLEU evaluator"],
  "A", "Composite evaluators such as Output Quality batch several evaluators into one judge call.", source=EVALS,
  why=["One call for several.", "Fewer rows, same calls each.", "Different purpose.", "Different purpose."]),

# ---------------- D4 observability (2)
Q('obs', 's', "An analyst must view model metrics in Azure Monitor but not change settings. Which role fits?",
  ["Monitoring Reader", "Monitoring Contributor", "Foundry Owner", "Contributor"],
  "A", "Monitoring Reader can view metrics.", source=FMON,
  why=["View only.", "Can change settings.", "Far too broad.", "Far too broad."]),
Q('obs', 's', "Where in the Foundry portal can a project lead see costs per agent and model deployment?",
  ["Project Monitor > Cost", "Manage, then Quota", "Build, then Evaluations", "The playground"],
  "A", "The project's Monitor > Cost view (preview) shows project, agent and deployment costs.", source=COST,
  why=["Per-agent cost view.", "Throughput caps.", "Quality scores.", "Testing only."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "On a very large index, good keyword matches are missing from hybrid results. What should you try?",
  ["Raise maxTextRecallSize", "Lower the vector k", "Lower chunk overlap", "Drop semantic ranking"],
  "A", "A larger maxTextRecallSize sends more BM25 results to fusion.", source=HYBRIDQ,
  why=["More keyword candidates.", "Fewer vector results.", "Unrelated.", "Unrelated."]),
Q('rag', 's', "You truncate embeddings to 512 dimensions with binary quantization. What risk should you test for?",
  ["Lower search quality", "Larger index size", "Slower query parsing", "Lost keyword matching"],
  "A", "Truncating below about 1,000 dimensions with binary compression can reduce quality.", source=MRL,
  why=["Documented risk.", "It shrinks the index.", "Not the effect.", "Keyword search is separate."]),
Q('rag', 's', "What should limit your maximum chunk size?",
  ["Every model's input limit", "The number of index replicas", "The Azure region of the index", "The query language setting"],
  "A", "Chunks must fit the limits of each model that processes them, such as embedding and summarisation models.", source=CHUNK,
  why=["Every model's limit.", "Unrelated.", "Unrelated.", "Unrelated."]),
Q('rag', 's', "What does a high groundedness score tell you?",
  ["No claims beyond the context", "The answer covers every expected fact", "The answer reads fluently", "The retriever found the best chunks"],
  "A", "Groundedness is precision: no claims outside the supplied context.", source=RAGEVAL,
  why=["Precision.", "That's completeness.", "That's fluency.", "That's retrieval."]),

# ---------------- D5 fine-tuning (1)
Q('ft', 's', "When is full_valid_loss calculated during fine-tuning?",
  ["At the end of each epoch", "After every training batch", "Only after the job ends", "Only for checkpoint one"],
  "A", "Full validation loss and accuracy are computed at the end of each epoch.", source=FTHOW,
  why=["Per epoch.", "That's train_loss.", "Also during training.", "Not limited."]),
]
