# Question audit: ML Pro (dbx-mlp)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://www.databricks.com/learn/certification/machine-learning-professional). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 472 questions in 8 exams. Regenerate with `python3 tools/audit.py report dbx-mlp` after editing `dbx-mlp.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 59 | 22 | 36 | 1 | 0 | 1.64 | 1.81 | 14 | 15 |
| 2 | 59 | 26 | 31 | 2 | 0 | 1.59 | 1.90 | 13 | 15 |
| 3 | 59 | 31 | 27 | 1 | 0 | 1.49 | 1.90 | 11 | 24 |
| 4 | 59 | 40 | 18 | 1 | 0 | 1.34 | 1.56 | 28 | 35 |
| 5 | 59 | 41 | 17 | 1 | 0 | 1.32 | 1.75 | 20 | 32 |
| 6 | 59 | 45 | 14 | 0 | 0 | 1.24 | 1.61 | 24 | 38 |
| 7 | 59 | 45 | 14 | 0 | 0 | 1.24 | 1.61 | 25 | 41 |
| 8 | 59 | 39 | 20 | 0 | 0 | 1.34 | 1.75 | 16 | 40 |
| All | 472 | 289 | 177 | 6 | 0 | 1.40 | 1.74 | 151 | 240 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Model Development | 208 | 1.52 | 2.15 | 2% |
| 2 MLOps | 208 | 1.34 | 2.05 | 1% |
| 3 Model Deployment | 56 | 1.18 | 1.61 | 0% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (100)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E1 #52 (e1q38) | Production data is restricted, and the model must retrain weekly on it. How should environ | Same decision as E1 #28 (e1q27): train from released code in the production environment, since data scientists cannot write to or copy prod data. |
| E1 #59 (e1q48) | Which two statistics does data profiling compute for categorical columns? Each correct ans | No scenario: asks which statistics apply to categorical columns. Same table of statistics as E1 #19 (e1q42), whose explanation already lists the categorical ones. |
| E2 #40 (e2q31) | Functions live in one notebook and their tests in another that uses `%run`. What is a draw | No scenario: asks the drawback of notebook-defined functions with %run. Same fact as E1 #48 (e1q31): keep functions and tests in Python files, not notebooks. |
| E3 #22 (e3q18) | How should a custom pyfunc model include a fitted label encoder file it needs at predictio | Same fact as E1 #32 (e1q17): ship files a custom pyfunc model needs through its artifacts instead of paths or temp folders. |
| E3 #28 (e3q39) | How does a triggered retraining flow usually start from monitoring results? | Same decision as E1 #30 (e1q40): a SQL alert calling a webhook starts the training job. |
| E3 #42 (e3q11) | A team trains a reinforcement learning agent with many parallel simulation rollouts. Which | Same decision as E1 #40 (e1q10): choose Ray for task-parallel simulation workloads. |
| E3 #46 (e3q15) | A data scientist runs 5-fold cross-validation by hand and wants each fold's metrics visibl | Same decision as E1 #49 (e1q15): group related runs as nested child runs under one parent. |
| E3 #48 (e3q34) | Which layout makes ML feature functions easiest to test in CI outside Databricks notebooks | Same fact as E1 #48 (e1q31) and E2 #40 (e2q31): keep functions and tests in Python files outside notebooks. |
| E3 #54 (e3q16) | A reviewer marks a finished run as `approved=yes` from a separate notebook. Which call doe | Same decision as E1 #51 (e1q16): use MlflowClient with the run ID to change a finished run. |
| E4 #1 (e4q15) | A forecasting job trains one model per region and wants a single place to compare all regi | Same decision as E1 #49 (e1q15): group related runs as nested child runs under one parent run. |
| E4 #8 (e4q36) | Prod jobs need bigger clusters than dev jobs, but the bundle defines the job once. How? | Same decision as E1 #20 (e1q37): override per-target values in one bundle instead of duplicating it. |
| E4 #26 (e4q19) | Why is a custom pyfunc preferred over pre-processing in the caller for serving? | No scenario: asks why a pyfunc beats caller pre-processing. Same decision as E1 #58 (e1q18): put the logic in the model so every path runs identical code. |
| E4 #28 (e4q17) | Which method of a custom `PythonModel` runs on every scoring call? | No scenario: asks which PythonModel method runs per call. Same fact as E1 #32 (e1q17): load_context runs once, predict per call. |
| E4 #36 (e4q14) | For each statement about pandas Function APIs, select Yes if it is true. | No scenario: statements about pandas Function APIs. Statements 1 and 3 repeat E3 #8 (e3q9) and statement 2 repeats E1 #25 (e1q9). |
| E4 #39 (e4q26) | Which two statements about point-in-time lookups are true? Each correct answer is a comple | No scenario: two true statements about point-in-time lookups. The lookback_window offline-only fact repeats E1 #21 (e1q26) statement 3. |
| E4 #41 (e4q13) | An Optuna study must tune a LightGBM model on 8 GB of data with 200 trials. Where do the t | Same fact as E1 #11 (e1q13): MlflowSparkStudy runs Optuna trials on Spark executors. |
| E4 #42 (e4q6) | A call-center app needs a single prediction within 20 ms, and the training data is 2 GB. W | Same decision as E2 #45 (e2q5): a low-latency per-request score favours a light single-node model behind an endpoint over Spark ML. |
| E4 #57 (e4q24) | What must be true of a feature table before it is published to the Online Feature Store? | Same fact as E4 #35 (e4q22): feature table primary key columns must be non-nullable. |
| E4 #58 (e4q40) | Which mechanism can evaluate each retrained model version automatically as soon as it is r | Same fact as E1 #13 (e1q29): a deployment job runs on each new model version. |
| E5 #3 (e5q22) | How are new Online Feature Stores provisioned on Databricks today? | No scenario: asks what backs new Online Feature Stores. Same fact as E1 #21 (e1q26) statement 1: new online stores are Lakebase-backed. |
| E5 #6 (e5q52) | Which statement about endpoint health metrics is true? | No scenario: asks what health metrics show. Same fact as E1 #17 (e1q49): health metrics are infrastructure signals, not quality. |
| E5 #8 (e5q59) | Logging a custom model to Unity Catalog fails with a schema error. What is missing? | Same fact as E1 #44 (e1q19): Unity Catalog requires a model signature to register a custom model. |
| E5 #21 (e5q41) | A Challenger wins overall but loses badly on one region. What should promotion logic consi | Same fact as E2 #46 (e2q27): validate performance on data slices before promotion. B and D are irrelevant, and the stem hints at slices ("loses badly on one region"). |
| E5 #23 (e5q8) | Spark prepares training data, and Ray Train must consume it without writing files by hand. | Same fact as E1 #18 (e1q14) option E: ray.data.from_spark is the hand-off from Spark to Ray. |
| E5 #27 (e5q14) | One group in an `applyInPandas` job is 30 times larger than the rest and fails with out-of | Same fact as E1 #25 (e1q9): applyInPandas loads whole groups into memory, so skewed groups fail and must be split. |
| E5 #33 (e5q32) | A pull request's unit tests fail. What should happen in the recommended workflow? | No scenario: A, C and D defeat the gate. Same fact as E2 #17 (e2q32): failing unit tests reject the pull request. |
| E5 #41 (e5q30) | Which two checks belong in model validation before a version becomes Challenger? Each corr | No scenario: A, B and D are irrelevant. Same fact as E2 #46 (e2q27): validation checks metadata and compliance as well as slice performance. |
| E5 #43 (e5q7) | Which statement about Spark ML pipelines is true? | No scenario: a fitted PipelineModel is a transformer, a Spark ML basic. Same fact as E2 #34 (e2q1). |
| E5 #48 (e5q47) | PSI for `tenure` is 0.15 this week. How should it be read? | Same fact as E1 #6 (e1q43): interpreting PSI against the 0.1 and 0.2 thresholds. |
| E5 #51 (e5q55) | Which MLflow 3 feature can automate evaluate, approve, then update the endpoint for each n | Same fact as E1 #13 (e1q29): a deployment job runs on each new model version. |
| E5 #57 (e5q1) | An ad-click model must learn from all 1.5 TB of last month's impressions, not a sample. Wh | Same decision as E1 #10 (e1q1): use Spark ML to train one model on data too large for a single machine. |
| E6 #10 (e6q30) | In deploy-code promotion, what do CI tests in staging usually run on? | No scenario: asks what staging CI tests run on. Same trade-off as E2 #2 (e2q33): staging uses a sample of production-like data to trade fidelity for cost. |
| E6 #19 (e6q4) | A scikit-learn model must score events from a Kafka-fed Delta table continuously. Which ap | Same decision as E3 #50 (e3q7): score a single-node model at scale with spark_udf. |
| E6 #20 (e6q41) | A retrained Challenger wins offline. How can the team confirm on live traffic before full  | Same decision as E4 #31 (e4q30): confirm a Challenger online with a small traffic share or A/B test. |
| E6 #24 (e6q19) | Which two calls log to a run that is not the active run? Each correct answer is a complete | Same decision as E1 #51 (e1q16): use the client API with a run ID to log to a run that is not active. |
| E6 #27 (e6q35) | Where are the dev, staging and prod deployment settings of a bundle defined? | No scenario: asks where per-environment settings live. Same fact as E1 #20 (e1q37): targets in databricks.yml hold per-environment values. |
| E6 #30 (e6q12) | Which DeepSpeed capability helps train models limited by GPU memory? | No scenario: asks what DeepSpeed offers. Same fact as E3 #35 (e3q12): DeepSpeed targets memory-bound models. |
| E6 #32 (e6q1) | A team trains a Spark ML GBT on an 800 MB table and wants faster iteration and more algori | Same decision as E1 #2 (e1q11): when data fits on one machine, prefer single-node training over distributed Spark. |
| E6 #35 (e6q7) | Which statement about `StandardScaler` in Spark ML is true? | No scenario: asks which statement about StandardScaler is true. Same concept as E4 #27 (e4q1): estimators are fitted before they transform. |
| E6 #36 (e6q54) | Where in the Serving UI do you change traffic percentages between served models? | No scenario: asks where traffic percentages change. Same fact as E1 #41 (e1q55): update the endpoint configuration. |
| E6 #37 (e6q16) | Why put the 2 GB model loading code in `load_context` rather than `predict` of a custom mo | Same fact as E1 #32 (e1q17): load_context runs once at load, so heavy loading belongs there instead of predict. |
| E6 #39 (e6q15) | A per-segment training job logged 40 child runs. Which tag links each child to its parent? | Same fact as E2 #27 (e2q15): children link to the parent through the mlflow.parentRunId tag. |
| E6 #41 (e6q24) | A model trained on a time series feature table with a 7-day `lookback_window` is served on | Same fact as E1 #21 (e1q26) statement 3: online lookups use the latest value and ignore lookback_window. |
| E6 #45 (e6q39) | A model's F1 on labelled inference data falls below 0.7. What should the retraining workfl | Same decision as E1 #30 (e1q40): a SQL alert on metric tables triggers retraining. |
| E6 #48 (e6q8) | A retailer forecasts sales at store, region and national levels with many independent comp | Same decision as E1 #40 (e1q10): choose Ray for task-parallel compute. Option A names Delta Live, the older name of Lakeflow Spark Declarative Pipelines. |
| E6 #49 (e6q31) | What is an advantage of keeping a function and its tests in the same notebook? | No scenario: asks the advantage of function and tests in one notebook. Same topic as E1 #48 (e1q31): notebooks versus Python files for functions and tests. |
| E6 #52 (e6q33) | An integration test passed in staging, but staging used only a 1% sample. What risk remain | Same fact as E2 #2 (e2q33): a small staging sample lowers fidelity and can hide problems at scale. |
| E6 #56 (e6q17) | A serving request has raw `birth_date`; the model was trained on `age_years`. How do you k | Same decision as E1 #58 (e1q18): derive features inside the model so training, batch and serving share one implementation. |
| E6 #59 (e6q40) | Which comparison is fair when selecting between Champion and Challenger after retraining? | No scenario: asks which comparison is fair. Same decision as E1 #16 (e1q41): compare both models on the same data and metric. |
| E7 #5 (e7q11) | Feature engineering on 8 TB of logs feeds a Ray training step. Which engine should do the  | Same decision as E3 #34 (e3q13): Spark does the large-scale feature engineering and joins before the compute-heavy step. |
| E7 #6 (e7q38) | Which authentication should CI/CD use to deploy bundles automatically? | Same decision as E3 #38 (e3q37): automation authenticates as a service principal via OAuth M2M. C and D are plainly insecure. |
| E7 #10 (e7q31) | What is a benefit of keeping functions and tests in files outside notebooks? | No scenario: asks the benefit of tests in files outside notebooks. Same topic as E1 #48 (e1q31): Python files are reusable and testable outside notebooks. |
| E7 #12 (e7q19) | A model accepts a `top_k` setting at inference time. How should it be declared so serving  | Same fact as E3 #39 (e3q57): declare inference params in the signature so requests can pass them to predict. |
| E7 #15 (e7q10) | An image classifier fits on one GPU, but 2 million images take too long per epoch. Which s | Same decision as E2 #39 (e2q10): data parallelism shortens training of a model that fits on one GPU. |
| E7 #19 (e7q57) | Which request body uses the `dataframe_records` format? | Same fact as E2 #14 (e2q57): dataframe_records is a list of row objects. |
| E7 #23 (e7q4) | A registered Spark ML model must be loaded as a `PipelineModel` in a job. Which call fits? | Same fact as E3 #11 (e3q3): the spark flavor logs and loads Spark ML PipelineModels. |
| E7 #26 (e7q9) | Ray on an autoscaling Databricks cluster should grow from 2 to 8 worker nodes with demand. | Same fact as E2 #11 (e2q11): setup_ray_cluster takes min and max worker node arguments. |
| E7 #27 (e7q45) | Which table should receive the inference profile when requests are logged by an AI Gateway | Same decision as E1 #27 (e1q52): unpack the raw inference table JSON into a flat table before profiling. |
| E7 #29 (e7q13) | A model trains in 40 minutes on a 4-GPU node and data fits locally. A colleague proposes a | Same decision as E1 #2 (e1q11): do not distribute training when it fits on one machine, because of overhead and complexity. |
| E7 #30 (e7q54) | A Model Serving rollout at 20% shows higher error rates on the new version. How do you rol | Same decision as E2 #20 (e2q54): roll back by sending all traffic back to the old version. |
| E7 #32 (e7q53) | How does a canary rollout differ from a blue-green switch? | No scenario: asks how canary differs from blue-green. Same concept as E1 #39 (e1q53): canary shifts traffic gradually. |
| E7 #35 (e7q29) | What starts the CI unit tests in the recommended Git flow? | No scenario: asks what starts CI unit tests. Same fact as E2 #17 (e2q32): unit tests run on every pull request. |
| E7 #36 (e7q58) | How should a production application authenticate to a serving endpoint? | Same decision as E3 #38 (e3q37): production callers authenticate as a service principal with OAuth. |
| E7 #39 (e7q18) | A scikit-learn model needs a fitted scaler and a lookup CSV at prediction time. What is th | Same decision as E3 #22 (e3q18): package the fitted scaler and lookup file with the model through artifacts. |
| E7 #43 (e7q32) | A test checks that the staging training job registers a new model version. What kind of te | Same fact as E1 #12 (e1q33): a test running a pipeline in staging is an integration test. |
| E7 #45 (e7q20) | A label row has `ts = 10:05`. The time series feature table has values at 10:00 and 10:10  | Same fact as E1 #5 (e1q20): a point-in-time lookup returns the latest value at or before the event time. |
| E7 #46 (e7q51) | Which two tools can receive exported serving endpoint health metrics? Each correct answer  | No scenario: asks where health metrics can be exported. Same fact as E2 #59 (e2q49): Prometheus and Datadog. |
| E7 #47 (e7q36) | In which environment are real-time serving endpoints first created and tested? | No scenario: asks where endpoints are first tested. Same fact as E3 #14 (e3q32): staging creates and tests real-time endpoints. |
| E7 #49 (e7q55) | Which traffic split is invalid on a Model Serving endpoint? | No scenario: asks which traffic split is invalid. Same fact as E1 #1 (e1q54): percentages must be whole numbers summing to 100. |
| E7 #55 (e7q33) | Which data source is right for running unit tests? | No scenario: B and D are risky production data. Same fact as E1 #7 (e1q34): unit tests use fake data close to production. |
| E7 #57 (e7q41) | What is a downside of retraining on every drift alert without checks? | No scenario: A, B and D are unrelated claims. Same decision as E2 #5 (e2q40): retraining on noisy alerts wastes resources. |
| E7 #59 (e7q2) | A team needs CatBoost, which MLlib does not provide, on 3 GB of data. What is the sensible | Same decision as E1 #2 (e1q11): single-node libraries are the choice when the data fits on one machine and MLlib lacks the algorithm. |
| E8 #2 (e8q6) | A Spark ML model scores IoT readings in a streaming query writing to Delta. After a code f | Same fact as E3 #32 (e3q6): a streaming query resumes without reprocessing only if its checkpoint location is kept. |
| E8 #4 (e8q7) | When is Spark ML the better choice than a single-node library for training? | No scenario: asks when Spark ML beats a single-node library. Same decision as E1 #10 (e1q1): Spark ML for data too big for one machine. |
| E8 #5 (e8q32) | How should a training notebook use feature functions that have pytest tests? | Same fact as E1 #48 (e1q31): import tested functions from Python files rather than copying or %run. |
| E8 #9 (e8q11) | Per-group inference must use a different model for each `country`. Why use `applyInPandas` | Same question as E6 #25 (e6q13): applyInPandas gives each call the whole group, unlike a Series-to-Series UDF. |
| E8 #10 (e8q10) | Scoring 10 billion rows with a single-node model overnight is too slow on one large VM. Wh | Same decision as E3 #50 (e3q7): scale out bulk scoring of a single-node model with spark_udf. |
| E8 #12 (e8q24) | In batch scoring with `score_batch`, what value does a lookup miss give to an on-demand UD | Same fact as E2 #19 (e2q26): a missing lookup is None in batch and NaN online. |
| E8 #14 (e8q43) | A KS test on `amount` gives p = 0.42. How should it be read? | Same skill as E2 #35 (e2q42): reading a p-value from a drift test, here KS with a large p-value. |
| E8 #15 (e8q1) | A colleague says a scikit-learn model must be rewritten in Spark ML before it can score a  | Same decision as E6 #19 (e6q4): wrap a scikit-learn model with spark_udf to score a stream without a rewrite. |
| E8 #16 (e8q31) | Which mapping of tests to environments matches the recommended workflow? | No scenario: asks which tests run where. Same fact as E1 #12 (e1q33): unit tests on pull requests, integration tests in staging. |
| E8 #17 (e8q34) | A notebook-based test job passes even when a test fails. Which fix makes failures visible? | Same fix as E1 #57 (e1q32): assert the pytest return code so the job fails. |
| E8 #19 (e8q36) | When does CI/CD deploy the bundle to prod in the recommended flow? | No scenario: asks what triggers production deployment. Same fact as E3 #1 (e3q28): a release branch drives the prod update. |
| E8 #20 (e8q37) | Which pair best isolates environments for a large regulated ML platform? | Same decision as E3 #45 (e3q35): separate catalogs plus workspaces for strong isolation. |
| E8 #21 (e8q40) | A team retrains weekly. How should they implement this? | A scheduled job for weekly retraining is common sense and B-D fall without product knowledge. Same fact as E1 #42 (e1q39): scheduled retraining is the starting point. |
| E8 #23 (e8q47) | Which reference catches gradual drift away from the training distribution? | Same decision as E1 #8 (e1q44): detect gradual drift with a fixed baseline instead of the previous window. |
| E8 #26 (e8q51) | Which signals together describe model health in a monitoring pipeline? | No scenario: asks which signals describe model health. Same fact as E1 #17 (e1q49): health metrics are operational, not drift or quality. |
| E8 #27 (e8q12) | Which of these is included in Databricks Runtime ML for distributed deep learning? | No scenario: asks what ships in Databricks Runtime ML. Option B names Delta Sharing, now OpenSharing at docs.databricks.com/aws/en/delta-sharing. Same fact as E2 #13 (e2q14) statement 1. |
| E8 #31 (e8q5) | Which Spark ML stage must be fitted on training data only, then reused for scoring? | No scenario: asks which stage is fitted. Same concept as E4 #27 (e4q1): estimators learn state, transformers do not. |
| E8 #32 (e8q41) | A drift alert should start retraining. What is needed between the alert and the training j | Same decision as E1 #30 (e1q40): an alert calls a webhook that starts the training job. |
| E8 #35 (e8q52) | A team wants endpoint latency in Datadog and model drift in Databricks. Which pairing fits | Same fact as E2 #59 (e2q49): export health metrics to an external tool and profile inference data for drift. |
| E8 #46 (e8q14) | For each statement about Spark and Ray on Databricks, select Yes if it is true. | No scenario: statements about Spark and Ray. Statements repeat E1 #18 (e1q14): Ray runs on the same cluster as Spark and suits compute, Spark ETL. |
| E8 #49 (e8q39) | What is a robust strategy for picking the model to promote after retraining? | B, C and D are not quality criteria. Same decision as E3 #37 (e3q40): promote only when the Challenger beats the Champion by a margin on the same data. |
| E8 #52 (e8q19) | A real-time model needs `hour_of_day` from the request timestamp. Training used the same d | Same decision as E1 #58 (e1q18): derive request-time features inside the model so every path runs the same code. |
| E8 #53 (e8q23) | CONTINUOUS publishing to the online store fails to start. What should you check on the sou | Same fact as E1 #34 (e1q24): CONTINUOUS and TRIGGERED publishing require change data feed. |
| E8 #54 (e8q42) | Which test should be read to judge drift in a categorical `plan_type` column? | Same fact as E1 #59 (e1q48): the chi-squared test is the categorical drift test. |
| E8 #56 (e8q48) | For each statement about data profiling alerts, select Yes if it is true. | No scenario: statements about data profiling alerts. Statement 3 repeats E3 #43 (e3q47): alerts can notify through webhooks, Slack and more. |
| E8 #57 (e8q55) | Mirrored (shadow) traffic is sent to a new deployment. What do clients receive? | No scenario: asks what clients receive from mirrored traffic. Same fact as E2 #25 (e2q53): shadow traffic never returns the new model's answers. |
| E8 #58 (e8q56) | A custom pyfunc with a tokenizer file is registered in Unity Catalog. What is needed in th | Same fact as E1 #44 (e1q19): Unity Catalog needs a signature to register a custom model, alongside artifacts. |
| E8 #59 (e8q8) | A team trains 1,000 small, independent models for an ensemble. Which kind of parallelism a | Same decision as E3 #6 (e3q14): many independent model fits are task-parallel. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (28)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #1 (e1q54) | On a Model Serving endpoint with versions 4 and 5 as served entities, which traffic split  | No scenario; traffic percentages must sum to 100, and a candidate picks 90 and 10 by common sense. |
| E1 #7 (e1q34) | What data should unit tests for feature functions use? | No scenario; fake non-production data is common sense, and A-C fall without product knowledge. |
| E2 #34 (e2q1) | In Spark ML, what does calling `fit()` on a `Pipeline` return? | No scenario: asks what Pipeline.fit() returns, a Spark ML basic that a candidate below this level already knows. |
| E2 #54 (e2q2) | A pipeline has eight numeric columns and a `GBTClassifier`. Which stage must come before t | Foundational Spark ML fact (VectorAssembler builds the features vector); A, C and D are unrelated stages. |
| E3 #3 (e3q55) | Version 7 has fully replaced version 6 after a gradual rollout. What final route config fi | The stem states that 7 fully replaced 6; the only split that sums to 100 with all traffic on 7 follows by common sense. |
| E3 #12 (e3q58) | A request to `/serving-endpoints/fraud/invocations` returns 404. What is the likely cause? | A 404 on a named endpoint means not found; common sense picks A without Databricks knowledge. |
| E3 #56 (e3q31) | Which test framework does Databricks recommend for Python unit tests? | No scenario: asks the recommended Python test framework; A, C and D are other languages, so pytest falls out without Databricks knowledge. |
| E4 #3 (e4q49) | For how long does the Serving UI show endpoint health metrics by default? | No scenario: asks the default range of the Serving UI health charts (14 days, as monitor-diagnose-endpoints says); a number that drives no decision. |
| E4 #14 (e4q32) | Which system can run unit tests automatically on every code change? | No scenario: a CI system running tests is basic; A, C and D are unrelated to running tests. |
| E4 #24 (e4q56) | Which Databricks SDK call creates a serving endpoint? | No scenario: B, C and D create other resources, so serving_endpoints.create falls out without product knowledge. |
| E4 #47 (e4q57) | What is the CPU deployment timeout for a custom model endpoint? | No scenario: asks the CPU deployment timeout (30 minutes); a limit that drives no decision. The key is unchecked: the custom-models and limits pages do not state it. |
| E4 #50 (e4q11) | What does horizontal scaling mean for an ML training workload? | No scenario: definition of horizontal scaling, which a candidate below this level already knows. |
| E4 #56 (e4q46) | What is the smallest time window granularity data profiling offers? | No scenario: asks the smallest profile granularity; a number that drives no decision. |
| E5 #11 (e5q11) | What limits vertical scaling of an ML workload? | No scenario: the ceiling on scaling up is the largest machine, which common sense gives; B-D are unrelated. |
| E5 #25 (e5q3) | A Spark ML classifier is created with default settings. Which input columns does it expect | No scenario: default column names of a Spark ML classifier are a foundational fact; A, B and D are invented names. |
| E5 #29 (e5q38) | In which catalog should the production model be registered by the production training job? | No scenario: a prod job registering into the prod catalog is common sense, and the stem echoes the key. |
| E5 #43 (e5q7) | Which statement about Spark ML pipelines is true? | No scenario: a fitted PipelineModel is a transformer, a Spark ML basic. Same fact as E2 #34 (e2q1). |
| E6 #21 (e6q59) | Which name format registers a custom model in Unity Catalog? | No scenario: Unity Catalog models use three-level names, a basic fact for this level. |
| E7 #2 (e7q59) | What kind of code can a custom pyfunc model on Model Serving run? | No scenario: custom pyfunc models run arbitrary Python; B, C and D are implausible restrictions. |
| E7 #42 (e7q52) | Is enabling inference tables free? | No scenario: asks whether inference tables are free; common sense says a logging feature is billed. |
| E7 #56 (e7q22) | Which capacity values can `fe.create_online_store` use? | No scenario: asks the capacity values of create_online_store; a list of constants that drives no decision. |
| E8 #3 (e8q50) | Which endpoint health metric best shows that callers receive failures? | Error rate is the obvious failure signal; the stem echoes "failures", and A-C are load and volume metrics. |
| E8 #8 (e8q17) | What should be logged as a parameter rather than a metric? | Parameters are inputs and metrics are results, a basic MLflow distinction below this level. |
| E8 #21 (e8q40) | A team retrains weekly. How should they implement this? | A scheduled job for weekly retraining is common sense and B-D fall without product knowledge. Same fact as E1 #42 (e1q39): scheduled retraining is the starting point. |
| E8 #22 (e8q58) | A REST client calls an endpoint. Which header carries authentication? | An HTTP Authorization bearer header is general REST knowledge, and A, B and D are not authentication headers. |
| E8 #30 (e8q33) | An integration test in staging reads data. Which catalog should it use? | A staging test reading staging data is common sense, and the stem repeats "staging". |
| E8 #38 (e8q27) | Where should data scientists explore new model ideas in the recommended setup? | No scenario: exploring ideas belongs in development; B and D are not exploration spaces. |
| E8 #44 (e8q57) | Which UI path deploys a registered custom model as an endpoint? | No scenario: Serving, Create endpoint is the only plausible UI path among A-D. |

