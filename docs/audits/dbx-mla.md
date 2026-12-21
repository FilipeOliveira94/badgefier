# Question audit: ML Assoc (dbx-mla)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://www.databricks.com/learn/certification/machine-learning-associate). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 360 questions in 8 exams. Regenerate with `python3 tools/audit.py report dbx-mla` after editing `dbx-mla.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 45 | 11 | 33 | 1 | 0 | 1.78 | 1.84 | 9 | 14 |
| 2 | 45 | 13 | 30 | 2 | 0 | 1.76 | 1.82 | 9 | 16 |
| 3 | 45 | 19 | 25 | 1 | 0 | 1.60 | 1.78 | 12 | 21 |
| 4 | 45 | 24 | 20 | 1 | 0 | 1.49 | 1.69 | 15 | 25 |
| 5 | 45 | 31 | 14 | 0 | 0 | 1.31 | 1.58 | 19 | 30 |
| 6 | 45 | 31 | 14 | 0 | 0 | 1.31 | 1.40 | 27 | 42 |
| 7 | 45 | 34 | 10 | 1 | 0 | 1.27 | 1.40 | 28 | 41 |
| 8 | 45 | 31 | 14 | 0 | 0 | 1.31 | 1.38 | 28 | 40 |
| All | 360 | 194 | 160 | 6 | 0 | 1.48 | 1.61 | 147 | 229 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Databricks Machine Learning | 128 | 1.42 | 2.33 | 2% |
| 2 Data Processing | 72 | 1.54 | 1.88 | 0% |
| 3 Model Development | 112 | 1.53 | 2.40 | 3% |
| 4 Model Deployment and Monitoring | 48 | 1.42 | 1.54 | 2% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (1)

More than one option is defensible, or the stem leaves out a deciding fact.

| Question | Stem | Note |
| --- | --- | --- |
| E3 #41 (e3q16) | Staging and prod are separate catalogs. You must promote a validated version from `staging | C (mlflow.register_model on the run) also promotes the model without retraining, and its own why line says it is possible; the stem names no criterion (such as keeping the version link) that rules it out. |

