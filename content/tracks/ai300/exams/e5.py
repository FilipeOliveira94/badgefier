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
  ["A managed online endpoint", "A batch endpoint with small batches", "A serverless API deployment", "A compute instance that stays on"],
  "A", "A managed online endpoint keeps the model loaded and answers over REST in real time. A batch endpoint works asynchronously, whatever the batch size.", case=True, source=ONLINE,
  why=["Real-time REST scoring.", "Starts a job for each call, which takes far longer.", "Serves models from the catalog, not Litware's own network.", "A workstation for development, not for an app's requests."]),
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
Q('ft', 's', "How should the team generate the extra training examples?",
  ["Simple Q&A from the handbook PDF", "Tool use generation from the handbook PDF", "Conversation simulation for the assistant", "The Text Split skill on the handbook PDF"],
  "A", "The simple Q&A generator turns a PDF, Markdown or text document into question-answer pairs. The tool use generator builds conversations with API calls.", case=True, source=SYNTH,
  why=["Accepts a PDF document.", "It needs an OpenAPI file, not a PDF.", "Makes test conversations for an evaluation.", "Cuts text into chunks for a search index."]),
Q('obs', 's', "Which metrics should operations chart, split by ModelDeploymentName?",
  ["TimeToResponse and TotalTokens", "ProvisionedUtilization and InputTokens", "ModelAvailabilityRate and TotalTokens", "TimeToResponse and ModelRequests"],
  "A", "TimeToResponse shows latency, and TotalTokens adds up the tokens of prompts and answers. Both can be split by deployment.", case=True, source=FMON,
  why=["Latency and tokens.", "Shows load, and the tokens of the prompts only.", "The first one shows server errors, not latency.", "The second one counts calls, not tokens."]),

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
  ["In a registry", "In one shared workspace", "In a shared Git repo", "In a feature store"],
  "A", "Registries share environments, components and models across workspaces, so every job uses the same version.", source=REG_SHARE,
  why=["Shared across workspaces.", "Jobs in other workspaces can't use it from there.", "Each workspace would build a copy of its own.", "It shares features, not environments."]),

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
  ["The code had uncommitted changes", "The last commit wasn't pushed yet", "The branch was behind the remote", "The job didn't run from main"],
  "A", "The value comes from git status: it is True when the folder has changes without a commit. Then the stored commit doesn't fully describe the code.", source=GIT,
  why=["Uncommitted changes.", "An unpushed commit still counts as clean.", "The value compares nothing with the remote.", "The branch name is stored in azureml.git.branch."]),

# ---------------- D2 training (4)
Q('train', 's', "A sweep with grid sampling fails on a uniform(0.01, 0.1) learning rate. Why?",
  ["Grid only supports choice values", "Uniform works only with random sampling", "Learning rates need a loguniform range", "Grid needs an early termination policy"],
  "A", "Grid sampling tries every combination, so it needs a finite list of values. For a range such as uniform, use random or Bayesian sampling.", source=SWEEP,
  why=["Grid needs discrete choices.", "Bayesian sampling supports it as well.", "Often a good choice, but not a rule.", "A policy is optional for every sampling method."]),
Q('train', 's', "An AutoML regression job predicts delivery minutes. Which of these can you set as its primary metric?",
  ["normalized_root_mean_squared_error", "root_mean_squared_error", "mean_absolute_error", "norm_macro_recall"],
  "A", "For regression, the primary metric can be a normalized error, r2_score or spearman_correlation. AutoML reports the plain errors too, but doesn't optimize for them.", source=AUTOML,
  why=["Regression metric.", "It is reported, but only the normalized one can be primary.", "It is reported, but only the normalized one can be primary.", "Classification metric."]),
Q('train', 's', "A notebook prototype works. What should you do so training can run on a schedule?",
  ["Turn it into a command job script", "Put a schedule on the compute instance", "Attach the notebook to serverless Spark", "Register the notebook as a data asset"],
  "A", "Schedules start jobs, so the code must first run as a job. A script in a command job can also become a step of a pipeline.", source=LOGM,
  why=["Repeatable, schedulable job.", "Starts and stops the VM; it runs no notebook.", "Someone still runs the cells by hand.", "Gives the file a version, but runs nothing."]),
