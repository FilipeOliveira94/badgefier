from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 6"
CASE_NAME = "Adventure Works"
CASE = """
**Overview.** Adventure Works, an outdoor retailer, runs a product recommendation model and a generator that drafts marketing copy.

**Existing environment.**
- The data platform team maintains cleaning and feature components used by three data science teams in separate workspaces.
- The recommendation model is retrained by an Azure Machine Learning pipeline that someone starts by hand each week.
- The copy generator runs in a Foundry project. Marketers and engineers both edit its prompts.

**Requirements.**
- The cleaning and feature components must be published once and reused by every team.
- Retraining must start automatically every Monday at 05:00.
- Every prompt change must be reviewed by an engineer and be traceable to a release.
- Marketing has three prompt variants and needs evidence to pick one.
- Drafts must not reproduce copyrighted text.
- Marketing's token use must be hard-capped for the project.
"""

QS = [
# ---------------- case study (6)
Q('assets', 's', "Where should the data platform team publish the shared components?",
  ["In an Azure Machine Learning registry", "In each team's workspace by copy", "In the default datastore of one workspace", "In a compute instance's file share"],
  "A", "Registries share versioned components across workspaces.", case=True, source=REG_SHARE,
  why=["One shared, versioned source.", "Copies drift apart.", "Not a component store.", "Personal storage only."]),
Q('train', 's', "How should the weekly retraining be started?",
  ["A schedule with a weekly cron", "A compute cluster set to min 1 node", "A Monday reminder for the team", "An online endpoint that runs the pipeline"],
  "A", "Pipeline schedules use cron or recurrence triggers.", case=True, source=SCHED,
  why=["Runs on a timetable.", "Doesn't start jobs.", "Still manual.", "Endpoints score; they don't train."]),
Q('prompt', 's', "How should Adventure Works manage prompt changes?",
  ["Git plus reviewed pull requests", "Let marketers edit prompts in the playground", "Email prompt changes to engineering", "Keep one prompt file per marketer"],
  "A", "Prompts as code give review and a link from each release to its prompt version.", case=True, source=PVER,
  why=["Reviewed and traceable.", "No review or history.", "No traceability.", "No single source of truth."]),
Q('prompt', 's', "How should marketing pick between the three variants?",
  ["Evaluate all three on the same dataset", "Choose the variant written most recently", "Choose the variant with the most words", "Let each marketer use their favourite"],
  "A", "Running the same dataset and evaluators on every variant gives comparable scores.", case=True, source=PVER,
  why=["Comparable evidence.", "Recency isn't quality.", "Length isn't quality.", "No evidence at all."]),
Q('geval', 's', "Which evaluator checks the copyright requirement?",
  ["Protected material", "Groundedness", "Indirect attack", "Fluency"],
  "A", "The protected material evaluator detects copyrighted content.", case=True, source=SAFETY,
  why=["Detects copyrighted text.", "Checks faithfulness to context.", "Detects injected instructions.", "Language quality."]),
Q('obs', 's', "Which feature enforces the token cap for the project and is generally available?",
  ["AI gateway token limits", "Cost Management budgets", "Cost analysis by tag", "Application Insights alerts"],
  "A", "AI gateway token limits cap the tokens a project can use on a deployment.", case=True, source=COST,
  why=["GA token cap.", "Alerts only.", "Reporting only.", "Alerts only."]),

# ---------------- D1 workspace and compute (3)
Q('ws', 's', "Training must run on an Arc-enabled Kubernetes cluster in the company's data centre. What should you do?",
  ["Attach it as Kubernetes compute", "Create a serverless compute job", "Create a compute instance on it", "Register it as a datastore"],
  "A", "Azure Machine Learning can attach AKS or Arc-enabled Kubernetes clusters as compute.", source=COMPUTE,
  why=["Supported compute type.", "Runs on Azure-managed VMs.", "Instances are Azure VMs.", "Datastores are storage."]),
Q('ws', 'm2', "Which two built-in roles can create compute in a workspace? Each correct answer is a complete solution.",
  ["AzureML Compute Operator", "Contributor", "AzureML Data Scientist", "Reader", "AzureML Registry User"],
  "AB", "Compute Operator manages compute; Contributor can create or attach compute. Data Scientist can't.", source=ROLES,
  why=["Creates and manages compute.", "Can create or attach compute.", "Excludes compute creation.", "Read only.", "Registry assets only."]),
Q('ws', 's', "Cluster nodes stay up for a long time after each short job finishes. Which setting should you lower?",
  ["idle_time_before_scale_down", "max_instances", "min_instances", "instance_count"],
  "A", "idle_time_before_scale_down controls how long idle nodes stay before release.", source=COMPUTE,
  why=["Controls idle time.", "Caps scale-out.", "Already the floor.", "A job setting."]),

# ---------------- D1 assets (2)
Q('assets', 's', "What does registering a data asset create?",
  ["A versioned data pointer", "A full copy in the workspace", "A new storage account", "A compressed backup"],
  "A", "Data assets are pointers with metadata; the data stays where it is.", source=DATA,
  why=["Pointer plus metadata.", "No copy is made.", "Nothing is provisioned.", "No backup is made."]),
Q('assets', 's', "Training needs an OS package that a conda file can't install. How should you define the environment?",
  ["A Dockerfile context", "From a curated environment", "From a conda file only", "From a pip freeze file"],
  "A", "A Docker build context (Dockerfile) can install system packages.", source=ENVS_HOW,
  why=["Full control of the image.", "Can't add OS packages.", "Python packages only.", "Python packages only."]),

# ---------------- D1 IaC and network (3)
Q('iac', 's', "A CI job must create compute, environments and jobs from YAML files. Which CLI should it use?",
  ["The Azure CLI ml extension (v2)", "The Docker CLI", "The GitHub CLI", "The Bicep CLI only"],
  "A", "az ml (CLI v2) creates workspace assets from YAML.", source=GHA,
  why=["Creates assets from YAML.", "Builds images only.", "Manages GitHub.", "Deploys Azure resources, not jobs."]),
Q('iac', 'yn', "For each statement about workspace networking, select Yes if it is true.",
  ["A private endpoint controls inbound access to the workspace.", "Managed network isolation controls outbound traffic from managed compute.", "Allow internet outbound mode supports FQDN rules."],
  "YYN", "Private endpoints handle inbound; the managed network handles outbound; FQDN rules need approved outbound.", source=MNET,
  why=["Inbound path.", "Outbound control.", "Approved-outbound only."]),
Q('iac', 's', "Serverless Spark jobs fail in a workspace with a managed network. What should you run?",
  ["provision-network with --include-spark", "workspace sync-keys", "compute connect-ssh", "environment create"],
  "A", "Serverless Spark needs the managed network provisioned with the Spark option.", source=MNET,
  why=["Adds Spark networking.", "Refreshes keys.", "Opens SSH.", "Creates an environment."]),

# ---------------- D2 training (4)
Q('train', 's', "A scikit-learn script should log parameters, metrics and the model with one line of code. What should you add?",
  ["mlflow.autolog()", "mlflow.start_run()", "mlflow.log_param()", "mlflow.set_experiment()"],
  "A", "autolog captures parameters, metrics and models for supported libraries.", source=MLFLOW,
  why=["Logs everything automatically.", "Opens a run; logs nothing.", "Logs one parameter.", "Names the experiment."]),
Q('train', 's', "In Azure Machine Learning, what does an MLflow run correspond to?",
  ["A job", "A component", "A datastore", "An environment"],
  "A", "Each job is tracked as an MLflow run.", source=MLFLOW,
  why=["Jobs are runs.", "A reusable step.", "A storage reference.", "Software definition."]),
Q('train', 's', "A language model no longer fits in one GPU's memory. Which option helps most?",
  ["DeepSpeed sharding", "A larger training dataset", "More sweep trials", "AutoML with ONNX output"],
  "A", "DeepSpeed shards model state across GPUs so large models fit.", source=DIST,
  why=["Splits the model across GPUs.", "Uses more memory.", "Doesn't change memory per GPU.", "Not for large deep models."]),
Q('train', 's', "AutoML used automatic featurization. What must the scoring code do with raw inputs?",
  ["Nothing extra", "Repeat each step in score.py", "Run AutoML again before scoring", "Convert inputs to ONNX first"],
  "A", "AutoML featurization becomes part of the model and runs at prediction time.", source=AUTOML,
  why=["Applied automatically.", "Duplicated work.", "Not needed.", "Not required."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "Model churn is archived. You register version 9 under the same name. What is its state?",
  ["Archived", "Active", "Deleted", "Pending"],
  "A", "New versions under an archived model container are archived automatically.", source=MODELS,
  why=["Inherits the archive.", "Not for archived containers.", "Nothing is deleted.", "No such state."]),
Q('reg', 's', "Marketing asks whether a discount causes customers to buy more. Which dashboard component helps?",
  ["Causal analysis", "Error analysis", "Fairness assessment", "Data analysis"],
  "A", "Causal analysis estimates the effect of a treatment feature using EconML.", source=RAI,
  why=["Treatment effects.", "Error cohorts.", "Group fairness.", "Data distributions."]),
Q('reg', 's', "Training rows have timestamps. How does offline feature retrieval avoid using future feature values?",
  ["A point-in-time join on the timestamp", "A random split of each feature set", "A cross join with the online store", "A daily snapshot of the training data"],
  "A", "Offline retrieval joins features as they were at each observation's timestamp.", source=FRS,
  why=["Values valid at that time.", "Mixes time periods.", "Online store is for serving.", "Doesn't align per row."]),

# ---------------- D2 deployment (4)
Q('deploy', 's', "Callers of a Kubernetes online endpoint want Microsoft Entra tokens for scoring. What is the issue?",
  ["aad_token is unsupported", "Entra needs a batch endpoint", "Entra needs a public IP", "Entra works only with mirroring"],
  "A", "aad_token data-plane auth is supported for managed online endpoints only.", source=AUTH,
  why=["Kubernetes lacks aad_token.", "Not related.", "Not related.", "Not related."]),
Q('deploy', 's', "How many instances are recommended per online deployment for high availability?",
  ["At least three", "Exactly one", "At least ten", "Two in two regions"],
  "A", "Microsoft recommends at least three instances for high availability.", source=ROLLOUT,
  why=["Recommended minimum.", "No redundancy.", "Not required.", "Not the recommendation."]),
Q('deploy', 's', "In a batch deployment, what does mini_batch_size control?",
  ["File count per run() call", "Rows per output file", "Nodes in the cluster", "Retries per failed file"],
  "A", "mini_batch_size is the number of files per run() call.", source=BATCH_YAML,
  why=["Files per call.", "Not this setting.", "That's instance_count.", "That's retry_settings."]),
Q('deploy', 's', "You want to step through score.py in a debugger before any deployment. What should you use?",
  ["The inference HTTP server", "A batch endpoint job", "A mirrored deployment", "An Event Grid trigger"],
  "A", "azureml-inference-server-http runs the scoring script locally for debugging.", source=TROUBLE,
  why=["Local debugging.", "Needs a deployment.", "Needs a deployment.", "Not for debugging."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "Which reference data can a data drift signal compare production inputs against?",
  ["Training or recent data", "Only ground truth labels", "Only the validation predictions", "Only a synthetic sample"],
  "A", "Data drift uses training data or recent past production data as reference.", source=MON,
  why=["Both are allowed.", "Used for performance.", "Used for prediction drift.", "Not a listed option."]),
Q('mon', 's', "The team must be told when any training job fails. Which event should they subscribe to?",
  ["RunStatusChanged", "ModelRegistered", "ModelDeployed", "DatasetDriftDetected"],
  "A", "RunStatusChanged fires on status changes, including failed.", source=EVENTS,
  why=["Includes failures.", "Registration only.", "Deployment only.", "Drift only."]),
Q('mon', 's', "Besides Event Grid, how can monitoring alerts reach the team?",
  ["Email notifications", "SMS through Key Vault", "Git commit comments", "Container logs"],
  "A", "Model monitors can send alert notifications by email.", source=MON_HOW,
  why=["Supported channel.", "Not a channel.", "Not a channel.", "Not a notification."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "What does agent network injection require in your virtual network?",
  ["A delegated /27 subnet", "A public IP for each agent", "A NAT rule per tool endpoint", "A peering to the Foundry tenant"],
  "A", "Agents use a subnet delegated to Microsoft.App/environments, /27 or larger.", source=FPL,
  why=["Documented requirement.", "Not used.", "Not required.", "Not required."]),
Q('fdy', 's', "A web app only calls a published agent and must not build anything. Which role fits?",
  ["Foundry Agent Consumer", "Foundry User", "Foundry Project Manager", "Foundry Owner"],
  "A", "Agent Consumer can only call agent endpoints.", source=FRBAC,
  why=["Least privilege.", "Can build.", "Can build and publish.", "Full control."]),
Q('fdy', 's', "Which statement about the Azure Contributor role on a Foundry resource is true?",
  ["Models yes, role assignments no", "It can assign any role to anyone", "It can only read the resource", "It can only call published agents"],
  "A", "Contributor can create projects and manage models but can't assign roles.", source=FRBAC,
  why=["Correct scope.", "That's Owner.", "That's Reader.", "That's Agent Consumer."]),
Q('fdy', 's', "Agents must read a search index in another resource. Which identity should get the role there?",
  ["The Foundry identity", "Each developer's user account", "The GitHub workflow identity", "An anonymous public identity"],
  "A", "Grant external resource access to the Foundry account's managed identity.", source=FRBAC,
  why=["Runs the agents' calls.", "Not used at runtime.", "Only for deployments.", "Not secure."]),

# ---------------- D3 model deployment (5)
Q('models', 'm2', "Which two statements about Developer deployments are true? Each correct answer is a complete solution.",
  ["They are deleted automatically after 24 hours", "They have no SLA", "They reserve capacity for a month", "They run batch jobs at half price", "They suit latency-sensitive production"],
  "AB", "Developer deployments are for evaluating fine-tuned models: fixed 24-hour lifetime, no SLA.", source=FDTYPES,
  why=["Fixed 24-hour lifetime.", "No SLA.", "That's provisioned.", "That's batch.", "Not suited to it."]),
Q('models', 's', "You have spare VM quota but can't create a managed compute deployment. Why?",
  ["Managed compute has its own quota", "VM quota applies only to batch", "Managed compute needs a reservation", "Managed compute needs a hub"],
  "A", "Managed compute quota is per accelerator SKU and separate from VM quota.", source=FDEPLOY,
  why=["Separate quota process.", "Not true.", "Not required.", "Not required."]),
Q('models', 's', "A test app has low, spiky traffic. Which billing fits best?",
  ["Standard pay-per-token", "Regional provisioned", "Global provisioned", "Data zone provisioned"],
  "A", "Standard suits development and variable traffic; provisioned suits steady high volume.", source=PTU,
  why=["Pay only for use.", "Hourly reserved cost.", "Hourly reserved cost.", "Hourly reserved cost."]),
Q('models', 's', "Which leaderboard measure matters most for a chat app where users wait for the first words?",
  ["Time to first token", "Quality index", "Toxigen F1", "Cost per run"],
  "A", "Time to first token measures how soon the reply starts.", source=FBENCH,
  why=["First-word delay.", "Accuracy, not speed.", "Safety measure.", "Cost, not speed."]),
Q('models', 's', "How does Azure tell you that a model version you use will retire?",
  ["Email and Azure Service Health", "A popup in the playground", "A deleted deployment", "An Event Grid ModelDeployed event"],
  "A", "Retirements are announced by email, Service Health and the retirement tables.", source=FVERS,
  why=["Documented channels.", "Not a notice channel.", "Not a notice.", "Azure ML event."]),

# ---------------- D3 prompts (1)
Q('prompt', 's', "What is true of Microsoft Agent Framework compared with prompt flow?",
  ["It is code-first", "It is a visual drag-and-drop editor", "It runs only in the classic portal", "It stores prompts in the deployment"],
  "A", "Agent Framework is a code-first Python and .NET framework without a visual graph editor.", source=PFRETIRE,
  why=["Code-first.", "That was prompt flow.", "Not true.", "Not true."]),

# ---------------- D4 evaluation (3)
Q('geval', 's', "Which evaluator compares meaning, not words, between a response and a reference answer?",
  ["Similarity", "BLEU", "ROUGE", "F1 score"],
  "A", "Similarity is AI-assisted; BLEU, ROUGE and F1 measure word overlap.", source=EVALS,
  why=["Judged by a model.", "N-gram overlap.", "N-gram overlap.", "Token overlap."]),
Q('geval', 's', "You don't set evaluation_level on a run. Which level is used?",
  ["Turn", "Conversation", "Session", "Project"],
  "A", "Turn is the default level; conversation must be set.", source=EVALS,
  why=["Default.", "Must be set.", "Not a level.", "Not a level."]),
Q('geval', 's', "An agent often misunderstands what users want. Which evaluator measures this?",
  ["Intent resolution", "Tool call accuracy", "Fluency", "BLEU"],
  "A", "Intent resolution checks whether the agent identified and addressed the user's intent.", source=EVALS,
  why=["Measures intent handling.", "Measures tool use.", "Language quality.", "Word overlap."]),

# ---------------- D4 observability (2)
Q('obs', 's', "Security must see who changed deployments and access settings. Which log category should you export?",
  ["Audit", "RequestResponse", "Trace", "AllMetrics"],
  "A", "The Audit category records deployments, configuration changes and access control events.", source=FMON,
  why=["Configuration changes.", "Inference traffic.", "Debug traces.", "Metrics only."]),
Q('obs', 's', "What drives the cost of Foundry tracing?",
  ["App Insights volume and retention", "The number of Foundry projects", "The PTUs of the model deployment", "The count of evaluators configured"],
  "A", "Tracing cost depends on Application Insights ingestion and retention.", source=TRACE,
  why=["Ingestion and retention.", "Not a cost driver.", "Model billing, not tracing.", "Evaluation billing, not tracing."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "You want exactly one sentence per chunk with the Text Split skill. Which mode should you set?",
  ["sentences", "pages", "paragraphs", "tokens"],
  "A", "textSplitMode sentences produces one sentence per chunk.", source=CHUNK,
  why=["One sentence each.", "Several sentences each.", "Not a mode.", "Not a mode."]),
Q('rag', 's', "In a hybrid query, which parameter caps how many results are returned to the caller?",
  ["top", "k", "weight", "exhaustive"],
  "A", "top caps the response; k sets nearest neighbours per vector query.", source=HYBRIDQ,
  why=["Caps the response.", "Vector neighbours only.", "Fusion weighting.", "Exact KNN switch."]),
Q('rag', 's', "Your app sends query text, and the index has a vectorizer. Which vector query kind should it use?",
  ["text", "vector", "hybrid", "embedding"],
  "A", "kind: text lets the service vectorize the query with the index's vectorizer.", source=VQUERY,
  why=["Integrated vectorization.", "Needs a ready vector.", "Not a kind.", "Not a kind."]),
Q('rag', 's', "When is a vector similarity threshold applied in a hybrid query?",
  ["Before fusion", "After the semantic ranker runs", "Only on keyword results", "Only when orderby is set"],
  "A", "Threshold filtering happens before results from different recall sets are fused.", source=VQUERY,
  why=["Pre-fusion filtering.", "Not the order.", "Vector results only.", "Unrelated."]),

# ---------------- D5 fine-tuning (3)
Q('ft', 's', "Reviewers marked which of two drafts has the better brand tone. Which method uses this signal?",
  ["Direct preference optimization", "Supervised fine-tuning", "Reinforcement fine-tuning", "Hybrid retrieval"],
  "A", "DPO trains on preferred and rejected responses to the same input.", source=FTC,
  why=["Preference pairs.", "Single target answers.", "Needs a grader.", "Not training."]),
Q('ft', 's', "What is a trade-off of a Global Standard deployment of a fine-tuned model?",
  ["Weights may sit outside your geography", "It can't be called from the same region", "It only supports batch requests", "It expires after 24 hours"],
  "A", "Global Standard uses global capacity; weights might be stored outside your geography.", source=FTC,
  why=["Residency trade-off.", "Not true.", "Not true.", "That's Developer."]),
Q('ft', 's', "What should you do with a reference file before using it to generate synthetic training data?",
  ["Remove PII", "Split it into many small files", "Translate it into several languages", "Convert it to a CSV table"],
  "A", "Reference files should exclude PII; each generator takes one file.", source=SYNTH,
  why=["Documented guidance.", "Takes one file.", "Not required.", "Not an accepted format."]),
]