## Duplicates (98)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #1 (e2q17) | Which statistics does `df.describe()` return that `df.summary()` also returns, while `summ | No scenario: asks what summary() adds to describe(). Same fact as E1 #15 (e1q17): summary() adds the quartiles. |
| E3 #19 (e3q3) | In production, the inference job loads the model by the alias `@Champion`. What is the mai | Same decision as E1 #37 (e1q15): move the Champion alias so a job that loads by alias deploys a new version with no code change. |
| E3 #22 (e3q30) | Which statement about a Spark ML Pipeline is correct? | No scenario: asks which statement about Pipeline is correct. Same fact as E1 #36 (e1q31): a Pipeline is an Estimator whose fit returns a PipelineModel. |
| E3 #28 (e3q25) | When is one-hot encoding usually unnecessary? | No scenario: asks when one-hot encoding is unnecessary. Same decision as E1 #21 (e1q24): tree models take indexed categories, linear models need one-hot. |
| E3 #32 (e3q38) | A model trained on `log1p(sales)` reports RMSE 0.21. A colleague's model on raw sales repo | Same decision as E1 #14 (e1q37): a model trained on a log target reports RMSE in log units until predictions are back-transformed. |
| E3 #33 (e3q15) | Which statement about aliases in Unity Catalog is true? | No scenario: asks which alias statement is true. Same fact as E1 #39 (e1q16) statement 2: each alias points to exactly one version. |
| E4 #8 (e4q19) | Why is the mean ± 3 standard deviations rule weak for heavily skewed data? | Same reasoning as E1 #45 (e1q18): mean and standard deviation are inflated by a skewed tail, so the 3-sigma rule is weak. |
| E4 #12 (e4q30) | Why fit a Pipeline on the training split and then call `transform` on the test split? | Same principle as E2 #29 (e2q22): fit preprocessing on the training split only and apply the fitted result to the test split. |
| E4 #17 (e4q15) | What does the workspace model registry offer that Unity Catalog models replace with aliase | No scenario: asks what UC replaces workspace stages with. Same fact as E1 #39 (e1q16) statement 3: stages are not supported in Unity Catalog, aliases and tags replace them. |
| E4 #20 (e4q34) | You want to tune a single-node XGBoost model on Databricks with trials spread across the c | Same decision as E2 #16 (e2q33): Optuna or Ray Tune replace Hyperopt for distributed tuning on current runtimes. |
| E4 #22 (e4q8) | Which two are benefits of feature tables in Unity Catalog? Each correct answer is a comple | No scenario: asks the benefits of UC feature tables. Same fact as E2 #19 (e2q8): governance and lineage across workspaces. B, D and E are not credible benefits. |
| E4 #37 (e4q29) | A company has 300 labeled examples and a fixed rule that already reaches 95% of the target | Whether ML is worth building against a rule baseline has no outline line. Same decision as E2 #37 (e2q27). B, C and D (deep learning, always beats the rule, no labels) fall without product knowledge. |
| E4 #38 (e4q21) | For each statement about comparing features, select Yes if it is true. | No scenario: statements about Pearson and chi-squared. Repeats E1 #31 (e1q20) for Pearson being linear, E1 #33 (e1q19) for chi-squared on categories and E3 #15 (e3q20) for zero correlation. |
| E4 #41 (e4q25) | Which kind of feature most often benefits from a log transform? | No scenario: asks which feature benefits from a log transform. Same fact as E1 #12 (e1q25): log suits positive right-skewed values. A, B and C fall without product knowledge. |
| E4 #44 (e4q24) | What does `OneHotEncoder` take as input in Spark ML? | No scenario: asks what OneHotEncoder takes as input. Same fact as E2 #8 (e2q23): it takes category indices from StringIndexer. |
| E5 #1 (e5q26) | Which model family is usually a strong default for tabular data with non-linear effects an | No scenario: asks which model family is a strong tabular default. Same fact as E1 #30 (e1q29): gradient-boosted trees for tabular data. A, B and C (CNN, k-means, linear) fall without product knowledge. |
| E5 #4 (e5q38) | Stakeholders want to know which features push predictions up or down across the whole cust | Same local versus global SHAP decision as E2 #24 (e2q38): a summary plot or mean absolute SHAP gives the global view. |
| E5 #11 (e5q4) | In SQL, how do you make an existing Delta table `ml.features.users` usable as a feature ta | Same fact as E1 #29 (e1q4): a primary key constraint is all a UC Delta table needs to be a feature table. |
| E5 #19 (e5q24) | Why does k-nearest neighbours need one-hot encoding for a nominal `colour` feature indexed | Same fact as E1 #21 (e1q24): index codes imply a false order or distance for nominal categories, so one-hot encoding is needed. |
| E5 #21 (e5q16) | A model version is in use as `Champion`. A colleague wants to tag it `owner=risk-team`. Wh | Same decision as E2 #2 (e2q15): a tag is metadata and does not change what is served. |
| E5 #23 (e5q35) | What is a trade-off of Bayesian search compared with random search? | No scenario: asks the trade-off of Bayesian search. Same fact as E2 #5 (e2q35): trials depend on earlier results, which limits parallelism. |
| E5 #25 (e5q40) | Which statement about streaming inference compared with batch inference is true? | No scenario: asks what streaming inference does. Same decision as E3 #24 (e3q40): streaming scores new rows as they arrive. |
| E5 #27 (e5q18) | Which statement about the IQR outlier rule is true? | No scenario: asks which statement about the IQR rule is true. Same fact as E1 #45 (e1q18): the IQR rule uses quartiles, so skew does not distort it. |
| E5 #31 (e5q25) | A model was trained on `log(price)`. What must the API do before returning a price to user | Same decision as E1 #14 (e1q37): exponentiate a log-target prediction to return to original units. B and D fall without product knowledge. |
| E5 #32 (e5q30) | You fit `StandardScaler` as part of a Pipeline. What does the fitted scaler store? | No scenario: asks what a fitted StandardScaler stores. Same principle as E2 #29 (e2q22): preprocessing statistics are learned on the training data only. |
| E5 #37 (e5q34) | A data set has only 800 rows. Why is cross-validation preferred over a single 80/20 split? | Same fact as E1 #38 (e1q35): cross-validation gives a more reliable estimate than a single split. |
| E5 #38 (e5q15) | Which two are benefits of the Unity Catalog model registry over the workspace model regist | No scenario: asks the benefits of the UC registry over the workspace registry. Same facts as E1 #39 (e1q16) (cross-workspace, no stages) and E4 #17 (e4q15). A, C and E are not credible benefits. |
| E6 #5 (e6q19) | You want to compare the distribution of `order_value` for mobile and web orders side by si | Same decision as E2 #14 (e2q20): box plots per group compare a continuous variable across categories. A, B and D fall without product knowledge. |
| E6 #9 (e6q32) | Which search tries every combination of the listed values? | No scenario: asks which search tries every combination. Same fact as E3 #7 (e3q32): grid search is exhaustive, random search samples. |
| E6 #10 (e6q39) | What is a reason to prefer SHAP over impurity-based feature importance? | No scenario: asks why prefer SHAP over impurity importance. Same fact as E1 #1 (e1q39): SHAP explains individual predictions. |
| E6 #13 (e6q10) | Which statement about Databricks Autologging is true? | No scenario: asks which Autologging statement is true. Same fact as E2 #4 (e2q11) statement 3: Autologging covers the driver only; workers need an explicit call. |
| E6 #14 (e6q30) | Which object do you save to reuse all fitted preprocessing and model steps in production? | No scenario: asks which object to save to reuse all fitted steps. Same fact as E1 #36 (e1q31): fit returns a PipelineModel holding every fitted stage. |
| E6 #15 (e6q34) | With CrossValidator, numFolds=4 and a grid of 5 x 2 values, how many models are trained du | Same calculation as E1 #44 (e1q32): grid size times numFolds gives the models trained during model selection. |
| E6 #16 (e6q15) | A new version `prod.ml.churn` v12 beat Champion in an A/B test. What is the final promotio | Same decision as E1 #37 (e1q15): move the Champion alias to the new version to promote it. |
| E6 #19 (e6q22) | Which statement about mean imputation is true? | No scenario: asks which statement about mean imputation is true. Same fact as E1 #5 (e1q22): the mean is pulled by extreme values, so skewed data takes the median. |
| E6 #22 (e6q1) | Which benefit is a main reason to choose Databricks Runtime ML over a standard runtime for | No scenario: asks why choose Databricks Runtime ML. Same decision as E1 #3 (e1q1): preinstalled, tested ML libraries. B, C and D fall without product knowledge. |
| E6 #24 (e6q9) | You need a CSV file of feature importances saved with a run. Which call fits? | Same decision as E1 #20 (e1q9): a file such as a CSV or a plot is logged with log_artifact. |
| E6 #26 (e6q2) | In the recommended workflow, what access do data scientists ideally have to production dat | No scenario: asks what access data scientists have to production data. Same fact as E4 #32 (e4q2): data scientists usually get read-only access to production. |
| E6 #27 (e6q29) | Which measure helps decide if an ML project is worth funding? | Asks what decides whether an ML project is worth funding, which no outline skill covers. Same decision as E2 #37 (e2q27): value against cost. A, B and C fall without product knowledge. |
| E6 #29 (e6q38) | You trained on `log(y)` and computed MAE on log predictions versus log labels. What is the | Same decision as E1 #14 (e1q37): metrics on a log target are in log units until predictions are back-transformed. |
| E6 #30 (e6q11) | You want the best run by lowest validation RMSE. Which `order_by` value fits `search_runs` | Same decision as E1 #24 (e1q11): find the best run with search_runs ordered by the metric. |
| E6 #33 (e6q18) | Q1 of `session_seconds` is 100 and Q3 is 300. Which value is below the lower 1.5 x IQR fen | Same calculation as E3 #12 (e3q18): the 1.5 x IQR fence from Q1 and Q3. |
| E6 #34 (e6q3) | A model takes three weeks of GPU time to train and is retrained once a year. Development c | Same decision as E2 #13 (e2q43): very costly, rare training favours deploying the trained model. |
| E6 #40 (e6q36) | Which metric is the harmonic mean of precision and recall? | No scenario: asks which metric is the harmonic mean of precision and recall. Same metric as E4 #33 (e4q36). B and C are regression metrics and fall without product knowledge. |
| E6 #41 (e6q37) | A model's accuracy is 97% on data where 97% of rows are negative. What should you check ne | Same decision as E1 #8 (e1q27): accuracy is misleading under imbalance, so check recall. A, B and D fall without product knowledge. |
| E6 #42 (e6q33) | What is the main downside of k-fold cross-validation? | No scenario: asks the downside of k-fold cross-validation. Same fact as E1 #38 (e1q35): k times the fits. B, C and D fall without product knowledge. |
| E6 #43 (e6q43) | A scoring pipeline should switch to a new model as soon as the Champion alias moves, witho | Same decision as E1 #37 (e1q15): reference the model by alias so a moved alias deploys with no code change. |
| E6 #44 (e6q17) | Which method shows the most frequent values of every column of a Spark DataFrame in a visu | Same fact as E1 #7 (e1q21): dbutils.data.summarize gives the visual per-column summary. A, B and D fall without product knowledge. |
| E7 #2 (e7q29) | Which evaluation practice is right after rebalancing training data for a rare-event model? | Same decision as E2 #17 (e2q29): resample training data only and keep the real class ratio in evaluation. C and D (training data only, drop the minority class) fall without product knowledge. |
| E7 #3 (e7q17) | What does `df.summary()` return that `df.describe()` does not? | No scenario: asks what summary() returns that describe() does not. Same fact as E1 #15 (e1q17) and E2 #1 (e2q17): summary() adds the quartiles. |
| E7 #8 (e7q31) | When is `toPandas()` an acceptable step in a training workflow? | No scenario: asks when toPandas() is acceptable. Same fact as E2 #32 (e2q31): toPandas collects all rows to the driver. |
| E7 #10 (e7q16) | Besides USE CATALOG and USE SCHEMA, which two give a job's service principal enough rights | Same fact as E2 #27 (e2q14): EXECUTE on the model (or ownership) is what loads a registered model. |
| E7 #12 (e7q10) | Autologging captured a model but no input example. Why? | Same fact as E2 #4 (e2q11) statement 2: log_input_examples is False by default in Autologging. |
| E7 #15 (e7q19) | Which pair of features would you compare with a scatter plot? | Common sense: a scatter plot needs two continuous features. Same decision as E4 #11 (e4q18). B, C and D are all categorical pairs. |
| E7 #16 (e7q36) | Which classification metric is most sensitive to confident wrong probabilities? | No scenario: asks which metric is sensitive to confident wrong probabilities. Same decision as E3 #13 (e3q36): log loss scores probabilities. A, C and D are all the hard-label metrics. |
| E7 #17 (e7q18) | A team removes rows outside 1.5 x IQR from the training data. Which data should the fences | Same principle as E2 #29 (e2q22): compute preprocessing statistics on the training split only. |
| E7 #18 (e7q24) | Which model type usually needs no one-hot encoding for a 6-value categorical feature index | No scenario: asks which model needs no one-hot encoding. Same decision as E1 #21 (e1q24): trees take indices, linear and distance models need one-hot. D is the only tree model. |
| E7 #19 (e7q23) | Why is median imputation usually better than mean imputation for `delivery_days`, which ha | Same decision as E1 #5 (e1q22): the median is robust to a long tail, so it replaces the mean for skewed data. |
| E7 #22 (e7q28) | A model is both inaccurate on training data and slow to improve. Which step can reduce bia | Same decision as E5 #6 (e5q29): more features or flexibility reduce bias. A, C and D all increase bias and fall without product knowledge. |
| E7 #24 (e7q40) | Which format is the tensor row format for endpoint requests? | No scenario: asks which format is the tensor row format. Same fact set as E1 #10 (e1q43): instances is row tensors, inputs is columnar, dataframe_split is for DataFrames. |
| E7 #25 (e7q4) | Which package provides `FeatureEngineeringClient`? | No scenario: asks which package provides FeatureEngineeringClient. Same fact as E2 #11 (e2q4). |
| E7 #27 (e7q25) | You trained a model on `log1p(units)`. Which function converts predictions back to units? | Same decision as E1 #14 (e1q37): invert the transform on predictions (here expm1 for log1p) before reporting in original units. |
| E7 #28 (e7q9) | Which statement describes a workspace experiment? | No scenario: asks which statement describes a workspace experiment. Same fact as E2 #44 (e2q9): a workspace experiment accepts runs from any notebook. |
| E7 #30 (e7q21) | Which histogram shape suggests a log transform could help? | Same fact as E1 #12 (e1q25): a long right tail is the case for a log transform. A, B and C fall without product knowledge. |
| E7 #31 (e7q45) | Which custom metric type reads data from the monitored table itself? | No scenario: asks which custom metric type reads the monitored table. Same fact as E2 #18 (e2q45): aggregate metrics read the table, derived metrics read stored aggregates. |
| E7 #33 (e7q32) | Which tuning method chooses the next hyperparameters based on earlier trial results? | No scenario: asks which tuning method uses earlier trial results. Same fact as E1 #4 (e1q33): Bayesian search learns from earlier trials. |
| E7 #35 (e7q20) | Which two methods compare two categorical features? Each correct answer is a complete solu | No scenario: asks which methods compare two categorical features. Same decision as E1 #33 (e1q19): chi-squared test on a contingency table. A, B and E are numeric or single-variable tools. |
| E7 #36 (e7q34) | Which data should never be used while choosing hyperparameters? | No scenario: asks which data must not be used while tuning. Same decision as E3 #5 (e3q35): keep the test set untouched by tuning. |
| E7 #37 (e7q43) | A team has strict separation: only the prod workspace can read production data. Training i | Same decision as E1 #34 (e1q3): when dev cannot read production data, deploy the code and train in production. |
| E7 #39 (e7q30) | What does `PipelineModel.transform(test_df)` do? | No scenario: asks what PipelineModel.transform does. Same principle as E4 #12 (e4q30): the fitted stages are applied to the test data without refitting. |
| E7 #40 (e7q35) | A grid of 3 x 3 x 2 settings is cross-validated with 3 folds. How many models are trained  | Same calculation as E1 #44 (e1q32): combinations times folds plus one refit. |
| E7 #41 (e7q33) | Which statement about `MlflowSparkStudy` is true? | No scenario: asks which statement about MlflowSparkStudy is true. Same fact as E1 #2 (e1q34): it runs Optuna trials on Spark executors. |
| E7 #43 (e7q41) | Why does Databricks advise against scale to zero for a latency-critical production endpoin | Same fact as E3 #1 (e3q42): scale to zero causes a cold start on the next request. A, B and C fall without product knowledge. |
| E7 #44 (e7q39) | For each statement about SHAP values, select Yes if it is true. | No scenario: statements about SHAP. Statements 1 and 2 repeat E1 #1 (e1q39) (local) and E2 #24 (e2q38) (global ranking). |
| E8 #1 (e8q32) | Which statement about random search versus grid search is generally true? | No scenario: asks how random search compares with grid search. Same fact as E3 #7 (e3q32): random search samples, grid search is exhaustive. |
| E8 #2 (e8q24) | Which model is LEAST likely to need one-hot encoded features? | No scenario: asks which model least needs one-hot encoding. Same decision as E1 #21 (e1q24). D is the only tree model. |
| E8 #3 (e8q18) | Which code computes the first and third quartiles of `price` with 1% relative error? | Same fact as E3 #25 (e3q19): approxQuantile returns approximate quartiles for IQR work. |
| E8 #4 (e8q6) | Why train on `training_set.load_df()` as returned, rather than adding columns from outside | Same decision as E3 #30 (e3q6): columns added after load_df are not replayed at inference, so they cause a train-serve mismatch. |
| E8 #6 (e8q33) | Which tool is no longer included in Databricks Runtime ML after 16.4 LTS? | No scenario: asks which tool is no longer in the ML runtime after 16.4 LTS. Same fact as E2 #16 (e2q33): Hyperopt is gone, Optuna or Ray Tune are recommended. |
| E8 #7 (e8q11) | You want MLflow to autolog Spark MLlib training in a serverless notebook. What is needed? | Same decision as E1 #32 (e1q12): on serverless, call mlflow.autolog() explicitly. |
| E8 #8 (e8q37) | False alarms in a fraud system cost far more than missed fraud. Which metric should guide  | Same decision as E2 #31 (e2q36): precision when false positives are costly. B and D are regression metrics and fall without product knowledge. |
| E8 #10 (e8q34) | How does `MlflowSparkStudy` help tune a single-node scikit-learn model? | No scenario: asks how MlflowSparkStudy helps tune a single-node model. Same fact as E1 #2 (e1q34): trials run on executors. |
| E8 #11 (e8q40) | A recommendation API must answer each user request in under 50 ms. Which serving approach  | Same decision as E2 #21 (e2q40): a per-request latency target calls for a real-time endpoint. A, C and D fall without product knowledge. |
| E8 #12 (e8q17) | What does `precise=True` change in `dbutils.data.summarize`? | No scenario: asks what precise=True changes. Same fact as E4 #6 (e4q17): precise=True makes most summarize statistics exact. |
| E8 #17 (e8q29) | A model has very low training error and much higher validation error. Which change is LEAS | Same diagnosis as E1 #6 (e1q28): a train-validation gap is overfitting, fixed by regularization, fewer features or more data, not more capacity. |
| E8 #18 (e8q41) | Which statement about `dataframe_records` compared with `dataframe_split` is true? | No scenario: asks how dataframe_records differs from dataframe_split. Same fact as E1 #10 (e1q43): records orientation does not guarantee column order. |
| E8 #19 (e8q12) | Which two calls log several values in one call? Each correct answer is a complete solution | No scenario: asks which calls log several values in one call. Same fact as E5 #30 (e5q10): log_params takes a dictionary. A, C and D are the singular calls. |
| E8 #22 (e8q13) | Which statement about model signatures in Unity Catalog is true? | No scenario: asks about signatures in UC. Same fact as E1 #23 (e1q14): UC requires a signature on model versions. B, C and D fall without product knowledge. |
| E8 #23 (e8q27) | Which approach handles imbalance by adjusting the cut-off rather than the data? | No scenario: asks which approach adjusts the cut-off. Same decision as E5 #41 (e5q28): threshold tuning. The key repeats the stem's word cut-off and the other three all change data. |
| E8 #24 (e8q35) | Which setting in CrossValidator controls how many parameter combinations are evaluated at  | No scenario: asks which CrossValidator setting controls concurrency. Same decision as E3 #35 (e3q34): the parallelism parameter. A, B and D are unrelated settings. |
| E8 #33 (e8q26) | Which algorithm suits predicting a probability that a customer accepts an offer, with coef | Same decision as E4 #18 (e4q26): logistic regression for an interpretable yes or no prediction. A, B and C fall without product knowledge. |
| E8 #36 (e8q14) | Which pattern keeps environments separate in the Unity Catalog model registry? | No scenario: asks which pattern separates environments in the registry. Same decision as E1 #25 (e1q2): one catalog per environment. B, C and D fall without product knowledge. |
| E8 #37 (e8q25) | For each statement about log transforms, select Yes if it is true. | No scenario: statements about log transforms. Repeats E1 #14 (e1q37) (exponentiate predictions) and E6 #1 (e6q25) (negatives). |
| E8 #38 (e8q28) | Which data type most favours deep learning over classical ML? | Common sense: unstructured audio favours deep learning, and A, B and C are all tabular. Same decision as E6 #31 (e6q28). |
| E8 #39 (e8q39) | After dropping 40 low-importance features, validation RMSE stays the same and training is  | Same decision as E2 #26 (e2q39): drop low-importance features, retrain, compare, and keep the simpler model if the metric holds. |
| E8 #40 (e8q43) | Which tool scores a feature-store model in batch when you only have the lookup keys? | Same decision as E1 #43 (e1q7): fe.score_batch scores from the keys alone. B, C and D fall without product knowledge. |
| E8 #42 (e8q19) | Which statement about removing outliers is correct? | No scenario: asks which statement about removing outliers is correct. Same decision as E3 #44 (e3q21): check whether they are errors or real events. A, B and C are absolute claims. |
| E8 #43 (e8q23) | Why is it a problem to impute missing values using statistics from the whole data set befo | Same principle as E2 #29 (e2q22): imputation statistics come from the training split only. A, C and D fall without product knowledge. |