## Low-context stems (151)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #1 (e1q54) | On a Model Serving endpoint with versions 4 and 5 as served entities, which traffic split  | No scenario; traffic percentages must sum to 100, and a candidate picks 90 and 10 by common sense. |
| E1 #7 (e1q34) | What data should unit tests for feature functions use? | No scenario; fake non-production data is common sense, and A-C fall without product knowledge. |
| E1 #9 (e1q59) | For each statement about custom pyfunc models on Model Serving, select Yes if it is true. | No scenario: statements about code_paths and artifacts. |
| E1 #12 (e1q33) | Which test belongs in the staging environment rather than in unit tests on a pull request? | No scenario: asks which test belongs in staging rather than unit tests. |
| E1 #13 (e1q29) | A deployment job is linked to a Unity Catalog model. When does it start automatically? | No scenario: asks what triggers a deployment job; acceptable recall because the trigger defines how the job behaves. |
| E1 #15 (e1q56) | Which MLflow call creates a serving endpoint for a Unity Catalog model from Python? | No scenario: asks which MLflow call creates an endpoint; a side detail of deployment. |
| E1 #17 (e1q49) | Which signals does the Serving UI show for endpoint health? | No scenario: asks what the Serving UI health view shows. |
| E1 #18 (e1q14) | Which two are true of Ray and Spark on Databricks? Each correct answer is a complete solut | No scenario: two true statements about Ray and Spark. |
| E1 #19 (e1q42) | Which statistic does data profiling compute for drift on a numeric column? | No scenario: asks which statistic is computed for numeric drift; acceptable recall because it drives monitor interpretation. |
| E1 #21 (e1q26) | For each statement about online feature stores on Databricks, select Yes if it is true. | No scenario: statements about online feature stores. |
| E1 #42 (e1q39) | What does Databricks recommend as the starting point for retraining a production model? | No scenario: asks the recommended starting point for retraining; A, B and D fall without product knowledge. |
| E1 #48 (e1q31) | Where does Databricks recommend storing Python functions and their unit tests for an ML pr | No scenario: asks where to store functions and tests. |
| E1 #53 (e1q36) | Which command creates a new ML project from the MLOps Stacks template? | No scenario: asks which command initializes the MLOps Stacks template. |
| E1 #59 (e1q48) | Which two statistics does data profiling compute for categorical columns? Each correct ans | No scenario: asks which statistics apply to categorical columns. Same table of statistics as E1 #19 (e1q42), whose explanation already lists the categorical ones. |
| E2 #10 (e2q48) | Which two are true of drift in data profiling? Each correct answer is a complete solution. | No scenario: two true statements about drift in data profiling. |
| E2 #13 (e2q14) | For each statement about scaling ML on Databricks, select Yes if it is true. | No scenario: statements about scaling ML on Databricks. |
| E2 #17 (e2q32) | When should unit tests for the feature engineering code run? | No scenario: A, B and D are plainly wrong triggers for unit tests. |
| E2 #18 (e2q36) | Which two ML assets can a Declarative Automation Bundle declare as resources so each targe | No scenario: asks which ML assets a bundle can declare. |
| E2 #21 (e2q35) | How does Databricks recommend separating dev, staging and prod data and models in one meta | No scenario: asks how environments are separated in one metastore. |
| E2 #33 (e2q38) | Which access should data scientists ideally have to the prod catalog? | No scenario: asks which access data scientists should have to prod. |
| E2 #34 (e2q1) | In Spark ML, what does calling `fit()` on a `Pipeline` return? | No scenario: asks what Pipeline.fit() returns, a Spark ML basic that a candidate below this level already knows. |
| E2 #37 (e2q28) | Which Databricks feature orchestrates the feature, training, validation and inference pipe | No scenario: only Lakeflow Jobs is an orchestrator among A-D. |
| E2 #40 (e2q31) | Functions live in one notebook and their tests in another that uses `%run`. What is a draw | No scenario: asks the drawback of notebook-defined functions with %run. Same fact as E1 #48 (e1q31): keep functions and tests in Python files, not notebooks. |
| E2 #42 (e2q47) | In the profile metrics table, what does `column_name = ':table'` mean? | No scenario: asks what column_name = ':table' means in the metrics table; a side detail. |
| E2 #46 (e2q27) | Which check belongs in model validation before a version receives the Challenger alias? | No scenario: A, C and D are irrelevant checks, so only slice performance is plausible. |
| E2 #48 (e2q30) | Which privileges does a reviewer need to approve a model version in a deployment job? | No scenario: asks which privileges a reviewer needs to approve a version. |
| E2 #58 (e2q59) | For each statement about deploying custom models, select Yes if it is true. | No scenario: statements about deploying custom models. |
| E3 #1 (e3q28) | In the recommended Git flow, what updates the production jobs? | No scenario: asks what updates production jobs in the recommended Git flow. |
| E3 #7 (e3q38) | Which three parts make up a project created from MLOps Stacks? | No scenario: asks the three components of an MLOps Stacks project. |
| E3 #8 (e3q9) | How do pandas Function APIs differ from Series-to-Series pandas UDFs? | No scenario: asks how pandas Function APIs differ from Series UDFs. |
| E3 #10 (e3q30) | Why should a deployment job keep its maximum concurrent runs at 1? | No scenario: asks why a deployment job keeps max concurrent runs at 1; acceptable recall because it is a documented setting that drives job configuration. |
| E3 #14 (e3q32) | Which part of serving is tested in staging, according to the recommended workflow? | No scenario: asks which part of serving is tested in staging. |
| E3 #15 (e3q50) | Which privileges are needed on the target schema to enable an inference table? | No scenario: asks which privileges are needed to enable an inference table. |
| E3 #31 (e3q59) | In MLflow on Databricks, where are models registered by default in recent versions? | No scenario: asks where models are registered by default. |
| E3 #43 (e3q47) | Where can a SQL alert on a drift metric send its notification? | No scenario: asks which destinations a SQL alert supports; a side detail of alerting. |
| E3 #47 (e3q26) | For each statement about point-in-time lookups, select Yes if it is true. | No scenario: statements about point-in-time lookups. |
| E3 #56 (e3q31) | Which test framework does Databricks recommend for Python unit tests? | No scenario: asks the recommended Python test framework; A, C and D are other languages, so pytest falls out without Databricks knowledge. |
| E3 #58 (e3q21) | How many timestamp keys can a time series feature table have? | No scenario: asks how many timestamp keys a time series table has. |
| E4 #2 (e4q3) | A `TrainValidationSplit` has `trainRatio=0.8`. What does it do with the data? | No scenario: asks what trainRatio=0.8 does. |
| E4 #3 (e4q49) | For how long does the Serving UI show endpoint health metrics by default? | No scenario: asks the default range of the Serving UI health charts (14 days, as monitor-diagnose-endpoints says); a number that drives no decision. |
| E4 #6 (e4q58) | Which REST call creates a new serving endpoint? | No scenario: asks which REST call creates an endpoint; a side detail of deployment. |
| E4 #7 (e4q43) | In the drift metrics table, which column tells baseline drift apart from consecutive drift | No scenario: asks which drift-table column distinguishes baseline from consecutive drift; a column name. |
| E4 #9 (e4q53) | Why is a canary rollout safer than replacing a model for all users at once? | No scenario: A, B and C are false claims, and D restates what a canary is. |
| E4 #10 (e4q31) | How are SQL functions tested in the approach Databricks describes? | No scenario: asks how SQL functions are tested; A, B and D are other languages. |
| E4 #11 (e4q41) | Which is a valid reason for a triggered retraining rather than waiting for the schedule? | No scenario: A, C and D are irrelevant events, so only a drift alert is plausible. |
| E4 #14 (e4q32) | Which system can run unit tests automatically on every code change? | No scenario: a CI system running tests is basic; A, C and D are unrelated to running tests. |
| E4 #21 (e4q42) | Which distance is computed for categorical columns and equals half the sum of absolute dif | No scenario: asks which categorical distance equals half the sum of absolute differences; acceptable recall because the definition identifies the statistic. |
| E4 #24 (e4q56) | Which Databricks SDK call creates a serving endpoint? | No scenario: B, C and D create other resources, so serving_endpoints.create falls out without product knowledge. |
| E4 #26 (e4q19) | Why is a custom pyfunc preferred over pre-processing in the caller for serving? | No scenario: asks why a pyfunc beats caller pre-processing. Same decision as E1 #58 (e1q18): put the logic in the model so every path runs identical code. |
| E4 #27 (e4q1) | Which of these Spark ML stages is an estimator that must be fitted before it can transform | No scenario: asks which Spark ML stage is an estimator. |
| E4 #28 (e4q17) | Which method of a custom `PythonModel` runs on every scoring call? | No scenario: asks which PythonModel method runs per call. Same fact as E1 #32 (e1q17): load_context runs once, predict per call. |
| E4 #29 (e4q35) | Which environment's assets are usually temporary in the recommended workflow? | No scenario: asks which environment's assets are temporary. |
| E4 #30 (e4q28) | Which lifecycle activity maps to MLflow experiments and runs on Databricks? | No scenario: B is the only tracking option; A, C and D name other lifecycle activities. |
| E4 #31 (e4q30) | How can a Challenger be compared online, after offline validation? | No scenario: asks how a Challenger is compared online. |
| E4 #33 (e4q23) | Which data types can a time series feature table's timestamp key use? | No scenario: asks the data types of a timestamp key. |
| E4 #34 (e4q51) | Which monitoring pipeline component needs delayed ground-truth labels? | No scenario: asks which monitoring component needs delayed labels. |
| E4 #36 (e4q14) | For each statement about pandas Function APIs, select Yes if it is true. | No scenario: statements about pandas Function APIs. Statements 1 and 3 repeat E3 #8 (e3q9) and statement 2 repeats E1 #25 (e1q9). |
| E4 #39 (e4q26) | Which two statements about point-in-time lookups are true? Each correct answer is a comple | No scenario: two true statements about point-in-time lookups. The lookback_window offline-only fact repeats E1 #21 (e1q26) statement 3. |
| E4 #43 (e4q2) | How do you measure a fitted Spark ML model on a held-out test DataFrame? | No scenario: asks how to measure a fitted Spark ML model on a test set. |
| E4 #47 (e4q57) | What is the CPU deployment timeout for a custom model endpoint? | No scenario: asks the CPU deployment timeout (30 minutes); a limit that drives no decision. The key is unchecked: the custom-models and limits pages do not state it. |
| E4 #48 (e4q29) | A reviewer clicks Approve on a model version in the deployment job sidebar. What happens? | No scenario: asks what Approve does in a deployment job. |
| E4 #50 (e4q11) | What does horizontal scaling mean for an ML training workload? | No scenario: definition of horizontal scaling, which a candidate below this level already knows. |
| E4 #52 (e4q25) | Which runtime and catalog setup is required for on-demand features? | No scenario: asks the runtime and catalog requirement for on-demand features. |
| E4 #54 (e4q37) | Which command checks a bundle's configuration before deploying it? | No scenario: asks which command validates a bundle. |
| E4 #55 (e4q48) | For each statement about data profiling output, select Yes if it is true. | No scenario: statements about data profiling output. |
| E4 #56 (e4q46) | What is the smallest time window granularity data profiling offers? | No scenario: asks the smallest profile granularity; a number that drives no decision. |
| E5 #3 (e5q22) | How are new Online Feature Stores provisioned on Databricks today? | No scenario: asks what backs new Online Feature Stores. Same fact as E1 #21 (e1q26) statement 1: new online stores are Lakebase-backed. |
| E5 #5 (e5q56) | Which GPU workload type does not support autoscaling or scale to zero? | No scenario: asks which GPU workload type lacks autoscaling; a side detail (create-manage-serving-endpoints says GPU_XLARGE does not support it). |
| E5 #6 (e5q52) | Which statement about endpoint health metrics is true? | No scenario: asks what health metrics show. Same fact as E1 #17 (e1q49): health metrics are infrastructure signals, not quality. |
| E5 #10 (e5q10) | In data-parallel training, what does each worker hold? | No scenario: asks what each worker holds in data-parallel training. |
| E5 #11 (e5q11) | What limits vertical scaling of an ML workload? | No scenario: the ceiling on scaling up is the largest machine, which common sense gives; B-D are unrelated. |
| E5 #12 (e5q29) | How does a deployment job recognise its approval task? | No scenario: asks how a deployment job identifies its approval task; a naming rule. |
| E5 #17 (e5q53) | What is the main cost of a blue-green deployment? | No scenario: asks the main cost of blue-green deployment. |
| E5 #18 (e5q24) | Where is a FeatureSpec stored? | No scenario: asks where a FeatureSpec is stored. |
| E5 #25 (e5q3) | A Spark ML classifier is created with default settings. Which input columns does it expect | No scenario: default column names of a Spark ML classifier are a foundational fact; A, B and D are invented names. |
| E5 #29 (e5q38) | In which catalog should the production model be registered by the production training job? | No scenario: a prod job registering into the prod catalog is common sense, and the stem echoes the key. |
| E5 #32 (e5q58) | Which input format does Databricks recommend for tabular requests to custom model endpoint | No scenario: asks which request key is recommended for tables. |
| E5 #33 (e5q32) | A pull request's unit tests fail. What should happen in the recommended workflow? | No scenario: A, C and D defeat the gate. Same fact as E2 #17 (e2q32): failing unit tests reject the pull request. |
| E5 #36 (e5q26) | For each statement about Feature Serving endpoints, select Yes if it is true. | No scenario: statements about Feature Serving endpoints. |
| E5 #38 (e5q12) | Why does `MlflowStorage` batch its writes to the tracking server? | No scenario: asks why MlflowStorage batches writes. |
| E5 #41 (e5q30) | Which two checks belong in model validation before a version becomes Challenger? Each corr | No scenario: A, B and D are irrelevant. Same fact as E2 #46 (e2q27): validation checks metadata and compliance as well as slice performance. |
| E5 #43 (e5q7) | Which statement about Spark ML pipelines is true? | No scenario: a fitted PipelineModel is a transformer, a Spark ML basic. Same fact as E2 #34 (e2q1). |
| E5 #44 (e5q44) | What should a baseline table for an inference profile ideally contain? | No scenario: asks what a baseline table should contain. |
| E5 #47 (e5q48) | Which two are true of creating a data profile with the current API? Each correct answer is | No scenario: two true statements about creating a data profile. |
| E5 #53 (e5q28) | Who owns the production catalog and release process in the recommended workflow? | No scenario: asks who owns the production catalog and release process. |
| E5 #56 (e5q19) | What does a custom `PythonModel.predict` receive when the endpoint gets a `dataframe_split | No scenario: asks what type predict receives for a dataframe_split request. |
| E6 #3 (e6q26) | A feature table is dropped with `fe.drop_table`. What about its copy in the online store? | No scenario: asks what happens to the online copy when a feature table is dropped. |
| E6 #4 (e6q44) | Which setting tells an inference profile which quality metrics to compute? | No scenario: asks which profile setting selects quality metrics. |
| E6 #5 (e6q29) | Which pipelines load the Champion model in the recommended production setup? | No scenario: only inference pipelines use a model among A-D. |
| E6 #9 (e6q47) | In the profile metrics table, how are baseline statistics told apart from statistics on th | No scenario: asks which profile-metrics column separates baseline from input statistics; a column name. |
| E6 #10 (e6q30) | In deploy-code promotion, what do CI tests in staging usually run on? | No scenario: asks what staging CI tests run on. Same trade-off as E2 #2 (e2q33): staging uses a sample of production-like data to trade fidelity for cost. |
| E6 #11 (e6q20) | A time series feature table should receive new rows from a stream. Is that supported? | No scenario: asks whether a time series feature table supports streaming writes. |
| E6 #13 (e6q52) | Which two belong to the logging and model performance parts of a monitoring pipeline? Each | No scenario: A, C and E are not monitoring tasks, so B and D fall without product knowledge. |
| E6 #16 (e6q34) | A notebook runs pytest. Which call matches the documented pattern? | No scenario: asks which pytest.main call matches the documented pattern; syntax recall. |
| E6 #17 (e6q9) | How does TorchDistributor run PyTorch training on a cluster? | No scenario: asks how TorchDistributor runs training. |
| E6 #21 (e6q59) | Which name format registers a custom model in Unity Catalog? | No scenario: Unity Catalog models use three-level names, a basic fact for this level. |
| E6 #27 (e6q35) | Where are the dev, staging and prod deployment settings of a bundle defined? | No scenario: asks where per-environment settings live. Same fact as E1 #20 (e1q37): targets in databricks.yml hold per-environment values. |
| E6 #29 (e6q32) | Which of these is not a unit test of ML code? | No scenario: asks which test is not a unit test. |
| E6 #30 (e6q12) | Which DeepSpeed capability helps train models limited by GPU memory? | No scenario: asks what DeepSpeed offers. Same fact as E3 #35 (e3q12): DeepSpeed targets memory-bound models. |
| E6 #34 (e6q56) | With `client = get_deploy_client("databricks")`, which call scores a serving endpoint from | No scenario: asks which call scores a serving endpoint with the deployments client. |
| E6 #35 (e6q7) | Which statement about `StandardScaler` in Spark ML is true? | No scenario: asks which statement about StandardScaler is true. Same concept as E4 #27 (e4q1): estimators are fitted before they transform. |
| E6 #36 (e6q54) | Where in the Serving UI do you change traffic percentages between served models? | No scenario: asks where traffic percentages change. Same fact as E1 #41 (e1q55): update the endpoint configuration. |
| E6 #38 (e6q10) | In Optuna, what is the difference between `n_trials` and `n_jobs` in `optimize()`? | No scenario: asks the difference between n_trials and n_jobs. |
| E6 #42 (e6q18) | What does logging an `input_example` with a custom model give you? | No scenario: asks what an input_example gives. |
| E6 #44 (e6q27) | Which Databricks feature provides model versioning, aliases, grants and lineage? | No scenario: A, B and D are monitoring, orchestration and AutoML, so Unity Catalog falls out. |
| E6 #46 (e6q50) | How can service logs be kept outside the Serving UI for later analysis? | No scenario: asks how service logs can be kept outside the UI. |
| E6 #49 (e6q31) | What is an advantage of keeping a function and its tests in the same notebook? | No scenario: asks the advantage of function and tests in one notebook. Same topic as E1 #48 (e1q31): notebooks versus Python files for functions and tests. |
| E6 #50 (e6q36) | How is the YAML for bundle resources such as jobs and experiments structured? | No scenario: asks how bundle resource YAML is structured. |
| E6 #53 (e6q48) | For each statement about drift statistics, select Yes if it is true. | No scenario: statements about drift statistics. |
| E6 #59 (e6q40) | Which comparison is fair when selecting between Champion and Challenger after retraining? | No scenario: asks which comparison is fair. Same decision as E1 #16 (e1q41): compare both models on the same data and metric. |
| E7 #1 (e7q37) | What must be enabled on the target workspace before using MLOps Stacks? | No scenario: asks what must be enabled before using MLOps Stacks. Option D names Delta Sharing, which docs.databricks.com/aws/en/delta-sharing now titles OpenSharing. |
| E7 #2 (e7q59) | What kind of code can a custom pyfunc model on Model Serving run? | No scenario: custom pyfunc models run arbitrary Python; B, C and D are implausible restrictions. |
| E7 #3 (e7q23) | Without extra settings, which publish mode does `fe.publish_table` use? | No scenario: asks the default publish mode of publish_table (TRIGGERED, per the online feature store page); a default. |
| E7 #10 (e7q31) | What is a benefit of keeping functions and tests in files outside notebooks? | No scenario: asks the benefit of tests in files outside notebooks. Same topic as E1 #48 (e1q31): Python files are reusable and testable outside notebooks. |
| E7 #13 (e7q26) | For each statement about Feature Serving, select Yes if it is true. | No scenario: statements about Feature Serving. |
| E7 #14 (e7q56) | Which served entity setting controls concurrency (Small, Medium, Large)? | No scenario: asks which served entity setting sets concurrency. |
| E7 #17 (e7q25) | What does `fe.write_table` return when given a streaming DataFrame? | No scenario: asks what fe.write_table returns for a streaming DataFrame. |
| E7 #21 (e7q27) | Which Databricks capability maps to the monitoring stage of the model lifecycle? | No scenario: only Data profiling is a monitoring capability. Option B names Delta Sharing, now called OpenSharing at docs.databricks.com/aws/en/delta-sharing. |
| E7 #22 (e7q14) | What can `mapInPandas` return compared with the input batch? | No scenario: asks what mapInPandas can return. |
| E7 #28 (e7q12) | With `MlflowStorage`, how is an Optuna study tied to MLflow? | No scenario: asks how MlflowStorage ties an Optuna study to MLflow. |
| E7 #32 (e7q53) | How does a canary rollout differ from a blue-green switch? | No scenario: asks how canary differs from blue-green. Same concept as E1 #39 (e1q53): canary shifts traffic gradually. |
| E7 #33 (e7q42) | What does the KS statistic measure between two numeric samples? | No scenario: asks what the KS statistic measures. |
| E7 #34 (e7q47) | Where are aggregate and derived custom metrics stored? | No scenario: asks where aggregate and derived metrics are stored. |
| E7 #35 (e7q29) | What starts the CI unit tests in the recommended Git flow? | No scenario: asks what starts CI unit tests. Same fact as E2 #17 (e2q32): unit tests run on every pull request. |
| E7 #38 (e7q28) | How can a deployment job be connected to a registered model programmatically? | No scenario: asks how to connect a deployment job to a model programmatically. |
| E7 #41 (e7q3) | How do you add `regParam` values 0.01, 0.1 and 1.0 to a Spark ML search? | No scenario: asks how to add regParam values to a search. |
| E7 #42 (e7q52) | Is enabling inference tables free? | No scenario: asks whether inference tables are free; common sense says a logging feature is billed. |
| E7 #46 (e7q51) | Which two tools can receive exported serving endpoint health metrics? Each correct answer  | No scenario: asks where health metrics can be exported. Same fact as E2 #59 (e2q49): Prometheus and Datadog. |
| E7 #47 (e7q36) | In which environment are real-time serving endpoints first created and tested? | No scenario: asks where endpoints are first tested. Same fact as E3 #14 (e3q32): staging creates and tests real-time endpoints. |
| E7 #49 (e7q55) | Which traffic split is invalid on a Model Serving endpoint? | No scenario: asks which traffic split is invalid. Same fact as E1 #1 (e1q54): percentages must be whole numbers summing to 100. |
| E7 #54 (e7q48) | Which two are custom metric types in data profiling? Each correct answer is a complete sol | No scenario: asks which two are custom metric types. |
| E7 #55 (e7q33) | Which data source is right for running unit tests? | No scenario: B and D are risky production data. Same fact as E1 #7 (e1q34): unit tests use fake data close to production. |
| E7 #56 (e7q22) | Which capacity values can `fe.create_online_store` use? | No scenario: asks the capacity values of create_online_store; a list of constants that drives no decision. |
| E7 #57 (e7q41) | What is a downside of retraining on every drift alert without checks? | No scenario: A, B and D are unrelated claims. Same decision as E2 #5 (e2q40): retraining on noisy alerts wastes resources. |
| E7 #58 (e7q39) | Which component can promote a Challenger to Champion automatically after it passes checks? | No scenario: only the deployment pipeline among A-D can change an alias. |
| E8 #4 (e8q7) | When is Spark ML the better choice than a single-node library for training? | No scenario: asks when Spark ML beats a single-node library. Same decision as E1 #10 (e1q1): Spark ML for data too big for one machine. |
| E8 #13 (e8q18) | Which object do you pass to `mlflow.pyfunc.log_model` to log a custom model class? | No scenario: asks which log_model argument takes a custom model class. |
| E8 #16 (e8q31) | Which mapping of tests to environments matches the recommended workflow? | No scenario: asks which tests run where. Same fact as E1 #12 (e1q33): unit tests on pull requests, integration tests in staging. |
| E8 #19 (e8q36) | When does CI/CD deploy the bundle to prod in the recommended flow? | No scenario: asks what triggers production deployment. Same fact as E3 #1 (e3q28): a release branch drives the prod update. |
| E8 #26 (e8q51) | Which signals together describe model health in a monitoring pipeline? | No scenario: asks which signals describe model health. Same fact as E1 #17 (e1q49): health metrics are operational, not drift or quality. |
| E8 #27 (e8q12) | Which of these is included in Databricks Runtime ML for distributed deep learning? | No scenario: asks what ships in Databricks Runtime ML. Option B names Delta Sharing, now OpenSharing at docs.databricks.com/aws/en/delta-sharing. Same fact as E2 #13 (e2q14) statement 1. |
| E8 #31 (e8q5) | Which Spark ML stage must be fitted on training data only, then reused for scoring? | No scenario: asks which stage is fitted. Same concept as E4 #27 (e4q1): estimators learn state, transformers do not. |
| E8 #33 (e8q29) | Which architecture component moves code from dev to prod? | No scenario: asks which component moves code from dev to prod. |
| E8 #38 (e8q27) | Where should data scientists explore new model ideas in the recommended setup? | No scenario: exploring ideas belongs in development; B and D are not exploration spaces. |
| E8 #42 (e8q16) | With MLflow 3, which argument names the model when calling `mlflow.pyfunc.log_model`? | No scenario: asks which argument names the model in MLflow 3. |
| E8 #43 (e8q21) | Which client automates writing computed features into Unity Catalog feature tables? | No scenario: asks which client writes feature tables. |
| E8 #44 (e8q57) | Which UI path deploys a registered custom model as an endpoint? | No scenario: Serving, Create endpoint is the only plausible UI path among A-D. |
| E8 #46 (e8q14) | For each statement about Spark and Ray on Databricks, select Yes if it is true. | No scenario: statements about Spark and Ray. Statements repeat E1 #18 (e1q14): Ray runs on the same cluster as Spark and suits compute, Spark ETL. |
| E8 #47 (e8q25) | Which two are needed before creating a Feature Serving endpoint? Each correct answer is a  | No scenario: asks what is needed before creating a Feature Serving endpoint. |
| E8 #56 (e8q48) | For each statement about data profiling alerts, select Yes if it is true. | No scenario: statements about data profiling alerts. Statement 3 repeats E3 #43 (e3q47): alerts can notify through webhooks, Slack and more. |
| E8 #57 (e8q55) | Mirrored (shadow) traffic is sent to a new deployment. What do clients receive? | No scenario: asks what clients receive from mirrored traffic. Same fact as E2 #25 (e2q53): shadow traffic never returns the new model's answers. |

