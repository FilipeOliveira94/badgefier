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
Q('reg', 's', "Which Responsible AI dashboard component meets the auditors' requirement?",
  ["Model interpretability", "Counterfactual what-if", "Error analysis", "Causal analysis"],
  "A", "Interpretability shows global and individual (local) feature importance.", case=True, source=RAI,
  why=["Global and local importance.", "Shows changes that flip a result.", "Finds error-heavy cohorts.", "Estimates treatment effects."]),
Q('mon', 's', "Which monitoring signal tracks production accuracy once the loan outcomes arrive?",
  ["Model performance", "Data drift on the input features", "Prediction drift on the outputs", "Data quality on the input features"],
  "A", "Model performance compares predictions with ground truth labels.", case=True, source=MON,
  why=["Uses the arriving labels.", "Doesn't measure accuracy.", "Doesn't measure accuracy.", "Doesn't measure accuracy."]),
Q('models', 's', "Which deployment type should the support agent's model use?",
  ["Data Zone Provisioned", "Global Provisioned", "Data Zone Standard", "Global Standard"],
  "A", "Data Zone Provisioned keeps processing in the EU zone with reserved throughput.", case=True, source=FDTYPES,
  why=["EU zone and reserved capacity.", "Processing may leave the EU.", "No guaranteed throughput.", "Neither requirement met."]),
Q('geval', 's', "Which evaluator should the pull request workflow run to meet the content requirement?",
  ["Hate and unfairness", "Groundedness", "Coherence", "Fluency"],
  "A", "Hate and unfairness is a risk and safety evaluator with a 0–7 severity scale.", case=True, source=SAFETY,
  why=["Detects hateful or unfair content.", "Checks faithfulness to context.", "Checks logical flow.", "Checks language quality."]),
Q('fdy', 's', "Which role assignment should developers get?",
  ["Foundry User on support-dev", "Foundry User on the Foundry resource", "Foundry Account Owner on the resource", "Contributor on the resource group"],
  "A", "Foundry User at project scope allows building only in that project, with no model management.", case=True, source=FRBAC,
  why=["Build access in one project.", "Covers every project.", "Manages models; can't build.", "Manages everything."]),
Q('iac', 's', "What should you configure on the workspace to meet the network requirement?",
  ["A private endpoint; public access off", "Allow internet outbound managed network", "A service tag rule for AzureMachineLearning", "A user-assigned managed identity"],
  "A", "Inbound access is restricted with a private endpoint and public network access disabled.", case=True, source=NETPLAN,
  why=["Private inbound only.", "Controls outbound, not inbound.", "Outbound rule type.", "Identity, not network."]),

# ---------------- D1 workspace and compute (3)
Q('ws', 's', "A sweep runs 20 trials in parallel on GPU nodes. Which compute target suits it best?",
  ["A compute cluster", "A single compute instance", "The developer's laptop", "A local Docker endpoint"],
  "A", "Compute clusters scale out to many nodes for parallel trials.", source=COMPUTE,
  why=["Scales to parallel trials.", "One node only.", "Not a cloud target.", "For testing deployments."]),
Q('ws', 's', "You attach a user-assigned managed identity to a compute cluster and get a permission error. Which role do you also need?",
  ["Managed Identity Operator", "Key Vault Secrets User", "AzureML Registry User", "Storage Blob Data Reader"],
  "A", "Attaching a user-assigned identity to a cluster needs Managed Identity Operator.", source=ROLES,
  why=["Needed to assign the identity.", "For reading secrets.", "For registry assets.", "For blob data."]),
Q('ws', 's', "Where does a workspace keep the account key of a credential-based datastore?",
  ["Azure Key Vault", "Application Insights", "Azure Container Registry", "The compute instance disk"],
  "A", "Workspaces store secrets such as datastore credentials in the linked Key Vault.", source=DATA,
  why=["Holds workspace secrets.", "Holds telemetry.", "Holds images.", "Not a secret store."]),

