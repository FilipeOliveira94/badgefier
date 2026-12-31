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
  ["OpenID Connect with a federated identity credential", "Device code sign-in at the start of each workflow run", "The system-assigned managed identity of mlw-prod", "The GITHUB_TOKEN that each workflow run receives"],
  "A", "OIDC lets GitHub exchange its own token for an Azure token, so no client secret is stored. The credential sits on a Microsoft Entra application or a user-assigned managed identity. A workspace's system-assigned identity works only for that workspace.", case=True, source=GHA,
  why=["No secret stored; recommended option.", "A person has to enter the code, so no run finishes by itself.", "Only the workspace itself can use it, not a GitHub runner.", "It signs in to GitHub only; Azure doesn't accept it."]),
Q('models', 's', "Which deployment type should the assistant's chat model use?",
  ["Data Zone Standard", "Global Standard", "Global Batch", "Developer"],
  "A", "Data Zone deployments keep processing inside the EU data zone; Global types may process in any region.", case=True, source=FDTYPES,
  why=["Processing stays in the EU zone.", "Processing may happen in any region.", "Async jobs and global processing.", "Only for testing fine-tuned models."]),
Q('deploy', 's', "A green deployment holds the new model version. What should you configure first on the online endpoint?",
  ["Mirror a share of traffic to green", "Send test requests to green by its deployment name", "Set the traffic of blue and green to 100 percent each", "Turn on data collection for the blue deployment"],
  "A", "Mirrored traffic is copied to green, but callers still get blue's responses. Calling green by name also hides it from callers, but it tests only the samples you send.", case=True, source=ROLLOUT,
  why=["Shadow copy; callers never see green.", "Your own samples reach green, not a copy of live requests.", "Rejected: all traffic values together can't exceed 100.", "It stores live requests; none of them reaches green."]),
Q('geval', 's', "Which evaluator directly checks the release requirement for the assistant?",
  ["Groundedness", "Retrieval", "Relevance", "Response completeness"],
  "A", "Groundedness checks that the response stays within the supplied context. Relevance and retrieval can both score high while the answer adds a claim that no guideline contains.", case=True, source=RAGEVAL,
  why=["Compares response to retrieved context.", "Rates the retrieved text, not the answer.", "Rates how well the answer fits the question.", "Looks for expected facts that are missing."]),

# ---------------- D1 workspace and compute (2)
Q('ws', 's', "Every night, two nodes of a training cluster keep running, although no job has used them for hours. The cluster's idle time is set to 120 seconds. What should you change?",
  ["Set minimum nodes to 0", "Lower idle_time_before_scale_down to 60", "Turn on idle shutdown for the cluster", "Set the cluster tier to low_priority"],
  "A", "A cluster never scales below its minimum, however long the nodes are idle. With min_instances at 0 it releases all of them after the idle time.", source=COMPUTE,
  why=["Nodes are released when idle.", "Only nodes above the minimum are released.", "A setting of compute instances, not of clusters.", "The nodes get cheaper, but they keep running."]),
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
  ["In the job's properties", "In the job's environment version", "In the job's std_log.txt file", "In the workspace's activity log"],
  "A", "Jobs submitted from a Git folder record repo, branch, commit and a dirty flag as properties.", source=GIT,
  why=["Stored with the job automatically.", "Holds the image and packages.", "Holds what your script prints.", "Holds changes to the Azure resource."]),

# ---------------- D2 training (5)
Q('train', 's', "All trials of a sweep finish, but none has a value for the primary metric. The script calls mlflow.log_metric('AUC', auc) after each epoch. The sweep sets primary_metric to 'auc' and goal to 'maximize'. What is wrong?",
  ["The two names must match exactly", "The script may log the metric only once", "The script must use mlflow.autolog()", "The metric must be a built-in AutoML one"],
  "A", "The sweep finds its primary metric by the exact name that the script logs, and 'AUC' is not 'auc'.", source=SWEEP,
  why=["'auc' and 'AUC' differ.", "Logging it after each epoch is fine; policies even rely on it.", "log_metric is the documented way to report the metric.", "A sweep accepts any metric that your script logs."]),
