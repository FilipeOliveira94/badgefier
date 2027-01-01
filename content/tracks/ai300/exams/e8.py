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
  ["AutoML text classification", "A Hugging Face training script", "A sweep over a PyTorch script", "AutoML named entity recognition"],
  "A", "AutoML text classification needs only the data and a few settings. Named entity recognition is an AutoML task for text as well, but it labels single words.", case=True, source=AUTOML,
  why=["Least code.", "You still write and maintain the training code.", "It tunes a model, but you write the script.", "It labels words in a text, not whole documents."]),
Q('iac', 's', "How should the workflows sign in to Azure?",
  ["OIDC with a federated credential", "A client secret for the managed identity in GitHub", "A service principal's certificate in GitHub", "The identity of the GitHub-hosted runner"],
  "A", "The managed identity gets a federated credential that trusts the GitHub repository. Each run then receives a short-lived token, and nothing is stored.", case=True, source=GHA,
  why=["No stored secret.", "Managed identities have no client secrets.", "It is a stored secret, too.", "Such runners have none; it needs your own Azure VM."]),
Q('ft', 's', "Which training type meets the data location requirement?",
  ["Standard", "Global", "Developer", "Global Batch"],
  "A", "Standard training runs in the resource's region with data residency.", case=True, source=FTC,
  why=["In-region with residency.", "Data copied elsewhere.", "No residency guarantee.", "Not a training type."]),
Q('ft', 's', "Which deployment should be used for the one-day trial of each fine-tuned model?",
  ["Developer", "Standard", "Global Standard", "Provisioned"],
  "A", "Developer deployments last 24 hours with no hosting fee.", case=True, source=FTC,
  why=["Cheapest; lasts a day.", "Adds hosting charges.", "Production deployment.", "Reserved capacity billing."]),
Q('obs', 's', "Which metric should the alert use?",
  ["ModelAvailabilityRate", "ProvisionedUtilization", "TotalTokens", "TimeToResponse"],
  "A", "ModelAvailabilityRate is the share of calls without a server error (500 or above). It drops as soon as such errors appear.", case=True, source=FMON,
  why=["Tracks server errors.", "Shows how full a deployment is, not its errors.", "Shows use; it also falls when nobody asks anything.", "Shows how long answers take, not failures."]),
Q('geval', 's', "Which evaluator measures the release requirement?",
  ["Response completeness", "Groundedness", "Fluency", "Relevance"],
  "A", "Response completeness checks coverage of the expected ground truth.", case=True, source=RAGEVAL,
  why=["Recall of expected issues.", "No invention; not coverage.", "Language quality.", "On-topic, not complete."]),

# ---------------- D1 workspace and compute (3)
Q('ws', 's', "Can a user with only AzureML Data Scientist create an online endpoint in the workspace?",
  ["Yes, the role allows it", "No, it needs Compute Operator", "No, it needs Owner", "Only with a registry role"],
  "A", "Data Scientist can do everything except create or delete compute and change the workspace.", source=ROLES,
  why=["Allowed.", "Compute only.", "Not needed.", "Unrelated."]),
Q('ws', 's', "Which storage service can you register as a datastore with the Azure Machine Learning CLI v2?",
  ["ADLS Gen2", "Azure Cosmos DB", "Azure SQL Database", "Azure Table Storage"],
  "A", "Datastores point to blob containers, file shares and Azure Data Lake Storage. Data from a database is usually exported to one of them first.", source=DATA,
  why=["Supported storage.", "Not a supported storage service for datastores.", "Not a datastore type in v2.", "Of a storage account, only blobs and files are supported."]),
Q('ws', 's', "Several users need their own notebook environment. What should you create?",
  ["A compute instance each", "One shared compute instance", "A custom environment each", "A compute cluster with a node each"],
  "A", "A compute instance is a personal workstation with one owner. To share work, users share files or a Git repository, not the instance.", source=COMPUTE,
  why=["Single-user design.", "Instances aren't shared.", "It defines packages; it isn't a machine.", "It runs jobs; users can't open notebooks on it."]),