## Off-outline questions (4)

Not tied to a skill in the official outline.

| Question | Stem | Note |
| --- | --- | --- |
| E2 #37 (e2q27) | Before building a model, a manager asks whether ML is even worth it for routing support ti | Asks whether ML is worth building at all against a business baseline, which no outline skill covers. The other three options (tune on a sample, reserve GPUs, pick the most complex model) are all labelled premature in the stem's own logic. |
| E4 #37 (e4q29) | A company has 300 labeled examples and a fixed rule that already reaches 95% of the target | Whether ML is worth building against a rule baseline has no outline line. Same decision as E2 #37 (e2q27). B, C and D (deep learning, always beats the rule, no labels) fall without product knowledge. |
| E6 #27 (e6q29) | Which measure helps decide if an ML project is worth funding? | Asks what decides whether an ML project is worth funding, which no outline skill covers. Same decision as E2 #37 (e2q27): value against cost. A, B and C fall without product knowledge. |
| E7 #5 (e7q26) | Which question checks data availability before starting an ML project? | Asks which question checks data availability before an ML project, which no outline skill covers. Common sense picks C; A, B and D (notebook theme, GPU type, layer count) are not data checks. |

## Trivial questions (20)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #11 (e1q26) | A retailer wants to predict next month's spend in dollars for each customer from tabular h | Common sense answers it: a numeric dollar target is regression, and the distractors are other problem types nobody would pick. |
| E1 #13 (e1q23) | A `payment_method` string column has some nulls. Which imputation is appropriate? | Foundational fact (mean and median need numbers, so a category takes the mode); A and C are impossible for strings and D is silly. |
| E2 #12 (e2q26) | A team wants to group customers into segments, but there is no label column. Which algorit | Common sense answers it: no label column means clustering; B, C and D all need a label, as the stem implies. |
| E2 #33 (e2q12) | You compare two runs in the MLflow UI and want to hide parameters that are identical in bo | The fact is the name of a UI toggle in the run comparison page; it drives no decision. |
| E2 #40 (e2q19) | Which chart best shows the distribution of a single continuous feature such as `trip_minut | Common sense answers it: a histogram shows the distribution of one continuous feature; the other options are categorical or part-of-whole charts. |
| E3 #44 (e3q21) | When should you keep an extreme value instead of removing it as an outlier? | Common sense: keep a real rare event, drop errors and invalid rows. A, B and C each describe bad data. |
| E4 #5 (e4q32) | Which statement about hyperparameters is correct? | No scenario: hyperparameters are set before training. A candidate one level below this certification would answer without study. |
| E4 #11 (e4q18) | You want to see how `delivery_minutes` relates to `distance_km` across 10,000 orders. Whic | Common sense: two continuous variables call for a scatter plot. A, B and D are single-variable or part-of-whole charts and fall without product knowledge. |
| E5 #15 (e5q37) | Which two metrics suit a regression model that predicts house prices? Each correct answer  | Common sense: house prices are a numeric target, so the metrics are the regression ones. A, C and E (recall, F1, log loss) are classification metrics. |
| E5 #42 (e5q20) | Which chart fits a categorical feature such as `browser`? | Common sense: a bar chart of counts suits a categorical feature; the other charts are for continuous values. |
| E6 #12 (e6q26) | An airline needs to predict whether a flight will be delayed (yes or no). What kind of pro | Common sense: a yes or no outcome is binary classification, and the distractors are other problem types. |
| E6 #20 (e6q12) | Which tab in an MLflow 3 experiment lists models produced by its runs? | The fact is which tab of the experiment page lists models, a screen location that drives no decision. |
| E6 #31 (e6q28) | A team has 50 million labeled product images and GPUs available. Which approach is most su | Common sense: many labeled images and GPUs call for deep learning. A, C and D fall without product knowledge. |
| E7 #4 (e7q38) | What does a precision of 0.9 mean? | Definition of precision; a candidate one level below this certification would answer without study, and the other options are the definitions of recall, accuracy and R-squared. |
| E7 #5 (e7q26) | Which question checks data availability before starting an ML project? | Asks which question checks data availability before an ML project, which no outline skill covers. Common sense picks C; A, B and D (notebook theme, GPU type, layer count) are not data checks. |
| E7 #7 (e7q27) | Which statement about traditional ML training time compared with deep learning is generall | Common sense: classical ML trains faster than deep learning. A, C and D are absolute claims that fall without product knowledge. |
| E7 #15 (e7q19) | Which pair of features would you compare with a scatter plot? | Common sense: a scatter plot needs two continuous features. Same decision as E4 #11 (e4q18). B, C and D are all categorical pairs. |
| E7 #23 (e7q42) | What must the traffic percentages of an endpoint's routes add up to? | Fact: traffic percentages sum to 100; common sense and A, B and D fall without product knowledge. |
| E7 #38 (e7q1) | MLflow 3 comes preinstalled starting with which Databricks Runtime ML version? | The fact is a runtime version number that drives no decision. The key holds per the 17.0 ML and 17.1 ML release notes (MLflow 2.21.3, then 3.0.1), but the cited source (the Optuna page) does not state it. |
| E8 #38 (e8q28) | Which data type most favours deep learning over classical ML? | Common sense: unstructured audio favours deep learning, and A, B and C are all tabular. Same decision as E6 #31 (e6q28). |

