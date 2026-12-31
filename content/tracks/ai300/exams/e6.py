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
  ["In an Azure Machine Learning registry", "In a shared Git repository", "In an Azure container registry", "In a managed feature store"],
  "A", "A registry holds components once, with versions, and pipelines in any workspace can use them. A feature store sounds close, but it shares feature data.", case=True, source=REG_SHARE,
  why=["One shared, versioned source.", "Each team would register its own copy.", "It stores Docker images, not components.", "It shares feature sets, not pipeline components."]),
Q('train', 's', "How should the weekly retraining be started?",
  ["A schedule with a weekly cron", "An Event Grid subscription for the pipeline", "A start schedule on a compute instance", "A batch endpoint that runs the pipeline"],
  "A", "A pipeline schedule starts the job itself, with a cron expression or a recurrence. A batch endpoint can run a pipeline too, but only when it is called.", case=True, source=SCHED,
  why=["Runs on a timetable.", "Reacts to events, not to the time.", "Starts the VM, but submits no pipeline.", "Something still has to call it every Monday."]),
Q('prompt', 's', "How should Adventure Works manage prompt changes?",
  ["Git plus reviewed pull requests", "Agent versions saved in the Foundry portal", "Git with direct pushes to the main branch", "A change log that both teams keep"],
  "A", "Pull requests enforce the review, and the commit links a release to its prompt. A history alone, in Git or in the portal, doesn't make anyone review.", case=True, source=PVER,
  why=["Reviewed and traceable.", "They keep a history, but nobody must review a change.", "Traceable, but no engineer has to review it.", "It records changes, but doesn't enforce a review."]),
Q('prompt', 's', "How should marketing pick between the three variants?",
  ["Evaluate all three on the same dataset", "Run a red teaming scan on all three", "Compare their token use in Azure Monitor", "Let marketers try them in the playground"],
  "A", "With the same inputs and the same evaluators, the scores of the three variants can be compared. Playground tests are fine for a first impression.", case=True, source=PVER,
  why=["Comparable evidence.", "Shows safety gaps, not which copy is better.", "Shows cost, not quality.", "Everyone tests other inputs, so results don't compare."]),
Q('geval', 's', "In a test, the copy generator puts two verses of a famous song into a draft. Which evaluator is meant to flag this?",
  ["Protected material", "Groundedness", "Ungrounded attributes", "Sensitive data leakage"],
  "A", "The protected material evaluator looks for text under copyright, such as song lyrics, recipes and articles. Groundedness only compares a draft with its sources.", case=True, source=SAFETY,
  why=["Detects copyrighted text.", "Checks faithfulness to context.", "Looks for guesses about a person's traits.", "Looks for personal, financial or health data."]),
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
Q('ws', 's', "A compute cluster does scale to zero, but only an hour after each short job. Which setting should you lower?",
  ["idle_time_before_scale_down", "idle_time_before_shutdown_minutes", "min_instances", "limits.timeout"],
  "A", "idle_time_before_scale_down sets how many seconds a node may be idle before it is removed. The default is 120 seconds.", source=COMPUTE,
  why=["Controls idle time.", "The counterpart for compute instances.", "It is already zero, or the cluster would never empty.", "Stops a job that runs too long."]),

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
  ["provision-network with --include-spark", "provision-network without more options", "diagnose on the workspace", "update with --image-build-compute"],
  "A", "Serverless Spark needs a managed network that was provisioned with Spark support. The network that the first compute creates by itself doesn't have it.", source=MNET,
  why=["Adds Spark networking.", "Creates the network, but without Spark support.", "Reports setup problems; it changes nothing.", "Sets the compute that builds Docker images."]),

# ---------------- D2 training (4)
Q('train', 's', "A scikit-learn script should log parameters, metrics and the model with one line of code. What should you add?",
  ["mlflow.autolog()", "mlflow.start_run()", "mlflow.log_params()", "mlflow.sklearn.log_model()"],
  "A", "autolog captures parameters, metrics and the model for libraries such as scikit-learn. With the other calls you log each part yourself.", source=MLFLOW,
  why=["Logs everything automatically.", "Opens a run; logs nothing.", "Logs the parameters that you pass, but nothing else.", "Logs only the model."]),
Q('train', 's', "In Azure Machine Learning, what does an MLflow run correspond to?",
  ["A job", "An experiment", "A schedule", "A model version"],
  "A", "What MLflow calls a run is a job in Azure Machine Learning. Both group them in experiments.", source=MLFLOW,
  why=["Jobs are runs.", "It groups runs in both products.", "It starts jobs, but isn't a run.", "A run can create one, but isn't one."]),
Q('train', 's', "A language model no longer fits in one GPU's memory. Which option helps most?",
  ["DeepSpeed sharding", "A larger batch size", "VMs with InfiniBand", "PyTorch DDP on four GPUs"],
  "A", "DeepSpeed can split the model's state across GPUs, so none of them holds all of it. Data parallelism splits only the data.", source=DIST,
  why=["Splits the model across GPUs.", "Uses even more memory.", "Faster traffic between nodes, but no more memory per GPU.", "Every GPU still holds the whole model."]),