Q('train', 'm2', "Which two are early termination policies for sweep jobs? Each correct answer is a complete solution.",
  ["Bandit", "Truncation selection", "Sobol", "Hyperband", "Bayesian"],
  "AB", "Sweep jobs offer three policies: bandit, median stopping and truncation selection. Bayesian and Sobol decide which values to try, not when to stop.", source=SWEEP,
  why=["Termination policy.", "Termination policy.", "A form of random sampling.", "A known method, but not a policy of sweep jobs.", "Sampling method."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "Which open-source package does the Responsible AI dashboard use for fairness assessment?",
  ["Fairlearn", "DiCE", "EconML", "InterpretML"],
  "A", "Fairness assessment is built on Fairlearn.", source=RAI,
  why=["Fairness metrics.", "Counterfactuals.", "Causal analysis.", "Interpretability."]),
Q('reg', 's', "A real-time model packaged with a feature retrieval spec needs features at scoring time. Where are they read from?",
  ["The online store", "The feature set's source data", "The feature retrieval spec", "The offline store"],
  "A", "The scoring script loads the spec and looks up the values in the online store, which is built for low latency. Training reads from the offline store.", source=FRS,
  why=["Low-latency lookup.", "Too slow to read for each request.", "Lists the features, but holds no values.", "Serves training and batch scoring."]),
Q('reg', 's', "A model folder contains an MLmodel file, a conda file and model weights. Which type should you register it as?",
  ["mlflow_model", "custom_model", "triton_model", "uri_folder"],
  "A", "A folder with an MLmodel file is an MLflow model.", source=MODELS,
  why=["MLflow format.", "Loses no-code deployment.", "Triton layout differs.", "A data type."]),

# ---------------- D2 deployment (2)
Q('deploy', 's', "Last month a deployment worked. Today you deploy the same files again and get ImageBuildFailure. What should you check first?",
  ["Pinned conda versions", "The init() function", "The VM quota", "The probe settings"],
  "A", "Without fixed versions, a new build can pick up newer packages that don't fit together. Fixed versions make the build repeatable.", source=TROUBLE,
  why=["Dependency conflicts break builds.", "It runs only once the container starts.", "Too little quota gives OutOfQuota.", "Probes start after the image is built."]),
Q('deploy', 's', "In score.py, where should you load the model so it isn't reloaded for every request?",
  ["In init()", "In run()", "In __main__", "In each request handler"],
  "A", "init() runs once when the container starts; run() runs for each request.", source=TROUBLE,
  why=["Runs once at start-up.", "Runs per request.", "Not called by the server.", "Same as per request."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "An ETA model runs on an Azure Machine Learning online endpoint. What do you need to collect its production data for monitoring?",
  ["Collection on the deployment", "A custom logging service you build", "A batch job that copies request logs", "An Event Grid topic for each request"],
  "A", "Online endpoints in Azure Machine Learning can collect inference data for monitoring.", source=COLLECT,
  why=["Built-in collection.", "Not needed here.", "Not needed here.", "Not a data collection method."]),
Q('mon', 's', "When the monitor finds drift, an Azure Function should submit the retraining pipeline. What do you set up between the two?",
  ["An Event Grid subscription", "A diagnostic setting", "A Service Bus queue", "A schedule for the pipeline"],
  "A", "Azure Machine Learning sends its events to Event Grid, and a subscription passes them to handlers such as Azure Functions. Schedules don't support events.", source=EVENT_HOW,
  why=["Routes the event.", "Exports logs and metrics; it calls no function.", "The monitor doesn't put messages in it.", "Runs at set times, not when drift is found."]),
Q('mon', 's', "The feature payment_type has three values: card, cash and invoice. Which data drift metric fits it?",
  ["Pearson's chi-squared test", "Normalized Wasserstein distance", "Kolmogorov-Smirnov test", "Null value rate"],
  "A", "Chi-squared compares how often each category occurs. Wasserstein and Kolmogorov-Smirnov compare distributions of numbers.", source=MON,
  why=["Compares category counts.", "For numeric features.", "For numeric features.", "A data quality metric, not a drift metric."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "A project created in the portal works, but the same project created with the SDK can't use models. Why?",
  ["The project identity lacks its role", "The SDK creates hub-based projects only", "The SDK disables the project endpoint", "The SDK creates projects in another region"],
  "A", "The portal assigns Foundry User to the project identity automatically; SDK and CLI don't.", source=FRBAC,
  why=["Assign it yourself.", "Not true.", "Not true.", "Not true."]),
Q('fdy', 's', "Which Bicep resource type creates the Foundry resource itself?",
  ["Microsoft.CognitiveServices/accounts", "Microsoft.MachineLearningServices/workspaces", "Microsoft.CognitiveServices/accounts/projects", "Microsoft.CognitiveServices/accounts/deployments"],
  "A", "The Foundry resource is a Cognitive Services account. Its projects and model deployments are child resources of that account.", source=FBICEP,
  why=["The Foundry resource.", "Used for ML workspaces and the older hubs.", "A project inside the Foundry resource.", "A model deployment in the Foundry resource."]),
Q('fdy', 's', "Public access to the Foundry resource is disabled. How can a developer at home reach it?",
  ["Via VPN into the virtual network", "With the resource key instead of a sign-in", "With the Foundry Owner role on the resource", "Through the Foundry portal in a browser"],
  "A", "With public access off, a client needs a path into the virtual network, for example a VPN or a VM behind Azure Bastion.", source=FPL,
  why=["Private network path.", "A key changes who may call, not from where.", "Roles don't open the network.", "The portal also needs a network path to the resource."]),
Q('fdy', 'm2', "Which two Foundry roles can create Foundry resources? Each correct answer is a complete solution.",
  ["Foundry Account Owner", "Foundry Owner", "Foundry User", "Foundry Agent Consumer", "Foundry Project Manager"],
  "AB", "Foundry Account Owner and Foundry Owner can create Foundry resources (accounts). The other three roles work inside one that already exists.", source=FRBAC,
  why=["Can create resources.", "Can create resources.", "Builds only.", "Calls agents only.", "Manages work in projects; can't create a resource."], rev=2),

# ---------------- D3 model deployment (5)
Q('models', 's', "EU documents must be summarised overnight at the lowest cost, with processing kept in the EU. Which type fits?",
  ["Data Zone Batch", "Global Batch", "Data Zone Standard", "Data Zone Provisioned"],
  "A", "Data Zone Batch is discounted and keeps processing in the data zone.", source=FDTYPES,
  why=["Discounted and EU-bound.", "Processing may leave the EU.", "Full price.", "Hourly reserved cost."]),
Q('models', 's', "An app should keep its tested model version as long as possible, but it must not stop when that version is retired. Which upgrade policy fits?",
  ["Upgrade when the version expires", "Upgrade once a new default is available", "Opt out of automatic version upgrades", "Call the latest version of the API"],
  "A", "With this policy the deployment changes only when its version is retired. Opting out keeps the version as well, but then the deployment stops working.", source=FVERS,
  why=["Moves only at expiry.", "Moves earlier than needed.", "The deployment stops working at retirement.", "The API version doesn't change the model version."]),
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
  ["Clearly delimit the email", "Add examples of good replies", "Move the email to the system message", "Set the temperature to 0"],
  "A", "Clear delimiters show the model which part is instruction and which is content. They help, but they don't replace protection such as Prompt Shields.", source=PROMPT,
  why=["Separates data from instructions.", "Shows the style, not where the email starts and ends.", "There its text looks even more like an instruction.", "Makes answers less random, but separates nothing."]),
Q('prompt', 's', "How can a team trace a quality drop back to the prompt change that caused it?",
  ["Link each evaluation run to a prompt commit", "Ask two reviewers to approve each prompt", "Score a sample of live answers every day", "Write the model version in each prompt file"],
  "A", "When every score belongs to a commit, you find the first commit with a lower score and compare the two prompts.", source=PVER,
  why=["Version-to-score link.", "Can prevent mistakes, but links no scores.", "Shows when quality drops, not which change did it.", "The model isn't what changed here."]),

# ---------------- D4 evaluation (4)
Q('geval', 's', "Which evaluator needs a ground_truth answer for each row?",
  ["F1 score", "Groundedness", "Relevance", "Coherence"],
  "A", "F1 score counts the words that the response shares with the expected answer. The other three use a judge model instead of an expected answer.", source=EVALS,
  why=["Compares with ground truth.", "Compares the response with the context.", "Needs only the query and the response.", "Needs only the query and the response."]),
Q('geval', 's', "What must you provide to run AI-assisted evaluators such as relevance?",
  ["A judge model deployment", "An expected answer", "A grader in Python", "An Application Insights resource"],
  "A", "AI-assisted evaluators ask a model to judge each row. You name its deployment in deployment_name.", source=RAGEVAL,
  why=["They need a judge model.", "Relevance uses only the query and the response.", "For custom checks; built-in evaluators don't need one.", "Stores traces; a dataset can be scored without it."]),
Q('geval', 's', "In the ai-agent-evals GitHub Action, what does the deployment-name input set?",
  ["The judge model", "The agent that is being tested", "The GitHub environment to use", "The region for the evaluation"],
  "A", "deployment-name is the model used for evaluation judgment; agents are set by agent-ids.", source=EVALGHA,
  why=["The judge model.", "That's agent-ids.", "Not an input.", "Not an input."]),
Q('geval', 's', "A safety run reports a 4% defect rate for violence. What does this mean?",
  ["4% of rows failed", "4% of attacks succeeded", "A filter blocked 4% of answers", "The average severity was 4%"],
  "A", "Each row gets a severity score and passes or fails against a threshold. The defect rate is the share of rows with undesired content.", source=SAFETY,
  why=["Share of failed rows.", "That is the attack success rate of a red teaming scan.", "Evaluators score answers; they block nothing.", "It counts rows; it doesn't average severity."]),

# ---------------- D4 observability (2)
Q('obs', 's', "Every request to a provisioned deployment starts with the same 3,000-token system prompt. Which metric shows how much repeated work the deployment is spared?",
  ["TokensCacheMatchRate", "InputTokens", "NormalizedTimeBetweenTokens", "ProvisionedUtilization"],
  "A", "Repeated prompt starts can come from the prompt cache. TokensCacheMatchRate is the percentage of prompt tokens that did.", source=FMON,
  why=["Cache hit share.", "Counts prompt tokens; doesn't show how many were reused.", "Generation speed.", "Shows how full the deployment is, not why."]),
Q('obs', 's', "A project lead must see the project's cost in Foundry. Which role should you assign?",
  ["Cost Management Reader", "Foundry User", "Foundry Agent Consumer", "Monitoring Contributor"],
  "A", "Cost data is governed by Azure cost roles; no Foundry role grants it.", source=COST,
  why=["Grants cost visibility.", "No cost access.", "No cost access.", "Monitoring config, not cost."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "In hybrid queries, vector results are usually better than keyword results. Which setting reduces the keyword side's input to fusion?",
  ["A lower maxTextRecallSize", "A lower vector weight", "A lower k value", "A lower top value"],
  "A", "maxTextRecallSize sets how many keyword results take part in the merge. k does the same for the vector query.", source=HYBRIDQ,
  why=["Fewer keyword results.", "Makes the vector side count less.", "Takes fewer matches from the vector side.", "Returns fewer results after the merge."]),
Q('rag', 's', "You add queryType semantic to a hybrid query. What extra work does the search service do now?",
  ["Reranks the top merged results", "Turns the query text into a vector", "Adds matches that both queries missed", "Merges the two result lists into one"],
  "A", "The semantic ranker takes the top 50 merged results and scores them again by meaning. It can't bring in documents that neither query found.", source=HYBRID,
  why=["Reranks results.", "A vectorizer does that.", "It only works on results already found.", "Reciprocal Rank Fusion does that."]),
Q('rag', 's', "After you halve the chunk size, the search finds the right passage more often, but the answers got worse. What explains this?",
  ["Precision rises but context drops", "Short chunks get shorter vectors", "Context rises but precision drops", "The ranker skips short chunks"],
  "A", "A small chunk matches a question precisely, but it leaves out the text around it. Larger chunks or some overlap bring that text back.", source=CHUNK,
  why=["Precision vs context.", "The vector length depends on the model, not the text.", "That is the effect of larger chunks.", "It scores the top 50 results, whatever their length."]),
Q('rag', 's', "Two retrieval setups get equal scores on your test set. How do you find out which one serves real users better?",
  ["Run an A/B test on live traffic", "Mirror live traffic to one of them", "Use a stronger judge model", "Compare them on the leaderboard"],
  "A", "In an A/B test, each setup answers a share of real users, so you can compare how the answers work for them.", source=RAGEVAL,
  why=["Measures on real use.", "Users never see mirrored answers.", "The test questions stay the same.", "It compares models on public tests, not your setups."]),

# ---------------- D5 fine-tuning (1)
Q('ft', 's', "During reinforcement fine-tuning, reward rises fast but answers look worse. What is the likely cause?",
  ["The model games the grader", "The learning rate is too small", "The data has no sample answers", "The batch rewards are too noisy"],
  "A", "A model can learn to please the grader without solving the task. Test the grader with wrong answers that look right, and read some answers yourself.", source=FTC,
  why=["Reward hacking.", "Would slow learning.", "This method needs prompts and a grader, not samples.", "Noise goes up and down; it gives no steady rise."]),
]