## Possibly stale facts (4)

Product names, defaults or limits that may have changed; recheck the source.

| Question | Stem | Note |
| --- | --- | --- |
| E6 #48 (e6q8) | A retailer forecasts sales at store, region and national levels with many independent comp | Same decision as E1 #40 (e1q10): choose Ray for task-parallel compute. Option A names Delta Live, the older name of Lakeflow Spark Declarative Pipelines. |
| E7 #1 (e7q37) | What must be enabled on the target workspace before using MLOps Stacks? | No scenario: asks what must be enabled before using MLOps Stacks. Option D names Delta Sharing, which docs.databricks.com/aws/en/delta-sharing now titles OpenSharing. |
| E7 #21 (e7q27) | Which Databricks capability maps to the monitoring stage of the model lifecycle? | No scenario: only Data profiling is a monitoring capability. Option B names Delta Sharing, now called OpenSharing at docs.databricks.com/aws/en/delta-sharing. |
| E8 #27 (e8q12) | Which of these is included in Databricks Runtime ML for distributed deep learning? | No scenario: asks what ships in Databricks Runtime ML. Option B names Delta Sharing, now OpenSharing at docs.databricks.com/aws/en/delta-sharing. Same fact as E2 #13 (e2q14) statement 1. |

## Giveaways (50)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #7 (e1q34) | What data should unit tests for feature functions use? | No scenario; fake non-production data is common sense, and A-C fall without product knowledge. |
| E1 #42 (e1q39) | What does Databricks recommend as the starting point for retraining a production model? | No scenario: asks the recommended starting point for retraining; A, B and D fall without product knowledge. |
| E2 #3 (e2q34) | An integration test should prove the deployed endpoint works. What should its last step do | A, B and D are not tests of a deployed endpoint, so the key falls without product knowledge. |
| E2 #17 (e2q32) | When should unit tests for the feature engineering code run? | No scenario: A, B and D are plainly wrong triggers for unit tests. |
| E2 #37 (e2q28) | Which Databricks feature orchestrates the feature, training, validation and inference pipe | No scenario: only Lakeflow Jobs is an orchestrator among A-D. |
| E2 #46 (e2q27) | Which check belongs in model validation before a version receives the Challenger alias? | No scenario: A, C and D are irrelevant checks, so only slice performance is plausible. |
| E3 #13 (e3q25) | Customer aggregates change once a day. How does Databricks recommend keeping the feature t | A, B and C are poor practices for a daily-changing table, so a reader without product knowledge picks D. |
| E3 #17 (e3q33) | A function `spend_ratio(spend, visits)` divides two columns. Which unit test adds the most | A, C and D are not behaviour tests of the function, so B falls out without product knowledge. |
| E3 #20 (e3q29) | A deployment job runs with the model owner's credentials. What does Databricks recommend a | B, C and D are plainly poor owners; only the least-privilege service principal is reasonable. |
| E3 #36 (e3q54) | During a canary at 10%, what should the team watch before raising the share? | A, B and C are irrelevant to a canary decision, so D falls without product knowledge. |
| E3 #38 (e3q37) | Which identity should the CI system use to deploy ML bundles to prod? | A, C and D are plainly poor identities for CI; only the service principal is plausible. |
| E3 #56 (e3q31) | Which test framework does Databricks recommend for Python unit tests? | No scenario: asks the recommended Python test framework; A, C and D are other languages, so pytest falls out without Databricks knowledge. |
| E4 #5 (e4q39) | A retraining job logs 40 candidate runs to an experiment. How should it pick the best one  | A, C and D (most params, largest file, latest start) are not ways to pick the best model, so B falls without product knowledge. |
| E4 #9 (e4q53) | Why is a canary rollout safer than replacing a model for all users at once? | No scenario: A, B and C are false claims, and D restates what a canary is. |
| E4 #11 (e4q41) | Which is a valid reason for a triggered retraining rather than waiting for the schedule? | No scenario: A, C and D are irrelevant events, so only a drift alert is plausible. |
| E4 #14 (e4q32) | Which system can run unit tests automatically on every code change? | No scenario: a CI system running tests is basic; A, C and D are unrelated to running tests. |
| E4 #24 (e4q56) | Which Databricks SDK call creates a serving endpoint? | No scenario: B, C and D create other resources, so serving_endpoints.create falls out without product knowledge. |
| E4 #30 (e4q28) | Which lifecycle activity maps to MLflow experiments and runs on Databricks? | No scenario: B is the only tracking option; A, C and D name other lifecycle activities. |
| E5 #4 (e5q5) | `CrossValidator` uses a `RegressionEvaluator` with `rmse`. How does it pick the best model | A, C and D are not selection criteria; D picks the highest error, which contradicts the stem's RMSE. |
| E5 #7 (e5q39) | What code should a scheduled retraining job run? | B, C and D are untested or unreleased code, so A falls without product knowledge. |
| E5 #11 (e5q11) | What limits vertical scaling of an ML workload? | No scenario: the ceiling on scaling up is the largest machine, which common sense gives; B-D are unrelated. |
| E5 #21 (e5q41) | A Challenger wins overall but loses badly on one region. What should promotion logic consi | Same fact as E2 #46 (e2q27): validate performance on data slices before promotion. B and D are irrelevant, and the stem hints at slices ("loses badly on one region"). |
| E5 #25 (e5q3) | A Spark ML classifier is created with default settings. Which input columns does it expect | No scenario: default column names of a Spark ML classifier are a foundational fact; A, B and D are invented names. |
| E5 #29 (e5q38) | In which catalog should the production model be registered by the production training job? | No scenario: a prod job registering into the prod catalog is common sense, and the stem echoes the key. |
| E5 #33 (e5q32) | A pull request's unit tests fail. What should happen in the recommended workflow? | No scenario: A, C and D defeat the gate. Same fact as E2 #17 (e2q32): failing unit tests reject the pull request. |
| E5 #41 (e5q30) | Which two checks belong in model validation before a version becomes Challenger? Each corr | No scenario: A, B and D are irrelevant. Same fact as E2 #46 (e2q27): validation checks metadata and compliance as well as slice performance. |
| E5 #45 (e5q27) | A model version fails validation because a required documentation tag is missing. What sho | A, C and D are not sensible reactions, so B falls without product knowledge. |
| E5 #46 (e5q57) | A custom model needs a private Python wheel at serving time. What should the team do? | A, B and C cannot install a library at serving time, so D falls without product knowledge. |
| E5 #49 (e5q34) | An integration test creates a temporary serving endpoint in staging. What should happen af | A, B and D (promote, keep running, route prod traffic) are poor practice for a test endpoint. |
| E6 #5 (e6q29) | Which pipelines load the Champion model in the recommended production setup? | No scenario: only inference pipelines use a model among A-D. |
| E6 #6 (e6q53) | A model serves 50,000 requests per second. Which rollout limits risk best? | A, C and D (outage, all at once, no fallback) are plainly risky, so B falls without product knowledge. |
| E6 #13 (e6q52) | Which two belong to the logging and model performance parts of a monitoring pipeline? Each | No scenario: A, C and E are not monitoring tasks, so B and D fall without product knowledge. |
| E6 #33 (e6q25) | Teams in three workspaces on the same metastore need the same customer features. What shou | B, C and D (CSV exports, recomputing, copies) are plainly worse, so one shared table falls out without product knowledge. |
| E6 #44 (e6q27) | Which Databricks feature provides model versioning, aliases, grants and lineage? | No scenario: A, B and D are monitoring, orchestration and AutoML, so Unity Catalog falls out. |
| E6 #58 (e6q58) | A custom model calls an external API that needs a key. How should the key reach the model  | A, B and C expose or leak the key, so endpoint secrets fall out without product knowledge. |
| E7 #2 (e7q59) | What kind of code can a custom pyfunc model on Model Serving run? | No scenario: custom pyfunc models run arbitrary Python; B, C and D are implausible restrictions. |
| E7 #6 (e7q38) | Which authentication should CI/CD use to deploy bundles automatically? | Same decision as E3 #38 (e3q37): automation authenticates as a service principal via OAuth M2M. C and D are plainly insecure. |
| E7 #9 (e7q6) | Two classes are roughly balanced (48% and 52%). Which `BinaryClassificationEvaluator` metr | A, C and D are regression and clustering metrics, so B falls without product knowledge. |
| E7 #21 (e7q27) | Which Databricks capability maps to the monitoring stage of the model lifecycle? | No scenario: only Data profiling is a monitoring capability. Option B names Delta Sharing, now called OpenSharing at docs.databricks.com/aws/en/delta-sharing. |
| E7 #55 (e7q33) | Which data source is right for running unit tests? | No scenario: B and D are risky production data. Same fact as E1 #7 (e1q34): unit tests use fake data close to production. |
| E7 #57 (e7q41) | What is a downside of retraining on every drift alert without checks? | No scenario: A, B and D are unrelated claims. Same decision as E2 #5 (e2q40): retraining on noisy alerts wastes resources. |
| E7 #58 (e7q39) | Which component can promote a Challenger to Champion automatically after it passes checks? | No scenario: only the deployment pipeline among A-D can change an alias. |
| E8 #3 (e8q50) | Which endpoint health metric best shows that callers receive failures? | Error rate is the obvious failure signal; the stem echoes "failures", and A-C are load and volume metrics. |
| E8 #21 (e8q40) | A team retrains weekly. How should they implement this? | A scheduled job for weekly retraining is common sense and B-D fall without product knowledge. Same fact as E1 #42 (e1q39): scheduled retraining is the starting point. |
| E8 #22 (e8q58) | A REST client calls an endpoint. Which header carries authentication? | An HTTP Authorization bearer header is general REST knowledge, and A, B and D are not authentication headers. |
| E8 #24 (e8q38) | A bundle should create a training job, an experiment and a registered model together. Wher | A, C and D are not places to declare bundle resources, so B falls without product knowledge. |
| E8 #30 (e8q33) | An integration test in staging reads data. Which catalog should it use? | A staging test reading staging data is common sense, and the stem repeats "staging". |
| E8 #38 (e8q27) | Where should data scientists explore new model ideas in the recommended setup? | No scenario: exploring ideas belongs in development; B and D are not exploration spaces. |
| E8 #44 (e8q57) | Which UI path deploys a registered custom model as an endpoint? | No scenario: Serving, Create endpoint is the only plausible UI path among A-D. |
| E8 #49 (e8q39) | What is a robust strategy for picking the model to promote after retraining? | B, C and D are not quality criteria. Same decision as E3 #37 (e3q40): promote only when the Challenger beats the Champion by a margin on the same data. |

