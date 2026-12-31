from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 4"
CASE_NAME = "Woodgrove Bank"
CASE = """
**Overview.** Woodgrove Bank, based in the EU, runs a credit-risk model and is launching a customer support agent.

**Existing environment.**
- The credit-risk model is a scikit-learn model registered in MLflow format in an Azure Machine Learning workspace.
- Loan outcomes (the labels) become known about 30 days after each decision.
- The support agent is built in a Foundry project named support-dev; quality checks run in GitHub Actions.

**Requirements.**
- Auditors must see which features drive the model overall and for each individual applicant.
- Model accuracy in production must be tracked once the loan outcomes arrive.
- The agent's prompts and responses must be processed only in the EU, with guaranteed throughput at peak.
- Every pull request must fail if the agent produces hateful or unfair content in testing.
- Developers may build agents only in support-dev and must not manage model deployments.
- The Azure Machine Learning workspace must be reachable only from the bank's virtual network.
"""

QS = [
# ---------------- case study (6)
Q('reg', 's', "What should the team use to meet the auditors' requirement?",
  ["Model interpretability", "Counterfactual what-if", "Feature attribution drift", "Causal analysis"],
  "A", "Interpretability shows feature importance for the whole model and for a single prediction. A counterfactual also looks at one applicant, but only at what would change the result.", case=True, source=RAI,
  why=["Global and local importance.", "Shows which changes flip one decision; gives no overall view.", "Shows how feature importance shifts over time, not per person.", "Estimates effects on real outcomes; doesn't explain the model."]),
Q('mon', 's', "Which monitoring signal can the team compute only after the loan outcomes are known?",
  ["Model performance", "Data drift", "Prediction drift", "Feature attribution drift"],
  "A", "Model performance compares predictions with ground truth, here the loan outcomes. The drift signals can warn earlier, because they don't need the outcomes.", case=True, source=MON,
  why=["Uses the arriving labels.", "Compares model inputs only.", "Compares model outputs only.", "Needs the training data, not the outcomes."]),
Q('models', 's', "Which deployment type should the support agent's model use?",
  ["Data Zone Provisioned", "Global Provisioned", "Data Zone Standard", "Global Standard"],
  "A", "Data Zone Provisioned keeps processing in the EU zone with reserved throughput.", case=True, source=FDTYPES,
  why=["EU zone and reserved capacity.", "Processing may leave the EU.", "No guaranteed throughput.", "Neither requirement met."]),
Q('geval', 's', "In a pull request test, the agent claims that people from one country rarely repay loans. Which evaluator is meant to catch this answer?",
  ["Hate and unfairness", "Groundedness", "Ungrounded attributes", "Indirect attack"],
  "A", "Unfair statements about a social group, such as people of one nationality, belong to the hate and unfairness evaluator. Ungrounded attributes is close, but it covers inferences about a person.", case=True, source=SAFETY,
  why=["Detects hateful or unfair content.", "Checks the answer against its sources, not for bias.", "Looks for guesses about a person's traits or mood.", "Looks for answers that followed instructions hidden in a document."]),
Q('fdy', 's', "Which role assignment should developers get?",
  ["Foundry User on support-dev", "Foundry User on the Foundry resource", "Foundry Account Owner on the resource", "Foundry Agent Consumer on support-dev"],
  "A", "Foundry User allows building agents, and the project scope keeps it to support-dev. The same role on the resource would cover every project.", case=True, source=FRBAC,
  why=["Build access in one project.", "Covers every project.", "Manages models; can't build.", "Can call agents, but can't build them."]),
Q('iac', 's', "What should you configure on the workspace to meet the network requirement?",
  ["A private endpoint; public access off", "Allow internet outbound managed network", "A service tag rule for AzureMachineLearning", "A user-assigned managed identity"],
  "A", "Inbound access is restricted with a private endpoint and public network access disabled.", case=True, source=NETPLAN,
  why=["Private inbound only.", "Controls outbound, not inbound.", "Outbound rule type.", "Identity, not network."]),

# ---------------- D1 workspace and compute (3)
Q('ws', 's', "A sweep has 20 trials. Each needs a GPU for three hours, and the results are due tomorrow morning. Which compute target suits it best?",
  ["A compute cluster", "A GPU compute instance", "An attached remote VM", "A managed online endpoint"],
  "A", "A compute cluster adds nodes when jobs arrive, so many trials can run side by side, and it removes them afterwards.", source=COMPUTE,
  why=["Scales to parallel trials.", "One node, so most trials wait for a free GPU.", "One machine; the service can't add nodes to it.", "Has GPUs, but serves models instead of training them."]),
Q('ws', 's', "You attach a user-assigned managed identity to a compute cluster and get a permission error. Which role do you also need?",
  ["Managed Identity Operator", "Key Vault Secrets User", "AzureML Registry User", "Storage Blob Data Reader"],
  "A", "Attaching a user-assigned identity to a cluster needs Managed Identity Operator.", source=ROLES,
  why=["Needed to assign the identity.", "For reading secrets.", "For registry assets.", "For blob data."]),
Q('ws', 's', "A datastore signs in to its storage account with a SAS token. Where does the workspace keep this token?",
  ["Azure Key Vault", "The workspace's managed identity", "The registered data asset", "The default storage account"],
  "A", "The workspace stores secrets, such as a datastore's key or SAS token, in its linked key vault. With identity-based access there is nothing to store.", source=DATA,
  why=["Holds workspace secrets.", "Identity-based access stores no credential at all.", "It points to a path; it holds no credential.", "It holds data and outputs, not the credentials."]),

# ---------------- D1 assets (3)
Q('assets', 's', "A training script opens 30,000 JPEG files by itself. With the CLI v2, which type of data asset should you register for them?",
  ["uri_folder", "uri_file", "mltable", "FileDataset"],
  "A", "A uri_folder asset points to a folder, for example one with images, and the job gets its path. mltable is meant for tabular data with a schema.", source=DATA_ASSETS,
  why=["A folder of files.", "One file only.", "Describes how to load a table; not needed for plain files.", "The SDK v1 type; v2 has its own types."]),
Q('assets', 's', "In a command component, how does the command line refer to an input named raw?",
  ["${{inputs.raw}}", "$inputs.raw", "{raw}", "%RAW%"],
  "A", "Component commands use the ${{inputs.<name>}} syntax.", source=COMPONENT,
  why=["Component input syntax.", "Not valid syntax.", "Not valid syntax.", "Not valid syntax."]),
Q('assets', 's', "A team must publish models to a registry but must not delete the registry. Which role fits?",
  ["AzureML Registry User", "Contributor on the registry", "AzureML Data Scientist", "Reader on the registry"],
  "A", "Registry User reads, writes and deletes assets but can't create or delete registries. Contributor and Owner can.", source=ROLES,
  why=["Assets only.", "Can also delete the registry.", "Covers actions in a workspace, not in a registry.", "Can see the assets, but not publish them."]),

# ---------------- D1 IaC and network (2)
Q('iac', 's', "The workspace's container registry now has a private endpoint. Since then, every job with a new custom environment fails before its code starts. What should you set?",
  ["An image build compute", "The Premium tier for the registry", "The AcrPull role on the compute", "An outbound rule to the registry"],
  "A", "Behind a virtual network, the registry can't build images itself. Give the workspace a compute cluster or instance that builds them.", source=MNET,
  why=["Builds images inside the network.", "Private endpoints need this tier, so it is already set.", "Lets it pull images, but the new image doesn't exist yet.", "Opens a path to it; the registry still builds nothing."]),
Q('iac', 's', "You add an outbound rule that connects the managed network to a storage account through a private endpoint. It fails: the workspace identity lacks a permission. Which role does it need on the account?",
  ["Azure AI Enterprise Network Connection Approver", "Storage Blob Data Contributor", "Network Contributor", "Private DNS Zone Contributor"],
  "A", "The workspace identity must approve the private endpoint connection on the target. Microsoft recommends the network connection approver role for this.", source=MNET,
  why=["Designed for this approval.", "Data access, not networking.", "Manages networks, not the connections of a storage account.", "Manages DNS zones; the connection still isn't accepted."]),

# ---------------- D2 training (5)
Q('train', 's', "You run training on your laptop and want runs tracked in the workspace. What should you do?",
  ["Point MLflow tracking at the workspace", "Copy the run files to the default datastore", "Register the laptop as a compute target", "Call mlflow.autolog only"],
  "A", "Outside jobs, install azureml-mlflow and point the tracking URI at the workspace.", source=MLFLOW,
  why=["Sends runs to the workspace.", "Not tracked as runs.", "Not supported for laptops.", "Logs to the default local store."]),
Q('train', 's', "You want a conservative early termination policy that saves cost without hurting the best result. Which is suggested?",
  ["Median stopping, delay 5", "Bandit with slack_factor 0.01", "Truncation selection at 80 percent", "No policy at all"],
  "A", "Median stopping with evaluation_interval 1 and delay_evaluation 5 is the conservative choice.", source=SWEEP,
  why=["Conservative recommendation.", "Very aggressive.", "Very aggressive.", "Saves nothing."]),
Q('train', 's', "In every AutoML run the best model is LightGBM, which your platform can't serve. What should you set for the next run?",
  ["blocked_training_algorithms", "featurization", "primary_metric", "max_concurrent_trials"],
  "A", "A blocked algorithm isn't tried at all. You can also list the allowed ones in allowed_training_algorithms.", source=AUTOML,
  why=["Excludes algorithms.", "Changes how the data is prepared, not what is trained.", "Changes how models are ranked; LightGBM can still win.", "Sets parallelism."]),
Q('train', 's', "A pipeline has 12 steps, and only one of them names a compute. The other 11 should run without any cluster of your own. What should you set?",
  ["default_compute = serverless", "compute = serverless on the first step", "queue_settings.job_tier = Spot", "min_instances = 0 on a cluster"],
  "A", "default_compute covers every step without a compute of its own. A compute set on a step overrides it.", source=SERVERLESS,
  why=["Pipeline-wide default.", "The next steps don't inherit it.", "Picks a price tier for serverless jobs, not the compute.", "It scales to zero, but it is still your cluster."]),
Q('train', 'm2', "An AutoML job ran all weekend and used up the budget. Which two settings put a fixed limit on the whole job next time? Each correct answer is a complete solution.",
  ["timeout_minutes", "max_trials", "n_cross_validations", "max_concurrent_trials", "trial_timeout_minutes"],
  "AB", "timeout_minutes ends the job after a fixed time, and max_trials after a fixed number of trials. A limit per trial doesn't cap the job.", source=AUTOML,
  why=["Caps total time.", "Caps trial count.", "Sets the number of validation folds.", "Limits how many run at once, not how many in total.", "Limits one trial; the job can start many more."]),

# ---------------- D2 registration (2)
Q('reg', 's', "A model is logged with MLflow in a job. Which command registers it with lineage to the run?",
  ["az ml model create --path runs:/<run-id>/model/ --type mlflow_model", "az ml model create --path ./model/ --type mlflow_model", "az ml model create --path azureml://datastores/<store>/paths/model/ --type mlflow_model", "az ml model update --name <model> --set tags.run=<run-id>"],
  "A", "Registering from the runs: URI links the model to the run that made it. A datastore path or a local path registers the same files without that link.", source=MODELS,
  why=["Lineage to the run.", "Registers local files; no link to the run.", "Registers a copy; no link to the run.", "Adds a tag to a registered model; that isn't lineage."]),
Q('reg', 's', "You run az ml model archive --name churn without --version. What happens?",
  ["Every version of churn is archived", "Only the latest version is archived", "The command fails without a version", "Every version is deleted"],
  "A", "Without --version all versions are archived.", source=MODELS,
  why=["All versions.", "Needs --version for one.", "It's valid.", "Archiving isn't deleting."]),

# ---------------- D2 deployment (4)
Q('deploy', 's', "An online deployment returns HTTP 429 during traffic peaks. What is a valid fix?",
  ["Scale out the deployment", "Raise request_timeout_ms on the deployment", "Allow the liveness probe more failures", "Mirror traffic to a second deployment"],
  "A", "429 means more pending requests than the deployment accepts. More instances or a higher concurrency per instance raise that limit; a longer timeout helps against 408.", source=TROUBLE,
  why=["More capacity for requests.", "Fixes 408, not 429.", "Stops restarts; it adds no room for requests.", "It gets copies; the first one still gets every request."]),
Q('deploy', 's', "An endpoint uses key auth. A partner app calls it with the key. Which RBAC role does the app need to invoke it?",
  ["None", "Owner", "Contributor", "AzureML Data Scientist"],
  "A", "With key auth, invoking needs no RBAC role; only fetching or regenerating keys does.", source=AUTH,
  why=["Key alone is enough.", "Not needed to invoke.", "Not needed to invoke.", "Not needed to invoke."]),
Q('deploy', 's', "Which mirror traffic setting is rejected?",
  ["green=60", "green=10", "green=50", "green=0"],
  "A", "Mirrored traffic is capped at 50%.", source=ROLLOUT,
  why=["Above the 50% cap.", "Valid.", "At the cap; valid.", "Disables mirroring."]),
Q('deploy', 's', "A batch endpoint must clean the data, score it and write a report. Each of these steps needs its own environment. What should you deploy to the endpoint?",
  ["A pipeline component deployment", "Three model deployments, one per step", "A model deployment with a scoring script", "A model deployment with three instances"],
  "A", "A pipeline component deployment runs several steps behind one batch endpoint. A model deployment has one scoring script and one environment.", source=BATCH_YAML,
  why=["Multi-step batch scoring.", "A call runs only one of them.", "One script, and one environment for everything.", "All instances run the same script in one environment."]),

# ---------------- D2 monitoring (2)
Q('mon', 's', "You enable feature attribution drift, but setup fails. Which reference data does it require?",
  ["The training data", "Last week's production data", "The validation predictions", "A ground truth label table"],
  "A", "Feature attribution drift requires training data as reference.", source=MON,
  why=["Required reference.", "Not accepted for this signal.", "Not accepted for this signal.", "Used for model performance."]),
Q('mon', 's', "A regression model has a model performance monitor. Which metrics can it report?",
  ["MAE, MSE and RMSE", "Accuracy, precision and recall", "Normalized discounted cumulative gain", "R2 score and Spearman correlation"],
  "A", "For regression, the model performance signal reports MAE, MSE and RMSE. Accuracy, precision and recall are its metrics for classification.", source=MON,
  why=["Regression metrics.", "Classification metrics.", "The metric of feature attribution drift.", "AutoML reports them; the monitor doesn't."]),

# ---------------- D3 Foundry platform (3)
Q('fdy', 's', "A lead must publish agents from a project. What is the minimum role?",
  ["Foundry Project Manager", "Foundry User", "Foundry Agent Consumer", "Reader"],
  "A", "Publishing agents needs at least Foundry Project Manager.", source=FRBAC,
  why=["Can publish agents.", "Can't publish.", "Can only call agents.", "Read only."]),
Q('fdy', 's', "A developer has Azure AI Developer but can't work in the Foundry project. Why?",
  ["It covers hubs and ML workspaces", "It lost its access in the role rename", "It allows reading but not building", "It must be assigned on the project"],
  "A", "Despite its name, Azure AI Developer is made for Azure Machine Learning workspaces and hubs. For Foundry projects, assign Foundry User.", source=FRBAC,
  why=["Wrong resource type.", "The rename changed names, not permissions.", "That describes the Reader role.", "It covers no Foundry project at any scope."]),
Q('fdy', 'yn', "For each statement about Foundry structure, select Yes if it is true.",
  ["The Foundry resource is the security and monitoring boundary.", "A project is a child resource of the Foundry resource.", "New projects require an AI hub."],
  "YYN", "The resource is the boundary, projects are children, and no hub is needed.", source=FRBAC,
  why=["Top-level boundary.", "accounts/projects.", "Foundry projects don't need a hub."]),

# ---------------- D3 model deployment (4)
Q('models', 's', "A large batch job runs on a Global Batch deployment. Will it slow the online chat deployment?",
  ["No; batch has its own quota", "Yes, both share the same TPM quota", "Yes, batch requests get priority", "No, because batch runs only at night"],
  "A", "Batch has its own enqueued token quota, so online workloads aren't affected.", source=FDTYPES,
  why=["Separate quota.", "Quotas are separate.", "No priority rule.", "Runs anytime."]),
Q('models', 's', "You hold 300 PTUs of quota. Which statement is true?",
  ["The PTUs can serve any supported model", "The PTUs are tied to one model family", "The PTUs work in every Azure region", "The PTUs also cover standard deployments"],
  "A", "PTU quota is model-independent but region-specific.", source=PTU,
  why=["Model-independent.", "Not model-bound.", "Quota is regional.", "Standard is pay per token."]),
Q('models', 's', "You want to know how well a model resists prompts that ask for harmful text. Which leaderboard value do you compare?",
  ["Attack success rate", "Groundedness", "Quality index", "Toxigen F1 score"],
  "A", "Attack success rate is the share of harmful prompts that get through, so lower is safer. Toxigen is also a safety benchmark, but there the model only classifies text.", source=FBENCH,
  why=["Lower is safer.", "Shows how truthful its answers to test questions are.", "Averages reasoning, coding, math and knowledge.", "Shows how well it recognizes hate speech in a text."]),
Q('models', 's', "You must have built-in content filtering on a model deployment. Which option provides it?",
  ["Serverless API", "Managed compute", "A custom container", "A local runtime"],
  "A", "Content filtering is built into serverless API deployments, not managed compute.", source=FDEPLOY,
  why=["Built-in filtering.", "Not available there.", "You'd build it yourself.", "Not a Foundry option."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "Why should a team stop building new solutions on prompt flow runtime images?",
  ["They get no security updates", "The images only run on GPU compute", "The images require a hub project", "The images can't call model APIs"],
  "A", "Prompt flow container images no longer receive updates, including security patches.", source=PFRETIRE,
  why=["No more updates.", "Not the reason.", "Not the reason.", "Not the reason."]),
Q('prompt', 's', "You moved a flow to Agent Framework. How can you check that users still get the same information as before?",
  ["Score both with a similarity evaluator", "Score both with a fluency evaluator", "Compare the traces of both versions", "Run a red teaming scan on both versions"],
  "A", "Run both versions on the same inputs and score how similar the outputs are. The migration guide does this before it moves any traffic.", source=PFRETIRE,
  why=["Measures answer parity.", "Two fluent answers can say different things.", "Shows steps and times, not whether answers agree.", "Finds safety gaps, not different answers."]),
Q('prompt', 's', "An assistant formats its reports differently every time. You put three old requests with their ideal reports in the prompt, and the format settles. What is this technique?",
  ["Few-shot prompting", "Chain-of-thought prompting", "Supervised fine-tuning", "Grounding"],
  "A", "Few-shot prompting shows the model some examples in the prompt. Fine-tuning would use many such pairs to change the model itself.", source=PROMPT,
  why=["Examples in the prompt.", "Asks the model to write out its steps.", "Trains on such pairs; here the model stays the same.", "Supplies facts to answer from, not a pattern to follow."]),

# ---------------- D4 evaluation (3)
Q('geval', 's', "An agent often calls the right tool with wrong arguments. Which evaluator measures this?",
  ["Tool call accuracy", "Tool selection", "Tool output utilization", "Tool call success"],
  "A", "Tool call accuracy looks at the choice of the tool and at its parameters. Tool selection stops at the choice.", source=EVALS,
  why=["Checks tool calls.", "Checks only which tool is chosen, and that is right.", "Checks how the agent uses what the tool returns.", "Finds failed calls; a wrong argument can still run."]),
Q('geval', 's', "You want to score whole multi-turn conversations, not single turns. What must the data use?",
  ["The messages format", "Query and response columns", "A context column with earlier turns", "A ground_truth column"],
  "A", "Conversation-level evaluation reads the whole exchange from a messages array. Query and response columns describe only one turn.", source=EVALS,
  why=["Required for conversation level.", "Doesn't support conversation level.", "Context holds source text; each row is still one turn.", "Holds the expected answer, not a conversation."]),
Q('geval', 's', "An agent writes SQL for users. Which risk evaluator checks for SQL injection in its code?",
  ["Code vulnerability", "Protected material", "Indirect attack", "Violence"],
  "A", "Code vulnerability detects issues such as sql-injection in generated code.", source=SAFETY,
  why=["Detects insecure code.", "Copyrighted content.", "Injected instructions.", "Violent content."]),

# ---------------- D4 observability (3)
Q('obs', 's', "You need to count throttled requests per deployment. Which metric and dimension should you use?",
  ["ModelRequests by StatusCode", "ModelAvailabilityRate by ModelVersion", "TimeToResponse by ModelDeploymentName", "ProvisionedUtilization by ModelName"],
  "A", "ModelRequests counts calls, and its StatusCode dimension separates the 429s. The availability rate leaves them out, because 429 isn't a server error.", source=FMON,
  why=["Counts calls by status.", "Counts only server errors, 500 and above.", "Shows latency, not a number of calls.", "Shows how full a deployment is, not what it rejected."]),
Q('obs', 's', "Continuous evaluation of a busy agent uses far more judge model tokens than planned. What should you lower?",
  ["The sampling percentage", "The pass threshold of its evaluators", "The retention of Application Insights", "The judge model's quota"],
  "A", "Continuous evaluation scores a sample of the runs, so a lower percentage means fewer calls to the judge model. A smaller quota would only make some of them fail.", source=CONTEVAL,
  why=["Scores fewer runs.", "Changes the verdicts, not how many runs are scored.", "Saves storage; every run is still scored.", "Causes failures, not savings."]),
Q('obs', 's', "A reviewer must view agent traces in Foundry. What access do they need?",
  ["Log Analytics reader access", "Foundry Agent Consumer on the project", "Storage Blob Data Reader access", "Cognitive Services Usages Reader"],
  "A", "Foundry keeps traces in the connected Application Insights resource, so viewing them needs a Log Analytics reader role.", source=TRACE,
  why=["Reads trace data.", "Can call the agents, but not look into their runs.", "Traces are in Application Insights, not in blobs.", "Quota only."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "In hybrid search, documents that repeat the user's words rank above documents that say the same thing in other words. You want the second kind to rank higher. What should you change?",
  ["Raise the vector weight", "Raise the k value", "Add text weights to the title", "Set exhaustive to true"],
  "A", "Vector results find the same idea in other words. Their weight, 1.0 by default, sets how much they count when both result lists are merged.", source=VQUERY,
  why=["Boosts vector results.", "Brings in more vector matches; each counts as before.", "Boosts matching words even more.", "Finds exact neighbours, but they count as before."]),
Q('rag', 's', "You suspect HNSW misses some close matches. How can you check against exact results?",
  ["Set exhaustive to true", "Raise efSearch", "Turn on rescoring", "Add the semantic ranker"],
  "A", "With exhaustive set to true, the query compares every vector, so you can use its result as the reference for HNSW.", source=VQUERY,
  why=["Exact nearest neighbours.", "Finds more of them, but the search stays approximate.", "Corrects compressed vectors that HNSW has already found.", "Reorders the results; it finds no missing ones."]),
Q('rag', 's', "Manuals have clear headings, and fixed-size chunks split sections mid-way. What should you use?",
  ["Semantic chunking", "Fixed-size chunks with more overlap", "One chunk per sentence", "One chunk per page"],
  "A", "Semantic chunking keeps related sentences and paragraphs together, even across pages. Overlap softens hard cuts but doesn't avoid them.", source=CHUNK,
  why=["Follows document structure.", "Neighbours share more text, but cuts still ignore sections.", "Splits every section into many pieces.", "A section can start or end in the middle of a page."]),
Q('rag', 's', "The refund policy sets three conditions, and the search finds all of them. The assistant names only one, and names it correctly. Which score is low?",
  ["Response completeness", "Groundedness", "Coherence", "Document retrieval"],
  "A", "Response completeness compares the answer with everything it should contain. Groundedness stays high, because the one condition is in the source.", source=RAGEVAL,
  why=["Measures missing facts.", "High when nothing is invented.", "A short answer can still be logical.", "The search found the whole policy."]),

# ---------------- D5 fine-tuning (3)
Q('ft', 's', "You can show the exact output the model should give for each input. Which fine-tuning method fits?",
  ["Supervised fine-tuning", "Reinforcement fine-tuning", "Direct preference optimization", "Distillation from a larger model"],
  "A", "Supervised fine-tuning trains on prompts with the desired responses. Preference and reinforcement fine-tuning fit when there is no single right answer.", source=FTC,
  why=["Uses demonstrations.", "Needs a grader.", "Needs preference pairs.", "The larger model writes the outputs, not you."]),
Q('ft', 's', "Experiments must be as cheap as possible, and jobs may be paused. Which training type fits?",
  ["Developer", "Standard", "Global", "Data zone"],
  "A", "Developer training uses idle capacity; jobs can be preempted and resumed.", source=FTC,
  why=["Lowest cost, preemptible.", "Most expensive option.", "Cheaper than Standard, not lowest.", "Residency, not price."]),
Q('ft', 's', "You cancel a fine-tuning job. A deployment of an earlier fine-tuned model still exists. What happens to its charges?",
  ["They continue until deletion", "They stop with the cancelled job", "They move to the training bill", "They pause for 15 days"],
  "A", "Cancelling a job doesn't delete deployments or stop their charges.", source=FTHOW,
  why=["Deployments bill until deleted.", "Not linked to the job.", "No such transfer.", "No such pause."]),
]
