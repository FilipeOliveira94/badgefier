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
  ["An early termination policy", "A trial_timeout for each trial", "A lower max_concurrent_trials", "Bayesian sampling of the values"],
  "A", "An early termination policy compares running trials and stops the poor ones. A timeout looks only at the time, not at the result.", case=True, source=SWEEP,
  why=["Stops weak trials.", "Cuts long trials, whether they are good or poor.", "Fewer at a time, but as many in total.", "Picks values from past results; each trial still runs to its end."]),
Q('train', 's', "How should the pipeline meet the compute requirement for its two steps?",
  ["Set compute on each step", "Set one cluster as default_compute", "Use a cluster with CPU and GPU nodes", "List both clusters in default_compute"],
  "A", "Each step can name its own compute, which overrides the pipeline's default. The default alone can't tell the two steps apart.", case=True, source=PIPE,
  why=["Per-step compute.", "Both steps would run on the same cluster.", "All nodes of a cluster have the same VM size.", "It takes a single compute target."]),
Q('iac', 's', "What should you add to the managed network so jobs can reach pypi.org?",
  ["An FQDN outbound rule", "A service tag rule for Storage", "A private endpoint to pypi.org", "A network security group rule"],
  "A", "FQDN rules allow named destinations in approved-outbound mode.", case=True, source=MNET,
  why=["Allows pypi.org.", "Doesn't cover pypi.org.", "Not possible for public sites.", "Not a managed rule."]),
Q('rag', 's', "Which evaluator uses the manual sections that Northwind has for its 400 questions to compare chunk sizes and top_k values?",
  ["Document retrieval", "Retrieval", "Response completeness", "Groundedness"],
  "A", "Document retrieval compares the documents found with labelled ones, for example with NDCG. The retrieval evaluator helps when there are no labels.", case=True, source=RAGEVAL,
  why=["Uses the labelled sections.", "A judge model rates the passages; it uses no labels.", "Compares the answer with an expected answer.", "Checks the answer against the passages found."]),
Q('obs', 's', "What meets the hourly scoring requirement for real conversations?",
  ["Continuous evaluation, sampled", "A scheduled red teaming scan", "An alert on the assistant's traces", "A scheduled evaluation of the 400 questions"],
  "A", "Continuous evaluation takes a sample of real conversations and scores them. Scheduled evaluations also run regularly, but on a test dataset.", case=True, source=CONTEVAL,
  why=["Scores sampled live traffic.", "Uses simulated attacks, not real conversations.", "Reports errors or delays, but scores no answers.", "Uses a fixed test dataset, not real conversations."]),
Q('deploy', 's', "Which endpoint type fits the nightly turbine scoring?",
  ["Batch endpoint", "Managed online endpoint", "Kubernetes online endpoint", "Serverless API endpoint"],
  "A", "A batch endpoint starts a job that reads the files and writes the results. Online endpoints answer single requests and keep their VMs running all day.", case=True, source=BATCH,
  why=["Async file scoring.", "Real-time and always on.", "Real-time and always on.", "Serves models from the catalog, not Northwind's model."]),

# ---------------- D1 workspace and compute (3)
Q('ws', 's', "A user with AzureML Data Scientist must change the workspace's settings. Which role should be added?",
  ["Contributor", "Azure AI Developer", "AzureML Compute Operator", "User Access Administrator"],
  "A", "AzureML Data Scientist covers the work in a workspace, but not changes to the workspace itself. Contributor adds that.", source=ROLES,
  why=["Can modify the workspace.", "Works inside the workspace, but can't manage it either.", "Compute only.", "Can assign roles, but not change the settings."]),
Q('ws', 's', "A serverless job sets no resources. Which VM does it get?",
  ["A CPU VM picked from your quota", "The largest GPU VM in the region", "The same VM as your compute instance", "None; the job fails without resources"],
  "A", "Serverless picks a default CPU VM based on quota, performance, cost and disk.", source=SERVERLESS,
  why=["Default behaviour.", "Not the default.", "Unrelated.", "It runs with defaults."]),