## Low-context stems (147)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #10 (e1q43) | Which payload format does Databricks recommend for sending a pandas DataFrame to a custom  | No scenario: asks the recommended payload format. Acceptable recall: it decides how a client builds the request body. |
| E1 #18 (e1q30) | Which statement about Spark ML `StringIndexer` is correct? | No scenario: asks which statement about StringIndexer is correct. Acceptable recall: estimator versus transformer decides how a pipeline is built. |
| E1 #26 (e1q13) | Which model name format does the Unity Catalog model registry use? | No scenario: asks the model name format in Unity Catalog. Acceptable recall: the three-level name is needed to register and load every model. |
| E1 #27 (e1q45) | In a drift metrics table, rows with `drift_type = 'CONSECUTIVE'` compare what? | No scenario: asks what drift_type CONSECUTIVE compares. Acceptable recall: it is needed to read a drift metrics table. |
| E1 #29 (e1q4) | A team has a Unity Catalog Delta table of customer aggregates. What must the table have to | No scenario: asks what a table needs to be a feature table. Acceptable recall: the primary key requirement decides whether a table can be used. |
| E1 #36 (e1q31) | You call `pipeline.fit(train_df)` on a Pipeline with an Imputer, a VectorAssembler and a L | No scenario: asks what Pipeline.fit returns. Acceptable recall: PipelineModel is what later transform and tuning steps use. |
| E1 #38 (e1q35) | Which two statements about k-fold cross-validation compared with a single train-validation | No scenario: statements about k-fold cross-validation versus a single split. |
| E1 #39 (e1q16) | For each statement about models in Unity Catalog, select Yes if it is true. | No scenario: statements about Unity Catalog models. Acceptable recall: registry facts that decide how models are shared and promoted. |
| E1 #42 (e1q8) | Which two are true of online feature tables in the Databricks Online Feature Store? Each c | No scenario: asks which two statements are true of online feature tables. |
| E2 #1 (e2q17) | Which statistics does `df.describe()` return that `df.summary()` also returns, while `summ | No scenario: asks what summary() adds to describe(). Same fact as E1 #15 (e1q17): summary() adds the quartiles. |
| E2 #4 (e2q11) | For each statement about Databricks Autologging, select Yes if it is true. | No scenario: statements about Autologging defaults. Acceptable recall: the defaults decide what a run contains. |
| E2 #6 (e2q34) | What does `TrainValidationSplit` do differently from `CrossValidator`? | No scenario: asks how TrainValidationSplit differs from CrossValidator. Acceptable recall: it decides cost against reliability when tuning. |
| E2 #10 (e2q44) | Which statistic does data profiling compute for drift of a numeric column? | No scenario: asks which statistic profiling uses for numeric drift. A side detail of monitoring. |
| E2 #11 (e2q4) | Which client do you use to create and write feature tables in Unity Catalog from Python? | No scenario: asks which client creates UC feature tables. Acceptable recall: it is the entry point for the feature table skill. |
| E2 #19 (e2q8) | Which benefit do feature tables in Unity Catalog have over the deprecated Workspace Featur | No scenario: asks the benefit of UC feature tables. A (skips access control), B (no primary key) and C (not Delta) are not credible, so D is the only plausible benefit. |
| E2 #27 (e2q14) | Which privilege lets a user load a registered model version in Unity Catalog for inference | No scenario: asks which privilege loads a registered model. Acceptable recall: it decides which grant an inference user needs. |
| E2 #38 (e2q37) | Which two statements about RMSE and MAE are true? Each correct answer is a complete soluti | No scenario: statements about RMSE and MAE. |
| E2 #39 (e2q30) | Which component is a Transformer that does not need to be fitted? | No scenario: asks which component is a Transformer needing no fit. Acceptable recall: estimator versus transformer decides how a pipeline is built. |
| E3 #4 (e3q33) | What is Optuna's default sampler? | No scenario: asks Optuna's default sampler. Acceptable recall: it decides whether a search is Bayesian-style or random by default. |
| E3 #6 (e3q12) | Which two items can you search runs by in the MLflow experiment UI? Each correct answer is | No scenario: asks which items runs can be searched by. A, D and E (driver size, Spark task count, init script path) are not run attributes and fall without product knowledge. |
| E3 #7 (e3q32) | Which statement describes random search compared with grid search? | No scenario: asks how random search differs from grid search. Acceptable recall: it decides the search strategy. |
| E3 #22 (e3q30) | Which statement about a Spark ML Pipeline is correct? | No scenario: asks which statement about Pipeline is correct. Same fact as E1 #36 (e1q31): a Pipeline is an Estimator whose fit returns a PipelineModel. |
| E3 #26 (e3q39) | What do SHAP values for one prediction add up to, together with the base value? | No scenario: asks what SHAP values add up to. A, B and D are unrelated quantities and fall without product knowledge. |
| E3 #28 (e3q25) | When is one-hot encoding usually unnecessary? | No scenario: asks when one-hot encoding is unnecessary. Same decision as E1 #21 (e1q24): tree models take indexed categories, linear models need one-hot. |
| E3 #29 (e3q9) | Which item is recorded on an MLflow run page and links the run to the exact code that prod | No scenario: asks what a run page records to link it to its code. A, B and C (admin settings, audit log, Spark UI) are unrelated and fall without product knowledge. |
| E3 #31 (e3q13) | You log a model with `registered_model_name="prod.ml.churn"`. What happens? | No scenario: asks what registered_model_name does in log_model. Acceptable recall: it decides how a model gets its first and later versions. |
| E3 #33 (e3q15) | Which statement about aliases in Unity Catalog is true? | No scenario: asks which alias statement is true. Same fact as E1 #39 (e1q16) statement 2: each alias points to exactly one version. |
| E3 #38 (e3q22) | Which two statements about Spark ML `Imputer` are true? Each correct answer is a complete  | No scenario: statements about Spark ML Imputer. |
| E3 #39 (e3q5) | Which statement about `fe.log_model(..., training_set=ts)` is true? | No scenario: asks what fe.log_model with a training_set does. Acceptable recall: it explains how features are found at inference time. |
| E3 #40 (e3q27) | For each statement comparing deep learning with classical ML, select Yes if it is true. | No scenario: statements comparing deep learning with classical ML. |
| E4 #2 (e4q9) | What is the difference between `mlflow.log_param` and `mlflow.log_metric`? | No scenario: asks how log_param differs from log_metric. Acceptable recall: it decides which call logs a value that changes per step. |
| E4 #4 (e4q41) | What does a custom model endpoint return for a `dataframe_split` request? | No scenario: asks what a serving endpoint returns for a dataframe_split request. A response-format detail. |
| E4 #5 (e4q32) | Which statement about hyperparameters is correct? | No scenario: hyperparameters are set before training. A candidate one level below this certification would answer without study. |
| E4 #10 (e4q31) | Why do Spark ML algorithms usually need a `VectorAssembler` stage? | No scenario: asks why Spark ML needs VectorAssembler. Acceptable recall: it is a required step of every pipeline. |
| E4 #15 (e4q10) | `mlflow.search_runs(experiment_ids=[exp])` returns which type of object? | No scenario: asks what search_runs returns. Acceptable recall: it decides how the result is handled in code. |
| E4 #17 (e4q15) | What does the workspace model registry offer that Unity Catalog models replace with aliase | No scenario: asks what UC replaces workspace stages with. Same fact as E1 #39 (e1q16) statement 3: stages are not supported in Unity Catalog, aliases and tags replace them. |
| E4 #19 (e4q14) | Which privilege on a schema lets a user create a new registered model in it? | No scenario: asks which schema privilege creates a registered model. Acceptable recall: it decides which grant a data scientist needs. |
| E4 #21 (e4q43) | Which deployment approach is generally recommended by Databricks for most ML projects? | No scenario: asks which deployment approach Databricks recommends for most projects. A and B are not approaches, which leaves only C and D. |
| E4 #22 (e4q8) | Which two are benefits of feature tables in Unity Catalog? Each correct answer is a comple | No scenario: asks the benefits of UC feature tables. Same fact as E2 #19 (e2q8): governance and lineage across workspaces. B, D and E are not credible benefits. |
| E4 #30 (e4q33) | Optuna's `MedianPruner` is in use. What does it do? | No scenario: asks what MedianPruner does. A, C and D are not pruner behaviours and fall without product knowledge. |
| E4 #32 (e4q2) | In the production stage of the recommended MLOps workflow, who usually owns the production | No scenario: asks who owns production jobs. A, C and D (every scientist, cloud support, BI analysts) fall without product knowledge. |
| E4 #36 (e4q44) | Where does data profiling store the results of a custom drift metric? | No scenario: asks which table holds custom drift metric results. A side detail of monitoring output. |
| E4 #38 (e4q21) | For each statement about comparing features, select Yes if it is true. | No scenario: statements about Pearson and chi-squared. Repeats E1 #31 (e1q20) for Pearson being linear, E1 #33 (e1q19) for chi-squared on categories and E3 #15 (e3q20) for zero correlation. |
| E4 #41 (e4q25) | Which kind of feature most often benefits from a log transform? | No scenario: asks which feature benefits from a log transform. Same fact as E1 #12 (e1q25): log suits positive right-skewed values. A, B and C fall without product knowledge. |
| E4 #44 (e4q24) | What does `OneHotEncoder` take as input in Spark ML? | No scenario: asks what OneHotEncoder takes as input. Same fact as E2 #8 (e2q23): it takes category indices from StringIndexer. |
| E5 #1 (e5q26) | Which model family is usually a strong default for tabular data with non-linear effects an | No scenario: asks which model family is a strong tabular default. Same fact as E1 #30 (e1q29): gradient-boosted trees for tabular data. A, B and C (CNN, k-means, linear) fall without product knowledge. |
| E5 #2 (e5q41) | Which compute do Model Serving endpoints for custom models run on? | No scenario: asks which compute Model Serving runs on. B, C and D (all-purpose clusters, pools, SQL warehouses) fall without product knowledge. |
| E5 #3 (e5q43) | Can one Model Serving endpoint host a custom model and an external model together? | No scenario: asks whether one endpoint can host a custom and an external model. A serving limit detail. |
| E5 #6 (e5q29) | Which remedy addresses underfitting? | No scenario: asks which remedy addresses underfitting. Acceptable recall: it decides the fix for a bias problem. |
| E5 #9 (e5q39) | Why are SHAP values often computed on a sample of rows rather than the full data set? | No scenario: asks why SHAP is computed on a sample. A side detail of interpretation. |
| E5 #12 (e5q8) | Which statement about the Workspace Feature Store is true for Unity Catalog workspaces? | No scenario: asks the status of the Workspace Feature Store. Acceptable recall: it decides which feature store to use. |
| E5 #16 (e5q36) | A model reports ROC AUC of 0.50. What does this mean? | No scenario: asks what ROC AUC 0.50 means. Acceptable recall: it decides whether a model has any ranking skill. |
| E5 #17 (e5q12) | For each statement about MLflow experiments on Databricks, select Yes if it is true. | No scenario: statements about MLflow experiments on Databricks. Acceptable recall: platform basics. |
| E5 #22 (e5q45) | What should a baseline table for data profiling look like? | No scenario: asks what a baseline table looks like. A side detail of profiling setup. |
| E5 #23 (e5q35) | What is a trade-off of Bayesian search compared with random search? | No scenario: asks the trade-off of Bayesian search. Same fact as E2 #5 (e2q35): trials depend on earlier results, which limits parallelism. |
| E5 #25 (e5q40) | Which statement about streaming inference compared with batch inference is true? | No scenario: asks what streaming inference does. Same decision as E3 #24 (e3q40): streaming scores new rows as they arrive. |
| E5 #27 (e5q18) | Which statement about the IQR outlier rule is true? | No scenario: asks which statement about the IQR rule is true. Same fact as E1 #45 (e1q18): the IQR rule uses quartiles, so skew does not distort it. |
| E5 #28 (e5q33) | Which component stores Optuna study state in the MLflow tracking server on Databricks? | No scenario: asks which component stores Optuna study state in MLflow. Acceptable recall: it is the class needed for distributed Optuna. |
| E5 #32 (e5q30) | You fit `StandardScaler` as part of a Pipeline. What does the fitted scaler store? | No scenario: asks what a fitted StandardScaler stores. Same principle as E2 #29 (e2q22): preprocessing statistics are learned on the training data only. |
| E5 #35 (e5q27) | Which statement about deep learning feature engineering compared with classical ML is true | No scenario: asks how deep learning feature engineering differs. A, C and D fall without product knowledge. |
| E5 #36 (e5q44) | Which custom metric type compares a metric between the current window and the baseline? | No scenario: asks which custom metric type compares windows with the baseline. A side detail of monitoring. |
| E5 #38 (e5q15) | Which two are benefits of the Unity Catalog model registry over the workspace model regist | No scenario: asks the benefits of the UC registry over the workspace registry. Same facts as E1 #39 (e1q16) (cross-workspace, no stages) and E4 #17 (e4q15). A, C and E are not credible benefits. |
| E5 #40 (e5q31) | Why can't the same `VectorAssembler` instance appear twice in one Pipeline? | No scenario: asks why one VectorAssembler instance cannot appear twice in a Pipeline. A side detail of pipeline construction. |
| E5 #44 (e5q1) | Which statement about Databricks Runtime ML and AutoML is true for Databricks Runtime 18.0 | No scenario: asks the state of AutoML in Databricks Runtime 18.0 ML and above. Acceptable recall: it decides whether AutoML is available on the runtime. |
| E6 #1 (e6q25) | Which situation does NOT call for a log transform? | No scenario: asks which situation does not call for a log transform. |
| E6 #3 (e6q35) | In `study.optimize(objective, n_trials=64, n_jobs=8)`, what does n_jobs control? | No scenario: asks what Optuna's n_jobs controls. Acceptable recall: it decides how parallel a tuning run is. |
| E6 #4 (e6q20) | Which `Summarizer` metrics can describe a vector column of features? | No scenario: asks which metrics Summarizer provides. A, B and C (classification and regression metrics, p-values) fall without product knowledge. |
| E6 #6 (e6q6) | Which statement correctly contrasts offline and online feature tables? | No scenario: asks how offline and online feature tables differ. Acceptable recall: it decides which table is the source of truth. |
| E6 #8 (e6q44) | Which statistic does data profiling compute for drift in a categorical column? | No scenario: asks which statistic profiling uses for categorical drift. A side detail of monitoring. |
| E6 #9 (e6q32) | Which search tries every combination of the listed values? | No scenario: asks which search tries every combination. Same fact as E3 #7 (e3q32): grid search is exhaustive, random search samples. |
| E6 #10 (e6q39) | What is a reason to prefer SHAP over impurity-based feature importance? | No scenario: asks why prefer SHAP over impurity importance. Same fact as E1 #1 (e1q39): SHAP explains individual predictions. |
| E6 #11 (e6q16) | For each statement about Unity Catalog model tags, select Yes if it is true. | No scenario: statements about Unity Catalog model tags. Acceptable recall: tag behaviour decides how versions are labelled. |
| E6 #13 (e6q10) | Which statement about Databricks Autologging is true? | No scenario: asks which Autologging statement is true. Same fact as E2 #4 (e2q11) statement 3: Autologging covers the driver only; workers need an explicit call. |
| E6 #14 (e6q30) | Which object do you save to reuse all fitted preprocessing and model steps in production? | No scenario: asks which object to save to reuse all fitted steps. Same fact as E1 #36 (e1q31): fit returns a PipelineModel holding every fitted stage. |
| E6 #19 (e6q22) | Which statement about mean imputation is true? | No scenario: asks which statement about mean imputation is true. Same fact as E1 #5 (e1q22): the mean is pulled by extreme values, so skewed data takes the median. |
| E6 #20 (e6q12) | Which tab in an MLflow 3 experiment lists models produced by its runs? | The fact is which tab of the experiment page lists models, a screen location that drives no decision. |
| E6 #21 (e6q14) | How many custom aliases can a Unity Catalog registered model have? | No scenario: asks how many aliases a registered model can have. A documented limit (10). |
| E6 #22 (e6q1) | Which benefit is a main reason to choose Databricks Runtime ML over a standard runtime for | No scenario: asks why choose Databricks Runtime ML. Same decision as E1 #3 (e1q1): preinstalled, tested ML libraries. B, C and D fall without product knowledge. |
| E6 #23 (e6q13) | In MLflow 3 on Databricks, which registry is used by default? | No scenario: asks which registry MLflow 3 uses by default. Acceptable recall: it decides how models are registered. |
| E6 #25 (e6q4) | Which statement about who can declare a primary key constraint on a feature table is true? | No scenario: asks who can declare a primary key on a feature table. A side detail of table administration. |
| E6 #26 (e6q2) | In the recommended workflow, what access do data scientists ideally have to production dat | No scenario: asks what access data scientists have to production data. Same fact as E4 #32 (e4q2): data scientists usually get read-only access to production. |
| E6 #27 (e6q29) | Which measure helps decide if an ML project is worth funding? | Asks what decides whether an ML project is worth funding, which no outline skill covers. Same decision as E2 #37 (e2q27): value against cost. A, B and C fall without product knowledge. |
| E6 #28 (e6q5) | A FeatureLookup omits `feature_names`. Which features are joined? | No scenario: asks what a FeatureLookup joins when feature_names is omitted. Acceptable recall: it is a default that decides which columns reach training. |
| E6 #35 (e6q27) | Which approach reduces class imbalance by removing rows? | No scenario: asks which approach removes rows. The only option that removes rows is C, as the stem's wording says. |
| E6 #36 (e6q45) | A custom aggregate metric needs two columns, `f1` and `f2`. What do you set for `input_col | No scenario: asks the input_columns value for a multi-column custom metric. A side detail of monitoring. |
| E6 #37 (e6q41) | Which interface lets you query a serving endpoint from Python with MLflow? | No scenario: asks which interface queries an endpoint from Python. B, C and D (search_runs, log_model, spark_udf) do not call endpoints and fall without product knowledge. |
| E6 #38 (e6q8) | Which two statements about `fe.score_batch` are true? Each correct answer is a complete so | No scenario: statements about fe.score_batch. |
| E6 #39 (e6q31) | Which pandas API on Spark import is correct? | No scenario: asks the pandas API on Spark import. A, B and C name modules that do not exist. |
| E6 #40 (e6q36) | Which metric is the harmonic mean of precision and recall? | No scenario: asks which metric is the harmonic mean of precision and recall. Same metric as E4 #33 (e4q36). B and C are regression metrics and fall without product knowledge. |
| E6 #42 (e6q33) | What is the main downside of k-fold cross-validation? | No scenario: asks the downside of k-fold cross-validation. Same fact as E1 #38 (e1q35): k times the fits. B, C and D fall without product knowledge. |
| E6 #45 (e6q40) | Which inference option has the highest cost per prediction but the lowest latency? | No scenario: asks which inference option has the highest cost and lowest latency. Acceptable recall: it decides batch versus real-time serving. |
| E7 #1 (e7q13) | You use `MlflowClient().create_registered_model` and then which call to add a version from | No scenario: asks which call adds a version to a registered model. Acceptable recall: an API name needed to register models. |
| E7 #3 (e7q17) | What does `df.summary()` return that `df.describe()` does not? | No scenario: asks what summary() returns that describe() does not. Same fact as E1 #15 (e1q17) and E2 #1 (e2q17): summary() adds the quartiles. |
| E7 #4 (e7q38) | What does a precision of 0.9 mean? | Definition of precision; a candidate one level below this certification would answer without study, and the other options are the definitions of recall, accuracy and R-squared. |
| E7 #5 (e7q26) | Which question checks data availability before starting an ML project? | Asks which question checks data availability before an ML project, which no outline skill covers. Common sense picks C; A, B and D (notebook theme, GPU type, layer count) are not data checks. |
| E7 #7 (e7q27) | Which statement about traditional ML training time compared with deep learning is generall | Common sense: classical ML trains faster than deep learning. A, C and D are absolute claims that fall without product knowledge. |
| E7 #8 (e7q31) | When is `toPandas()` an acceptable step in a training workflow? | No scenario: asks when toPandas() is acceptable. Same fact as E2 #32 (e2q31): toPandas collects all rows to the driver. |
| E7 #13 (e7q6) | What is the purpose of `exclude_columns` in `create_training_set`? | No scenario: asks the purpose of exclude_columns. Acceptable recall: a parameter that shapes the training set. |
| E7 #14 (e7q7) | Which compute is required for the Databricks Online Feature Store client calls? | No scenario: asks the compute requirement of the Online Feature Store client. A, B and C fall without product knowledge. |
| E7 #16 (e7q36) | Which classification metric is most sensitive to confident wrong probabilities? | No scenario: asks which metric is sensitive to confident wrong probabilities. Same decision as E3 #13 (e3q36): log loss scores probabilities. A, C and D are all the hard-label metrics. |
| E7 #18 (e7q24) | Which model type usually needs no one-hot encoding for a 6-value categorical feature index | No scenario: asks which model needs no one-hot encoding. Same decision as E1 #21 (e1q24): trees take indices, linear and distance models need one-hot. D is the only tree model. |
| E7 #20 (e7q15) | Why is it useful to keep the previous Champion version after promoting a new one? | No scenario: asks why keep the previous Champion version. B, C and D fall without product knowledge. |
| E7 #23 (e7q42) | What must the traffic percentages of an endpoint's routes add up to? | Fact: traffic percentages sum to 100; common sense and A, B and D fall without product knowledge. |
| E7 #24 (e7q40) | Which format is the tensor row format for endpoint requests? | No scenario: asks which format is the tensor row format. Same fact set as E1 #10 (e1q43): instances is row tensors, inputs is columnar, dataframe_split is for DataFrames. |
| E7 #25 (e7q4) | Which package provides `FeatureEngineeringClient`? | No scenario: asks which package provides FeatureEngineeringClient. Same fact as E2 #11 (e2q4). |
| E7 #26 (e7q14) | Which statement about descriptions in Unity Catalog models is true for users with only CRE | No scenario: asks which actions CREATE MODEL VERSION and APPLY TAG allow. A side detail of registry privileges. |
| E7 #28 (e7q9) | Which statement describes a workspace experiment? | No scenario: asks which statement describes a workspace experiment. Same fact as E2 #44 (e2q9): a workspace experiment accepts runs from any notebook. |
| E7 #31 (e7q45) | Which custom metric type reads data from the monitored table itself? | No scenario: asks which custom metric type reads the monitored table. Same fact as E2 #18 (e2q45): aggregate metrics read the table, derived metrics read stored aggregates. |
| E7 #32 (e7q44) | Which output table holds model quality metrics such as F1 for an inference profile? | No scenario: asks which output table holds model quality metrics. A side detail of monitoring output. |
| E7 #33 (e7q32) | Which tuning method chooses the next hyperparameters based on earlier trial results? | No scenario: asks which tuning method uses earlier trial results. Same fact as E1 #4 (e1q33): Bayesian search learns from earlier trials. |
| E7 #34 (e7q8) | For each statement about feature tables in Unity Catalog, select Yes if it is true. | No scenario: statements about feature tables in Unity Catalog. |
| E7 #35 (e7q20) | Which two methods compare two categorical features? Each correct answer is a complete solu | No scenario: asks which methods compare two categorical features. Same decision as E1 #33 (e1q19): chi-squared test on a contingency table. A, B and E are numeric or single-variable tools. |
| E7 #36 (e7q34) | Which data should never be used while choosing hyperparameters? | No scenario: asks which data must not be used while tuning. Same decision as E3 #5 (e3q35): keep the test set untouched by tuning. |
| E7 #38 (e7q1) | MLflow 3 comes preinstalled starting with which Databricks Runtime ML version? | The fact is a runtime version number that drives no decision. The key holds per the 17.0 ML and 17.1 ML release notes (MLflow 2.21.3, then 3.0.1), but the cited source (the Optuna page) does not state it. |
| E7 #39 (e7q30) | What does `PipelineModel.transform(test_df)` do? | No scenario: asks what PipelineModel.transform does. Same principle as E4 #12 (e4q30): the fitted stages are applied to the test data without refitting. |
| E7 #41 (e7q33) | Which statement about `MlflowSparkStudy` is true? | No scenario: asks which statement about MlflowSparkStudy is true. Same fact as E1 #2 (e1q34): it runs Optuna trials on Spark executors. |
| E7 #42 (e7q22) | Which strategy does Spark ML `Imputer` use by default? | No scenario: asks the default Imputer strategy. A default value of a single class. |
| E7 #44 (e7q39) | For each statement about SHAP values, select Yes if it is true. | No scenario: statements about SHAP. Statements 1 and 2 repeat E1 #1 (e1q39) (local) and E2 #24 (e2q38) (global ranking). |
| E7 #45 (e7q2) | Which practice belongs to an MLOps strategy recommended by Databricks? | No scenario: asks which practice belongs to an MLOps strategy. A, C and D (skip tests, edit by hand, share one catalog) fall without product knowledge. |
| E8 #1 (e8q32) | Which statement about random search versus grid search is generally true? | No scenario: asks how random search compares with grid search. Same fact as E3 #7 (e3q32): random search samples, grid search is exhaustive. |
| E8 #2 (e8q24) | Which model is LEAST likely to need one-hot encoded features? | No scenario: asks which model least needs one-hot encoding. Same decision as E1 #21 (e1q24). D is the only tree model. |
| E8 #6 (e8q33) | Which tool is no longer included in Databricks Runtime ML after 16.4 LTS? | No scenario: asks which tool is no longer in the ML runtime after 16.4 LTS. Same fact as E2 #16 (e2q33): Hyperopt is gone, Optuna or Ray Tune are recommended. |
| E8 #10 (e8q34) | How does `MlflowSparkStudy` help tune a single-node scikit-learn model? | No scenario: asks how MlflowSparkStudy helps tune a single-node model. Same fact as E1 #2 (e1q34): trials run on executors. |
| E8 #12 (e8q17) | What does `precise=True` change in `dbutils.data.summarize`? | No scenario: asks what precise=True changes. Same fact as E4 #6 (e4q17): precise=True makes most summarize statistics exact. |
| E8 #13 (e8q22) | When might you drop rows with missing values instead of imputing? | No scenario: asks when to drop rows with missing values instead of imputing. |
| E8 #14 (e8q2) | Which step happens in the development stage of the recommended MLOps workflow? | No scenario: asks which step belongs to the development stage. Acceptable recall: it places work in the recommended workflow. |
| E8 #15 (e8q38) | Which evaluator metric name gives RMSE in Spark ML? | No scenario: asks the evaluator metric name for RMSE. A, B and C are classification metric names. |
| E8 #16 (e8q44) | What does an inference profile need in each row of the monitored table? | No scenario: asks what an inference profile needs per row. A side detail of monitoring setup. |
| E8 #18 (e8q41) | Which statement about `dataframe_records` compared with `dataframe_split` is true? | No scenario: asks how dataframe_records differs from dataframe_split. Same fact as E1 #10 (e1q43): records orientation does not guarantee column order. |
| E8 #19 (e8q12) | Which two calls log several values in one call? Each correct answer is a complete solution | No scenario: asks which calls log several values in one call. Same fact as E5 #30 (e5q10): log_params takes a dictionary. A, C and D are the singular calls. |
| E8 #21 (e8q5) | What happens when `fe.write_table` receives a streaming DataFrame? | No scenario: asks what write_table does with a streaming DataFrame. A side detail of feature table writes. |
| E8 #22 (e8q13) | Which statement about model signatures in Unity Catalog is true? | No scenario: asks about signatures in UC. Same fact as E1 #23 (e1q14): UC requires a signature on model versions. B, C and D fall without product knowledge. |
| E8 #23 (e8q27) | Which approach handles imbalance by adjusting the cut-off rather than the data? | No scenario: asks which approach adjusts the cut-off. Same decision as E5 #41 (e5q28): threshold tuning. The key repeats the stem's word cut-off and the other three all change data. |
| E8 #24 (e8q35) | Which setting in CrossValidator controls how many parameter combinations are evaluated at  | No scenario: asks which CrossValidator setting controls concurrency. Same decision as E3 #35 (e3q34): the parallelism parameter. A, B and D are unrelated settings. |
| E8 #25 (e8q45) | In a custom drift metric definition, which placeholders refer to the two windows being com | No scenario: asks the placeholders for the two windows in a drift metric. A side detail of custom metrics. |
| E8 #26 (e8q10) | Which information does the MLflow run page show? | No scenario: asks what the run page shows. B, C and D (pull request comments, table grants, billing) fall without product knowledge. |
| E8 #27 (e8q15) | Which call removes a tag from a registered model (not a version)? | No scenario: asks which call removes a model-level tag. Acceptable recall: an API name for registry maintenance. |
| E8 #29 (e8q36) | Which statement about R-squared is true? | No scenario: asks which statement about R-squared is true. Acceptable recall: it decides how a regression score is read. |
| E8 #30 (e8q30) | Which of these is an Estimator in Spark ML? | No scenario: asks which component is an Estimator. Acceptable recall: estimator versus transformer decides how a pipeline is built. |
| E8 #32 (e8q3) | Which two are cons of the deploy models approach? Each correct answer is a complete soluti | No scenario: asks which two are cons of the deploy models approach. |
| E8 #34 (e8q16) | A version copied with `copy_model_version` to `prod.ml.churn` needs which privilege on the | No scenario: asks the source privilege for copy_model_version. A side detail of registry privileges. |
| E8 #36 (e8q14) | Which pattern keeps environments separate in the Unity Catalog model registry? | No scenario: asks which pattern separates environments in the registry. Same decision as E1 #25 (e1q2): one catalog per environment. B, C and D fall without product knowledge. |
| E8 #37 (e8q25) | For each statement about log transforms, select Yes if it is true. | No scenario: statements about log transforms. Repeats E1 #14 (e1q37) (exponentiate predictions) and E6 #1 (e6q25) (negatives). |
| E8 #38 (e8q28) | Which data type most favours deep learning over classical ML? | Common sense: unstructured audio favours deep learning, and A, B and C are all tabular. Same decision as E6 #31 (e6q28). |
| E8 #42 (e8q19) | Which statement about removing outliers is correct? | No scenario: asks which statement about removing outliers is correct. Same decision as E3 #44 (e3q21): check whether they are errors or real events. A, B and C are absolute claims. |
| E8 #44 (e8q42) | Where do streaming predictions land when you score inside a Lakeflow Spark Declarative Pip | No scenario: asks where streaming predictions land in a pipeline. A, C and D (artifact, tag, endpoint) fall without product knowledge. |
| E8 #45 (e8q8) | Which endpoint type serves feature values directly to an application without a model? | No scenario: asks which endpoint type serves features without a model. B (webhook endpoint) is not an endpoint and A and D serve other things. |

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (86)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #4 (e1q33) | You have budget for 40 trials over 6 hyperparameters, some continuous. Which search is lik | B (one random trial) and C (manual tuning) fall without product knowledge, and D (grid over 6 parameters in 40 trials) falls by arithmetic. |
| E1 #21 (e1q24) | Which model most needs one-hot encoding of a 5-value categorical feature that was indexed  | A, B and C are all tree models with the identical why line, so the only non-tree option (D) stands out as the key. |
| E1 #30 (e1q29) | A team must classify 2,000 labeled rows of tabular loan data and explain each decision to  | A (language model) and B (CNN) fall without product knowledge, and C (deep network) falls to the stem's 2,000 rows; the key repeats the stem's explainability need. |
| E2 #14 (e2q20) | You need to compare `age` (continuous) across three `segment` values (categorical). Which  | A (pie chart of one column), C (correlation matrix of a categorical) and D (scatter of a categorical) fall without product knowledge. |
| E2 #19 (e2q8) | Which benefit do feature tables in Unity Catalog have over the deprecated Workspace Featur | No scenario: asks the benefit of UC feature tables. A (skips access control), B (no primary key) and C (not Delta) are not credible, so D is the only plausible benefit. |
| E2 #21 (e2q40) | A checkout page must get a fraud score in under 100 ms for each payment. Which approach fi | B (hourly job), C (nightly batch) and D (weekly manual run) all fail the stem's 100 ms per payment without product knowledge. |
| E2 #26 (e2q39) | A random forest shows 30 features with near-zero importance. What is a sensible next step? | A (drop the five most important features), C (ignore importance) and D (duplicate the features) fall without product knowledge; only B is a sensible step. |
| E2 #37 (e2q27) | Before building a model, a manager asks whether ML is even worth it for routing support ti | Asks whether ML is worth building at all against a business baseline, which no outline skill covers. The other three options (tune on a sample, reserve GPUs, pick the most complex model) are all labelled premature in the stem's own logic. |
| E3 #2 (e3q11) | A workspace admin must stop Autologging on every cluster in the workspace. What should the | A (delete experiments), B (uninstall MLflow) and C (read-only experiments) fall without product knowledge, leaving the admin setting. |
| E3 #6 (e3q12) | Which two items can you search runs by in the MLflow experiment UI? Each correct answer is | No scenario: asks which items runs can be searched by. A, D and E (driver size, Spark task count, init script path) are not run attributes and fall without product knowledge. |
| E3 #14 (e3q23) | Before imputing, you want the model to still know which `income` values were missing. What | C (row number) and D (random noise column) fall without product knowledge, and A (copy of the label) is obvious leakage. |
| E3 #21 (e3q37) | Positives are 0.1% of the data. Which curve is usually more informative than ROC for compa | A (learning-rate curve), C (residual plot, regression) and D (lift of accuracy) are not evaluation curves for a rare class; only B fits. |
| E3 #24 (e3q40) | IoT readings land continuously, and anomaly scores are needed within a minute, not per req | B (manual scoring) and D (nightly batch, too late for one minute) fall without product knowledge. |
| E3 #26 (e3q39) | What do SHAP values for one prediction add up to, together with the base value? | No scenario: asks what SHAP values add up to. A, B and D are unrelated quantities and fall without product knowledge. |
| E3 #27 (e3q29) | A gradient-boosted model overfits. Which change most directly reduces its variance? | A (more trees with no limit), C (remove regularization) and D (fewer rows) all raise variance and fall to general ML knowledge. |
| E3 #29 (e3q9) | Which item is recorded on an MLflow run page and links the run to the exact code that prod | No scenario: asks what a run page records to link it to its code. A, B and C (admin settings, audit log, Spark UI) are unrelated and fall without product knowledge. |
| E3 #44 (e3q21) | When should you keep an extreme value instead of removing it as an outlier? | Common sense: keep a real rare event, drop errors and invalid rows. A, B and C each describe bad data. |
| E4 #11 (e4q18) | You want to see how `delivery_minutes` relates to `distance_km` across 10,000 orders. Whic | Common sense: two continuous variables call for a scatter plot. A, B and D are single-variable or part-of-whole charts and fall without product knowledge. |
| E4 #18 (e4q26) | A bank needs a quick, interpretable baseline for a yes/no default prediction. Which algori | A (deep network), C (stacked ensemble) and D (image network) fall to the stem's words quick and interpretable. |
| E4 #21 (e4q43) | Which deployment approach is generally recommended by Databricks for most ML projects? | No scenario: asks which deployment approach Databricks recommends for most projects. A and B are not approaches, which leaves only C and D. |
| E4 #22 (e4q8) | Which two are benefits of feature tables in Unity Catalog? Each correct answer is a comple | No scenario: asks the benefits of UC feature tables. Same fact as E2 #19 (e2q8): governance and lineage across workspaces. B, D and E are not credible benefits. |
| E4 #27 (e4q22) | `age` is roughly symmetric with no extreme values and 2% missing. Which imputation is reas | A (mode of a string), B (maximum) and C (constant -1) all fall without product knowledge for a symmetric numeric column. |
| E4 #30 (e4q33) | Optuna's `MedianPruner` is in use. What does it do? | No scenario: asks what MedianPruner does. A, C and D are not pruner behaviours and fall without product knowledge. |
| E4 #32 (e4q2) | In the production stage of the recommended MLOps workflow, who usually owns the production | No scenario: asks who owns production jobs. A, C and D (every scientist, cloud support, BI analysts) fall without product knowledge. |
| E4 #33 (e4q36) | A churn team wants one number balancing missed churners and false alarms for an imbalanced | B (R-squared), D (MAE) and C (accuracy, misleading under imbalance) fall for a churn classification need. |
| E4 #35 (e4q12) | Two runs have validation RMSE 41.2 and 41.5. One model is 3 MB and scores in 5 ms; the oth | A (900 MB for a tiny gain) and C (whichever was trained last) fall against a latency-sensitive endpoint, and B is not a decision. |
| E4 #37 (e4q29) | A company has 300 labeled examples and a fixed rule that already reaches 95% of the target | Whether ML is worth building against a rule baseline has no outline line. Same decision as E2 #37 (e2q27). B, C and D (deep learning, always beats the rule, no labels) fall without product knowledge. |
| E4 #41 (e4q25) | Which kind of feature most often benefits from a log transform? | No scenario: asks which feature benefits from a log transform. Same fact as E1 #12 (e1q25): log suits positive right-skewed values. A, B and C fall without product knowledge. |
| E4 #43 (e4q37) | Which Spark ML evaluator metric would you use for ROC AUC of a binary classifier? | B (rmse), C (r2) and D (f1) are regression or multiclass metrics and fall for a binary ROC AUC need. |
| E5 #1 (e5q26) | Which model family is usually a strong default for tabular data with non-linear effects an | No scenario: asks which model family is a strong tabular default. Same fact as E1 #30 (e1q29): gradient-boosted trees for tabular data. A, B and C (CNN, k-means, linear) fall without product knowledge. |
| E5 #2 (e5q41) | Which compute do Model Serving endpoints for custom models run on? | No scenario: asks which compute Model Serving runs on. B, C and D (all-purpose clusters, pools, SQL warehouses) fall without product knowledge. |
| E5 #10 (e5q32) | You need reproducible results from a train/test split in Spark. What should you do? | A (cache), B (more partitions) and C (sort by label) do not affect randomSplit and fall without product knowledge. |
| E5 #15 (e5q37) | Which two metrics suit a regression model that predicts house prices? Each correct answer  | Common sense: house prices are a numeric target, so the metrics are the regression ones. A, C and E (recall, F1, log loss) are classification metrics. |
| E5 #30 (e5q10) | Which code logs three hyperparameters in one call? | A (log_artifact), B (log_metric) and D (set_tags with wrong arguments) fall without product knowledge. |
| E5 #31 (e5q25) | A model was trained on `log(price)`. What must the API do before returning a price to user | Same decision as E1 #14 (e1q37): exponentiate a log-target prediction to return to original units. B and D fall without product knowledge. |
| E5 #35 (e5q27) | Which statement about deep learning feature engineering compared with classical ML is true | No scenario: asks how deep learning feature engineering differs. A, C and D fall without product knowledge. |
| E5 #38 (e5q15) | Which two are benefits of the Unity Catalog model registry over the workspace model regist | No scenario: asks the benefits of the UC registry over the workspace registry. Same facts as E1 #39 (e1q16) (cross-workspace, no stages) and E4 #17 (e4q15). A, C and E are not credible benefits. |
| E5 #45 (e5q17) | In a notebook, you want summary statistics and histograms of a table without writing code  | A (compute event log), B (Git diff view) and D (Spark UI stage page) fall without product knowledge. |
| E6 #4 (e6q20) | Which `Summarizer` metrics can describe a vector column of features? | No scenario: asks which metrics Summarizer provides. A, B and C (classification and regression metrics, p-values) fall without product knowledge. |
| E6 #5 (e6q19) | You want to compare the distribution of `order_value` for mobile and web orders side by si | Same decision as E2 #14 (e2q20): box plots per group compare a continuous variable across categories. A, B and D fall without product knowledge. |
| E6 #7 (e6q42) | How do you add a private Python package needed by a custom pyfunc model? | B (alias name), C (laptop install) and D (model tag) cannot add a dependency and fall without product knowledge. |
| E6 #22 (e6q1) | Which benefit is a main reason to choose Databricks Runtime ML over a standard runtime for | No scenario: asks why choose Databricks Runtime ML. Same decision as E1 #3 (e1q1): preinstalled, tested ML libraries. B, C and D fall without product knowledge. |
| E6 #27 (e6q29) | Which measure helps decide if an ML project is worth funding? | Asks what decides whether an ML project is worth funding, which no outline skill covers. Same decision as E2 #37 (e2q27): value against cost. A, B and C fall without product knowledge. |
| E6 #31 (e6q28) | A team has 50 million labeled product images and GPUs available. Which approach is most su | Common sense: many labeled images and GPUs call for deep learning. A, C and D fall without product knowledge. |
| E6 #32 (e6q24) | Which two encodings are better than plain one-hot encoding for a feature with 100,000 cate | B (cast strings to doubles), C (dropLast false) and E (duplicate the column) are not size controls and fall without product knowledge. |
| E6 #35 (e6q27) | Which approach reduces class imbalance by removing rows? | No scenario: asks which approach removes rows. The only option that removes rows is C, as the stem's wording says. |
| E6 #37 (e6q41) | Which interface lets you query a serving endpoint from Python with MLflow? | No scenario: asks which interface queries an endpoint from Python. B, C and D (search_runs, log_model, spark_udf) do not call endpoints and fall without product knowledge. |
| E6 #39 (e6q31) | Which pandas API on Spark import is correct? | No scenario: asks the pandas API on Spark import. A, B and C name modules that do not exist. |
| E6 #40 (e6q36) | Which metric is the harmonic mean of precision and recall? | No scenario: asks which metric is the harmonic mean of precision and recall. Same metric as E4 #33 (e4q36). B and C are regression metrics and fall without product knowledge. |
| E6 #41 (e6q37) | A model's accuracy is 97% on data where 97% of rows are negative. What should you check ne | Same decision as E1 #8 (e1q27): accuracy is misleading under imbalance, so check recall. A, B and D fall without product knowledge. |
| E6 #42 (e6q33) | What is the main downside of k-fold cross-validation? | No scenario: asks the downside of k-fold cross-validation. Same fact as E1 #38 (e1q35): k times the fits. B, C and D fall without product knowledge. |
| E6 #44 (e6q17) | Which method shows the most frequent values of every column of a Spark DataFrame in a visu | Same fact as E1 #7 (e1q21): dbutils.data.summarize gives the visual per-column summary. A, B and D fall without product knowledge. |
| E7 #2 (e7q29) | Which evaluation practice is right after rebalancing training data for a rare-event model? | Same decision as E2 #17 (e2q29): resample training data only and keep the real class ratio in evaluation. C and D (training data only, drop the minority class) fall without product knowledge. |
| E7 #5 (e7q26) | Which question checks data availability before starting an ML project? | Asks which question checks data availability before an ML project, which no outline skill covers. Common sense picks C; A, B and D (notebook theme, GPU type, layer count) are not data checks. |
| E7 #7 (e7q27) | Which statement about traditional ML training time compared with deep learning is generall | Common sense: classical ML trains faster than deep learning. A, C and D are absolute claims that fall without product knowledge. |
| E7 #14 (e7q7) | Which compute is required for the Databricks Online Feature Store client calls? | No scenario: asks the compute requirement of the Online Feature Store client. A, B and C fall without product knowledge. |
| E7 #15 (e7q19) | Which pair of features would you compare with a scatter plot? | Common sense: a scatter plot needs two continuous features. Same decision as E4 #11 (e4q18). B, C and D are all categorical pairs. |
| E7 #16 (e7q36) | Which classification metric is most sensitive to confident wrong probabilities? | No scenario: asks which metric is sensitive to confident wrong probabilities. Same decision as E3 #13 (e3q36): log loss scores probabilities. A, C and D are all the hard-label metrics. |
| E7 #18 (e7q24) | Which model type usually needs no one-hot encoding for a 6-value categorical feature index | No scenario: asks which model needs no one-hot encoding. Same decision as E1 #21 (e1q24): trees take indices, linear and distance models need one-hot. D is the only tree model. |
| E7 #20 (e7q15) | Why is it useful to keep the previous Champion version after promoting a new one? | No scenario: asks why keep the previous Champion version. B, C and D fall without product knowledge. |
| E7 #22 (e7q28) | A model is both inaccurate on training data and slow to improve. Which step can reduce bia | Same decision as E5 #6 (e5q29): more features or flexibility reduce bias. A, C and D all increase bias and fall without product knowledge. |
| E7 #23 (e7q42) | What must the traffic percentages of an endpoint's routes add up to? | Fact: traffic percentages sum to 100; common sense and A, B and D fall without product knowledge. |
| E7 #29 (e7q3) | Drift alerts show model quality dropping. In the recommended workflow, what should eventua | A (delete inference table), B (roll back MLflow) and D (edit predictions by hand) fall without product knowledge. |
| E7 #30 (e7q21) | Which histogram shape suggests a log transform could help? | Same fact as E1 #12 (e1q25): a long right tail is the case for a log transform. A, B and C fall without product knowledge. |
| E7 #35 (e7q20) | Which two methods compare two categorical features? Each correct answer is a complete solu | No scenario: asks which methods compare two categorical features. Same decision as E1 #33 (e1q19): chi-squared test on a contingency table. A, B and E are numeric or single-variable tools. |
| E7 #43 (e7q41) | Why does Databricks advise against scale to zero for a latency-critical production endpoin | Same fact as E3 #1 (e3q42): scale to zero causes a cold start on the next request. A, B and C fall without product knowledge. |
| E7 #45 (e7q2) | Which practice belongs to an MLOps strategy recommended by Databricks? | No scenario: asks which practice belongs to an MLOps strategy. A, C and D (skip tests, edit by hand, share one catalog) fall without product knowledge. |
| E8 #2 (e8q24) | Which model is LEAST likely to need one-hot encoded features? | No scenario: asks which model least needs one-hot encoding. Same decision as E1 #21 (e1q24). D is the only tree model. |
| E8 #8 (e8q37) | False alarms in a fraud system cost far more than missed fraud. Which metric should guide  | Same decision as E2 #31 (e2q36): precision when false positives are costly. B and D are regression metrics and fall without product knowledge. |
| E8 #11 (e8q40) | A recommendation API must answer each user request in under 50 ms. Which serving approach  | Same decision as E2 #21 (e2q40): a per-request latency target calls for a real-time endpoint. A, C and D fall without product knowledge. |
| E8 #15 (e8q38) | Which evaluator metric name gives RMSE in Spark ML? | No scenario: asks the evaluator metric name for RMSE. A, B and C are classification metric names. |
| E8 #19 (e8q12) | Which two calls log several values in one call? Each correct answer is a complete solution | No scenario: asks which calls log several values in one call. Same fact as E5 #30 (e5q10): log_params takes a dictionary. A, C and D are the singular calls. |
| E8 #22 (e8q13) | Which statement about model signatures in Unity Catalog is true? | No scenario: asks about signatures in UC. Same fact as E1 #23 (e1q14): UC requires a signature on model versions. B, C and D fall without product knowledge. |
| E8 #23 (e8q27) | Which approach handles imbalance by adjusting the cut-off rather than the data? | No scenario: asks which approach adjusts the cut-off. Same decision as E5 #41 (e5q28): threshold tuning. The key repeats the stem's word cut-off and the other three all change data. |
| E8 #24 (e8q35) | Which setting in CrossValidator controls how many parameter combinations are evaluated at  | No scenario: asks which CrossValidator setting controls concurrency. Same decision as E3 #35 (e3q34): the parallelism parameter. A, B and D are unrelated settings. |
| E8 #26 (e8q10) | Which information does the MLflow run page show? | No scenario: asks what the run page shows. B, C and D (pull request comments, table grants, billing) fall without product knowledge. |
| E8 #33 (e8q26) | Which algorithm suits predicting a probability that a customer accepts an offer, with coef | Same decision as E4 #18 (e4q26): logistic regression for an interpretable yes or no prediction. A, B and C fall without product knowledge. |
| E8 #35 (e8q21) | Which chart compares the share of churners across five plan types? | A (histogram), B (line chart) and D (scatter plot) fall without product knowledge for a categorical comparison. |
| E8 #36 (e8q14) | Which pattern keeps environments separate in the Unity Catalog model registry? | No scenario: asks which pattern separates environments in the registry. Same decision as E1 #25 (e1q2): one catalog per environment. B, C and D fall without product knowledge. |
| E8 #38 (e8q28) | Which data type most favours deep learning over classical ML? | Common sense: unstructured audio favours deep learning, and A, B and C are all tabular. Same decision as E6 #31 (e6q28). |
| E8 #40 (e8q43) | Which tool scores a feature-store model in batch when you only have the lookup keys? | Same decision as E1 #43 (e1q7): fe.score_batch scores from the keys alone. B, C and D fall without product knowledge. |
| E8 #41 (e8q9) | Which call saves a fitted scikit-learn model as part of the current run? | A (set_tag), B (log_param) and D (log_metric) cannot save a model and fall without product knowledge. |
| E8 #42 (e8q19) | Which statement about removing outliers is correct? | No scenario: asks which statement about removing outliers is correct. Same decision as E3 #44 (e3q21): check whether they are errors or real events. A, B and C are absolute claims. |
| E8 #43 (e8q23) | Why is it a problem to impute missing values using statistics from the whole data set befo | Same principle as E2 #29 (e2q22): imputation statistics come from the training split only. A, C and D fall without product knowledge. |
| E8 #44 (e8q42) | Where do streaming predictions land when you score inside a Lakeflow Spark Declarative Pip | No scenario: asks where streaming predictions land in a pipeline. A, C and D (artifact, tag, endpoint) fall without product knowledge. |
| E8 #45 (e8q8) | Which endpoint type serves feature values directly to an application without a model? | No scenario: asks which endpoint type serves features without a model. B (webhook endpoint) is not an endpoint and A and D serve other things. |

