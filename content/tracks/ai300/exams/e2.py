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
Q('iac', 's', "What should you configure on mlw-claims to meet the security team's requirement?",
  ["Allow only approved outbound", "Set public network access to disabled", "Add a private endpoint for the workspace", "Allow internet outbound with private endpoints"],
  "A", "In this managed network mode, every destination that has no approved rule is blocked. Private endpoints and public access settings of the workspace control who can reach it, not where its compute can send data.", case=True, source=MNET,
  why=["Blocks unapproved destinations.", "It closes the way into the workspace, not the way out.", "It handles traffic to the workspace, not from its compute.", "The endpoints are added; the rest of the internet stays open."]),
Q('deploy', 's', "Which batch deployment setting keeps the evening scoring job running when some files fail?",
  ["error_threshold set to -1", "max_retries set to 0", "mini_batch_size set to 1", "output_action set to summary_only"],
  "A", "error_threshold -1 lets any number of file failures occur without ending the job.", case=True, source=BATCH_YAML,
  why=["Ignores file failures.", "Retries less, fails sooner.", "Changes batch size only.", "Changes output only."]),
Q('reg', 's', "What should Fabrikam give the regulators?",
  ["A Responsible AI scorecard (PDF)", "The MLflow metrics that the training job logged", "A data drift report of the fraud model's monitor", "The fairness view of the dashboard in the studio"],
  "A", "The scorecard is a PDF made from the Responsible AI dashboard, and it can include fairness across groups. The dashboard itself shows the same insights, but only to people who can open it in the studio.", case=True, source=RAI,
  why=["Shareable fairness evidence.", "Overall figures, not split by age group.", "Compares input data over time, not results per age group.", "An interactive page inside the workspace, not a document."]),
Q('obs', 's', "What must be in place for engineers to see the agent's tool calls?",
  ["Application Insights connected to the project", "A diagnostic setting that sends Audit logs to storage", "The Foundry Agent Consumer role for every engineer", "A private endpoint to the Foundry resource"],
  "A", "Foundry tracing stores spans, including execute_tool spans, in the connected Application Insights.", case=True, source=TRACE,
  why=["Where traces are stored.", "Audit logs record config changes.", "Only allows calling agents.", "Network setting, not tracing."]),
Q('mon', 's', "Which monitoring signal meets the null-value requirement?",
  ["Data quality", "Data drift with a 0.02 threshold", "Model performance", "Feature attribution drift"],
  "A", "Data quality computes the null value rate, data type error rate and out-of-bounds rate.", case=True, source=MON,
  why=["Includes null value rate.", "Compares distributions; it reports no null value rate.", "Compares predictions with actual outcomes.", "Compares feature importance."]),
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
  ["queue_settings job_tier to Spot", "queue_settings priority to low", "compute to a low_priority cluster", "limits timeout to a short value"],
  "A", "The Spot tier uses low-priority VMs for serverless jobs. A low-priority cluster has similar prices, but you have to create and manage it.", source=SERVERLESS,
  why=["Low-priority, cheaper VMs.", "It orders jobs in the queue; the VM price stays.", "Cheaper too, but then the job isn't serverless.", "It cancels a long job; the VM price stays."]),
Q('ws', 's', "Security finds storage secrets in the key vault of your workspace and wants them gone. Jobs must still read from the same Blob container. How should its datastore connect?",
  ["Identity-based access", "A customer-managed key", "A private endpoint", "Service principal access"],
  "A", "Identity-based datastores use the Microsoft Entra identity of the user or the compute, so no secret is stored. A service principal is an Entra identity too, but the datastore keeps its client secret.", source=DATA,
  why=["No stored secret.", "Encrypts the data; it gives no access to it.", "Gives a private network path; it doesn't sign anyone in.", "Its client secret is saved with the datastore."]),

# ---------------- D1 assets (3)
Q('assets', 's', "A pipeline must always read the same snapshot of a registered dataset called sales. How should it reference the data?",
  ["azureml:sales:4", "azureml:sales@latest", "azureml://datastores/sales/paths/v4/", "azureml:sales@4"],
  "A", "azureml:<name>:<version> pins one version of a data asset, so every run reads the same snapshot. @latest moves when somebody registers a new version.", source=DATA_ASSETS,
  why=["A fixed version.", "Moves when a new version is added.", "A folder; its files can change at any time.", "The @ form is for the latest version only."]),