Q('ws', 's', "A serverless job uses credential passthrough. Which identity appears in the storage log when the job reads its data?",
  ["The user who submitted the job", "The workspace's system identity", "The storage account's shared key", "The workspace's user-assigned identity"],
  "A", "With passthrough, the job reads storage with the Microsoft Entra token of the person who submitted it. So that person needs access to the data.", source=SERVERLESS,
  why=["Credential passthrough.", "Not supported for serverless.", "A key isn't an identity, and passthrough doesn't use it.", "The other option for serverless jobs, meant for production."]),

# ---------------- D1 assets (3)
Q('assets', 's', "A job uses environment azureml:train-env@latest. A colleague registers version 8 with a breaking change. What happens next run?",
  ["The job picks up version 8", "The job keeps the version of its last run", "The job fails until the label is moved", "The job waits until version 8 is approved"],
  "A", "@latest always points to the newest version. Write a version number instead when a job must not change by surprise.", source=ENVS_HOW,
  why=["latest moves forward.", "Only a fixed version number does that.", "The label moves by itself.", "Environments have no approval step."]),
Q('assets', 's', "You want to publish a reference dataset once, so that three workspaces use the same version of it. What should you use?",
  ["A data asset in a registry", "A data asset in one of the three workspaces", "A compute instance share", "A pipeline output"],
  "A", "A data asset in a registry is versioned once and every workspace can use that version. Creating it copies the data into registry storage.", source=MLB + "how-to-share-data-across-workspaces-with-registries",
  why=["One version, shared across workspaces.", "Registered in one workspace, it isn't shared with the others.", "Personal storage.", "Tied to one job."], rev=2),
Q('assets', 's', "In a pipeline, a train component needs the cleaned data that a prep component writes. How should you pass it on?",
  ["Wire prep's output to train's input", "Write to a fixed path both read", "Run both steps on the same cluster", "Give both the same default datastore"],
  "A", "Binding an output to an input passes the data and also tells the pipeline to run prep first. A fixed path does neither reliably.", source=PIPE,
  why=["Declares the dependency.", "Hidden coupling, no order.", "The steps can still land on different nodes.", "Sets where outputs go, but passes nothing on."]),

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
Q('train', 's', "A training script saves its confusion matrix as cm.png. Which call stores this file with the run?",
  ["mlflow.log_artifact", "mlflow.log_table", "mlflow.log_text", "mlflow.log_dict"],
  "A", "log_artifact uploads a file that already exists. For a figure still in memory you could use log_figure.", source=LOGM,
  why=["Stores files.", "Stores rows and columns as a table.", "Stores a string as a text file.", "Stores a dictionary as JSON or YAML."]),
Q('train', 's', "An AutoML job should stop when its score stops improving. Which setting does this?",
  ["enable_early_termination", "timeout_minutes", "max_trials", "trial_timeout_minutes"],
  "A", "enable_early_termination ends the job when the score doesn't improve in the short term. The other limits ignore the score.", source=AUTOML,
  why=["Stops a stalled search.", "Stops after a fixed time, whatever the score.", "Stops after a number of trials, whatever the score.", "Ends one trial, not the job."]),
Q('train', 'm2', "You want to know which of five finished jobs had the best AUC. Which two show the values of all five together? Each correct answer is a complete solution.",
  ["The Compare view in studio", "mlflow.search_runs in Python", "mlflow.log_metrics in Python", "The Responsible AI dashboard", "The Metrics tab of a job"],
  "AB", "search_runs returns the runs with their metrics as a table, and the studio view shows selected jobs next to each other.", source=COMPARE,
  why=["Side-by-side view.", "Returns a DataFrame of runs.", "Writes metrics; it doesn't read them.", "Examines one model, not several jobs.", "Shows the metrics of that job only."]),

# ---------------- D2 registration and RAI (3)
Q('reg', 's', "The Responsible AI dashboard shows only part of a 50,000-row test set. What should you do?",
  ["Downsample to 5,000 rows", "Split the data by column", "Use NumPy instead of pandas", "Increase the cluster size"],
  "A", "The dashboard visualises up to 5,000 data points, so downsample first.", source=RAI,
  why=["Fits the display limit.", "Columns aren't the issue.", "NumPy isn't supported.", "Doesn't change the limit."]),