## Other notes (1)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).

| Question | Stem | Note |
| --- | --- | --- |
| E5 #59 (e5q50) | An endpoint gets 40 queries per second, and each takes 0.05 s. Roughly what provisioned co | rationale: the why line gives 40 x 0.05 = 2, but create-manage-serving-endpoints says provisioned concurrency comes in multiples of 4 on CPU, so the smallest valid setting is 4. |

## Near-duplicate check (21 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E2Q4 (e2q17) ~ E4Q37 (e4q16) | 0.00 | 1.00 |
| E2Q14 (e2q57) ~ E5Q32 (e5q58) | 0.00 | 1.00 |
| E4Q29 (e4q35) ~ E7Q47 (e7q36) | 0.00 | 1.00 |
| E2Q19 (e2q26) ~ E8Q12 (e8q24) | 0.03 | 0.75 |
| E1Q37 (e1q45) ~ E3Q16 (e3q45) | 0.03 | 0.60 |
| E1Q37 (e1q45) ~ E8Q37 (e8q45) | 0.03 | 0.60 |
| E1Q40 (e1q10) ~ E3Q42 (e3q11) | 0.00 | 0.60 |
| E1Q40 (e1q10) ~ E6Q48 (e6q8) | 0.05 | 0.60 |
| E1Q46 (e1q47) ~ E2Q50 (e2q46) | 0.00 | 0.60 |
| E1Q50 (e1q35) ~ E8Q7 (e8q35) | 0.00 | 0.60 |
| E2Q25 (e2q53) ~ E3Q33 (e3q53) | 0.03 | 0.60 |
| E2Q36 (e2q25) ~ E7Q3 (e7q23) | 0.04 | 0.60 |
| E2Q54 (e2q2) ~ E8Q31 (e8q5) | 0.00 | 0.60 |
| E2Q56 (e2q7) ~ E8Q28 (e8q4) | 0.03 | 0.60 |
| E3Q16 (e3q45) ~ E8Q37 (e8q45) | 0.00 | 0.60 |
| E3Q21 (e3q56) ~ E6Q8 (e6q28) | 0.12 | 0.60 |
| E3Q34 (e3q13) ~ E7Q5 (e7q11) | 0.06 | 0.60 |
| E4Q27 (e4q1) ~ E8Q31 (e8q5) | 0.04 | 0.60 |
| E4Q29 (e4q35) ~ E8Q38 (e8q27) | 0.06 | 0.60 |
| E5Q29 (e5q38) ~ E8Q30 (e8q33) | 0.05 | 0.60 |
| E7Q47 (e7q36) ~ E8Q38 (e8q27) | 0.00 | 0.60 |