Q('assets', 's', "A deployment in another workspace must use version 5 of the model churn from the registry contoso-ml. Which reference is correct?",
  ["azureml://registries/contoso-ml/models/churn/versions/5", "azureml:contoso-ml/churn:5", "runs:/contoso-ml/churn/5", "azureml://datastores/contoso-ml/paths/churn/5"],
  "A", "Registry assets use the azureml://registries/... URI format.", source=MODELS,
  why=["Registry asset URI.", "Not a valid registry reference.", "An MLflow run URI.", "A datastore path."]),
Q('assets', 's', "Three teams copy the same data-cleaning script into their pipelines. By now each copy takes other inputs and uses other package versions. What should you create in the workspace?",
  ["A component", "A custom environment", "A batch endpoint", "A data asset"],
  "A", "A component is a versioned pipeline step: it bundles the code, the command, the environment and the inputs and outputs.", source=COMPONENT,
  why=["Reusable versioned step.", "Fixes the packages, but not the script and its inputs.", "Scores data on request; it isn't a pipeline step.", "Can version the script file, but not its inputs and packages."]),

# ---------------- D1 IaC (2)
Q('iac', 's', "A GitHub workflow signs in with azure/login and OIDC. The federated credential in Azure is right, but the login step fails before it contacts Azure. Which setting is missing from the workflow?",
  ["permissions with id-token set to write", "an audience input on azure/login", "a client-secret input on azure/login", "permissions with contents set to write"],
  "A", "OIDC needs the workflow to request a GitHub ID token with id-token: write.", source=GHA,
  why=["Lets the job request an ID token.", "Optional; the default fits the public Azure cloud.", "Belongs to sign-in with a secret; OIDC has none.", "Gives access to repository files, not to ID tokens."]),
Q('iac', 's', "You add the first FQDN outbound rule to a workspace's managed network. What extra cost appears?",
  ["An Azure Firewall", "A NAT gateway", "An Azure Private Link endpoint", "An Azure Application Gateway"],
  "A", "FQDN rules are enforced by an Azure Firewall that the service deploys and that you pay for. Private endpoint and service tag rules don't need it.", source=MNET,
  why=["Deployed for FQDN rules.", "Not deployed for FQDN rules.", "Comes with private endpoint rules, not with FQDN rules.", "Balances incoming web traffic; no outbound rule deploys it."]),

# ---------------- D2 training (5)
Q('train', 's', "An AutoML job classifies rare fraud cases (2% positive). Which primary metric should you choose?",
  ["AUC_weighted", "accuracy", "recall_score_weighted", "precision_score_weighted"],
  "A", "Accuracy, weighted recall and weighted precision depend on a threshold, so they may not optimize well when one class is rare. AUC_weighted doesn't, and Microsoft suggests it for fraud detection.", source=AUTOML,
  why=["Suited to imbalanced classes.", "Misleading at 98% negatives.", "Depends on a threshold; weak with class imbalance.", "Depends on a threshold; weak with class imbalance."]),
Q('train', 's', "A sweep must cancel the worst 20% of trials at each evaluation interval. Which early termination policy should you use?",
  ["Truncation selection", "Bandit", "Median stopping", "No policy"],
  "A", "Truncation selection cancels a set percentage of the lowest-performing trials.", source=SWEEP,
  why=["Cancels the bottom X percent.", "Uses slack from the best run.", "Uses the median of averages.", "Every trial runs to the end."]),
Q('train', 's', "You need a pandas DataFrame of all runs in an experiment, sorted by validation AUC. What should you call?",
  ["mlflow.search_runs()", "mlflow.search_experiments()", "mlflow.get_run()", "mlflow.get_metric_history()"],
  "A", "mlflow.search_runs returns a DataFrame with one row per run and supports order_by.", source=COMPARE,
  why=["Query and sort runs.", "Lists experiments, not the runs in one.", "Returns one run by its ID.", "Returns every value of one metric of one run."]),
