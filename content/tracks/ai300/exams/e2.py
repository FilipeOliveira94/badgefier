from common import Q
from src import *

# Every question cites the public page it was written from, and carries one rationale per option.
VERIFIED = "2026-12"
TITLE = "Practice Exam 2"
CASE_NAME = "Fabrikam Insurance"
CASE = """
**Overview.** Fabrikam Insurance scores insurance claims for fraud and runs a claims assistant agent for its call-centre staff.

**Existing environment.**
- An Azure Machine Learning workspace, mlw-claims, hosts a registered fraud model in MLflow format.
- New claim files land in Blob Storage every evening as CSV files.
- A Foundry project hosts the claims agent, which calls internal APIs as tools and uses a chat model deployment.

**Requirements.**
- Training and scoring compute must not send data to any internet destination that the security team hasn't approved.
- Every evening, all new claim files must be scored; a few unreadable files must not stop the run.
- Regulators must receive a document that shows how the fraud model performs across age groups.
- Engineers must be able to see each tool call the agent makes, with its arguments and timing.
- An alert must fire when more than 2% of the fraud model's input values are null.
- The agent's model version must change only after the team has tested the new version.
"""

QS = [
# ---------------- case study (6)
Q('iac', 's', "Which managed virtual network isolation mode should mlw-claims use?",
  ["Allow only approved outbound", "Allow internet outbound", "Disabled", "Allow internet outbound with FQDN rules"],
  "A", "Approved-outbound mode blocks every destination that isn't explicitly allowed.", case=True, source=MNET,
  why=["Blocks unapproved destinations.", "Internet stays open.", "No managed isolation.", "FQDN rules need approved-outbound mode."]),
Q('deploy', 's', "Which batch deployment setting keeps the evening scoring job running when some files fail?",
  ["error_threshold set to -1", "max_retries set to 0", "mini_batch_size set to 1", "output_action set to summary_only"],
  "A", "error_threshold -1 lets any number of file failures occur without ending the job.", case=True, source=BATCH_YAML,
  why=["Ignores file failures.", "Retries less, fails sooner.", "Changes batch size only.", "Changes output only."]),
Q('reg', 's', "What should Fabrikam give the regulators?",
  ["A Responsible AI scorecard (PDF)", "The MLflow MLmodel file of the fraud model", "The conda environment file used for training", "A screenshot of the endpoint's traffic chart"],
  "A", "The Responsible AI dashboard exports a PDF scorecard, including fairness across groups.", case=True, source=RAI,
  why=["Shareable fairness evidence.", "Packaging metadata, not fairness.", "Package list only.", "Shows traffic, not fairness."]),
Q('obs', 's', "What must be in place for engineers to see the agent's tool calls?",
  ["Application Insights connected to the project", "A diagnostic setting that sends Audit logs to storage", "The Foundry Agent Consumer role for every engineer", "A private endpoint to the Foundry resource"],
  "A", "Foundry tracing stores spans, including execute_tool spans, in the connected Application Insights.", case=True, source=TRACE,
  why=["Where traces are stored.", "Audit logs record config changes.", "Only allows calling agents.", "Network setting, not tracing."]),
Q('mon', 's', "Which monitoring signal meets the null-value requirement?",
  ["Data quality", "Data drift", "Prediction drift", "Feature attribution drift"],
  "A", "Data quality computes the null value rate, data type error rate and out-of-bounds rate.", case=True, source=MON,
  why=["Includes null value rate.", "Compares distributions.", "Compares outputs.", "Compares feature importance."]),
Q('models', 's', "Which version upgrade policy meets the agent's model requirement?",
  ["Opt out of automatic version upgrades", "Upgrade when the current version expires", "Upgrade once a new default is available", "Leave the default policy unchanged"],
  "A", "Opting out pins the version until the team upgrades it after testing.", case=True, source=FVERS,
  why=["Pinned until changed by the team.", "Upgrades automatically at expiry.", "Upgrades automatically.", "Might upgrade automatically."]),

# ---------------- D1 workspace and compute (3)
Q('ws', 's', "A lead must grant other users access to the workspace. Which built-in role allows changing role assignments?",
  ["Owner", "Contributor", "AzureML Data Scientist", "AzureML Compute Operator"],
  "A", "Only Owner (among these) can change role assignments.", source=ROLES,
  why=["Full access including role assignments.", "Can't assign roles.", "Can't assign roles.", "Compute only."]),
Q('ws', 's', "A serverless training job can tolerate interruptions and must cost as little as possible. What should you set?",
  ["queue_settings job_tier to Spot", "resources instance_count to 0", "compute to a compute instance", "identity to UserIdentityConfiguration"],
  "A", "The Spot tier uses low-priority VMs for serverless jobs.", source=SERVERLESS,
  why=["Low-priority, cheaper VMs.", "A job needs at least one node.", "Not serverless; costs remain.", "Identity doesn't affect price."]),
Q('ws', 's', "A datastore must let jobs read Blob Storage without saving an account key or SAS token. Which access type should you use?",
  ["Identity-based access", "Credential-based access", "Anonymous public access", "Shared key access"],
  "A", "Identity-based datastores use Microsoft Entra identities; no secret is stored.", source=DATA,
  why=["No stored secret.", "Stores a key or SAS.", "Exposes data publicly.", "Stores an account key."]),

# ---------------- D1 assets (3)
Q('assets', 's', "A pipeline must always read the same snapshot of a registered dataset called sales. How should it reference the data?",
  ["azureml:sales:4", "azureml:sales@latest", "azureml://datastores/sales", "https://sales.blob.core.windows.net"],
  "A", "Pinning a data asset version makes every run read the same snapshot.", source=DATA_ASSETS,
  why=["A fixed version.", "Moves when a new version is added.", "A datastore, not a data asset.", "Raw storage URL, no version."]),
Q('assets', 's', "A deployment in another workspace must use version 5 of the model churn from the registry contoso-ml. Which reference is correct?",
  ["azureml://registries/contoso-ml/models/churn/versions/5", "azureml:contoso-ml/churn:5", "runs:/contoso-ml/churn/5", "azureml://datastores/contoso-ml/paths/churn/5"],
  "A", "Registry assets use the azureml://registries/... URI format.", source=MODELS,
  why=["Registry asset URI.", "Not a valid registry reference.", "An MLflow run URI.", "A datastore path."]),
Q('assets', 's', "Three teams copy the same data-cleaning script into their pipelines. What should you create so each team reuses one versioned step?",
  ["A component", "A datastore", "A compute instance", "A data asset"],
  "A", "Components are reusable, versioned pipeline steps with typed inputs and outputs.", source=COMPONENT,
  why=["Reusable versioned step.", "A storage connection.", "A dev VM.", "Data, not code."]),

# ---------------- D1 IaC (2)
Q('iac', 's', "A GitHub workflow using azure/login with OIDC fails to get a token. Which setting is missing from the workflow?",
  ["permissions with id-token set to write", "a client-secret input on azure/login", "an AZURE_CREDENTIALS JSON secret", "a self-hosted runner in Azure"],
  "A", "OIDC needs the workflow to request a GitHub ID token with id-token: write.", source=GHA,
  why=["Lets the job request an ID token.", "Not used with OIDC.", "Used by the secret-based method.", "Hosted runners work with OIDC."]),
Q('iac', 's', "You add the first FQDN outbound rule to a workspace's managed network. What extra cost appears?",
  ["An Azure Firewall", "A NAT gateway", "An Azure Bastion host", "A VPN gateway"],
  "A", "FQDN rules are enforced by an Azure Firewall that the service deploys.", source=MNET,
  why=["Deployed for FQDN rules.", "Not deployed for FQDN rules.", "Not part of managed network.", "Not part of managed network."]),

# ---------------- D2 training (5)
Q('train', 's', "An AutoML job classifies rare fraud cases (2% positive). Which primary metric should you choose?",
  ["AUC_weighted", "accuracy", "r2_score", "normalized_mean_absolute_error"],
  "A", "AUC_weighted handles imbalanced data better than accuracy.", source=AUTOML,
  why=["Suited to imbalanced classes.", "Misleading at 98% negatives.", "A regression metric.", "A regression metric."]),
Q('train', 's', "A sweep must cancel the worst 20% of trials at each evaluation interval. Which early termination policy should you use?",
  ["Truncation selection", "Bandit", "Median stopping", "No policy"],
  "A", "Truncation selection cancels a set percentage of the lowest-performing trials.", source=SWEEP,
  why=["Cancels the bottom X percent.", "Uses slack from the best run.", "Uses the median of averages.", "Every trial runs to the end."]),
Q('train', 's', "You need a pandas DataFrame of all runs in an experiment, sorted by validation AUC. What should you call?",
  ["mlflow.search_runs()", "mlflow.log_metric with a step", "az ml job download", "mlflow.autolog with a sort key"],
  "A", "mlflow.search_runs returns a DataFrame and supports order_by.", source=COMPARE,
  why=["Query and sort runs.", "Writes a metric.", "Downloads job outputs.", "Logging, no sort option."]),
Q('train', 's', "A training pipeline must run every night at 02:00 without anyone submitting it. What should you create?",
  ["A schedule with a cron trigger", "A compute cluster with min nodes 1", "A batch endpoint with a default deployment", "An MLflow experiment with autolog"],
  "A", "Job schedules run pipelines on cron or recurrence triggers.", source=SCHED,
  why=["Runs the pipeline on a cron.", "Keeps a node alive; runs nothing.", "Scores data; doesn't train.", "Tracks runs; doesn't start them."]),
Q('train', 'm2', "Which two sampling algorithms in a sweep job can explore a continuous uniform range? Each correct answer is a complete solution.",
  ["Random sampling", "Bayesian sampling", "Grid sampling", "Median stopping", "Bandit"],
  "AB", "Random and Bayesian sampling support continuous distributions; grid needs choice values.", source=SWEEP,
  why=["Discrete and continuous.", "Supports uniform.", "Only choice values.", "A termination policy.", "A termination policy."]),

# ---------------- D2 registration (2)
Q('reg', 's', "A model was saved as a named job output but not logged with MLflow. Which path registers it?",
  ["azureml://jobs/<job>/outputs/artifacts/paths/model/", "runs:/<run-id>/outputs/model", "models:/<model-name>/versions/latest", "azureml://datastores/<job>/outputs/model/"],
  "A", "The azureml://jobs path works for any job output.", source=MODELS,
  why=["Any job output.", "runs: needs an MLflow-logged model.", "Not an Azure Machine Learning path.", "Datastore paths don't take job names."]),
Q('reg', 's', "Where must feature_retrieval_spec.yaml be placed so lineage to the feature sets is tracked?",
  ["In the root folder of the model artifact", "In the scoring script's code folder", "In the feature store's offline store", "In the environment's Docker context"],
  "A", "The spec must sit at the root of the model folder.", source=FRS,
  why=["Required location.", "Not read from there.", "Not packaged with the model.", "Not packaged with the model."]),

# ---------------- D2 deployment (3)
Q('deploy', 's', "Which traffic setting is rejected on an online endpoint with deployments blue and green?",
  ["blue=50 green=30", "blue=100 green=0", "blue=90 green=10", "blue=0 green=100"],
  "A", "Traffic must add up to 100 (or 0 to disable).", source=ROLLOUT,
  why=["Adds up to 80.", "Valid.", "Valid.", "Valid."]),
Q('deploy', 's', "Testers must call the green deployment directly with curl while blue keeps all traffic. What should they add?",
  ["The header azureml-model-deployment: green", "A query string parameter deployment=green", "A separate key for the green deployment", "A mirror-traffic setting of 100"],
  "A", "The azureml-model-deployment header routes a request to one deployment.", source=ROLLOUT,
  why=["Targets one deployment.", "Not supported.", "Keys belong to the endpoint.", "Mirroring is capped at 50%."]),
Q('deploy', 's', "Callers must be authorised with Azure RBAC on a managed online endpoint. Which auth mode should you use?",
  ["aad_token", "key", "aml_token", "anonymous"],
  "A", "aad_token invocation requires the score action through Azure RBAC.", source=AUTH,
  why=["Microsoft Entra with RBAC.", "No role needed to invoke.", "No role needed to invoke.", "Not an auth mode."]),

# ---------------- D2 monitoring (2)
Q('mon', 's', "You want to know whether the distribution of a model's predictions has shifted since validation. Which signal fits?",
  ["Prediction drift", "Data drift", "Data quality", "Model performance"],
  "A", "Prediction drift compares model outputs with validation or recent production data.", source=MON,
  why=["Compares outputs.", "Compares inputs.", "Checks nulls, types, ranges.", "Needs ground truth labels."]),
Q('mon', 's', "A model is hosted on a third-party platform, not in Azure Machine Learning. What must you do before Azure Machine Learning can monitor it?",
  ["Collect production data yourself", "Deploy a data collector to the other platform", "Enable autolog in the scoring code", "Register the platform as a datastore"],
  "A", "For models outside Azure Machine Learning, you collect production data and supply it to the monitor.", source=MON,
  why=["Required for external models.", "The collector is for Azure ML endpoints.", "Training-time logging.", "Datastores point at storage."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "You create a Foundry project with the Azure CLI. Agents in the project can't use the resource's models. What is missing?",
  ["Foundry User for the project identity", "Foundry Owner for every developer", "A private endpoint to the project", "A Cognitive Services Usages Reader assignment"],
  "A", "CLI and SDK deployments don't assign Foundry User to the project identity automatically.", source=FRBAC,
  why=["Portal does this; CLI doesn't.", "Far too broad and unrelated.", "Network isn't the issue.", "Only shows quota."]),
Q('fdy', 's', "An engineer without rights on the Foundry resource creates a private endpoint to it. What state is the connection in?",
  ["Pending", "Approved", "Rejected", "Disconnected"],
  "A", "Without Contributor or Owner rights, the connection waits for the resource owner's approval.", source=FPL,
  why=["Awaits owner approval.", "Needs rights on the resource.", "Only if the owner rejects it.", "Only after removal."]),
Q('fdy', 's', "A FinOps analyst must read Foundry model quota across a subscription. Which role and scope should you assign?",
  ["Cognitive Services Usages Reader at the subscription", "Foundry User at the project", "Reader at the resource group", "Foundry Account Owner at the resource"],
  "A", "Quota reads need Cognitive Services Usages Reader at subscription scope.", source=FRBAC,
  why=["Required role and scope.", "Doesn't grant quota reads.", "Wrong scope for quota.", "Too much access."]),
Q('fdy', 'yn', "For each statement about Foundry networking, select Yes if it is true.",
  ["Deleting all private endpoints makes the resource publicly reachable again.", "Agent network injection uses a delegated subnet in your virtual network.", "Clients use the same hostname inside and outside the virtual network."],
  "NYY", "Public access must be re-enabled explicitly; agents use a delegated subnet; DNS resolves the same name differently.", source=FPL,
  why=["You must change the firewall setting.", "Delegated to Microsoft.App/environments.", "Private DNS maps it to the private IP."]),

# ---------------- D3 model deployment (4)
Q('models', 's', "The leaderboard ranks Model X first on quality. What should you do before choosing it for your app?",
  ["Evaluate it on your own test data", "Deploy it straight to production", "Buy provisioned throughput for it", "Fine-tune it on the benchmark data"],
  "A", "Leaderboards use public datasets; confirm with evaluations on your own data.", source=FBENCH,
  why=["Confirms fit for your workload.", "Skips validation.", "Commits spend before validation.", "Benchmark data isn't your task."]),
Q('models', 's', "You buy an Azure reservation for PTUs, then can't create the deployment because no capacity is left. What should you have done?",
  ["Created the deployment before buying", "Bought a yearly instead of monthly term", "Chosen spillover in the reservation", "Requested a Developer deployment"],
  "A", "Reservations discount billing but don't guarantee capacity; deploy first.", source=PTU,
  why=["Confirms capacity first.", "Term doesn't reserve capacity.", "Spillover is a deployment setting.", "Unrelated to provisioned capacity."]),
Q('models', 's', "How is a model on Foundry managed compute billed?",
  ["Hourly per accelerator", "Per input and output token", "Per PTU through a reservation", "Per agent run"],
  "A", "Managed compute is billed hourly per accelerator SKU.", source=FDEPLOY,
  why=["Hourly per GPU.", "That's serverless API billing.", "That's provisioned billing.", "Not a billing unit."]),
Q('models', 's', "Which metric shows that a provisioned deployment is close to returning 429 errors?",
  ["ProvisionedUtilization", "ModelAvailabilityRate", "InputTokens", "TokensCacheMatchRate"],
  "A", "At 100% ProvisionedUtilization calls are throttled with 429.", source=FMON,
  why=["Percent of PTUs used.", "Shows server errors.", "Token count only.", "Cache hit share."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "The model's answers have the right facts but the wrong tone and layout. What should you add to the prompt?",
  ["Example ideal answers", "More documents from the index", "A higher max_tokens value", "A stop sequence after one line"],
  "A", "Few-shot examples show the model the expected style and structure.", source=PROMPT,
  why=["Demonstrates the target style.", "Adds facts, not style.", "Allows longer output only.", "Cuts the answer short."]),
Q('prompt', 's', "You have three prompt variants. How should you choose between them?",
  ["Score each with the same data and evaluators", "Ask a handful of users which wording they like", "Pick whichever variant has the shortest prompt", "Try each variant once in the playground"],
  "A", "A fair comparison uses the same data and evaluators for every variant.", source=PVER,
  why=["Comparable, repeatable scores.", "Small, subjective sample.", "Length isn't quality.", "One sample proves little."]),
Q('prompt', 's', "Where should the rules for an assistant's role, scope and refusals be written?",
  ["In the system message", "In the user's first message", "In the evaluation dataset", "In the deployment name"],
  "A", "The system message sets the model's role, rules and boundaries.", source=PROMPT,
  why=["Sets behaviour for the chat.", "Users can change or omit it.", "Used for testing, not runtime.", "Just a label."]),

# ---------------- D4 evaluation (4)
Q('geval', 's', "Your dataset has a column named question. A relevance evaluator expects query. How do you connect them?",
  ["Map query to {{item.question}}", "Rename the evaluator to question", "Add a ground_truth column", "Switch to a safety evaluator"],
  "A", "Data mapping binds evaluator inputs to dataset fields.", source=SAFETY,
  why=["Binds the field.", "Evaluator names are fixed.", "Not needed for relevance.", "Different purpose."]),
Q('geval', 's', "Retrieved web pages may contain hidden instructions that hijack the agent. Which evaluator targets this risk?",
  ["Indirect attack", "Groundedness", "Protected material", "Hate and unfairness"],
  "A", "The indirect attack (XPIA) evaluator detects injected instructions in content.", source=SAFETY,
  why=["Detects injected instructions.", "Checks faithfulness to context.", "Detects copyrighted content.", "Detects hateful content."]),
Q('geval', 's', "The ai-agent-evals GitHub Action runs on two agents. What does it report for the second agent?",
  ["Its scores compared with the baseline agent", "Only a pass or fail label for every test row", "A recommendation to fine-tune the second agent", "The token cost of each evaluated conversation"],
  "A", "With several agents, it compares each to the baseline with statistical significance.", source=EVALGHA,
  why=["Comparison against baseline.", "It reports scores, not only labels.", "Not part of the action.", "Not part of the action."]),
Q('geval', 's', "Which evaluator checks that a response includes all key facts from a reference answer?",
  ["Response completeness", "Groundedness", "Fluency", "Retrieval"],
  "A", "Response completeness measures recall against ground truth.", source=RAGEVAL,
  why=["Recall against ground truth.", "Precision against context.", "Language quality.", "Chunk relevance."]),

# ---------------- D4 observability (2)
Q('obs', 's', "Auditors need every inference request and response kept in a Log Analytics workspace. What should you configure on the Foundry resource?",
  ["Diagnostic settings with RequestResponse", "A metric alert on the ModelRequests metric", "An Application Insights availability test", "A monthly budget in Cost Management"],
  "A", "Diagnostic settings route resource logs such as RequestResponse to Log Analytics.", source=FMON,
  why=["Stores request logs.", "Alerts, doesn't store logs.", "Pings endpoints only.", "Tracks spend."]),
Q('obs', 'm2', "Which two options can stop a project from using more tokens or spend than allowed? Each correct answer is a complete solution.",
  ["AI gateway token limits", "Foundry cost controls set to block", "Azure Cost Management budgets", "Cost analysis views", "Application Insights alerts"],
  "AB", "Gateway token limits cap tokens; cost controls can block requests. Budgets only alert.", source=COST,
  why=["Caps tokens per project.", "Can block requests (preview).", "Alerts only.", "Read-only reporting.", "Alerts only."]),

# ---------------- D5 RAG (4)
Q('rag', 's', "You set maximumPageLength to 2000 on the Text Split skill. Which pageOverlapLength is allowed?",
  ["500", "1000", "1500", "2000"],
  "A", "Overlap must be less than half of maximumPageLength.", source=CHUNK,
  why=["Less than half.", "Equal to half; not allowed.", "More than half.", "Equal to the page length."]),
Q('rag', 's', "How does Azure AI Search merge keyword and vector results in a hybrid query?",
  ["Reciprocal Rank Fusion", "Highest raw score wins", "Vector results replace keywords", "Results alternate one by one"],
  "A", "Hybrid queries merge the result lists with RRF.", source=HYBRID,
  why=["RRF merges both lists.", "Scores aren't comparable.", "Both are kept.", "Not how ranking works."]),
Q('rag', 's', "A vector index built on text-embedding-3-large is too expensive to store. What reduces size with the least change?",
  ["MRL truncation with quantization", "Switch every query to keyword search", "Store each chunk twice in the index", "Lower the chunk overlap to zero"],
  "A", "text-embedding-3 models support MRL truncation combined with quantization.", source=MRL,
  why=["Shorter vectors, less storage.", "Drops semantic search.", "Increases size.", "Small effect; changes retrieval."]),
Q('rag', 's', "You test chunk sizes 256, 512 and 1024 against labelled relevance data. Which evaluator gives NDCG for each setting?",
  ["Document retrieval", "Groundedness", "Relevance", "Coherence"],
  "A", "Document retrieval returns NDCG, XDCG and fidelity, suited to parameter sweeps.", source=RAGEVAL,
  why=["Returns ranking metrics.", "Scores the response.", "Scores the response.", "Scores the response."]),

# ---------------- D5 fine-tuning (3)
Q('ft', 's', "Many answers to your task are valid, and a script can score answer quality. Which method fits?",
  ["Reinforcement fine-tuning", "Supervised fine-tuning", "Direct preference optimization", "Prompt caching"],
  "A", "RFT trains with prompts and a grader that scores responses.", source=FTC,
  why=["Uses a grader.", "Needs one target answer.", "Needs preferred/rejected pairs.", "Not training."]),
Q('ft', 's', "You want synthetic training data for an agent that calls your booking API. What reference file should you upload?",
  ["An OpenAPI spec of the API", "A PDF copy of the user manual", "A CSV export of past bookings", "The system message of the agent"],
  "A", "The tool-use generator takes an OpenAPI 3.0 or 3.1 JSON spec.", source=SYNTH,
  why=["Input for tool-use data.", "Input for simple Q&A.", "Not an accepted input.", "Not an accepted input."]),
Q('ft', 's', "Fine-tuning must be cheap, and data residency doesn't matter. Which training type should you pick for a production run?",
  ["Global", "Standard", "Data zone", "Developer"],
  "A", "Global training is cheaper than Standard and has no data-residency guarantee.", source=FTC,
  why=["Cheaper, no residency.", "In-region, costs more.", "Residency within a zone.", "Preemptible; for experiments."]),
]