Q('train', 's', "AutoML used automatic featurization. What must the scoring code do with raw inputs?",
  ["Nothing extra", "Repeat each step in score.py", "Run AutoML again before scoring", "Convert inputs to ONNX first"],
  "A", "AutoML featurization becomes part of the model and runs at prediction time.", source=AUTOML,
  why=["Applied automatically.", "Duplicated work.", "Not needed.", "Not required."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "Model churn is archived. You register version 9 under the same name. What is its state?",
  ["Archived", "Active", "Deleted", "Pending"],
  "A", "New versions under an archived model container are archived automatically.", source=MODELS,
  why=["Inherits the archive.", "Not for archived containers.", "Nothing is deleted.", "No such state."]),
Q('reg', 's', "From past sales data, marketing wants to estimate how many extra units a discount really sells. Which dashboard component helps?",
  ["Causal analysis", "Error analysis", "Model interpretability", "Counterfactual what-if"],
  "A", "Causal analysis estimates what a treatment, here the discount, does to a real outcome. The other components explain or test the model.", source=RAI,
  why=["Treatment effects.", "Error cohorts.", "Shows what drives the predictions, not real sales.", "Shows how the prediction would change, not real sales."]),
Q('reg', 's', "A failure model looks perfect in training, because some rows contain sensor values from after the failure. Which way to retrieve the features prevents this?",
  ["A point-in-time join on the timestamp", "A split of the rows by date", "A lookup in the online store", "A join on each feature's latest value"],
  "A", "For each row, the join takes the value that was valid at that row's timestamp. The latest value would leak information from the future.", source=FRS,
  why=["Values valid at that time.", "Splits training and test data; rows can still get later values.", "It serves the values needed for scoring now.", "The latest value can be newer than the training row."]),

# ---------------- D2 deployment (4)
Q('deploy', 's', "Callers of a Kubernetes online endpoint want Microsoft Entra tokens for scoring. What is the issue?",
  ["aad_token is unsupported", "aml_token must be enabled as well", "The cluster needs a managed identity", "The callers lack a role on the endpoint"],
  "A", "Only managed online endpoints accept Microsoft Entra tokens for scoring. A Kubernetes online endpoint takes a key or an aml_token.", source=AUTH,
  why=["Kubernetes lacks aad_token.", "An endpoint uses one method; this one lets no Entra token in.", "It is for the cluster's own access, not for callers.", "A role wouldn't help on this type of endpoint."]),
Q('deploy', 's', "How many instances are recommended per online deployment for high availability?",
  ["At least three", "Exactly one", "At least ten", "Two in two regions"],
  "A", "Microsoft recommends at least three instances for high availability.", source=ROLLOUT,
  why=["Recommended minimum.", "No redundancy.", "Not required.", "Not the recommendation."]),
Q('deploy', 's', "In a batch deployment, what does mini_batch_size control?",
  ["File count per run() call", "Rows per output file", "Nodes in the cluster", "Retries per failed file"],
  "A", "mini_batch_size is the number of files per run() call.", source=BATCH_YAML,
  why=["Files per call.", "Not this setting.", "That's instance_count.", "That's retry_settings."]),
Q('deploy', 's', "You want to step through score.py in a debugger without a container. What should you use?",
  ["The inference HTTP server", "The invoke command", "The container logs", "A local endpoint"],
  "A", "The inference HTTP server is a Python package that runs the scoring script on your machine. A local endpoint also tests the container, so it needs Docker.", source=TROUBLE,
  why=["Local debugging.", "Sends a request to an endpoint that already exists.", "Show output of a container that has already started.", "It runs the deployment in a local Docker container."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "Which reference data can a data drift signal compare production inputs against?",
  ["Training or recent data", "Ground truth data", "Only the training data", "Validation or test data"],
  "A", "Data drift compares production inputs with the training data or with recent production data. Only feature attribution drift insists on the training data.", source=MON,
  why=["Both are allowed.", "Used for model performance.", "Recent production data works as well.", "Used for prediction drift."]),
Q('mon', 's', "The team must be told when any training job fails. Which event should they subscribe to?",
  ["RunStatusChanged", "RunCompleted", "ModelDeployed", "DatasetDriftDetected"],
  "A", "RunStatusChanged reports changes of a run's status, including failures. RunCompleted sounds right, but it reports only success.", source=EVENTS,
  why=["Includes failures.", "Raised only after a run has succeeded.", "Deployment only.", "Drift only."]),
Q('mon', 's', "Besides Event Grid, how can monitoring alerts reach the team?",
  ["Email notifications", "Webhook calls", "Microsoft Teams messages", "SMS messages"],
  "A", "In a monitor's alert notification you list email addresses. For any other channel, handle its Event Grid event.", source=MON_HOW,
  why=["Supported channel.", "Only through a handler behind Event Grid.", "A monitor has no setting for a Teams channel.", "A monitor has no setting for phone numbers."]),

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
  ["The Foundry identity", "The user who created the agent", "The identity of the calling app", "The search service's identity"],
  "A", "The Foundry resource's managed identity connects to the index, so it needs the role there. The app only needs access to the agent.", source=FRBAC,
  why=["Runs the agents' calls.", "The agent doesn't run with that account.", "The app calls the agent, not the index.", "It is for what the search service itself reads."]),

# ---------------- D3 model deployment (5)
Q('models', 'm2', "Which two statements about Developer deployments are true? Each correct answer is a complete solution.",
  ["They are deleted automatically after 24 hours", "They have no SLA", "They reserve capacity for a month", "They run batch jobs at half price", "They suit latency-sensitive production"],
  "AB", "Developer deployments are for evaluating fine-tuned models: fixed 24-hour lifetime, no SLA.", source=FDTYPES,
  why=["Fixed 24-hour lifetime.", "No SLA.", "That's provisioned.", "That's batch.", "Not suited to it."]),
Q('models', 's', "You have spare VM quota but can't create a managed compute deployment. Why?",
  ["Managed compute has its own quota", "VM quota applies only to batch", "Managed compute needs a reservation", "Managed compute needs a hub"],
  "A", "Managed compute quota is per accelerator SKU and separate from VM quota.", source=FDEPLOY,
  why=["Separate quota process.", "Not true.", "Not required.", "Not required."]),
Q('models', 's', "Twenty testers use a chat app now and then, sometimes all at once. Which billing fits best?",
  ["Standard pay-per-token", "Regional provisioned", "Provisioned with a reservation", "Batch pay-per-token"],
  "A", "Standard bills only the tokens you use, which suits tests and uneven traffic. Provisioned throughput pays off with steady, high volume.", source=PTU,
  why=["Pay only for use.", "Hourly reserved cost.", "Cheaper per hour, but paid for in quiet hours too.", "Cheaper, but answers can take up to 24 hours."]),
Q('models', 's', "In a chat app nothing happens for seconds, then the text comes quickly. Which leaderboard measure do you compare to find a better model?",
  ["Time to first token", "Quality index", "Mean latency", "Generated tokens per second"],
  "A", "Time to first token is the wait until the reply starts. Mean latency mixes that wait with the time for the rest of the text.", source=FBENCH,
  why=["First-word delay.", "Accuracy, not speed.", "Covers the whole reply, not its start.", "Shows how fast text comes, which is fine here."]),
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
Q('geval', 's', "The reference answer says \"Shipping is free\". The agent says \"You pay nothing for delivery\". Which evaluator compares the two and gives a high score?",
  ["Similarity", "BLEU", "Relevance", "F1 score"],
  "A", "Similarity asks a model whether both texts mean the same. F1 score and BLEU count shared words, and here there are none.", source=EVALS,
  why=["Judged by a model.", "N-gram overlap.", "Rates the answer against the question; it doesn't use the reference answer.", "Token overlap."]),
Q('geval', 's', "You don't set evaluation_level on a run. Which level is used?",
  ["Turn", "Conversation", "Session", "Project"],
  "A", "Turn is the default level; conversation must be set.", source=EVALS,
  why=["Default.", "Must be set.", "Not a level.", "Not a level."]),
Q('geval', 's', "Users ask to change a flight, and the agent often explains how to choose a seat. Which evaluator is made to find this problem?",
  ["Intent resolution", "Tool call accuracy", "Task adherence", "Groundedness"],
  "A", "Intent resolution checks whether the agent recognizes what the user wants. Tool call accuracy looks only at the tools it calls.", source=EVALS,
  why=["Measures intent handling.", "Measures tool use.", "Checks whether the agent follows its instructions.", "Checks answers against sources; these can be correct."]),

# ---------------- D4 observability (2)
Q('obs', 's', "Last night someone deleted a model deployment. Which log category would show who did it?",
  ["Audit", "RequestResponse", "Trace", "AllMetrics"],
  "A", "The Audit category records administrative operations, such as changes to deployments and access. RequestResponse records calls to the model.", source=FMON,
  why=["Configuration changes.", "Inference traffic.", "Debug traces.", "Counts and times, but no accounts."]),
Q('obs', 's', "What drives the cost of Foundry tracing?",
  ["App Insights volume and retention", "The number of people who view traces", "The PTUs of the model deployment", "A Foundry fee for each trace"],
  "A", "Traces are stored in Application Insights, which bills the volume of data and how long you keep it.", source=TRACE,
  why=["Ingestion and retention.", "Viewing them needs a role, not a paid seat.", "They pay for the model, not for its traces.", "Foundry adds no fee of its own per trace."]),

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