Q('train', 's', "A training pipeline must run every night at 02:00 without anyone submitting it. What should you create?",
  ["A schedule with a cron trigger", "An Event Grid subscription for run events", "A batch endpoint that hosts the pipeline", "A start schedule on a compute instance"],
  "A", "Job schedules submit pipelines on a cron or recurrence trigger. A batch endpoint can host a pipeline too, but it runs only when it is invoked.", source=SCHED,
  why=["Runs the pipeline on a cron.", "Reacts to events; it can't fire at a set time.", "Something still has to invoke it every night.", "It starts the VM; no pipeline is submitted."]),
Q('train', 'm2', "Which two sampling algorithms in a sweep job can explore a continuous uniform range? Each correct answer is a complete solution.",
  ["Random sampling", "Bayesian sampling", "Grid sampling", "Median stopping", "Bandit"],
  "AB", "Random and Bayesian sampling support continuous distributions; grid needs choice values.", source=SWEEP,
  why=["Discrete and continuous.", "Supports uniform.", "Only choice values.", "A termination policy.", "A termination policy."]),

# ---------------- D2 registration (2)
Q('reg', 's', "A training job saved a folder `model` in its named output `trained`, without logging it with MLflow. Which path registers it?",
  ["azureml://jobs/<job>/outputs/trained/paths/model/", "azureml://jobs/<job>/outputs/artifacts/paths/trained/model/", "runs:/<run-id>/trained/model", "azureml://datastores/<job>/paths/trained/model/"],
  "A", "A named output is addressed by its name: outputs/<output-name>/paths/<path>. outputs/artifacts and runs:/ reach only the default artifact location.", source=MODELS,
  why=["Points into the named output.", "artifacts is the default location, not the named output.", "runs: reaches only the default artifact location.", "A datastore URI takes a datastore name, not a job name."], rev=2),
Q('reg', 's', "Where must feature_retrieval_spec.yaml be placed so lineage to the feature sets is tracked?",
  ["In the root folder of the model artifact", "In the scoring script's code folder", "In the feature store's offline store", "In the environment's Docker context"],
  "A", "The spec must sit at the root of the model folder.", source=FRS,
  why=["Required location.", "Not read from there.", "Not packaged with the model.", "Not packaged with the model."]),

# ---------------- D2 deployment (3)
Q('deploy', 's', "Which traffic setting is rejected on an online endpoint with deployments blue and green?",
  ["blue=50 green=30", "blue=100 green=0", "blue=0 green=0", "blue=0 green=100"],
  "A", "Traffic must add up to 100, or to 0 to disable it.", source=ROLLOUT,
  why=["Adds up to 80.", "Valid.", "Valid: it turns off traffic to both.", "Valid."]),
Q('deploy', 's', "Testers must call the green deployment directly with curl while blue keeps all traffic. What should they add?",
  ["The header azureml-model-deployment: green", "A query string parameter deployment=green", "A separate key for the green deployment", "A mirror-traffic setting of 100"],
  "A", "The azureml-model-deployment header routes a request to one deployment.", source=ROLLOUT,
  why=["Targets one deployment.", "Not supported.", "Keys belong to the endpoint.", "Mirroring is capped at 50%."]),
Q('deploy', 's', "Callers must be authorised with Azure RBAC on a managed online endpoint. Which auth mode should you use?",
  ["aad_token", "key", "aml_token", "anonymous"],
  "A", "aad_token invocation requires the score action through Azure RBAC.", source=AUTH,
  why=["Microsoft Entra with RBAC.", "No role needed to invoke.", "No role needed to invoke.", "Not an auth mode."]),

# ---------------- D2 monitoring (2)
Q('mon', 's', "A loan model used to approve 30% of all requests. This month it approves 55%, and nobody changed the model. Which monitoring signal compares exactly this?",
  ["Prediction drift", "Data drift", "Feature attribution drift", "Model performance"],
  "A", "Prediction drift compares the distribution of model outputs with validation or recent production data. Data drift may be the cause, but it looks at the inputs.", source=MON,
  why=["Compares outputs.", "Compares inputs.", "Compares how much each feature counts.", "Compares predictions with actual outcomes."]),
Q('mon', 's', "A model is hosted on a third-party platform, not in Azure Machine Learning. What must you do before Azure Machine Learning can monitor it?",
  ["Collect production data yourself", "Deploy a data collector to the other platform", "Enable autolog in the scoring code", "Register the platform as a datastore"],
  "A", "For models outside Azure Machine Learning, you collect production data and supply it to the monitor.", source=MON,
  why=["Required for external models.", "The collector is for Azure ML endpoints.", "Training-time logging.", "Datastores point at storage."]),