Q('train', 's', "You tune four hyperparameters with Bayesian sampling. What is the recommended minimum for max_total_trials?",
  ["80", "20", "40", "8"],
  "A", "Bayesian sampling works best with at least 20 times the number of tuned hyperparameters.", source=SWEEP,
  why=["20 × 4 hyperparameters.", "Only 5 per hyperparameter.", "Only 10 per hyperparameter.", "Far too few to converge."]),
Q('train', 's', "A script uses PyTorch DistributedDataParallel with one GPU per process. It must use every GPU of two nodes with four GPUs each. Which settings fit?",
  ["instance_count 2 and process_count_per_instance 4", "instance_count 8 and process_count_per_instance 1", "instance_count 2 and process_count_per_instance 1", "instance_count 2 and process_count_per_instance 8"],
  "A", "instance_count is the number of nodes. process_count_per_instance is counted per node, not for the whole job, and usually equals the GPUs of one node.", source=DIST,
  why=["Two nodes, one process per GPU.", "Asks for eight nodes, not two.", "One process per node leaves six GPUs idle.", "Eight is the total; each node would start eight processes."]),
Q('train', 'm2', "You want to compare jobs by training accuracy in the metric charts of the studio. Which two changes to a scikit-learn script make this possible? Each correct answer is a complete solution.",
  ["Call mlflow.autolog() before training", "Call mlflow.log_metric() for each metric", "Call mlflow.log_artifact() with a metrics file", "Write the accuracy to a file in the outputs folder", "Call mlflow.log_param() with the final accuracy"],
  "AB", "Azure Machine Learning jobs track with MLflow. Autologging and explicit log_metric calls both store metrics that the studio can chart; files and parameters aren't metrics.", source=MLFLOW,
  why=["Logs supported library values.", "Logs explicit metrics.", "The file is stored with the job, but it feeds no chart.", "It is uploaded as a file, not as a metric.", "It is stored as a parameter, not as a metric."]),