# ---------------- D1 assets (3)
Q('assets', 's', "Last night a pipeline gave different results, although nobody had changed its YAML file. A colleague had registered version 3 of one of its components. How should the file reference this component?",
  ["By name and version 2", "By name only", "By label latest", "By name and a tag"],
  "A", "A fixed version keeps the pipeline the same when newer ones are registered. A reference without a number can move to a newer version.", source=COMPONENT,
  why=["Fixed version.", "Resolves to a default.", "Moves to version 3.", "Tags help to find it, but don't choose a version."]),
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
  ["Resources match the template", "Run two creates a second set", "Run two deletes and recreates them all", "Run two fails as the names exist"],
  "A", "A template describes the final state, so a second run changes nothing if that state is already there.", source=BICEP_WS,
  why=["Idempotent.", "The same names point to the same resources.", "Existing resources stay and are updated if needed.", "Resources that exist already are no error."]),
Q('iac', 's', "Three data scientists work on the same Git repo from their compute instances. Where should they clone it?",
  ["Into their own user directory", "Into one folder for the whole team", "Onto the instance's temporary disk", "Into the default datastore"],
  "A", "A clone in your own user directory keeps your branch apart from the work of others on the same file share.", source=GIT,
  why=["Avoids collisions.", "Everyone would work on the same branch and files.", "Its content is lost when the instance stops.", "It holds data, not a working copy of code."]),

# ---------------- D2 training (4)
Q('train', 's', "Bayesian sampling isn't improving results. Which change may help it converge?",
  ["Fewer concurrent trials", "More concurrent trials", "Switch to grid sampling", "Remove the primary metric"],
  "A", "Bayesian sampling learns from finished trials; fewer concurrent trials help it converge.", source=SWEEP,
  why=["More finished trials to learn from.", "Less to learn from.", "Exhaustive, not adaptive.", "Required."]),
Q('train', 's', "Fifty random trials left large gaps in the search space. You want fifty new trials that are spread more evenly over the same ranges. What should you use?",
  ["Random with the sobol rule", "Grid sampling", "Bayesian sampling", "Random with a fixed seed"],
  "A", "Sobol is a rule of random sampling that fills the space more evenly. A seed alone only makes the same random trials repeatable.", source=SWEEP,
  why=["Quasi-random.", "It accepts only lists of values, not ranges.", "It gathers around good results instead of spreading out.", "You can repeat the trials, but they have gaps again."]),
Q('train', 's', "A sweep sets max_total_trials 50 and timeout 1,200 seconds. When does it stop?",
  ["At the first limit hit", "After 50 trials of 20 minutes each", "When both limits are reached", "After 20 minutes without progress"],
  "A", "The sweep ends after 50 trials or after 1,200 seconds in total, whichever comes first. Running trials are cancelled at the timeout.", source=SWEEP,
  why=["First limit wins.", "The limit per trial is trial_timeout, not timeout.", "One of them is enough.", "timeout counts all the time, with or without progress."]),