# ---------------- D1 assets (3)
Q('assets', 's', "A job reads a folder of 30,000 images. Which data asset type should you register?",
  ["uri_folder", "uri_file", "mltable", "custom_model"],
  "A", "uri_folder points at a whole folder.", source=DATA_ASSETS,
  why=["A folder of files.", "One file only.", "Tabular definitions.", "A model type."]),
Q('assets', 's', "In a command component, how does the command line refer to an input named raw?",
  ["${{inputs.raw}}", "$inputs.raw", "{raw}", "%RAW%"],
  "A", "Component commands use the ${{inputs.<name>}} syntax.", source=COMPONENT,
  why=["Component input syntax.", "Not valid syntax.", "Not valid syntax.", "Not valid syntax."]),
Q('assets', 's', "A team must publish models to a registry but must not delete the registry. Which role fits?",
  ["AzureML Registry User", "Owner on the registry", "AzureML Compute Operator", "Reader on the registry"],
  "A", "Registry User reads, writes and deletes assets but can't manage the registry resource.", source=ROLES,
  why=["Assets only.", "Can delete the registry.", "Compute only.", "Can't write assets."]),

# ---------------- D1 IaC and network (2)
Q('iac', 's', "The workspace's container registry is behind a private network, and environment builds fail. What should you set?",
  ["An image build compute", "A public IP on the registry", "A larger compute instance", "A second container registry"],
  "A", "A registry behind a VNet can't build images; set a compute cluster for builds.", source=MNET,
  why=["Builds images inside the network.", "Breaks the isolation.", "Not used for builds.", "Same problem again."]),
Q('iac', 's', "The workspace identity must approve private endpoints to a storage account. Which role should it have on the target?",
  ["Azure AI Enterprise Network Connection Approver", "Storage Blob Data Contributor", "Network Contributor on the subscription", "AzureML Data Scientist"],
  "A", "Since April 2025 approval isn't automatic; assign the network connection approver role.", source=MNET,
  why=["Designed for this approval.", "Data access, not networking.", "Too broad and wrong scope.", "Workspace role."]),

# ---------------- D2 training (5)
Q('train', 's', "You run training on your laptop and want runs tracked in the workspace. What should you do?",
  ["Point MLflow tracking at the workspace", "Copy the run files to the default datastore", "Register the laptop as a compute target", "Call mlflow.autolog only"],
  "A", "Outside jobs, install azureml-mlflow and point the tracking URI at the workspace.", source=MLFLOW,
  why=["Sends runs to the workspace.", "Not tracked as runs.", "Not supported for laptops.", "Logs to the default local store."]),
Q('train', 's', "You want a conservative early termination policy that saves cost without hurting the best result. Which is suggested?",
  ["Median stopping, delay 5", "Bandit with slack_factor 0.01", "Truncation selection at 80 percent", "No policy at all"],
  "A", "Median stopping with evaluation_interval 1 and delay_evaluation 5 is the conservative choice.", source=SWEEP,
  why=["Conservative recommendation.", "Very aggressive.", "Very aggressive.", "Saves nothing."]),
Q('train', 's', "AutoML keeps picking an algorithm that your platform can't serve. What should you set?",
  ["blocked_training_algorithms", "enable_early_termination", "n_cross_validations", "max_concurrent_trials"],
  "A", "Blocking an algorithm removes it from the AutoML search.", source=AUTOML,
  why=["Excludes algorithms.", "Stops a stalled search.", "Sets folds.", "Sets parallelism."]),
Q('train', 's', "Every step of a pipeline should run on serverless compute unless a step says otherwise. What should you set?",
  ["default_compute = serverless", "compute on the first step only", "instance_count to 0 for each step", "queue_settings on the pipeline"],
  "A", "default_compute applies to all steps; a step can override it.", source=SERVERLESS,
  why=["Pipeline-wide default.", "Only that step.", "Not valid.", "Not the compute setting."]),