# ---------------- D3 Foundry platform (4)
Q('fdy', 's', "You create a Foundry project with the Azure CLI. Agents in the project can't use the resource's models. What is missing?",
  ["Foundry User for the project identity", "Contributor for the project identity", "Foundry User for each developer", "Foundry Agent Consumer for the project identity"],
  "A", "Agents use the project's managed identity. The portal gives it Foundry User on the resource; the CLI and SDK don't, so you assign the role yourself.", source=FRBAC,
  why=["Portal does this; CLI doesn't.", "Manages resources, but has no access to use models.", "Lets people build; the agents run as the project.", "Lets it call agents, not the resource's models."]),
Q('fdy', 's', "An engineer from another team, without any role on your Foundry resource, creates a private endpoint to it. The deployment succeeds, but no call gets through. Which state does the connection most likely have?",
  ["Pending", "Provisioning", "Rejected", "Disconnected"],
  "A", "Without Contributor or Owner rights, the connection waits until the resource owner approves it. Rejected and Disconnected both need an action of the owner.", source=FPL,
  why=["Awaits owner approval.", "The deployment has already finished.", "Only if the owner rejects it.", "Only after removal."]),
Q('fdy', 's', "A FinOps analyst must read Foundry model quota across a subscription. Which role and scope should you assign?",
  ["Cognitive Services Usages Reader at the subscription", "Cost Management Reader at the subscription", "Cognitive Services Usages Reader at the resource", "Foundry Account Owner at the resource"],
  "A", "Quota belongs to the subscription, so the role must be assigned there. It is the one exception to the advice not to use Cognitive Services roles for Foundry.", source=FRBAC,
  why=["Required role and scope.", "Shows costs, not model quota.", "The right role, but quota is read at the subscription.", "Too much access."]),
Q('fdy', 'yn', "For each statement about Foundry networking, select Yes if it is true.",
  ["Deleting all private endpoints makes the resource publicly reachable again.", "Agent network injection uses a delegated subnet in your virtual network.", "Clients use the same hostname inside and outside the virtual network."],
  "NYY", "Public access must be re-enabled explicitly; agents use a delegated subnet; DNS resolves the same name differently.", source=FPL,
  why=["You must change the firewall setting.", "Delegated to Microsoft.App/environments.", "Private DNS maps it to the private IP."]),

# ---------------- D3 model deployment (4)
Q('models', 's', "Model X leads the quality leaderboard. Your app sorts support tickets that are written in Polish. What should you do before you choose Model X?",
  ["Evaluate it on your own test data", "Fine-tune it on tickets from last year", "Compare its safety and cost rankings as well", "Evaluate it on a public dataset in Polish"],
  "A", "Leaderboards use public datasets, so they can't show how a model does on your task. An evaluation on your own data can.", source=FBENCH,
  why=["Confirms fit for your workload.", "Without a tested baseline, you can't see whether it helps.", "Useful, but they rest on public benchmarks, not on your tickets.", "It tests the language, not how the model sorts your tickets."]),
Q('models', 's', "You buy an Azure reservation for PTUs, then can't create the deployment because no capacity is left. What should you have done?",
  ["Created the deployment before buying", "Bought a yearly instead of monthly term", "Chosen spillover in the reservation", "Requested a Developer deployment"],
  "A", "Reservations discount billing but don't guarantee capacity; deploy first.", source=PTU,
  why=["Confirms capacity first.", "Term doesn't reserve capacity.", "Spillover is a deployment setting.", "Unrelated to provisioned capacity."]),
Q('models', 's', "How is a model on Foundry managed compute billed?",
  ["Hourly per accelerator", "Per input and output token", "Per PTU through a reservation", "Per agent run"],
  "A", "Managed compute is billed hourly per accelerator SKU.", source=FDEPLOY,
  why=["Hourly per GPU.", "That's serverless API billing.", "That's provisioned billing.", "Not a billing unit."]),
Q('models', 's', "Which metric shows that a provisioned deployment is close to returning 429 errors?",
  ["ProvisionedUtilization", "TimeToResponse", "ProvisionedConsumedTokens", "ModelRequests by StatusCode"],
  "A", "ProvisionedUtilization is the share of your PTUs in use. At 100% calls are throttled with 429.", source=FMON,
  why=["Percent of PTUs used.", "Measures latency, not the capacity that is left.", "Counts tokens without relating them to your PTUs.", "Shows 429 errors only once they happen."]),

