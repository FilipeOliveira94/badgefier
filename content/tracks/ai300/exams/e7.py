from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 7"
CASE_NAME = "Northwind Energy"
CASE = """
**Overview.** Northwind Energy operates 4,000 wind turbines. It predicts component failures and gives technicians an assistant that answers from maintenance manuals.

**Existing environment.**
- Sensor data is in ADLS Gen2. A failure model is trained in Azure Machine Learning with a two-step pipeline: prep (CPU) and train (GPU).
- The workspace uses a managed virtual network in allow only approved outbound mode.
- The technician assistant runs in a Foundry project over an Azure AI Search index. Northwind has 400 technician questions with the manual sections that answer them.

**Requirements.**
- Tuning tests 200 hyperparameter configurations; poor trials must stop early to save cost.
- The prep step must run on a CPU cluster and the train step on a GPU cluster.
- Training jobs must install packages from pypi.org.
- Chunk size and top_k for the index must be chosen from measured retrieval quality.
- A sample of real assistant conversations must be scored for quality every hour.
- Every night, failure risk must be scored for all 4,000 turbines from files; no caller waits for results.
"""

QS = [
# ---------------- case study (6)
Q('train', 's', "What should Northwind add to the sweep job to meet the tuning cost requirement?",
  ["An early termination policy", "A larger max_total_trials", "Grid sampling instead", "A longer trial_timeout"],
  "A", "Early termination policies stop poorly performing trials.", case=True, source=SWEEP,
  why=["Stops weak trials.", "Runs more trials.", "Runs every combination.", "Lets trials run longer."]),
Q('train', 's', "How should the pipeline meet the compute requirement for its two steps?",
  ["Set compute on each step", "Set one default_compute only", "Use serverless Spark for both", "Run both on a compute instance"],
  "A", "A step's compute setting overrides the pipeline default.", case=True, source=PIPE,
  why=["Per-step compute.", "One target for both.", "Not the requirement.", "One VM, no GPU split."]),
Q('iac', 's', "What should you add to the managed network so jobs can reach pypi.org?",
  ["An FQDN outbound rule", "A service tag rule for Storage", "A private endpoint to pypi.org", "A network security group rule"],
  "A", "FQDN rules allow named destinations in approved-outbound mode.", case=True, source=MNET,
  why=["Allows pypi.org.", "Doesn't cover pypi.org.", "Not possible for public sites.", "Not a managed rule."]),
Q('rag', 's', "Which evaluator should Northwind run while trying chunk sizes and top_k values?",
  ["Document retrieval", "Fluency", "Coherence", "Violence"],
  "A", "Document retrieval scores retrieved documents against labelled relevance (NDCG, XDCG, fidelity).", case=True, source=RAGEVAL,
  why=["Uses the labelled sections.", "Language quality.", "Logical flow.", "Safety."]),
Q('obs', 's', "What meets the hourly scoring requirement for real conversations?",
  ["Continuous evaluation, sampled", "A weekly evaluation in GitHub", "A model leaderboard check", "A diagnostic setting for Audit logs"],
  "A", "Continuous evaluation samples production runs and scores them with evaluators.", case=True, source=CONTEVAL,
  why=["Scores sampled live traffic.", "Not real traffic.", "Public benchmarks only.", "Config changes only."]),
Q('deploy', 's', "Which endpoint type fits the nightly turbine scoring?",
  ["Batch endpoint", "Managed online endpoint", "Kubernetes online endpoint", "Local endpoint"],
  "A", "Batch endpoints run asynchronous scoring jobs over files.", case=True, source=BATCH,
  why=["Async file scoring.", "Real-time and always on.", "Real-time and always on.", "Testing only."]),

# ---------------- D1 workspace and compute (3)
Q('ws', 's', "A user with AzureML Data Scientist must change the workspace's settings. Which role should be added?",
  ["Contributor", "Reader", "AzureML Compute Operator", "AzureML Registry User"],
  "A", "Data Scientist can't modify the workspace; Contributor can.", source=ROLES,
  why=["Can modify the workspace.", "Read only.", "Compute only.", "Registry assets only."]),
Q('ws', 's', "A serverless job sets no resources. Which VM does it get?",
  ["A CPU VM picked from your quota", "The largest GPU VM in the region", "The same VM as your compute instance", "None; the job fails without resources"],
  "A", "Serverless picks a default CPU VM based on quota, performance, cost and disk.", source=SERVERLESS,
  why=["Default behaviour.", "Not the default.", "Unrelated.", "It runs with defaults."]),
Q('ws', 's', "A serverless job uses UserIdentityConfiguration. Whose identity reaches storage?",
  ["The user who submitted the job", "The workspace's system identity", "The storage account's own key", "The compute cluster's identity"],
  "A", "User identity passes the submitter's Entra token to storage.", source=SERVERLESS,
  why=["Credential passthrough.", "Not supported for serverless.", "No key is used.", "No cluster involved."]),

# ---------------- D1 assets (3)
Q('assets', 's', "A job uses environment azureml:train-env@latest. A colleague registers version 8 with a breaking change. What happens next run?",
  ["The job picks up version 8", "The job keeps the old version", "The job fails to resolve it", "The job rebuilds version 1"],
  "A", "@latest resolves to the newest version at run time; pin a version to avoid surprises.", source=ENVS_HOW,
  why=["latest moves forward.", "Only with a pinned version.", "It resolves fine.", "Not how labels work."]),
Q('assets', 's', "Three workspaces need the same reference dataset without copying files between them. What should you use?",
  ["A data asset in a registry", "A datastore in each workspace", "A compute instance share", "A pipeline output"],
  "A", "Registries can share data assets across workspaces.", source=REG_SHARE,
  why=["Shared across workspaces.", "Not shared or versioned.", "Personal storage.", "Tied to one job."]),
Q('assets', 's', "In a pipeline, how does a train component receive the output of a prep component?",
  ["Wire prep's output to train's input", "Write to a fixed path both read", "Copy the files with a script step", "Register the output as a model"],
  "A", "Pipelines connect outputs to inputs; this also sets the run order.", source=PIPE,
  why=["Declares the dependency.", "Hidden coupling, no order.", "Extra work.", "Data isn't a model."]),

# ---------------- D1 IaC and network (2)
Q('iac', 's', "A public GitHub repo stores Azure IDs for OIDC sign-in. Where should they be kept?",
  ["Environment secrets", "Repository variables", "The workflow YAML", "A README file"],
  "A", "For public repos, use environment secrets rather than repository secrets.", source=GHA,
  why=["Recommended for public repos.", "Visible to anyone with access.", "Public in the repo.", "Public in the repo."]),
Q('iac', 's', "A workspace uses allow only approved outbound. Can you switch it to allow internet outbound?",
  ["No, that change isn't supported", "Yes, with az ml workspace update", "Yes, after deleting all compute", "Yes, but only in the portal"],
  "A", "Approved-outbound can't be changed back to internet outbound.", source=MNET,
  why=["Documented limitation.", "Not allowed.", "Not allowed.", "Not allowed."]),

# ---------------- D2 training (3)
Q('train', 's', "A script draws a confusion matrix image. How should it be stored with the run?",
  ["mlflow.log_artifact", "mlflow.log_metric", "mlflow.log_param", "mlflow.set_tag"],
  "A", "Files such as plots are logged as artifacts.", source=LOGM,
  why=["Stores files.", "Numbers only.", "Single values.", "Short text."]),
Q('train', 's', "An AutoML job should stop when its score stops improving. Which setting does this?",
  ["enable_early_termination", "max_concurrent_trials", "blocked_training_algorithms", "n_cross_validations"],
  "A", "enable_early_termination ends the job if the score stops improving in the short term.", source=AUTOML,
  why=["Stops a stalled search.", "Parallelism.", "Excludes algorithms.", "Validation folds."]),
Q('train', 'm2', "Which two let you compare metrics across several finished jobs? Each correct answer is a complete solution.",
  ["The Compare view in studio", "mlflow.search_runs in Python", "az ml compute list", "The environment build log", "The datastore browser"],
  "AB", "Studio Compare and MLflow search_runs both compare runs.", source=COMPARE,
  why=["Side-by-side view.", "Returns a DataFrame of runs.", "Lists compute.", "Build output only.", "Shows files."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "The Responsible AI dashboard shows only part of a 50,000-row test set. What should you do?",
  ["Downsample to 5,000 rows", "Split the data by column", "Use NumPy instead of pandas", "Increase the cluster size"],
  "A", "The dashboard visualises up to 5,000 data points, so downsample first.", source=RAI,
  why=["Fits the display limit.", "Columns aren't the issue.", "NumPy isn't supported.", "Doesn't change the limit."]),
Q('reg', 's', "Model files sit in a blob container registered as datastore mlstore. Which path registers them?",
  ["azureml://datastores/mlstore/paths/models/v1", "runs:/mlstore/models/v1", "azureml:mlstore:models/v1", "https://mlstore/paths/models/v1"],
  "A", "Datastore paths use azureml://datastores/<name>/paths/<path>.", source=MODELS,
  why=["Datastore URI.", "MLflow run URI.", "Not valid.", "Not valid."]),
Q('reg', 's', "The prod workspace must deploy the model version that QA approved in the registry. How should the deployment reference it?",
  ["Its registry URI and version", "By uploading the file again", "By the dev workspace job name", "By the label latest"],
  "A", "Deploying the exact registry version keeps dev, test and prod identical.", source=REG_SHARE,
  why=["Exact approved version.", "Creates a new copy.", "Not reachable from prod.", "May move to a newer one."]),

# ---------------- D2 deployment (3)
Q('deploy', 's', "Testers call green with the azureml-model-deployment header while 10% of traffic is mirrored to green. Are their calls also mirrored?",
  ["No, named calls aren't mirrored", "Yes, all calls are mirrored", "Yes, but only in studio", "No, mirroring stops entirely"],
  "A", "Requests that specify a deployment aren't mirrored.", source=ROLLOUT,
  why=["Documented behaviour.", "Not for named calls.", "Not a rule.", "Mirroring continues."]),
Q('deploy', 's', "A scoring call returns HTTP 424. Where should you look for the reason?",
  ["The model error headers", "The endpoint's traffic table", "The environment build log", "The workspace's role list"],
  "A", "424 means the model container returned an error; the error headers give the status and reason.", source=TROUBLE,
  why=["Holds model error details.", "Not related.", "Build succeeded.", "Not related."]),
Q('deploy', 's', "After moving all traffic to green and verifying it, what is the last rollout step?",
  ["Delete the blue deployment", "Delete the whole endpoint", "Mirror traffic back to blue", "Regenerate the endpoint keys"],
  "A", "Once green is proven, remove the old deployment to free resources.", source=ROLLOUT,
  why=["Frees the old capacity.", "Breaks clients.", "Not needed.", "Not part of rollout."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "A monitor runs daily and you don't set a production window. Which window does it use?",
  ["One day, the monitoring frequency", "The full production history", "Seven days", "Twice the frequency"],
  "A", "The production lookback window defaults to the monitoring frequency.", source=MON,
  why=["Default window.", "Not the default.", "Not the default.", "That's the reference offset."]),
Q('mon', 's', "Which monitoring signal applies to a question-answering generative AI app?",
  ["Generation safety and quality", "Feature attribution drift", "Data quality on tabular inputs", "Regression model performance"],
  "A", "The generative AI signal scores groundedness, relevance and other quality measures.", source=MON,
  why=["For Q&A apps.", "Tabular models.", "Tabular models.", "Tabular models."]),
Q('mon', 's', "Which drift metric suits a numeric feature?",
  ["Normalized Wasserstein distance", "Pearson's chi-squared test", "Null value rate", "Out-of-bounds rate"],
  "A", "Wasserstein compares numeric distributions; chi-squared suits categories.", source=MON,
  why=["Numeric distributions.", "Categorical.", "Data quality.", "Data quality."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "Agent tools fail with 'name or host unknown' when calling private APIs through the virtual network. What is missing?",
  ["A project-level capability host", "A public DNS record for the API", "The Foundry Owner role for the agent", "A larger delegated subnet"],
  "A", "A project-level capability host is needed for tools to reach endpoints through the VNet.", source=FPL,
  why=["Required for VNet tool calls.", "Not the fix.", "Roles don't route traffic.", "Size isn't the issue."]),
Q('fdy', 's', "You bring your own AI Search and Cosmos DB for a private agent setup. What must you do yourself?",
  ["Add their private endpoints", "Disable their managed identity", "Assign them Foundry User", "Give them public IP addresses"],
  "A", "Private endpoints to your own resources aren't created automatically.", source=FPL,
  why=["Not automatic.", "Breaks secure access.", "Roles are for principals.", "Breaks isolation."]),
Q('fdy', 's', "At which scope should you assign administration and monitoring roles?",
  ["The Foundry resource", "Each individual agent", "The model deployment", "The evaluation dataset"],
  "A", "The Foundry resource is the administrative, security and monitoring boundary.", source=FRBAC,
  why=["Top-level boundary.", "Agent scope covers invocation only.", "Not a role scope.", "Not a role scope."]),
Q('fdy', 'yn', "For each statement about Foundry access, select Yes if it is true.",
  ["Foundry User includes permission to call agent endpoints.", "Agent-scope role assignments isolate project files between callers.", "Reader on the resource lets a user see it but not change it."],
  "YNY", "Foundry User can call agents; agent scope doesn't isolate files; Reader is read-only.", source=FRBAC,
  why=["Included.", "Use separate projects for that.", "Read only."]),

# ---------------- D3 model deployment (5)
Q('models', 's', "You need reserved throughput and the highest availability of capacity, with no residency rules. Which type fits?",
  ["Global Provisioned", "Regional Provisioned", "Data Zone Provisioned", "Global Standard"],
  "A", "Global Provisioned reserves PTUs and can process in any region.", source=FDTYPES,
  why=["Reserved, any region.", "Geography-bound.", "Zone-bound.", "No reserved throughput."]),
Q('models', 's', "Which commitment terms do Azure reservations for provisioned throughput offer?",
  ["One month or one year", "One day or one week", "Three or five years", "Per request only"],
  "A", "PTU reservations are monthly or yearly.", source=PTU,
  why=["Documented terms.", "Not offered.", "Not offered.", "Not a reservation."]),
Q('models', 's', "Two models meet your quality bar. One is much larger. Which should you usually pick?",
  ["The smaller one", "The larger one", "Both behind one router", "Neither, fine-tune a third"],
  "A", "A smaller model that meets the bar usually costs less and responds faster.", source=FBENCH,
  why=["Cheaper and faster.", "Pays for unneeded capacity.", "Adds complexity.", "Unneeded work."]),
Q('models', 's', "A partner model's next generation has a new model ID. What must you check before switching?",
  ["App config and API version", "The workspace's managed network", "The Responsible AI scorecard", "The datastore credentials"],
  "A", "Partner models can change IDs between generations, and the API version may change too.", source=FVERS,
  why=["Both can change.", "Unrelated.", "Unrelated.", "Unrelated."]),
Q('models', 's', "You must compare candidate models on safety before shortlisting. Which leaderboard data helps?",
  ["HarmBench attack success rate", "Time to first token", "Generated tokens per second", "Cost per benchmark run"],
  "A", "HarmBench attack success rate measures safety; lower is better.", source=FBENCH,
  why=["Safety measure.", "Speed.", "Speed.", "Cost."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "Where should agent instructions live so that a change goes through CI tests?",
  ["In versioned files in the repo", "In the agent's portal settings only", "In each developer's local notes", "In the model deployment's tags"],
  "A", "Instructions kept as files in Git go through pull requests and CI like code.", source=PVER,
  why=["Reviewed and tested.", "No CI or history.", "Not shared.", "Not a prompt store."]),
Q('prompt', 's', "Answers run far too long for the mobile app. What should you add to the prompt?",
  ["A clear length limit", "More few-shot examples", "A higher temperature", "More retrieved chunks"],
  "A", "State output constraints such as length explicitly.", source=PROMPT,
  why=["Sets the limit.", "May lengthen output.", "More randomness.", "More to summarise."]),
Q('prompt', 's', "Which part of the prompt should tell the assistant to refuse questions outside maintenance topics?",
  ["The system message", "The retrieved context", "The user question", "The evaluation dataset"],
  "A", "Scope and refusal rules belong in the system message.", source=PROMPT,
  why=["Sets rules.", "Data, not rules.", "Controlled by users.", "Testing only."]),

# ---------------- D4 evaluation (4)
Q('geval', 's', "Which inputs give the best groundedness results?",
  ["Query, response and context", "Response and ground truth", "Query and ground truth", "Response only"],
  "A", "Groundedness works best with query, response and context together.", source=RAGEVAL,
  why=["Recommended inputs.", "That's completeness.", "No response to judge.", "No context to compare."]),
Q('geval', 's', "How are risk and safety evaluations billed?",
  ["On consumption", "Per project per month", "Free for all workloads", "Per PTU reserved"],
  "A", "Risk and safety evaluations are billed on consumption.", source=OBS,
  why=["Usage-based.", "Not the model.", "Not free.", "Not PTU-based."]),
Q('geval', 's', "You must score answers against a company-specific rule that no built-in evaluator covers. What should you use?",
  ["A custom evaluator", "The fluency evaluator", "The BLEU evaluator", "A model leaderboard"],
  "A", "Custom evaluators hold your own scoring logic.", source=EVALS,
  why=["Your own logic.", "Language only.", "Word overlap only.", "Public benchmarks."]),
Q('geval', 's', "What does Microsoft recommend alongside the AI red teaming agent?",
  ["Human-in-the-loop review", "Turning off content filters", "Skipping safety evaluators", "Only testing in production"],
  "A", "Pair automated red teaming with human review.", source=OBS,
  why=["Recommended pairing.", "Unsafe.", "Removes coverage.", "Too late."]),

# ---------------- D4 observability (2)
Q('obs', 's', "Streaming replies feel slow even though they start quickly. Which metric shows generation speed?",
  ["NormalizedTimeBetweenTokens", "ModelAvailabilityRate", "ModelRequests", "InputTokens"],
  "A", "NormalizedTimeBetweenTokens tracks token generation rate for streaming.", source=FMON,
  why=["Generation speed.", "Error share.", "Call count.", "Prompt size."]),
Q('obs', 's', "Which option can lower cost per request by sending simple prompts to cheaper models?",
  ["Model router", "Diagnostic settings", "Private endpoints", "Trace sampling"],
  "A", "The model router picks a model per request, which can lower cost.", source=COST,
  why=["Routes by request.", "Logging.", "Networking.", "Telemetry volume."]),

# ---------------- D5 RAG (3)
Q('rag', 's', "What must a hybrid query include to use the semantic ranker?",
  ["queryType semantic and a semantic configuration", "A vector weight above 1.0", "exhaustive set to true", "An orderby clause"],
  "A", "Semantic ranking needs queryType and semanticConfiguration.", source=HYBRIDQ,
  why=["Required settings.", "Not required.", "Not required.", "Overrides ranking."]),
Q('rag', 's', "Which content usually benefits from more chunk overlap?",
  ["Narrative text", "Highly structured tables", "Short product codes", "Numeric sensor logs"],
  "A", "Narrative text benefits from more overlap; structured data needs less.", source=CHUNK,
  why=["Ideas span boundaries.", "Needs less overlap.", "Too short to chunk.", "Structured data."]),
Q('rag', 's', "Which tool helps compare embedding models before testing on your own data?",
  ["The embedding model leaderboard", "The Responsible AI dashboard", "The managed network list", "The AutoML job view"],
  "A", "Leaderboards include an embedding quality index for retrieval and clustering tasks.", source=FBENCH,
  why=["Ranks embedding models.", "For tabular ML models.", "Networking.", "Tabular ML."]),

# ---------------- D5 fine-tuning (3)
Q('ft', 's', "You are unsure which epoch count to use for a first fine-tuning run. What should you do?",
  ["Leave n_epochs as auto", "Set n_epochs to 100", "Set n_epochs to 0", "Remove the validation file"],
  "A", "Start with the defaults (auto) and tune from the results.", source=FTHOW,
  why=["Recommended start.", "Overfitting risk.", "No training.", "Loses the main check."]),
Q('ft', 's', "You need a custom loss and your own training loop. Which Foundry option fits?",
  ["Programmed Training", "Managed Training", "A Developer deployment", "Data generation"],
  "A", "Programmed Training (preview) lets you write the training loop.", source=FTC,
  why=["Custom loop.", "Predefined methods only.", "Inference only.", "Creates data only."]),
Q('ft', 's', "Can a LoRA adapter trained on one base model be served on a similarly named base model?",
  ["No, they aren't interchangeable", "Yes, if the names start the same", "Yes, after a format conversion", "Yes, on managed compute only"],
  "A", "Adapters only work with the exact base model they were trained on.", source=FTC,
  why=["Documented caution.", "Names don't matter.", "Not supported.", "Still not compatible."]),
]