## Other notes (0)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).


## Near-duplicate check (14 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E1Q10 (e1q43) ~ E7Q24 (e7q40) | 0.00 | 1.00 |
| E4Q36 (e4q44) ~ E7Q32 (e7q44) | 0.00 | 1.00 |
| E1Q20 (e1q9) ~ E8Q41 (e8q9) | 0.00 | 0.60 |
| E1Q41 (e1q36) ~ E2Q31 (e2q36) | 0.03 | 0.60 |
| E1Q41 (e1q36) ~ E7Q16 (e7q36) | 0.00 | 0.60 |
| E2Q18 (e2q45) ~ E5Q36 (e5q44) | 0.06 | 0.60 |
| E2Q18 (e2q45) ~ E7Q31 (e7q45) | 0.07 | 0.60 |
| E2Q45 (e2q7) ~ E5Q34 (e5q7) | 0.05 | 0.60 |
| E3Q13 (e3q36) ~ E7Q16 (e7q36) | 0.00 | 0.60 |
| E3Q20 (e3q14) ~ E4Q3 (e4q16) | 0.00 | 0.60 |
| E3Q20 (e3q14) ~ E8Q27 (e8q15) | 0.04 | 0.60 |
| E4Q3 (e4q16) ~ E8Q27 (e8q15) | 0.00 | 0.60 |
| E5Q36 (e5q44) ~ E7Q31 (e7q45) | 0.11 | 0.60 |
| E6Q9 (e6q32) ~ E7Q33 (e7q32) | 0.00 | 0.60 |