Q('train', 'm2', "Which two features aren't available in AutoML distributed training mode? Each correct answer is a complete solution.",
  ["Cross-validation", "Ensemble models", "LightGBM", "Classification", "Regression"],
  "AB", "Distributed mode doesn't support cross-validation, ensembles, ONNX or code generation.", source=AUTOML,
  why=["Not supported.", "Not supported.", "The distributed algorithm.", "Supported.", "Supported."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "A pickled model was trained without MLflow. Which type should you register it as?",
  ["custom_model", "mlflow_model", "triton_model", "uri_file"],
  "A", "Models in formats Azure Machine Learning doesn't treat specially are custom.", source=MODELS,
  why=["Generic type.", "Needs an MLmodel file.", "Needs Triton layout.", "A data type."]),
Q('reg', 's', "The classifier rarely recognizes leases. Which Responsible AI dashboard component shows whether they were underrepresented in training?",
  ["Data analysis", "Fairness assessment", "Error analysis", "Model interpretability"],
  "A", "Data analysis shows how the data is distributed, including types with too many or too few examples. Error analysis would confirm the errors, not their cause.", source=RAI,
  why=["Shows representation.", "Compares model results between groups of people.", "Shows where errors pile up, not how the data is spread.", "Feature importance."]),
Q('reg', 's', "A custom MLflow model fails in the Responsible AI dashboard. Which methods must it provide?",
  ["predict and predict_proba", "fit and transform", "init and run", "load and save"],
  "A", "Models must implement predict() and predict_proba(), or be wrapped to do so.", source=RAI,
  why=["Required interface.", "Training methods.", "Scoring script hooks.", "Not required."]),

# ---------------- D2 deployment (4)
Q('deploy', 's', "An endpoint must stop answering for one hour. Both deployments must stay in place, so that you can switch back at once. Which traffic setting does this?",
  ["blue=0 green=0", "blue=1 green=0", "blue=0 green=100", "blue=100 green=100"],
  "A", "The total can be 0, which turns traffic off, or 100. The deployments keep running, so you can switch back at once.", source=ROLLOUT,
  why=["Totals 0.", "Rejected: the total must be 0 or 100.", "Green still answers all requests.", "Rejected: the total must be 0 or 100."]),
Q('deploy', 's', "Which permission does a client need to fetch an aml_token for an endpoint?",
  ["The token action", "The endpoint score action", "Storage Blob Data Reader", "No permission at all"],
  "A", "Fetching an aml_token is a control-plane action needing the token permission.", source=AUTH,
  why=["Control-plane token action.", "Used for aad_token invoke.", "Unrelated.", "Control plane needs RBAC."]),
Q('deploy', 's', "Each mini-batch of a batch deployment needs about 90 seconds. Which setting must change?",
  ["retry_settings timeout", "request_settings request_timeout_ms", "max_retries", "output_file_name"],
  "A", "The default per-mini-batch timeout is 30 seconds; raise it.", source=BATCH_YAML,
  why=["Default is 30 s.", "An online deployment setting; batch deployments don't have it.", "Retries, not time.", "Output name."], rev=2),
Q('deploy', 's', "What must be installed to deploy to a local endpoint?",
  ["Docker", "Kubernetes", "Spark", "Terraform"],
  "A", "Local endpoints run the container in local Docker.", source=TROUBLE,
  why=["Required.", "Not needed.", "Not needed.", "Not needed."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "Monitoring must read data without stored credentials. What should you configure?",
  ["A user-assigned identity", "A SAS token on the default datastore", "An account key in Azure Key Vault", "The sign-in of a team member"],
  "A", "The monitor reads the data with a user-assigned identity that has access to the storage. No key or token is stored anywhere.", source=MON,
  why=["Credential-less access.", "A stored credential.", "Well protected, but still a stored credential.", "The monitor runs on a schedule, without that person."]),
Q('mon', 'm2', "After a sensor update, a temperature column has empty cells and numbers such as 999. Which two metrics of a model monitor measure these faults directly? Each correct answer is a complete solution.",
  ["Null value rate", "Out-of-bounds rate", "Population Stability Index", "Jensen-Shannon distance", "Data type error rate"],
  "AB", "Empty cells count in the null value rate, and values outside the usual range in the out-of-bounds rate. Drift metrics only compare distributions.", source=MON,
  why=["Data quality metric.", "Data quality metric.", "Shows that the distribution moved, not why.", "Drift metric.", "999 is wrong, but it is still a number."]),
Q('mon', 's', "The service desk must be told as soon as apps can call a new model. Which event fits?",
  ["ModelDeployed", "ModelRegistered", "RunCompleted", "RunStatusChanged"],
  "A", "ModelDeployed is raised when a model is deployed to an endpoint. ModelRegistered comes earlier: a registered model isn't live yet.", source=EVENTS,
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
  ["Repeat it at the end", "Raise the answer's token limit", "Lower the temperature", "Move it to the middle"],
  "A", "Models can give more weight to the end of a prompt, so repeating the instruction there can help.", source=PROMPT,
  why=["Counters recency effects.", "Allows longer answers; the instruction stays ignored.", "Makes answers less random, not more obedient.", "The end can count more than the middle."]),
Q('prompt', 's', "Two engineers test different prompt ideas at the same time. How should they work in Git?",
  ["A branch per idea, then a PR", "Commits to main, with a review later", "One prompt file per idea in main", "One shared branch for both ideas"],
  "A", "A branch keeps each idea apart, and the pull request reviews and tests it before it reaches main.", source=PVER,
  why=["Isolated and reviewed.", "A bad prompt could be released before the review.", "Unfinished ideas would reach main without a review.", "Their changes mix, so results can't be told apart."]),
Q('prompt', 's', "A prompt says: \"Is this clause about payment, liability or termination? Answer with one word.\" What technique is this?",
  ["Zero-shot prompting", "Few-shot prompting", "Prompt chaining", "Chain of thought"],
  "A", "The prompt states the task and shows no solved case, so it is zero-shot. With a few solved clauses in it, it would be few-shot.", source=PROMPT,
  why=["No examples.", "Needs examples.", "Splits a task into several prompts.", "Asks for reasoning steps."]),

# ---------------- D4 evaluation (3)
Q('geval', 's', "Your safety policy is stricter than the default. How can a risk evaluator fail more answers?",
  ["Lower its threshold", "Raise its threshold", "Add a ground truth column", "Use a bigger judge model"],
  "A", "Answers pass at or below the threshold; a lower threshold fails more of them.", source=SAFETY,
  why=["Stricter pass mark.", "More lenient.", "Not used.", "No judge deployment used."]),
Q('geval', 's', "Lawyers want accuracy to count for 50% of an answer's score, tone for 20% and format for 30%. Which evaluator fits?",
  ["Rubric", "Response completeness", "Output Quality", "Similarity"],
  "A", "With the rubric evaluator you define the criteria and their weights, and a judge model scores each one.", source=EVALS,
  why=["Weighted criteria.", "Looks only for missing facts.", "Combines fixed evaluators; you can't set such weights.", "Compares the answer with one expected answer."]),
Q('geval', 's', "Running six quality evaluators makes six judge calls per row. Which option reduces this?",
  ["A composite evaluator", "A smaller judge model", "A sample of the rows", "A higher pass threshold"],
  "A", "A composite evaluator such as Output Quality scores several aspects in one judge call.", source=EVALS,
  why=["One call for several.", "Each call costs less, but there are still six.", "Fewer rows, but still six calls for each.", "Changes the verdicts, not the calls."]),

# ---------------- D4 observability (2)
Q('obs', 's', "An analyst must view model metrics in Azure Monitor but not change settings. Which role fits?",
  ["Monitoring Reader", "Monitoring Contributor", "Cognitive Services Usages Reader", "Cost Management Reader"],
  "A", "Monitoring Reader is the least role that shows metrics. Monitoring Contributor can also change settings, such as diagnostic settings.", source=FMON,
  why=["View only.", "Can change settings.", "Shows quota use, not Azure Monitor metrics.", "Shows costs, not metrics."]),
Q('obs', 's', "Where in the Foundry portal can a project lead see costs per agent and model deployment?",
  ["Project Monitor > Cost", "Manage > Quota", "Manage > Cost", "Manage > Operations"],
  "A", "Inside a project, Monitor > Cost (preview) splits the costs by agent and model deployment. Manage > Cost looks at the whole subscription.", source=COST,
  why=["Per-agent cost view.", "Caps throughput; it shows no costs.", "Shows spending across the subscription.", "Shows runs, requests and tokens behind the costs."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "On a very large index, good keyword matches are missing from hybrid results. What should you try?",
  ["Raise maxTextRecallSize", "Lower the vector k", "Lower chunk overlap", "Drop semantic ranking"],
  "A", "A larger maxTextRecallSize sends more BM25 results to fusion.", source=HYBRIDQ,
  why=["More keyword candidates.", "Fewer vector results.", "Unrelated.", "Unrelated."]),
Q('rag', 's', "You truncate embeddings to 512 dimensions with binary quantization. What risk should you test for?",
  ["Lower search quality", "Slower vector queries", "Worse keyword matches", "Loss of the original vectors"],
  "A", "Microsoft recommends 1,024 dimensions or more with binary quantization. Below about 1,000, search quality drops.", source=MRL,
  why=["Documented risk.", "Smaller vectors make queries faster.", "Keyword search doesn't use the vectors.", "They are kept, unless you choose to discard them."]),
Q('rag', 's', "What sets the largest size that a chunk may have?",
  ["Every model's input limit", "The page length of the source", "The vector's dimensions", "The k value of the queries"],
  "A", "A chunk must fit into each model that reads it, such as the embedding model and the chat model. Text beyond the limit is cut or refused.", source=CHUNK,
  why=["Every model's limit.", "A chunk can be shorter or longer than a page.", "They are the same for short and long chunks.", "It limits the results, not their length."]),
Q('rag', 's', "What does a high groundedness score tell you?",
  ["No claims beyond the context", "The answer covers every expected fact", "The facts in the answer are true", "The retriever found the best chunks"],
  "A", "Groundedness checks that the answer adds nothing to the supplied context. If the context is wrong, a grounded answer is wrong too.", source=RAGEVAL,
  why=["Precision.", "That's completeness.", "Only as true as the context itself.", "That's retrieval."]),

# ---------------- D5 fine-tuning (1)
Q('ft', 's', "When is full_valid_loss calculated during fine-tuning?",
  ["At the end of each epoch", "After every training batch", "Only after the job ends", "Only for checkpoint one"],
  "A", "Full validation loss and accuracy are computed at the end of each epoch.", source=FTHOW,
  why=["Per epoch.", "That's train_loss.", "Also during training.", "Not limited."]),
]