Q('reg', 's', "Model files sit in a blob container registered as datastore mlstore. Which path registers them?",
  ["azureml://datastores/mlstore/paths/models/v1", "runs:/mlstore/models/v1", "azureml:mlstore:models/v1", "https://mlstore/paths/models/v1"],
  "A", "Datastore paths use azureml://datastores/<name>/paths/<path>.", source=MODELS,
  why=["Datastore URI.", "MLflow run URI.", "Not valid.", "Not valid."]),
Q('reg', 's', "Several workspaces share a model, and a newer one arrives every week. How should the prod deployment refer to the one that QA approved?",
  ["Its registry URI and version", "By a copy uploaded to prod", "By its name in the dev workspace", "By the label latest"],
  "A", "The registry URI with a version number always means the same model, in every workspace. The latest label moves on with the next upload.", source=REG_SHARE,
  why=["Exact approved version.", "A separate copy, without a link to the approved one.", "Prod can't use assets of another workspace.", "May move to a newer one."]),

# ---------------- D2 deployment (3)
Q('deploy', 's', "Testers call green with the azureml-model-deployment header while 10% of traffic is mirrored to green. Are their calls also mirrored?",
  ["No, named calls aren't mirrored", "Yes, all calls are mirrored", "Yes, but only in studio", "No, mirroring stops entirely"],
  "A", "Requests that specify a deployment aren't mirrored.", source=ROLLOUT,
  why=["Documented behaviour.", "Not for named calls.", "Not a rule.", "Mirroring continues."]),
Q('deploy', 's', "A scoring call returns HTTP 424. Where should you look for the reason?",
  ["The model error headers", "The Azure activity log", "The environment build log", "The autoscale history"],
  "A", "With 424, the call reached the model container, but the container didn't return 200. The response headers carry the model's own status and reason.", source=TROUBLE,
  why=["Holds model error details.", "Records changes to resources, not scoring calls.", "Build succeeded.", "Shows changes in capacity, not errors of the model."]),
Q('deploy', 's', "After moving all traffic to green and verifying it, what is the last rollout step?",
  ["Delete the blue deployment", "Delete the endpoint and create it again", "Mirror traffic back to blue", "Rename the green deployment to blue"],
  "A", "Without traffic, blue still runs on its VMs and costs money. Delete it once you no longer need it for a rollback.", source=ROLLOUT,
  why=["Frees the old capacity.", "It would interrupt every client.", "Not needed.", "Clients call the endpoint, so the name doesn't matter."]),

# ---------------- D2 monitoring (3)
Q('mon', 's', "A monitor runs daily and you don't set a production window. Which window does it use?",
  ["One day, the monitoring frequency", "The full production history", "Seven days", "Twice the frequency"],
  "A", "The production lookback window defaults to the monitoring frequency.", source=MON,
  why=["Default window.", "Not the default.", "Not the default.", "That's the reference offset."]),
Q('mon', 's', "Which monitoring signal applies to a question-answering generative AI app?",
  ["Generation safety and quality", "Feature attribution drift", "Data quality on tabular inputs", "Regression model performance"],
  "A", "The generative AI signal scores groundedness, relevance and other quality measures.", source=MON,
  why=["For Q&A apps.", "Tabular models.", "Tabular models.", "Tabular models."]),
Q('mon', 's', "The feature wind_speed holds values such as 7.3 and 12.8. Which data drift metric fits it?",
  ["Normalized Wasserstein distance", "Pearson's chi-squared test", "Mean absolute error", "Out-of-bounds rate"],
  "A", "The Wasserstein distance compares two distributions of numbers. The chi-squared test compares how often categories occur.", source=MON,
  why=["Numeric distributions.", "Categorical.", "Compares predictions with actual values.", "Data quality."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "Agent tools fail with 'name or host unknown' when calling private APIs through the virtual network. What is missing?",
  ["A project-level capability host", "A capability host on the account only", "A connection to the API in the project", "A larger delegated subnet"],
  "A", "Tools reach endpoints in your network only when the project has a capability host. One at the account level isn't enough.", source=FPL,
  why=["Required for VNet tool calls.", "Without one for the project, the calls still fail.", "It holds the address and credentials, not the network path.", "Size isn't the issue."]),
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
  ["The smaller one", "The larger one", "The one released last", "The one ranked higher"],
  "A", "When both are good enough, the smaller model usually costs less and answers faster. A public index matters less than your own quality bar.", source=FBENCH,
  why=["Cheaper and faster.", "Pays for unneeded capacity.", "A newer model isn't cheaper or faster by itself.", "Your bar is met; more quality only costs more."]),
