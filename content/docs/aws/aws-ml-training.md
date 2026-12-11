---
id: aws-ml-training
title: Training, tuning and customizing models on AWS
platform: aws
summary: SageMaker AI training jobs and script mode, automatic model tuning, distributed and Spot training, overfitting and catastrophic forgetting, and Bedrock model customization.
verified: 2026-12
---
A SageMaker AI training job runs a container on managed instances, reads data from S3 (or EFS or FSx), writes the model artifact back to S3 and shuts down, so you pay only for training time.

## Training jobs and script mode
tags: aws.ml-train
> - **Built-in algorithm**: pick the algorithm image, set hyperparameters, point at data.
> - **Script mode**: your own training script runs inside an AWS-managed framework container (PyTorch, TensorFlow, scikit-learn, XGBoost, Hugging Face).
> - Extra Python packages come from a `requirements.txt` next to the script; a custom image in **ECR** is needed only for unusual system dependencies.
> - Input channels appear under `/opt/ml/input/data/<channel>`; save the model to `/opt/ml/model` so it is uploaded to S3.

The SageMaker Python SDK (`ModelTrainer` in the current SDK) starts jobs; Boto3 `CreateTrainingJob` or the CLI do the same. Metrics printed to logs can be captured with regex metric definitions and appear in CloudWatch.

## Hyperparameters
tags: aws.ml-train, ml-tuning
> - **Learning rate** too high: loss oscillates or diverges; too low: training is slow.
> - **Batch size**: larger batches use the GPU better but may need a higher learning rate and generalize slightly worse.
> - **Epochs**: one pass over the data; too many lead to overfitting. **Steps** = examples per epoch / batch size × epochs.
> - Regularization (L1, L2, dropout), tree depth and number of rounds control model complexity.

## Automatic model tuning
tags: aws.ml-train, ml-tuning
> - **Bayesian optimization** uses earlier results to choose the next values; good when each job is expensive.
> - **Random search** is independent per job, so it runs many jobs in parallel well.
> - **Grid search** tries every combination of categorical values only.
> - **Hyperband** stops weak configurations early using intermediate metrics; fastest for iterative algorithms.

Define an objective metric (for example `validation:auc`, maximize), ranges (log scale for learning rates) and limits for total and parallel jobs. **Warm start** reuses results of earlier tuning jobs. Early stopping of training jobs (`Auto`) ends jobs that are unlikely to beat the best one; with Hyperband its own early stopping is used.

## Reducing training time and cost
tags: aws.ml-train, aws.ml-cost
> - **Early stopping** ends training when the validation metric stops improving.
> - **Distributed data parallel**: copy the model to every GPU, split the batches (SMDDP library, PyTorch DDP or FSDP).
> - **Model parallel**: split a model that does not fit in one GPU's memory (SMP library: tensor, pipeline and sharded parallelism).
> - **Managed Spot Training**: up to 90% cheaper; set `MaxWaitTimeInSeconds` larger than `MaxRuntimeInSeconds` and use **checkpoints** in S3.

Spot training never falls back to On-Demand: if capacity is missing the job waits until the maximum wait time. Keep instances, data and FSx in the same Availability Zone and use EFA-enabled instances for multi-node training. **SageMaker HyperPod** provides persistent, self-healing clusters for very long foundation model training.

## Overfitting, underfitting and forgetting
tags: aws.ml-train, ml-algorithms
> - **Overfitting**: training error low, validation error high. Add data, regularize, simplify, stop earlier, augment.
> - **Underfitting**: both errors high. Add features, use a more expressive model, train longer, reduce regularization.
> - **Catastrophic forgetting**: fine-tuning on a narrow dataset erases general skills. Mix in general data, lower the learning rate, train fewer epochs, or use parameter-efficient methods such as **LoRA**.
> - A loss that becomes `NaN` usually means a learning rate that is too high, bad input values or exploding gradients.

## Combining models
tags: aws.ml-train, ml-algorithms
> - **Bagging** (random forest) reduces variance by averaging models trained on samples.
> - **Boosting** (XGBoost) adds models that correct earlier errors.
> - **Stacking** trains a meta-model on the predictions of base models.
> - AutoGluon-Tabular ensembles and stacks automatically.

## Customizing foundation models
tags: aws.ml-train, aws.ml-genai-data
> - **Prompt engineering**: instructions, few-shot examples, output format, role; managed with Bedrock Prompt Management.
> - **Supervised fine-tuning**: labeled prompt and completion pairs teach a task or style.
> - **Continued pre-training**: unlabeled domain text adds domain knowledge.
> - **Distillation**: a large teacher model trains a smaller, cheaper student for one use case. **Reinforcement fine-tuning** learns from a reward function.

A customized Bedrock model is used through **Provisioned Throughput** or an on-demand **custom model deployment**. In SageMaker AI you can fine-tune JumpStart or Hugging Face models in training jobs and host them on endpoints. Keep the base model, training data version and hyperparameters together for every fine-tuned version.

## Optimizing retrieval
tags: aws.ml-train, aws.ml-kb
> - Tune **chunk size and overlap**, then the **number of results** returned.
> - Add a **reranker** and **metadata filters** to cut irrelevant chunks.
> - Try **hybrid search** when exact terms (codes, names) matter.
> - Compare embedding models and dimensions on your own queries with retrieval evaluations.