Q('train', 'm2', "Which two settings cap how long or how much an AutoML job runs? Each correct answer is a complete solution.",
  ["timeout_minutes", "max_trials", "primary_metric", "n_cross_validations", "featurization mode"],
  "AB", "set_limits takes timeout_minutes and max_trials, among others.", source=AUTOML,
  why=["Caps total time.", "Caps trial count.", "Chooses the metric.", "Sets folds.", "Controls preprocessing."]),

# ---------------- D2 registration (2)
Q('reg', 's', "A model is logged with MLflow in a job. Which command registers it with lineage to the run?",
  ["az ml model create --path runs:/<run-id>/model/ --type mlflow_model", "az ml model create --path ./model.pkl --type custom_model", "az ml data create --path runs:/<run-id>/model/ --type uri_folder", "az ml job download --name <run-id> --output-name model"],
  "A", "Registering from the runs: URI as an MLflow model keeps lineage to the run.", source=MODELS,
  why=["Lineage to the run.", "Local file, no lineage.", "Creates data, not a model.", "Downloads; doesn't register."]),
Q('reg', 's', "You run az ml model archive --name churn without --version. What happens?",
  ["Every version of churn is archived", "Only the latest version is archived", "The command fails without a version", "Every version is deleted"],
  "A", "Without --version all versions are archived.", source=MODELS,
  why=["All versions.", "Needs --version for one.", "It's valid.", "Archiving isn't deleting."]),

# ---------------- D2 deployment (4)
Q('deploy', 's', "An online deployment returns HTTP 429 during traffic peaks. What is a valid fix?",
  ["Scale out the deployment", "Raise request_timeout_ms on the deployment", "Switch the endpoint to aml_token auth", "Move the model to a batch endpoint"],
  "A", "429 means too many pending requests; scale out or allow more concurrency and back off.", source=TROUBLE,
  why=["More capacity for requests.", "Fixes 408, not 429.", "Auth doesn't add capacity.", "Changes the use case."]),
Q('deploy', 's', "An endpoint uses key auth. A partner app calls it with the key. Which RBAC role does the app need to invoke it?",
  ["None", "Owner", "Contributor", "AzureML Data Scientist"],
  "A", "With key auth, invoking needs no RBAC role; only fetching or regenerating keys does.", source=AUTH,
  why=["Key alone is enough.", "Not needed to invoke.", "Not needed to invoke.", "Not needed to invoke."]),
Q('deploy', 's', "Which mirror traffic setting is rejected?",
  ["green=60", "green=10", "green=50", "green=0"],
  "A", "Mirrored traffic is capped at 50%.", source=ROLLOUT,
  why=["Above the 50% cap.", "Valid.", "At the cap; valid.", "Disables mirroring."]),
Q('deploy', 's', "Batch scoring needs three steps: preprocess, score and post-process. What should you deploy to the batch endpoint?",
  ["A pipeline component deployment", "Three model deployments in parallel", "A managed online deployment", "A compute instance schedule"],
  "A", "Batch endpoints can deploy pipeline components for multi-step scoring.", source=BATCH_YAML,
  why=["Multi-step batch scoring.", "Doesn't chain steps.", "Real-time, not batch.", "Not a deployment type."]),

# ---------------- D2 monitoring (2)
Q('mon', 's', "You enable feature attribution drift, but setup fails. Which reference data does it require?",
  ["The training data", "Last week's production data", "The validation predictions", "A ground truth label table"],
  "A", "Feature attribution drift requires training data as reference.", source=MON,
  why=["Required reference.", "Not accepted for this signal.", "Not accepted for this signal.", "Used for model performance."]),
Q('mon', 's', "A regression model has a model performance monitor. Which metrics can it report?",
  ["MAE, MSE and RMSE", "Accuracy, precision and recall", "Null rate and type errors", "PSI and Jensen-Shannon"],
  "A", "Regression model performance uses MAE, MSE and RMSE.", source=MON,
  why=["Regression metrics.", "Classification metrics.", "Data quality metrics.", "Drift metrics."]),