Q('models', 's', "A partner model's next generation has a new model ID. What must you check before switching?",
  ["App config and API version", "The app's role on the resource", "The version upgrade policy", "The index's vector dimensions"],
  "A", "Your app names the model it calls, so its settings must change, and sometimes the API version too.", source=FVERS,
  why=["Both can change.", "It covers the new deployment as well.", "A new model ID is a new deployment, not an upgrade.", "They depend on the embedding model."]),
Q('models', 's', "Users of a public chatbot sometimes ask for dangerous instructions. You want to shortlist models that refuse them. Which leaderboard value helps?",
  ["HarmBench attack success rate", "TruthfulQA groundedness", "Toxigen F1 score", "WMDP accuracy"],
  "A", "HarmBench sends harmful requests and counts how often the model complies; lower is better. Toxigen and WMDP are about safety too, but measure other things.", source=FBENCH,
  why=["Safety measure.", "Shows how truthful answers are, not how safe.", "Shows how well a model recognizes toxic text.", "Shows how much a model knows about dangerous fields."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "Someone changed an agent's instructions on Friday, and nobody had tested the new text. Where should the instructions live to prevent this?",
  ["In versioned files in the repo", "In an app setting of the web app", "In a table that the app reads", "In agent versions in the portal"],
  "A", "Instructions in files go through pull requests and CI like code. Agent versions in the portal keep a history, but nothing runs tests on them.", source=PVER,
  why=["Reviewed and tested.", "A change there skips the pipeline.", "A change there skips the pipeline.", "They keep a history, but trigger no CI tests."]),
Q('prompt', 's', "Answers run far too long for the mobile app. What should you add?",
  ["A clear length limit", "A request for bullet points", "A rule to use only the sources", "A lower max_completion_tokens"],
  "A", "Say in the prompt how long an answer may be, for example three sentences. A token limit is a safety net: it can stop the text in mid-sentence.", source=PROMPT,
  why=["Sets the limit.", "Changes the layout; lists can be just as long.", "Limits the facts, not the length.", "Cuts the text off; the model doesn't write shorter."]),
Q('prompt', 's', "Which part of the prompt should tell the assistant to refuse questions outside maintenance topics?",
  ["The system message", "The retrieved context", "The first user message", "The few-shot examples"],
  "A", "The system message sets the role and the limits for the whole conversation. Examples can support a rule, but don't replace it.", source=PROMPT,
  why=["Sets rules.", "Data, not rules.", "It isn't meant for rules, and later messages can push it aside.", "They show some refusals, but state no rule."]),

# ---------------- D4 evaluation (4)
Q('geval', 's', "Which inputs give the best groundedness results?",
  ["Query, response and context", "Response and ground truth", "Query and response", "Response and context"],
  "A", "Groundedness compares the response with the context, and the query improves the scoring. An expected answer belongs to response completeness.", source=RAGEVAL,
  why=["Recommended inputs.", "That's completeness.", "Nothing to compare the response with.", "Accepted, but scoring is better with the query."]),
Q('geval', 's', "How are risk and safety evaluations billed?",
  ["On consumption", "Per project per month", "Free for all workloads", "Per PTU reserved"],
  "A", "Risk and safety evaluations are billed on consumption.", source=OBS,
  why=["Usage-based.", "Not the model.", "Not free.", "Not PTU-based."]),
Q('geval', 's', "Every refund answer must name the ticket number and the correct deadline. How do you score 1,000 answers for this?",
  ["A custom evaluator", "With the relevance evaluator", "With the fluency evaluator", "With a blocklist in the guardrail"],
  "A", "Built-in evaluators don't know your company's rules. In a custom evaluator you check them with code or with a judge prompt.", source=EVALS,
  why=["Your own logic.", "Checks whether an answer fits the question.", "Checks the language, not the content.", "Blocks certain words, but gives no score."]),
Q('geval', 's', "What does Microsoft recommend alongside the AI red teaming agent?",
  ["Human-in-the-loop review", "Benchmark scores from the leaderboard", "A scan of the production agent", "Continuous evaluation of its attacks"],
  "A", "The agent finds many problems automatically, but Microsoft advises that people check its results and look for more.", source=OBS,
  why=["Recommended pairing.", "They compare models, not your application.", "Run it in an environment like production instead.", "That scores real conversations after the launch."]),

# ---------------- D4 observability (2)
Q('obs', 's', "Streaming replies feel slow even though they start quickly. Which metric shows generation speed?",
  ["NormalizedTimeBetweenTokens", "TimeToResponse", "ProvisionedUtilization", "OutputTokens"],
  "A", "NormalizedTimeBetweenTokens shows how fast the text flows after the first token. TimeToResponse covers the time before it.", source=FMON,
  why=["Generation speed.", "Shows the wait for the start, which is short here.", "Shows how full the deployment is.", "Counts tokens, but not how fast they come."]),
Q('obs', 's', "Most questions to a live assistant are simple, a few are hard. One large model answers them all. What lowers the cost without hurting the hard ones?",
  ["Model router", "Global Batch", "Spillover", "Provisioned throughput"],
  "A", "The model router judges each prompt and sends simple ones to smaller, cheaper models.", source=COST,
  why=["Routes by request.", "Cheaper, but answers can take up to 24 hours.", "Moves overflow to a standard deployment of the model.", "Reserves capacity for the same large model."]),

# ---------------- D5 RAG (3)
Q('rag', 's', "What must a hybrid query include to use the semantic ranker?",
  ["queryType semantic and a semantic configuration", "A vector weight above 1.0", "exhaustive set to true", "An orderby clause"],
  "A", "Semantic ranking needs queryType and semanticConfiguration.", source=HYBRIDQ,
  why=["Required settings.", "Not required.", "Not required.", "Overrides ranking."]),
Q('rag', 's', "Which content usually benefits from more chunk overlap?",
  ["Narrative text", "Highly structured tables", "Separate FAQ entries", "Numeric sensor logs"],
  "A", "In a story or a conversation, one idea often runs across the end of a chunk. Highly structured data may need less overlap.", source=CHUNK,
  why=["Ideas span boundaries.", "Needs less overlap.", "Each entry is complete, so nothing spans two chunks.", "Structured data."]),
Q('rag', 's', "A new search needs a model that turns text into vectors. Which tool helps you compare the candidates before you test them on your own data?",
  ["The embedding model leaderboard", "The quality index of language models", "The semantic ranker in the search index", "The document retrieval evaluator"],
  "A", "Embedding models have a quality index of their own, based on tasks such as retrieval and clustering. Then test the best ones on your data.", source=FBENCH,
  why=["Ranks embedding models.", "It ranks models that write text, not embeddings.", "It reorders results; it compares no models.", "It needs your own labelled data."]),

# ---------------- D5 fine-tuning (3)
Q('ft', 's', "You are unsure which epoch count to use for a first fine-tuning run. What should you do?",
  ["Leave n_epochs as auto", "Set n_epochs to 20 to be safe", "Set n_epochs to 1 to save cost", "Copy n_epochs from another project"],
  "A", "With auto, the service picks a value for your data. Look at the results first, then change it if needed.", source=FTHOW,
  why=["Recommended start.", "More passes increase the risk of overfitting.", "One pass is often too little to learn the task.", "The right number depends on the training data."]),
Q('ft', 's', "You need a custom loss and your own training loop. Which Foundry option fits?",
  ["Programmed Training", "Managed Training", "A Developer deployment", "Data generation"],
  "A", "Programmed Training (preview) lets you write the training loop.", source=FTC,
  why=["Custom loop.", "Predefined methods only.", "Inference only.", "Creates data only."]),
Q('ft', 's', "Can a LoRA adapter trained on one base model be served on a similarly named base model?",
  ["No, they aren't interchangeable", "Yes, if the names start the same", "Yes, after a format conversion", "Yes, on managed compute only"],
  "A", "Adapters only work with the exact base model they were trained on.", source=FTC,
  why=["Documented caution.", "Names don't matter.", "Not supported.", "Still not compatible."]),
]
