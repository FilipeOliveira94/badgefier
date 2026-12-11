from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 1"
CASE_NAME = "Contoso Pharmaceuticals"
CASE = """
**Overview.** Contoso Pharmaceuticals builds a hospital readmission-risk model and a clinician assistant that answers questions from internal treatment guidelines.

**Existing environment.**
- Two Azure Machine Learning workspaces, mlw-dev and mlw-prod, in the same Microsoft Entra tenant.
- Data scientists hold the AzureML Data Scientist role in mlw-dev and train models in notebooks.
- A Microsoft Foundry resource in West Europe hosts the clinician assistant, which uses a retrieval step over the guideline documents.
- Deployment workflows run in GitHub Actions.

**Requirements.**
- The exact model version validated in mlw-dev must be deployed in mlw-prod without retraining.
- Data scientists must create their own compute clusters but must not change workspace settings.
- GitHub workflows must not store any Azure client secret.
- Prompts and responses of the assistant must be processed only inside the EU.
- A new model version must receive a copy of live requests before any caller sees its predictions.
- Before each release, the team must confirm that assistant answers stay within the retrieved guideline text.
"""

QS = [
# ---------------- case study (6)
Q('assets', 's', "How should Contoso make the validated readmission model available to mlw-prod?",
  ["Share the model version through a registry", "Retrain the model in mlw-prod from the same notebook", "Copy the model files to the mlw-prod default datastore", "Export the model as ONNX and attach it to the endpoint"],
  "A", "Registries hold one versioned copy of a model that several workspaces can deploy, which meets the no-retraining rule.", case=True, source=REGISTRIES,
  why=["Same version, usable from both workspaces.", "Retraining breaks the exact-version rule.", "Loses registry versioning and lineage.", "Format change; not a promotion mechanism."]),
Q('ws', 's', "Which role should be added for the data scientists in mlw-dev to meet the compute requirement?",
  ["AzureML Compute Operator", "Contributor", "Owner", "AzureML Registry User"],
  "A", "AzureML Data Scientist can't create compute; Compute Operator adds only that, without workspace changes.", case=True, source=ROLES,
  why=["Adds compute management only.", "Also allows changing the workspace.", "Also allows role assignments.", "Covers registry assets, not compute."]),
Q('iac', 's', "How should the GitHub workflows authenticate to Azure?",
  ["OpenID Connect with a federated identity credential", "A service principal with a client secret in GitHub", "A personal access token stored as a repository secret", "The workspace storage account key in a variable"],
  "A", "OIDC lets GitHub exchange its own token for an Azure token, so no client secret is stored.", case=True, source=GHA,
  why=["No secret stored; recommended option.", "Stores a secret, which is forbidden here.", "Not an Azure sign-in method.", "A secret, and far too broad."]),
Q('models', 's', "Which deployment type should the assistant's chat model use?",
  ["Data Zone Standard", "Global Standard", "Global Batch", "Developer"],
  "A", "Data Zone deployments keep processing inside the EU data zone; Global types may process in any region.", case=True, source=FDTYPES,
  why=["Processing stays in the EU zone.", "Processing may happen in any region.", "Async jobs and global processing.", "Only for testing fine-tuned models."]),
Q('deploy', 's', "A green deployment holds the new model version. What should you configure first on the online endpoint?",
  ["Mirror a share of traffic to green", "Send 10 percent of live traffic to green", "Delete the blue deployment", "Switch the endpoint to aad_token auth"],
  "A", "Mirrored traffic is copied to green, but callers still get blue's responses.", case=True, source=ROLLOUT,
  why=["Shadow copy; callers never see green.", "Callers would get green predictions.", "Removes the rollback path.", "Auth has nothing to do with rollout."]),
Q('geval', 's', "Which evaluator directly checks the release requirement for the assistant?",
  ["Groundedness", "Fluency", "Coherence", "BLEU"],
  "A", "Groundedness checks that the response stays within the supplied context.", case=True, source=RAGEVAL,
  why=["Compares response to retrieved context.", "Language quality only.", "Logical flow only.", "N-gram overlap with a reference answer."]),

# ---------------- D1 workspace and compute (2)
Q('ws', 's', "A training cluster costs money overnight even though no jobs run. What should you change?",
  ["Set minimum nodes to 0", "Increase idle_time_before_scale_down", "Switch the cluster to a larger VM size", "Move the cluster to a different region"],
  "A", "With min instances at 0 the cluster scales to zero nodes when idle.", source=COMPUTE,
  why=["Nodes are released when idle.", "Keeps nodes alive for longer.", "Raises the cost per hour.", "Doesn't stop idle nodes."]),
Q('ws', 's', "A command job has no compute target set. Where does it run?",
  ["On serverless compute", "On the user's compute instance", "On the first compute cluster in the workspace", "The job is rejected until compute is set"],
  "A", "Omitting compute sends the job to serverless compute.", source=SERVERLESS,
  why=["Default when compute is omitted.", "Not chosen automatically.", "No such fallback exists.", "Omitting compute is valid."]),

# ---------------- D1 assets (2)
Q('assets', 's', "An AutoML classification job needs tabular training data with a defined schema. Which data asset type should you register?",
  ["mltable", "uri_file", "uri_folder", "custom_model"],
  "A", "AutoML tabular jobs read MLTable data assets.", source=AUTOML,
  why=["Table definition used by AutoML.", "A single file pointer, no schema.", "A folder pointer, no schema.", "A model type, not data."]),
Q('assets', 's', "You add a package to a registered custom environment. What happens when you register the change?",
  ["A new environment version is created", "The existing version is updated in place", "All past jobs are rebuilt with the package", "The curated base image is modified"],
  "A", "Environments are immutable; every change produces a new version.", source=ENVS,
  why=["Versions are immutable.", "Versions can't be edited.", "Past jobs keep their original image.", "Curated images are Microsoft-managed."]),

# ---------------- D1 IaC and network (2)
Q('iac', 's', "A workspace must block all outbound internet traffic except to pypi.org. Which managed network setup meets this?",
  ["Allow only approved outbound with an FQDN rule", "Allow internet outbound with a service tag rule", "Allow internet outbound with a private endpoint", "Disabled mode with a network security group"],
  "A", "FQDN rules are only available in approved-outbound mode, which blocks everything else.", source=MNET,
  why=["Blocks all but the approved FQDN.", "Internet stays open; tag rules unavailable.", "Internet traffic stays open.", "No managed isolation at all."]),
Q('iac', 's', "Where can you find the Git commit that produced a training job submitted from a cloned repo?",
  ["In the job's properties", "In the environment's conda file", "In the compute cluster's activity log", "In the datastore's access log"],
  "A", "Jobs submitted from a Git folder record repo, branch, commit and a dirty flag as properties.", source=GIT,
  why=["Stored with the job automatically.", "Holds packages, not Git data.", "Tracks compute operations.", "Not recorded there."]),

# ---------------- D2 training (5)
Q('train', 's', "A sweep job shows no values for its primary metric. The script logs 'AUC' with MLflow; the sweep sets primary_metric='auc'. What is wrong?",
  ["The two names must match exactly", "Bayesian sampling cannot log metrics", "The sweep needs more concurrent trials", "The early termination policy is missing"],
  "A", "The sweep reads the metric by the exact name the script logs.", source=SWEEP,
  why=["'auc' and 'AUC' differ.", "Sampling doesn't affect logging.", "Concurrency isn't the cause.", "Missing values come from the name."]),
Q('train', 's', "You tune four hyperparameters with Bayesian sampling. What is the recommended minimum for max_total_trials?",
  ["80", "20", "40", "8"],
  "A", "Bayesian sampling works best with at least 20 times the number of tuned hyperparameters.", source=SWEEP,
  why=["20 × 4 hyperparameters.", "Only 5 per hyperparameter.", "Only 10 per hyperparameter.", "Far too few to converge."]),
Q('train', 's', "A PyTorch job must run on 2 nodes with 4 GPUs each. Which settings should you use?",
  ["instance_count 2 and process_count_per_instance 4", "instance_count 8 and process_count_per_instance 1", "instance_count 4 and process_count_per_instance 2", "instance_count 1 and process_count_per_instance 8"],
  "A", "instance_count is the node count; process_count_per_instance is usually one per GPU.", source=DIST,
  why=["Two nodes, one process per GPU.", "Asks for eight nodes.", "Swaps nodes and processes.", "Only one node."]),
Q('train', 'm2', "Which two actions record parameters and metrics from a training script in the workspace? Each correct answer is a complete solution.",
  ["Call mlflow.autolog() before training", "Call mlflow.log_metric() for each metric", "Print the metrics to standard output", "Write the metrics to a local CSV file", "Add the metrics to the environment file"],
  "AB", "Azure Machine Learning jobs track with MLflow; autolog or explicit log calls both store values.", source=MLFLOW,
  why=["Logs supported library values.", "Logs explicit metrics.", "Only visible in logs, not tracked.", "Not tracked as metrics.", "Environments hold packages."]),
Q('train', 's', "A training pipeline reruns every night, but the data prep step's code and inputs rarely change. How can you avoid rerunning that step?",
  ["Reuse the step's previous output", "Move the step into the training script", "Run the pipeline on serverless compute", "Lower the step's instance_count to 1"],
  "A", "Pipelines can reuse a step's earlier output when its code, inputs and settings are unchanged.", source=PIPE,
  why=["Unchanged steps are skipped.", "It would always run.", "Compute choice doesn't skip work.", "Still runs the step."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "A model logged with MLflow must be deployed to an online endpoint with the least effort. What can you omit?",
  ["The scoring script and environment", "The instance type of the deployment", "The endpoint's authentication mode", "The model version reference"],
  "A", "MLflow models support no-code deployment: Azure Machine Learning creates the scoring script and environment.", source=MODELS_MLF,
  why=["Generated for MLflow models.", "A VM size is still needed.", "The endpoint still needs an auth mode.", "The deployment needs a model."]),
Q('reg', 's', "Which Responsible AI dashboard component shows the smallest feature change that would flip a loan denial into approval?",
  ["Counterfactual what-if", "Error analysis", "Causal analysis", "Data analysis"],
  "A", "Counterfactual what-if (DiCE) finds minimal changes that change the prediction.", source=RAI,
  why=["Minimal changes that flip the output.", "Finds cohorts with high error.", "Estimates treatment effects.", "Explores data distributions."]),
Q('reg', 's', "You archive version 2 of a registered model. A deployment still uses it. What is true?",
  ["It remains usable by references", "The deployment fails at its next restart", "The model files are deleted from storage", "Version 2 is renumbered as version 3"],
  "A", "Archiving hides a version from default lists; it can still be referenced and used.", source=MODELS,
  why=["Archived ≠ deleted.", "Archiving doesn't break references.", "Files stay in place.", "Versions are never renumbered."]),

# ---------------- D2 deployment (3)
Q('deploy', 's', "A new online deployment fails with ResourceNotReady. The image built fine. What is the most likely cause?",
  ["The scoring script fails during init()", "The workspace has no container registry", "The VM size quota is exhausted", "The endpoint uses key authentication"],
  "A", "ResourceNotReady means the container starts but the scoring script crashes or probes fail.", source=TROUBLE,
  why=["Container starts, then crashes.", "The image was built, so the registry works.", "That raises OutOfQuota.", "Auth mode doesn't affect start-up."]),
Q('deploy', 's', "You want to test a new scoring script against a deployment configuration without using cloud quota. What should you do?",
  ["Deploy with --local to Docker", "Deploy it to a compute instance", "Run it as a batch endpoint job", "Mirror 50 percent of traffic to it"],
  "A", "Local endpoints run the same container in Docker on your machine.", source=TROUBLE,
  why=["Runs locally, no Azure quota.", "Not an online deployment target.", "Different scoring model.", "Uses cloud capacity."]),
Q('deploy', 's', "A batch deployment must write every prediction to one output file. Which output_action should it use?",
  ["append_row", "summary_only", "append_file", "write_all"],
  "A", "append_row writes all predictions to the output file (predictions.csv by default).", source=BATCH_YAML,
  why=["Appends predictions to one file.", "Writes no predictions file.", "Not a valid value.", "Not a valid value."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "You want to detect that a model's input features no longer look like the training data. Which signal should you configure?",
  ["Data drift", "Prediction drift", "Data quality", "Model performance"],
  "A", "Data drift compares production inputs to reference data such as the training set.", source=MON,
  why=["Compares input distributions.", "Compares outputs, not inputs.", "Checks nulls, types and ranges.", "Needs ground truth labels."]),
Q('mon', 'yn', "For each statement about Azure Machine Learning model monitoring, select Yes if it is true.",
  ["Feature attribution drift requires training data as reference data.", "Model performance monitoring works without ground truth labels.", "Data quality checks include the null value rate."],
  "YNY", "Feature attribution drift needs training data; model performance needs ground truth; data quality includes null rate.", source=MON,
  why=["Training data is required.", "Ground truth is required.", "Null value rate is a data quality metric."]),
Q('mon', 's', "A drift alert must automatically start a retraining workflow. Which service should receive the monitoring event?",
  ["Azure Event Grid", "Azure Key Vault", "Azure Container Registry", "Azure Bastion"],
  "A", "Monitoring alerts are published to Event Grid, which can trigger automated workflows.", source=MON,
  why=["Routes events to automation.", "Stores secrets.", "Stores images.", "Remote VM access."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "A developer must build and test agents in one Foundry project without managing model deployments. Which assignment follows least privilege?",
  ["Foundry User (project) and Reader (resource)", "Foundry Account Owner on the Foundry resource", "Contributor on the whole resource group", "Foundry Owner on the Foundry resource"],
  "A", "Foundry User on the project plus Reader on the resource is the recommended developer setup.", source=FRBAC,
  why=["Build access only, scoped to the project.", "Manages models; can't build.", "Far broader than needed.", "Full control; too broad."]),
Q('fdy', 'yn', "For each statement about Foundry roles, select Yes if it is true.",
  ["Foundry Agent Consumer can call agent endpoints.", "Foundry Account Owner can build agents in projects.", "Foundry Project Manager can assign the Foundry User role."],
  "YNY", "Agent Consumer only calls agents; Account Owner manages resources but doesn't build; Project Manager can assign Foundry User.", source=FRBAC,
  why=["Its only permission.", "It can't build in projects.", "Limited to Foundry User."]),
Q('fdy', 's', "Your Foundry resource must not be reachable from the internet. Developers connect from the corporate network. What should you configure?",
  ["A private endpoint with public access disabled", "A service endpoint on the developers' subnet", "An IP rule allowing the developers' home addresses", "A managed identity on the Foundry project"],
  "A", "A private endpoint plus disabled public access limits traffic to your virtual network.", source=FPL,
  why=["Private path only.", "Public endpoint stays reachable.", "Public access stays on.", "Identity isn't network control."]),
Q('fdy', 's', "Which Bicep resource type represents a Foundry project?",
  ["Microsoft.CognitiveServices/accounts/projects", "Microsoft.MachineLearningServices/workspaces", "Microsoft.CognitiveServices/accounts/deployments", "Microsoft.Search/searchServices/indexes"],
  "A", "Projects are child resources of the Foundry resource (accounts).", source=FBICEP,
  why=["Child of the Foundry resource.", "An Azure Machine Learning workspace.", "A model deployment.", "A search index."]),

# ---------------- D3 model deployment (4)
Q('models', 's', "Each night you summarise two million documents and results are needed by the next morning. Which deployment type costs least?",
  ["Global Batch", "Global Standard", "Global Provisioned", "Standard"],
  "A", "Batch deployments cost 50% less than Global Standard with a 24-hour target.", source=FDTYPES,
  why=["Discounted async processing.", "Full pay-per-token price.", "Reserved hourly capacity.", "Full price, regional."]),
Q('models', 's', "A production deployment must never change model version without testing. Which upgrade policy should you choose?",
  ["Opt out of automatic version upgrades", "Upgrade once a new default version is available", "Upgrade when the current version expires", "Accept the deployment's default policy"],
  "A", "Opting out pins the version; you upgrade manually after testing.", source=FVERS,
  why=["Pinned until you change it.", "Changes version automatically.", "Changes version at expiry.", "Might upgrade automatically."]),
Q('models', 's', "A provisioned deployment returns HTTP 429 at peak times. Peaks are short and occasional. What should you configure?",
  ["Spillover to a standard deployment", "An Azure reservation for more PTUs", "A Developer deployment for peaks", "A lower max_tokens on all requests"],
  "A", "Spillover routes overflow from a full provisioned deployment to a standard deployment.", source=PTU,
  why=["Overflow goes to pay-per-token.", "Reservations discount; they add no capacity.", "Only for fine-tuned model testing.", "Doesn't fix peak capacity."]),
Q('models', 's', "You need an open-weight model from the Hugging Face collection served on dedicated GPUs. Which option fits?",
  ["Managed compute", "Global Standard serverless API", "Data Zone Batch", "Developer deployment"],
  "A", "Managed compute hosts open-source and custom models on dedicated, Foundry-managed GPUs.", source=FDEPLOY,
  why=["Dedicated GPUs for open models.", "For models sold by Azure and partners.", "Async batch for supported models.", "Fine-tuned model testing only."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "Your team wants prompt changes reviewed and traceable to a release. What should you do?",
  ["Keep prompt files in Git; change by pull request", "Edit prompts directly in the Foundry playground only", "Keep every prompt in a shared team spreadsheet", "Hard-code the prompts inside each notebook cell"],
  "A", "Treating prompts as code gives review, history and a link to each release.", source=PVER,
  why=["Review and history built in.", "No review or version history.", "No link to code releases.", "Scattered and untracked."]),
Q('prompt', 's', "A team plans a new project on prompt flow. What should you advise?",
  ["Use Microsoft Agent Framework instead", "Use prompt flow, as it is the current default", "Use prompt flow only with Kubernetes compute", "Use the prompt flow VS Code extension instead"],
  "A", "Prompt flow is retiring and isn't recommended for new development.", source=PFRETIRE,
  why=["The recommended migration target.", "It's retiring.", "Still the retiring product.", "Also retiring."]),
Q('prompt', 's', "The model sometimes returns free text instead of the JSON your code parses. What should you add to the prompt first?",
  ["An explicit output format with an example", "A higher temperature setting for the model", "A longer list of words the model must avoid", "More retrieved documents in the context"],
  "A", "Stating the format and showing an example is the simplest way to get structured output.", source=PROMPT,
  why=["Tells the model the exact shape.", "Makes output less predictable.", "Doesn't define a format.", "Adds context, not format."]),

# ---------------- D4 evaluation (3)
Q('geval', 's', "You run a safety evaluation for violence. Which input do you NOT need to provide?",
  ["A judge model deployment name", "The query for each row", "The response for each row", "A Foundry project"],
  "A", "Safety evaluators use Microsoft-hosted models, so no deployment_name is needed, but a project is.", source=SAFETY,
  why=["Not needed for safety evaluators.", "Required input.", "Required input.", "Required for safety evaluators."]),
Q('geval', 's', "A relevance score is 3 on the 1–5 scale with default settings. What is the result?",
  ["Pass", "Fail", "Not scored", "Needs review"],
  "A", "1–5 evaluators pass at 3 or higher by default.", source=RAGEVAL,
  why=["Threshold is 3.", "Fails only below 3.", "It is scored.", "Not an output label."]),
Q('geval', 's', "Which evaluator checks whether retrieved chunks were relevant to the query, without ground truth?",
  ["Retrieval", "Document retrieval", "Response completeness", "Similarity"],
  "A", "The Retrieval evaluator judges chunk relevance from query and context only.", source=RAGEVAL,
  why=["Needs only query and context.", "Needs labelled relevance data.", "Needs a ground truth answer.", "Needs a ground truth answer."]),

# ---------------- D4 observability (3)
Q('obs', 's', "Which Azure Monitor metric shows the total tokens used by one model deployment?",
  ["TotalTokens split by ModelDeploymentName", "ModelRequests split by StatusCode", "ProvisionedUtilization averaged hourly", "TimeToResponse split by region"],
  "A", "TotalTokens counts input plus output tokens; split it by deployment name.", source=FMON,
  why=["Tokens per deployment.", "Counts calls, not tokens.", "Percent of PTUs used.", "Latency, not tokens."]),
Q('obs', 'm2', "Agent traces must not leak personal data. Which two actions should you take? Each correct answer is a complete solution.",
  ["Redact personal data before it reaches telemetry", "Restrict who can read the trace content", "Disable Application Insights sampling", "Store API keys in span attributes", "Export traces to a public storage container"],
  "AB", "Traces can hold user input and output; minimise it and control access.", source=TRACE,
  why=["Keeps data out of telemetry.", "Limits exposure.", "Sampling isn't a privacy control.", "Never put secrets in spans.", "Exposes data."]),
Q('obs', 's', "Finance wants an email when monthly Foundry spend reaches 80% of a set amount. Requests must keep working. What should you use?",
  ["An Azure Cost Management budget", "An AI gateway token limit", "A Foundry cost control set to block", "A lower deployment quota"],
  "A", "Budgets send alerts at thresholds and don't block requests.", source=COST,
  why=["Alerts only, no blocking.", "Caps tokens.", "Could block requests.", "Caps throughput."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "Users search manuals by exact part numbers such as PX-4410, but vector search misses them. What should you enable?",
  ["Hybrid keyword and vector search", "A larger embedding model only", "A higher vector similarity threshold", "Exhaustive KNN on the vector field"],
  "A", "Keyword (BM25) search matches exact terms; hybrid merges it with vector results.", source=HYBRID,
  why=["Adds exact-term matching.", "Still vector-only.", "Filters out more results.", "Still vector-only."]),
Q('rag', 's', "You enable the semantic ranker on hybrid queries. What value should you use for k on the vector query?",
  ["50", "5", "10", "1000"],
  "A", "The semantic ranker takes up to 50 results, so k=50 gives it full input.", source=HYBRIDQ,
  why=["Matches the ranker's input size.", "Starves the ranker.", "Starves the ranker.", "Beyond what the ranker uses."]),
Q('rag', 's', "What is the suggested starting chunk configuration for vector search?",
  ["About 512 tokens with 25 percent overlap", "About 8,000 tokens with no overlap", "One sentence per chunk with no overlap", "About 64 tokens with 50 percent overlap"],
  "A", "Microsoft suggests starting near 512 tokens with 25% overlap, then tuning.", source=CHUNK,
  why=["Documented starting point.", "Near the embedding limit; dilutes vectors.", "Loses surrounding context.", "Too small; overlap must be under half."]),
Q('rag', 's', "Low-similarity chunks keep reaching the prompt and confuse the model. Which query setting removes them?",
  ["A vectorSimilarity threshold", "A higher vector query weight", "A larger maxTextRecallSize", "A larger k value"],
  "A", "A threshold drops vector results below a minimum similarity.", source=VQUERY,
  why=["Filters weak matches.", "Changes fusion weight only.", "Sends more text results.", "Returns even more results."]),

# ---------------- D5 fine-tuning (3)
Q('ft', 's', "You have pairs of preferred and rejected answers for the same prompts. Which fine-tuning method uses this data?",
  ["Direct preference optimization", "Supervised fine-tuning", "Reinforcement fine-tuning", "Continued pretraining"],
  "A", "DPO learns from a preferred and a rejected response to the same input.", source=FTC,
  why=["Uses preferred and rejected pairs.", "Uses one target response.", "Uses a grader.", "Not a listed method."]),
Q('ft', 's', "During fine-tuning, training loss keeps falling but validation loss starts rising. What does this indicate?",
  ["The model is overfitting", "The learning rate is too low", "The validation file is malformed", "The model needs more epochs"],
  "A", "Diverging training and validation loss is the classic overfitting sign.", source=FTHOW,
  why=["Memorising, not generalising.", "Would slow both losses.", "It would fail to load.", "More epochs worsen it."]),
Q('ft', 's', "You want to test a new fine-tuned model for a day without paying hosting fees. Which deployment type should you use?",
  ["Developer", "Standard", "Global Standard", "Regional Provisioned"],
  "A", "Developer deployments are for evaluating fine-tuned models: 24 hours, no hosting fee, no SLA.", source=FTC,
  why=["Short-lived, no hosting fee.", "Adds hosting charges.", "Production deployment.", "Reserved capacity billing."]),
]