Q('train', 's', "Every night a pipeline spends 40 minutes on its data prep step, although the step's code and inputs rarely change. How can the pipeline save these 40 minutes?",
  ["Reuse the step's previous output", "Mount the step's input data as read-only", "Use the step's cached environment image", "Set the step's is_deterministic to false"],
  "A", "Pipelines can reuse a step's earlier output when its code, inputs and settings are unchanged. This is the default; is_deterministic: false turns it off.", source=PIPE,
  why=["Unchanged steps are skipped.", "It changes how data is read; the step still runs.", "It saves the image build; the step still runs.", "That makes the step run every time."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "A model logged with MLflow must be deployed to an online endpoint with the least effort. What can you omit?",
  ["The scoring script and environment", "The instance type of the deployment", "The endpoint's authentication mode", "The model version reference"],
  "A", "MLflow models support no-code deployment: Azure Machine Learning creates the scoring script and environment.", source=MODELS_MLF,
  why=["Generated for MLflow models.", "A VM size is still needed.", "The endpoint still needs an auth mode.", "The deployment needs a model."]),
Q('reg', 's', "The model denied a customer's loan. The customer asks what would have had to be different for the model to approve it. Which Responsible AI dashboard component helps?",
  ["Counterfactual what-if", "Fairness assessment", "Causal analysis", "Model interpretability"],
  "A", "Counterfactual what-if (DiCE) finds the closest data points that get the opposite prediction. Causal analysis sounds similar, but it is about real-world outcomes, not the model's decision.", source=RAI,
  why=["Minimal changes that flip the output.", "Compares groups of people, not one customer.", "Estimates effects on real outcomes, not on the model's decision.", "Shows how much each feature counted, not what to change."]),
Q('reg', 's', "You archive version 2 of a registered model. A deployment still uses it. What is true?",
  ["It remains usable by references", "The deployment fails at its next restart", "The model files are deleted from storage", "Version 2 is renumbered as version 3"],
  "A", "Archiving hides a version from default lists; it can still be referenced and used.", source=MODELS,
  why=["Archived ≠ deleted.", "Archiving doesn't break references.", "Files stay in place.", "Versions are never renumbered."]),

# ---------------- D2 deployment (3)
Q('deploy', 's', "A new online deployment fails with ResourceNotReady. The image built fine. What is the most likely cause?",
  ["The scoring script fails during init()", "The workspace has no container registry", "The VM size quota is exhausted", "The endpoint uses key authentication"],
  "A", "ResourceNotReady means the container starts but the scoring script crashes or probes fail.", source=TROUBLE,
  why=["Container starts, then crashes.", "The image was built, so the registry works.", "That raises OutOfQuota.", "Auth mode doesn't affect start-up."]),
Q('deploy', 's', "You changed a scoring script and its deployment YAML, but your subscription has no VM quota left this week. How can you test both together?",
  ["Deploy with --local to Docker", "Deploy to the cloud and leave traffic at 0", "Start the script with azmlinfsrv on your laptop", "Run the script as a serverless job"],
  "A", "With --local, the same deployment YAML creates a container in Docker on your machine. The inference HTTP server also runs locally, but it ignores the deployment's settings.", source=TROUBLE,
  why=["Runs locally, no Azure quota.", "The deployment's VMs need quota even without traffic.", "It runs score.py only; the deployment YAML isn't used.", "Serverless jobs also use VM quota, and skip the YAML."]),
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
Q('mon', 's', "A drift alert must automatically start a retraining workflow. To which service does Azure Machine Learning publish the monitoring event?",
  ["Azure Event Grid", "Azure Notification Hubs", "Azure Event Hubs", "Azure Service Bus"],
  "A", "Azure Machine Learning publishes monitoring events to Event Grid. A subscription there can start a workflow, or pass the event on to Event Hubs or Service Bus.", source=MON,
  why=["Routes events to automation.", "Sends push notifications to mobile apps.", "Takes in telemetry streams; the workspace doesn't publish there.", "Queues messages between apps; the workspace doesn't publish there."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "A developer must build and test agents in one Foundry project without managing model deployments. Which assignment follows least privilege?",
  ["Foundry User (project) and Reader (resource)", "Foundry Agent Consumer (project) and Reader (resource)", "Azure AI Developer (project) and Reader (resource)", "Foundry Project Manager (project) and Reader (resource)"],
  "A", "Foundry User on the project plus Reader on the resource is the recommended developer setup. Azure AI Developer sounds right, but it doesn't apply to Foundry projects.", source=FRBAC,
  why=["Build access only, scoped to the project.", "Can only call agents, not build them.", "Made for ML workspaces and hubs, not Foundry projects.", "It can build too, but also publish agents and assign roles."]),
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
Q('prompt', 's', "After an incident, nobody can say who approved a prompt change or which release brought it live. How should the team handle prompts from now on?",
  ["Keep prompt files in Git; change by pull request", "Store prompts in App Configuration, one label each", "Log each prompt as a parameter of an MLflow run", "Save each change as a new agent version in Foundry"],
  "A", "Treating prompts as code gives review, history and a link to each release. Version numbers alone show what changed, not who approved it.", source=PVER,
  why=["Review and history built in.", "Labels tell variants apart; they carry no approval.", "Shows what a run used; it has no approval and no release.", "Keeps every version, but nobody has to approve one."]),
Q('prompt', 's', "A team plans a new project on prompt flow. What should you advise?",
  ["Use Microsoft Agent Framework instead", "Use prompt flow, as it is the current default", "Use prompt flow only with Kubernetes compute", "Use the prompt flow VS Code extension instead"],
  "A", "Prompt flow is retiring and isn't recommended for new development.", source=PFRETIRE,
  why=["The recommended migration target.", "It's retiring.", "Still the retiring product.", "Also retiring."]),
Q('prompt', 's', "Your code parses the model's answer as JSON. Now and then the answer comes with friendly sentences around it, and parsing fails. What should you add to the prompt first?",
  ["An explicit output format with an example", "A question and answer pair in plain sentences", "An instruction to reason step by step", "Grounding text from the source documents"],
  "A", "Stating the format and showing an example is the simplest way to get structured output.", source=PROMPT,
  why=["Tells the model the exact shape.", "The model copies the style of its examples.", "It makes the model write more text, not less.", "It improves the facts, not the shape of the answer."]),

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
Q('obs', 's', "Three teams use the same model, and each team has a deployment of its own in one Foundry resource. How can you chart the tokens that each team uses in Azure Monitor?",
  ["TotalTokens split by ModelDeploymentName", "ModelRequests split by ModelDeploymentName", "TotalTokens split by ModelName", "InputTokens split by ModelDeploymentName"],
  "A", "TotalTokens counts input plus output tokens. Splitting it by deployment name separates teams that share a model.", source=FMON,
  why=["Tokens per deployment.", "Counts calls, not tokens.", "All three use the same model, so there is one line.", "Leaves out the tokens that the model writes."]),
Q('obs', 'm2', "Customers type personal data into an agent's chat, and it must not leak through the agent's traces. Which two actions should you take? Each correct answer is a complete solution.",
  ["Redact personal data before it reaches telemetry", "Restrict who can read the trace content", "Filter personal data out of the model's output", "Lower the share of traces that are sampled", "Encrypt the stored traces with your own key"],
  "AB", "Traces can hold user input, model output and tool arguments. Remove personal data before it is recorded, and give read access only to those who need it.", source=TRACE,
  why=["Keeps data out of telemetry.", "Limits exposure.", "The traces also record what customers type.", "Fewer traces are kept, but they still hold personal data.", "Everyone with read access still sees the text."]),
Q('obs', 's', "Finance wants an email when monthly Foundry spend reaches 80% of a set amount. Requests must keep working. What should you use?",
  ["An Azure Cost Management budget", "A scheduled email of a cost analysis view", "An Azure Monitor alert on TotalTokens", "An Azure Cost Management anomaly alert"],
  "A", "Budgets send alerts at thresholds such as 80% and don't block requests. An anomaly alert also sends an email, but it looks for unusual spending, not for your amount.", source=COST,
  why=["Alerts only, no blocking.", "Arrives on fixed dates, whatever the spend.", "Counts tokens, not money.", "Reports unusual changes, not a set amount."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "Users search manuals by exact part numbers such as PX-4410, but vector search misses them. What should you enable?",
  ["Hybrid keyword and vector search", "Scalar quantization with oversampling", "Semantic ranking of the vector results", "Exhaustive KNN on the vector field"],
  "A", "Keyword (BM25) search matches exact terms; hybrid merges it with vector results. Exhaustive KNN finds the true nearest vectors, but a part number has little meaning to embed.", source=HYBRID,
  why=["Adds exact-term matching.", "It saves storage and still compares vectors only.", "It reorders what was found; it can't add a missed page.", "Still vector-only."]),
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
Q('ft', 's', "After ten epochs of fine-tuning, a model answers its training questions almost perfectly. On new questions, the checkpoint from epoch 3 does better than the final model. What does this indicate?",
  ["The model is overfitting", "The learning rate multiplier is too low", "Validation data leaked into training", "The model needs a few more epochs"],
  "A", "The model memorizes its training data: training loss keeps falling while validation loss starts to rise. Use an earlier checkpoint or fewer epochs.", source=FTHOW,
  why=["Memorising, not generalising.", "The training answers would then be poor, too.", "New questions would then look too good, not worse.", "More epochs would make new questions worse."]),
Q('ft', 's', "You want to test a new fine-tuned model for a day without paying hosting fees. Which deployment type should you use?",
  ["Developer", "Standard", "Global Standard", "Regional Provisioned"],
  "A", "Developer deployments are for evaluating fine-tuned models: 24 hours, no hosting fee, no SLA.", source=FTC,
  why=["Short-lived, no hosting fee.", "Adds hosting charges.", "Production deployment.", "Reserved capacity billing."]),
]
