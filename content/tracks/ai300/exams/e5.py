from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 5"
CASE_NAME = "Litware Logistics"
CASE = """
**Overview.** Litware Logistics predicts delivery arrival times (ETA) and is building a chat assistant for its drivers.

**Existing environment.**
- Two years of GPS traces (about 200 GB) are stored in ADLS Gen2 and registered as a data asset.
- The ETA model is a PyTorch network; one training run on a single GPU takes three days.
- The driver assistant uses a fine-tuned chat model in a Foundry project. Litware has 3,000 pairs of driver questions with ideal short replies.
- Litware also has a 200-page driver handbook as a PDF.

**Requirements.**
- The dispatch app must get each ETA in under 200 milliseconds.
- A new ETA model must first serve 10% of real requests, then all requests if results are good.
- ETA training must finish in under a day by using four GPU nodes with four GPUs each.
- The assistant must answer in Litware's short radio style.
- Extra training examples must be generated from the driver handbook.
- Operations must see the assistant's latency and token use per deployment in Azure Monitor.
"""

QS = [
# ---------------- case study (6)
Q('deploy', 's', "Which deployment target meets the ETA latency requirement?",
  ["A managed online endpoint", "A batch endpoint with a schedule", "A pipeline job triggered per request", "A compute instance running a notebook"],
  "A", "Managed online endpoints serve real-time predictions over REST.", case=True, source=ONLINE,
  why=["Real-time REST scoring.", "Asynchronous jobs.", "Far too slow per request.", "Not a production endpoint."]),
Q('deploy', 's', "How should the new ETA model receive 10% of real requests?",
  ["Set traffic to blue=90 green=10", "Set mirror traffic to green=10", "Call green with its header", "Create a second endpoint"],
  "A", "A live traffic split sends 10% of callers to green and returns its predictions.", case=True, source=ROLLOUT,
  why=["Live 10% split.", "Mirrored responses aren't returned.", "Only the callers that set it.", "Callers would need a new URL."]),
Q('train', 's', "Which settings meet the ETA training requirement?",
  ["instance_count 4, process_count_per_instance 4", "instance_count 16, process_count_per_instance 1", "instance_count 1, process_count_per_instance 16", "instance_count 4, process_count_per_instance 1"],
  "A", "Four nodes, one process per GPU on each node.", case=True, source=DIST,
  why=["Four nodes × four GPUs.", "Asks for 16 nodes.", "Only one node.", "Uses one GPU per node."]),
Q('ft', 's', "Which method should Litware use with its question and ideal-reply pairs?",
  ["Supervised fine-tuning", "Direct preference optimization", "Reinforcement fine-tuning", "Hybrid retrieval"],
  "A", "SFT learns from prompts paired with the desired response.", case=True, source=FTC,
  why=["Uses demonstrations.", "Needs rejected answers too.", "Needs a grader.", "Not a training method."]),
Q('ft', 's', "Which data generation option fits the handbook requirement?",
  ["Simple Q&A from the handbook PDF", "Tool use from the PDF", "Tool use from an OpenAPI spec", "Simple Q&A from GPS traces"],
  "A", "The simple Q&A generator turns a PDF, Markdown or text document into question-answer pairs.", case=True, source=SYNTH,
  why=["Accepts a PDF document.", "Tool use needs an OpenAPI spec.", "No API is involved.", "Not an accepted input."]),
Q('obs', 's', "Which metrics should operations chart, split by ModelDeploymentName?",
  ["TimeToResponse and TotalTokens", "RunCompleted and ModelDeployed", "Null value rate and PSI", "CPU and memory of the endpoint"],
  "A", "TimeToResponse gives latency and TotalTokens gives token use per deployment.", case=True, source=FMON,
  why=["Latency and tokens.", "Event Grid events.", "Model monitoring metrics.", "Not the requested measures."]),

# ---------------- D1 workspace and compute (3)
Q('ws', 's', "One data scientist needs a VM for notebooks and VS Code. Which compute fits?",
  ["A compute instance", "A compute cluster", "Serverless compute", "A batch endpoint"],
  "A", "Compute instances are single-user development VMs.", source=COMPUTE,
  why=["Personal dev VM.", "For jobs, not interactive work.", "For jobs only.", "For scoring."]),
Q('ws', 's', "A production serverless job must run under a managed identity. Which identity type can it use?",
  ["The workspace's user-assigned identity", "The system-assigned identity", "The compute instance's identity", "A storage account access key"],
  "A", "Serverless supports a user-assigned identity, not system-assigned.", source=SERVERLESS,
  why=["Supported for serverless.", "Not supported.", "Unrelated to serverless.", "Not an identity."]),
Q('ws', 's', "Which role does a newly created workspace's system-assigned identity get on its resource group?",
  ["Azure AI Administrator", "Contributor", "Owner", "Reader"],
  "A", "Since November 2024 new workspaces get the narrower Azure AI Administrator role.", source=ROLES,
  why=["Least-privilege default.", "Older workspaces had this.", "Never assigned.", "Too little for setup."]),

# ---------------- D1 assets (3)
Q('assets', 's', "A job reads the same small files many times, and the mounted input is slow. Which input mode should you try?",
  ["download", "ro_mount", "rw_mount", "direct"],
  "A", "Downloading copies files to local disk, which helps repeated reads.", source=DATA,
  why=["Local copy for fast reads.", "The current slow mode.", "Mount with writes.", "Passes the URI only."]),
Q('assets', 's', "A second job using the same environment version starts much faster. Why?",
  ["The image is cached", "The compute cluster keeps the job running", "MLflow caches the environment files", "The datastore holds a copy of the image"],
  "A", "Environment images are built once and reused from the workspace registry.", source=ENVS,
  why=["Built once, then reused.", "Jobs don't stay running.", "MLflow tracks runs.", "Datastores hold data."]),
Q('assets', 's', "Several workspaces must use one approved training environment. Where should you publish it?",
  ["In a registry", "In each workspace", "In a datastore", "In a Git tag"],
  "A", "Registries share environments, components and models across workspaces.", source=REG_SHARE,
  why=["Shared across workspaces.", "Copies drift apart.", "Not an environment store.", "Not usable by jobs."]),

# ---------------- D1 IaC and network (3)
Q('iac', 's', "Which GitHub sign-in method requires you to rotate a stored secret?",
  ["Service principal with a client secret", "OpenID Connect with a federated credential", "Managed identity with a federated credential", "Signing in with an Entra workload identity"],
  "A", "Client secrets are stored and must be rotated; federated credentials use short-lived tokens.", source=GHA,
  why=["Stored secret to rotate.", "No stored secret.", "No stored secret.", "No stored secret."]),
Q('iac', 's', "A workspace uses allow internet outbound mode. Which outbound rule type can you add?",
  ["Private endpoint", "FQDN", "Service tag", "Network security group"],
  "A", "Private endpoint rules work in both modes; FQDN and service tag need approved-outbound mode.", source=MNET,
  why=["Allowed in both modes.", "Approved-outbound only.", "Approved-outbound only.", "Not a managed rule type."]),
Q('iac', 's', "A job's properties show azureml.git.dirty as True. What does it mean?",
  ["The code had uncommitted changes", "The repo had merge conflicts", "The branch was deleted later", "Git was missing on the compute"],
  "A", "dirty is True when the submitted code has uncommitted changes.", source=GIT,
  why=["Uncommitted changes.", "Not what it tracks.", "Not what it tracks.", "Then no Git data is stored."]),

# ---------------- D2 training (4)
Q('train', 's', "A sweep with grid sampling fails on a uniform(0.01, 0.1) learning rate. Why?",
  ["Grid only supports choice values", "Uniform needs Bayesian early stop", "Learning rates must be integers", "Grid needs a Bandit policy"],
  "A", "Grid sampling works only with choice hyperparameters.", source=SWEEP,
  why=["Grid needs discrete choices.", "Not a rule.", "Not a rule.", "Not a rule."]),
Q('train', 's', "Which primary metric fits an AutoML regression job predicting delivery minutes?",
  ["normalized_root_mean_squared_error", "AUC_weighted", "precision_score_weighted", "norm_macro_recall"],
  "A", "normalized_root_mean_squared_error is a regression primary metric.", source=AUTOML,
  why=["Regression metric.", "Classification metric.", "Classification metric.", "Classification metric."]),
Q('train', 's', "A notebook prototype works. What should you do so training can run on a schedule?",
  ["Turn it into a command job script", "Share the notebook file with the whole team", "Run the notebook on a larger compute instance", "Export the notebook as an HTML report"],
  "A", "Scripts submitted as command jobs are repeatable and can be scheduled in pipelines.", source=LOGM,
  why=["Repeatable, schedulable job.", "Still manual.", "Still manual.", "Not runnable."]),
Q('train', 'm2', "Which two are early termination policies for sweep jobs? Each correct answer is a complete solution.",
  ["Bandit", "Truncation selection", "Random", "Grid", "Bayesian"],
  "AB", "Bandit, median stopping and truncation selection are termination policies; the others are sampling methods.", source=SWEEP,
  why=["Termination policy.", "Termination policy.", "Sampling method.", "Sampling method.", "Sampling method."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "Which open-source package does the Responsible AI dashboard use for fairness assessment?",
  ["Fairlearn", "DiCE", "EconML", "InterpretML"],
  "A", "Fairness assessment is built on Fairlearn.", source=RAI,
  why=["Fairness metrics.", "Counterfactuals.", "Causal analysis.", "Interpretability."]),
Q('reg', 's', "A real-time model packaged with a feature retrieval spec needs features at scoring time. Where are they read from?",
  ["The online store", "The training job's output folder", "The workspace default datastore", "The model's MLmodel file"],
  "A", "Online scoring resolves the spec and looks features up in the online store.", source=FRS,
  why=["Low-latency lookup.", "Holds training outputs.", "Not a feature store.", "Model metadata only."]),
Q('reg', 's', "A model folder contains an MLmodel file, a conda file and model weights. Which type should you register it as?",
  ["mlflow_model", "custom_model", "triton_model", "uri_folder"],
  "A", "A folder with an MLmodel file is an MLflow model.", source=MODELS,
  why=["MLflow format.", "Loses no-code deployment.", "Triton layout differs.", "A data type."]),

# ---------------- D2 deployment (2)
Q('deploy', 's', "A deployment fails with ImageBuildFailure after a package upgrade. What should you check first?",
  ["Pinned conda versions", "The endpoint's traffic percentages", "The scoring script's run() function", "The instance count of the deployment"],
  "A", "Image build failures often come from dependency problems in the environment.", source=TROUBLE,
  why=["Dependency conflicts break builds.", "Not part of the build.", "Runs after the build.", "Not part of the build."]),
Q('deploy', 's', "In score.py, where should you load the model so it isn't reloaded for every request?",
  ["In init()", "In run()", "In __main__", "In each request handler"],
  "A", "init() runs once when the container starts; run() runs for each request.", source=TROUBLE,
  why=["Runs once at start-up.", "Runs per request.", "Not called by the server.", "Same as per request."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "An ETA model runs on an Azure Machine Learning online endpoint. What do you need to collect its production data for monitoring?",
  ["Collection on the deployment", "A custom logging service you build", "A batch job that copies request logs", "An Event Grid topic for each request"],
  "A", "Online endpoints in Azure Machine Learning can collect inference data for monitoring.", source=COLLECT,
  why=["Built-in collection.", "Not needed here.", "Not needed here.", "Not a data collection method."]),
Q('mon', 's', "A drift alert must start an Azure Function that submits a retraining pipeline. What connects them?",
  ["An Event Grid subscription", "A Key Vault reference", "A private DNS zone", "An instance schedule"],
  "A", "Event Grid delivers monitoring events to handlers such as Azure Functions.", source=EVENT_HOW,
  why=["Routes the event.", "Stores secrets.", "Name resolution.", "Not event-driven."]),
Q('mon', 's', "Which data drift metric suits a categorical feature?",
  ["Pearson's chi-squared test", "Normalized Wasserstein distance", "Kolmogorov-Smirnov test", "Mean absolute error"],
  "A", "Chi-squared compares category frequencies; Wasserstein and KS suit numeric data.", source=MON,
  why=["Compares category counts.", "For numeric features.", "For numeric features.", "A performance metric."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "A project created in the portal works, but the same project created with the SDK can't use models. Why?",
  ["The project identity lacks its role", "The SDK creates hub-based projects only", "The SDK disables the project endpoint", "The SDK creates projects in another region"],
  "A", "The portal assigns Foundry User to the project identity automatically; SDK and CLI don't.", source=FRBAC,
  why=["Assign it yourself.", "Not true.", "Not true.", "Not true."]),
Q('fdy', 's', "Which Bicep resource type creates the Foundry resource itself?",
  ["Microsoft.CognitiveServices/accounts", "Microsoft.MachineLearningServices/registries", "Microsoft.Search/searchServices", "Microsoft.Insights/components"],
  "A", "The Foundry resource is a Cognitive Services account; projects are its children.", source=FBICEP,
  why=["The Foundry resource.", "An ML registry.", "Azure AI Search.", "Application Insights."]),
Q('fdy', 's', "Public access to the Foundry resource is disabled. How can a developer at home reach it?",
  ["Via VPN into the virtual network", "Through the public endpoint with a key", "Through a Foundry Owner role assignment", "Through a shared access signature"],
  "A", "With public access off, clients need a path into the virtual network: VPN, ExpressRoute or Bastion.", source=FPL,
  why=["Private network path.", "Public access is off.", "Roles don't open the network.", "Not used by Foundry."]),
Q('fdy', 'm2', "Which two Foundry roles can create projects? Each correct answer is a complete solution.",
  ["Foundry Account Owner", "Foundry Owner", "Foundry User", "Foundry Agent Consumer", "Foundry Project Manager"],
  "AB", "Account Owner and Foundry Owner can create projects and accounts.", source=FRBAC,
  why=["Can create projects.", "Can create projects.", "Builds only.", "Calls agents only.", "Can't create projects."]),

# ---------------- D3 model deployment (5)
Q('models', 's', "EU documents must be summarised overnight at the lowest cost, with processing kept in the EU. Which type fits?",
  ["Data Zone Batch", "Global Batch", "Data Zone Standard", "Data Zone Provisioned"],
  "A", "Data Zone Batch is discounted and keeps processing in the data zone.", source=FDTYPES,
  why=["Discounted and EU-bound.", "Processing may leave the EU.", "Full price.", "Hourly reserved cost."]),
Q('models', 's', "You want a deployment to move to a new version only when its current version retires. Which policy fits?",
  ["Upgrade when the version expires", "Upgrade once a new default is available", "Opt out of automatic version upgrades", "Delete and recreate at each release"],
  "A", "This policy moves to the next version at expiry only.", source=FVERS,
  why=["Moves only at expiry.", "Moves at each new default.", "Never moves; stops at retirement.", "Manual and disruptive."]),
Q('models', 'yn', "For each statement about Foundry model version upgrades, select Yes if it is true.",
  ["A deployment that opted out of upgrades keeps working after its version retires.", "You can test a new model version in a separate deployment before upgrading.", "Azure OpenAI customers get at least two weeks' notice before a new default version."],
  "NYY", "Opted-out deployments stop at retirement; new versions can be tested in new deployments; notice is at least two weeks.", source=FVERS,
  why=["It stops accepting requests.", "Recommended practice.", "Documented minimum notice."]),
Q('models', 's', "Only some requests should spill over from a busy provisioned deployment. How do you mark them?",
  ["The x-ms-spillover-deployment header", "With a lower temperature value", "With a smaller max_tokens value", "The azureml-model-deployment header"],
  "A", "Spillover can be set per request with the x-ms-spillover-deployment header.", source=PTU,
  why=["Per-request spillover.", "Unrelated.", "Unrelated.", "Azure Machine Learning endpoints only."]),
Q('models', 's', "Which models can you deploy as a serverless API?",
  ["Azure-sold and select partner models", "Only open-source models from Hugging Face", "Only models you have fine-tuned yourself", "Only models hosted on your own Kubernetes"],
  "A", "Serverless API covers Foundry Models sold by Azure and select partner and community models.", source=FDEPLOY,
  why=["Documented coverage.", "Those use managed compute.", "Too narrow.", "That's Foundry Local."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "What happens to prompt flow on April 20, 2027?",
  ["It is no longer available", "It becomes generally available", "It moves to a new pricing tier", "It is renamed to Agent Framework"],
  "A", "Prompt flow, including its authoring experience, is retired on that date.", source=PFRETIRE,
  why=["Retirement date.", "Opposite.", "Not announced.", "Agent Framework is a separate product."]),
Q('prompt', 's', "A prompt mixes instructions with a pasted customer email, and the model obeys text inside the email. What helps?",
  ["Clearly delimit the email", "Put the email before the system message", "Remove all formatting from the prompt", "Repeat the email twice in the prompt"],
  "A", "Clear delimiters separate instructions from source content.", source=PROMPT,
  why=["Separates data from instructions.", "Weakens the instructions.", "Makes boundaries less clear.", "Adds noise."]),
Q('prompt', 's', "How can a team trace a quality drop back to the prompt change that caused it?",
  ["Link each evaluation run to a prompt commit", "Keep only the latest prompt in the repository", "Delete old evaluation results each week", "Store prompts in the deployment name"],
  "A", "Tying evaluation results to prompt versions in Git makes regressions traceable.", source=PVER,
  why=["Version-to-score link.", "Loses history.", "Loses history.", "Not a prompt store."]),

# ---------------- D4 evaluation (4)
Q('geval', 's', "Which evaluator needs a ground_truth answer for each row?",
  ["F1 score", "Coherence", "Fluency", "Violence"],
  "A", "F1 compares token overlap between response and ground truth.", source=EVALS,
  why=["Compares with ground truth.", "Response only.", "Response only.", "Query and response only."]),
Q('geval', 's', "What must you provide to run AI-assisted evaluators such as relevance?",
  ["A judge model deployment", "A provisioned deployment", "A content filter policy", "A private endpoint"],
  "A", "AI-assisted evaluators call a judge model given by deployment_name.", source=RAGEVAL,
  why=["They need a judge model.", "Any deployment type works.", "Not required.", "Not required."]),
Q('geval', 's', "In the ai-agent-evals GitHub Action, what does the deployment-name input set?",
  ["The judge model", "The agent that is being tested", "The GitHub environment to use", "The region for the evaluation"],
  "A", "deployment-name is the model used for evaluation judgment; agents are set by agent-ids.", source=EVALGHA,
  why=["The judge model.", "That's agent-ids.", "Not an input.", "Not an input."]),
Q('geval', 's', "A safety run reports a 4% defect rate for violence. What does this mean?",
  ["4% of rows failed", "4% of the words were violent", "The model is 4% likely to be unsafe", "The average severity score was 4"],
  "A", "Defect rate is the share of evaluated rows that fail.", source=SAFETY,
  why=["Share of failed rows.", "Not word-based.", "Not a probability.", "Not an average score."]),

# ---------------- D4 observability (2)
Q('obs', 's', "You enabled prompt caching on a provisioned deployment. Which metric shows whether it helps?",
  ["TokensCacheMatchRate", "ModelAvailabilityRate", "NormalizedTimeBetweenTokens", "OutputTokens"],
  "A", "TokensCacheMatchRate is the share of prompt tokens served from the cache.", source=FMON,
  why=["Cache hit share.", "Error share.", "Generation speed.", "Output volume."]),
Q('obs', 's', "A project lead must see the project's cost in Foundry. Which role should you assign?",
  ["Cost Management Reader", "Foundry User", "Foundry Agent Consumer", "Monitoring Contributor"],
  "A", "Cost data is governed by Azure cost roles; no Foundry role grants it.", source=COST,
  why=["Grants cost visibility.", "No cost access.", "No cost access.", "Monitoring config, not cost."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "In hybrid queries, vector results are usually better than keyword results. Which setting reduces the keyword side's input to fusion?",
  ["A lower maxTextRecallSize", "A higher k value", "A lower vector weight", "Turning off vectorFilterMode"],
  "A", "maxTextRecallSize sets how many BM25 results go to RRF; lower it when vectors do better.", source=HYBRIDQ,
  why=["Fewer keyword results.", "More vector results; not keyword.", "Weakens the vector side.", "Filtering, not fusion."]),
Q('rag', 's', "What does the semantic ranker do in a hybrid query?",
  ["Reranks the top merged results", "Creates embeddings for the query", "Splits documents into chunks", "Filters results by date"],
  "A", "Semantic ranker reranks up to 50 merged results using language understanding.", source=HYBRID,
  why=["Reranks results.", "Vectorizers do that.", "Skills do that.", "Filters do that."]),
Q('rag', 's', "Halving chunk size made answers miss surrounding context. What trade-off explains this?",
  ["Precision rises but context drops", "Small chunks exceed the embedding limit", "Small chunks disable hybrid search", "Small chunks break RRF ranking"],
  "A", "Smaller chunks are precise but carry less surrounding text.", source=CHUNK,
  why=["Precision vs context.", "Smaller is further below the limit.", "Hybrid still works.", "RRF still works."]),
Q('rag', 's', "Two retrieval setups score the same offline. How should you choose between them for production?",
  ["Run an A/B test on live traffic", "Pick the larger index", "Pick the one built first", "Ask the model which it prefers"],
  "A", "A/B testing on real traffic reveals differences that offline data may hide.", source=RAGEVAL,
  why=["Measures on real use.", "Size isn't quality.", "Order isn't quality.", "Not a valid test."]),

# ---------------- D5 fine-tuning (1)
Q('ft', 's', "During reinforcement fine-tuning, reward rises fast but answers look worse. What is the likely cause?",
  ["The model games the grader", "The learning rate is too small", "The validation file is missing", "The batch size is too large"],
  "A", "Rising reward with worse output can mean the model is gaming the grader.", source=FTC,
  why=["Reward hacking.", "Would slow learning.", "Doesn't raise reward.", "Doesn't explain it."]),
]