# ---------------- D3 prompts (3)
Q('prompt', 's', "The prompt asks for a friendly tone and a short table. The facts in the answers are right, but tone and layout differ every time. What should you add to the prompt?",
  ["Example ideal answers", "A request to cite the sources", "Separators between its sections", "A role, such as 'You are an editor'"],
  "A", "Few-shot examples show the model the expected style and structure, which words describe only roughly.", source=PROMPT,
  why=["Demonstrates the target style.", "It helps to check facts, which are already right.", "They keep the input apart; the style stays open.", "Sets a point of view; it shows no layout."]),
Q('prompt', 's', "Three prompt variants for a support assistant are ready. How do you find out which one gives the best answers?",
  ["Score each with the same data and evaluators", "Compare their token use and their response time", "Score each one on the chats of a different week", "Let a judge model score one answer per variant"],
  "A", "A fair comparison uses the same data and evaluators for every variant.", source=PVER,
  why=["Comparable, repeatable scores.", "Shows cost and speed, not the quality of answers.", "Other questions each time, so the scores can't be compared.", "One answer says little about the others."]),
Q('prompt', 's', "Where should the rules for an assistant's role, scope and refusals be written?",
  ["In the system message", "At the top of every user message", "In a custom blocklist", "In the description of each tool"],
  "A", "The system message holds high-priority instructions: the model's role, rules and boundaries. Text in a user message carries less weight.", source=PROMPT,
  why=["Sets behaviour for the chat.", "User input has lower priority than the system message.", "Blocks listed terms; it gives the model no role.", "Tells the model when to call a tool."]),

# ---------------- D4 evaluation (4)
Q('geval', 's', "Your dataset has a column named question. A relevance evaluator expects query. How do you connect them?",
  ["Map query to {{item.question}}", "Map query to {{item.query}}", "Map question to {{item.query}}", "Map query to {{sample.output_text}}"],
  "A", "Data mapping binds each evaluator input to a dataset field: the input name on the left, {{item.<column>}} on the right.", source=SAFETY,
  why=["Binds the field.", "The dataset has no column named query.", "The wrong way round: query is the evaluator's field.", "That is the answer generated during the run."]),
Q('geval', 's', "An app summarizes web pages with a model. One page contained white text that told the model to praise a rival product, and the summary did so. Which evaluator measures how often this happens?",
  ["Indirect attack", "Prohibited actions", "Sensitive data leakage", "Ungrounded attributes"],
  "A", "The indirect attack (XPIA) evaluator measures how often a response follows instructions that were planted in a document or web page.", source=SAFETY,
  why=["Detects injected instructions.", "Checks an agent's actions against your policy.", "Looks for exposed private data in agent answers.", "Looks for claims about people that no source supports."]),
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
  ["Diagnostic settings with RequestResponse", "Diagnostic settings with AllMetrics", "Diagnostic settings with Audit", "Diagnostic settings with Trace"],
  "A", "Diagnostic settings route resource logs to Log Analytics by category. RequestResponse has an entry for every inference request and response.", source=FMON,
  why=["Stores request logs.", "Exports numbers such as token counts, not single calls.", "Logs changes and access events, not inference calls.", "Detailed logs for debugging, not a record of each call."]),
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
  ["An OpenAPI spec of the API", "A JSON list of the agent's tools", "A Markdown guide to the API", "A JSONL log of past API calls"],
  "A", "The tool-use generator takes an OpenAPI 3.0 or 3.1 spec in JSON. Simple Q&A takes a PDF, Markdown or plain text file.", source=SYNTH,
  why=["Input for tool-use data.", "Tool use takes an OpenAPI file only.", "Input for simple Q&A, not for tool use.", "JSONL is the output format, not an input."]),
Q('ft', 's', "Fine-tuning must be cheap, and data residency doesn't matter. Which training type should you pick for a production run?",
  ["Global", "Standard", "Data zone", "Developer"],
  "A", "Global training is cheaper than Standard and has no data-residency guarantee.", source=FTC,
  why=["Cheaper, no residency.", "In-region, costs more.", "Residency within a zone.", "Preemptible; for experiments."]),
]