# ---------------- D3 Foundry platform (3)
Q('fdy', 's', "A lead must publish agents from a project. What is the minimum role?",
  ["Foundry Project Manager", "Foundry User", "Foundry Agent Consumer", "Reader"],
  "A", "Publishing agents needs at least Foundry Project Manager.", source=FRBAC,
  why=["Can publish agents.", "Can't publish.", "Can only call agents.", "Read only."]),
Q('fdy', 's', "A developer has Azure AI Developer but can't work in the Foundry project. Why?",
  ["It covers hubs and ML workspaces", "That role is only for reading quota", "That role needs a private endpoint", "That role works only in the portal"],
  "A", "Azure AI Developer covers Azure Machine Learning workspaces and hubs, not Foundry projects.", source=FRBAC,
  why=["Wrong resource type.", "That's Usages Reader.", "Network isn't the issue.", "Not a limitation."]),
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
Q('models', 's', "Which leaderboard value is better when it is lower?",
  ["Attack success rate", "Quality index", "Throughput", "Toxigen F1"],
  "A", "Lower attack success rate means a safer model.", source=FBENCH,
  why=["Lower is safer.", "Higher is better.", "Higher is better.", "Higher is better."]),
Q('models', 's', "You must have built-in content filtering on a model deployment. Which option provides it?",
  ["Serverless API", "Managed compute", "A custom container", "A local runtime"],
  "A", "Content filtering is built into serverless API deployments, not managed compute.", source=FDEPLOY,
  why=["Built-in filtering.", "Not available there.", "You'd build it yourself.", "Not a Foundry option."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "Why should a team stop building new solutions on prompt flow runtime images?",
  ["They get no security updates", "The images only run on GPU compute", "The images require a hub project", "The images can't call model APIs"],
  "A", "Prompt flow container images no longer receive updates, including security patches.", source=PFRETIRE,
  why=["No more updates.", "Not the reason.", "Not the reason.", "Not the reason."]),
Q('prompt', 's', "After moving a flow to Agent Framework, how can you check that answers still match the old flow?",
  ["Score both with a similarity evaluator", "Compare the two source files line by line", "Count the tokens of each response", "Ask the model if they match"],
  "A", "The migration guidance validates parity by scoring outputs with a similarity evaluator.", source=PFRETIRE,
  why=["Measures answer parity.", "Code differs by design.", "Length isn't meaning.", "Not a reliable test."]),
Q('prompt', 's', "A prompt asks for a task with no examples. A version that adds three examples works better. What is this technique?",
  ["Few-shot prompting", "Zero-shot prompting", "Fine-tuning", "Retrieval"],
  "A", "Adding examples in the prompt is few-shot prompting.", source=PROMPT,
  why=["Examples in the prompt.", "That's the version with none.", "Changes model weights.", "Fetches documents."]),

# ---------------- D4 evaluation (3)
Q('geval', 's', "An agent often calls the right tool with wrong arguments. Which evaluator measures this?",
  ["Tool call accuracy", "Intent resolution", "Fluency", "Coherence"],
  "A", "Tool call accuracy checks tool choice and arguments.", source=EVALS,
  why=["Checks tool calls.", "Checks understanding of intent.", "Language quality.", "Logical flow."]),
Q('geval', 's', "You want to score whole multi-turn conversations, not single turns. What must the data use?",
  ["The messages format", "Query and response columns", "A ground_truth column", "One row per token"],
  "A", "Conversation-level evaluation requires the messages data format.", source=EVALS,
  why=["Required for conversation level.", "Doesn't support conversation level.", "Not the requirement.", "Not a format."]),
Q('geval', 's', "An agent writes SQL for users. Which risk evaluator checks for SQL injection in its code?",
  ["Code vulnerability", "Protected material", "Indirect attack", "Violence"],
  "A", "Code vulnerability detects issues such as sql-injection in generated code.", source=SAFETY,
  why=["Detects insecure code.", "Copyrighted content.", "Injected instructions.", "Violent content."]),

# ---------------- D4 observability (3)
Q('obs', 's', "You need to count throttled requests per deployment. Which metric and dimension should you use?",
  ["ModelRequests by StatusCode", "TotalTokens split by ModelName", "TimeToResponse split by Region", "InputTokens split by ApiName"],
  "A", "ModelRequests has a StatusCode dimension; filter for 429.", source=FMON,
  why=["Counts calls by status.", "Tokens; no status.", "Latency, not counts.", "Tokens; no status."]),
Q('obs', 's', "Continuous evaluation would score every agent run and cost too much. What should you lower?",
  ["The sampling percentage", "The Application Insights retention", "The trace span count", "The judge model's quota"],
  "A", "Continuous evaluation samples runs; a lower sampling rate scores fewer of them.", source=CONTEVAL,
  why=["Scores fewer runs.", "Storage only.", "Not a setting.", "Causes failures, not savings."]),
Q('obs', 's', "A reviewer must view agent traces in Foundry. What access do they need?",
  ["Log Analytics reader access", "Foundry Account Owner on the resource", "Owner on the storage account", "Cognitive Services Usages Reader"],
  "A", "Viewing traces needs read access to the connected Application Insights data.", source=TRACE,
  why=["Reads trace data.", "Not needed for traces.", "Unrelated resource.", "Quota only."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "In hybrid queries, vector matches should count more than keyword matches. What should you change?",
  ["Raise the vector weight", "Lower the k value", "Add an orderby clause", "Turn off the semantic ranker"],
  "A", "weight (default 1.0) scales a vector query's influence in fusion.", source=VQUERY,
  why=["Boosts vector results.", "Returns fewer matches.", "Overrides relevance.", "Unrelated to weighting."]),
Q('rag', 's', "You suspect HNSW misses some close matches. How can you check against exact results?",
  ["Set exhaustive to true", "Raise the chunk overlap", "Add a keyword query", "Enable the semantic ranker"],
  "A", "exhaustive=true runs exact KNN for that query.", source=VQUERY,
  why=["Exact nearest neighbours.", "Changes the index content.", "Adds a different result set.", "Reranks; still approximate."]),
Q('rag', 's', "Manuals have clear headings, and fixed-size chunks split sections mid-way. What should you use?",
  ["Semantic chunking", "Larger fixed chunks with no overlap", "One chunk per whole document", "Random chunk boundaries"],
  "A", "Semantic or structure-based chunking keeps related sections together.", source=CHUNK,
  why=["Follows document structure.", "Still splits sections.", "Too large to embed well.", "Worse than fixed size."]),
Q('rag', 's', "Answers contain no invented facts but often miss key details. Which score is low?",
  ["Response completeness", "Groundedness", "Fluency", "Coherence"],
  "A", "Completeness is recall; groundedness is precision.", source=RAGEVAL,
  why=["Measures missing facts.", "High when nothing is invented.", "Language only.", "Flow only."]),

# ---------------- D5 fine-tuning (3)
Q('ft', 's', "You can show the exact output the model should give for each input. Which method fits?",
  ["Supervised fine-tuning", "Reinforcement fine-tuning", "Direct preference optimization", "Semantic ranking"],
  "A", "SFT trains on prompts with the desired responses.", source=FTC,
  why=["Uses demonstrations.", "Needs a grader.", "Needs preference pairs.", "Not training."]),
Q('ft', 's', "Experiments must be as cheap as possible, and jobs may be paused. Which training type fits?",
  ["Developer", "Standard", "Global", "Data zone"],
  "A", "Developer training uses idle capacity; jobs can be preempted and resumed.", source=FTC,
  why=["Lowest cost, preemptible.", "Most expensive option.", "Cheaper than Standard, not lowest.", "Residency, not price."]),
Q('ft', 's', "You cancel a fine-tuning job. A deployment of an earlier fine-tuned model still exists. What happens to its charges?",
  ["They continue until deletion", "They stop with the cancelled job", "They move to the training bill", "They pause for 15 days"],
  "A", "Cancelling a job doesn't delete deployments or stop their charges.", source=FTHOW,
  why=["Deployments bill until deleted.", "Not linked to the job.", "No such transfer.", "No such pause."]),
]
