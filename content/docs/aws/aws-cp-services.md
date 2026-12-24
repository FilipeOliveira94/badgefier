---
id: aws-cp-services
title: AWS core services for the Cloud Practitioner
platform: aws
summary: Ways to use AWS, global infrastructure, compute, databases, networking, storage, AI and analytics, and the other service families on the exam.
verified: 2026-12
---
Cloud Practitioner questions test recognition: given a need, name the service. Learn one sentence per service and the few pairs that are easy to mix up.

## Ways to use AWS and deployment options
tags: aws-cp.infra
> - **AWS Management Console**: web UI, good for one-time tasks and learning.
> - **AWS CLI** and **SDKs**: programmatic access through the APIs, good for scripts and applications.
> - **Infrastructure as code** with **AWS CloudFormation** (templates create stacks of resources) for repeatable, version-controlled environments.
> - Managed deployment: **AWS Elastic Beanstalk** (upload code, AWS provisions the platform), **Amazon Lightsail** (simple bundled virtual servers at a fixed monthly price).

Choose the console for an occasional manual change, the CLI or SDK to automate API calls, and CloudFormation when the same environment must be created again and again.

## Global infrastructure
tags: aws-cp.infra
> - A **Region** is a geographic area with **at least three Availability Zones**; you choose Regions for **latency to users, data sovereignty/compliance, service availability and price**.
> - An **Availability Zone** is one or more discrete data centers with redundant power and networking; AZs in a Region are physically separate (many kilometres apart, within about 100 km) and **don't share single points of failure**.
> - **Edge locations** (points of presence) cache content for **CloudFront** and serve **Route 53** DNS and **Global Accelerator** close to users.
> - **Local Zones** put compute near a metro area; **AWS Outposts** runs AWS infrastructure in your own data center.

High availability = deploy across **multiple AZs**. Disaster recovery, business continuity, very low latency for global users and data residency rules are reasons to use **multiple Regions**.

## Compute
tags: aws-cp.compute
> - **Amazon EC2**: virtual servers. Families: **general purpose** (balanced), **compute optimized** (batch, gaming, HPC), **memory optimized** (large in-memory databases), **storage optimized** (high local I/O), **accelerated computing** (GPUs for ML and graphics).
> - **Containers**: **Amazon ECS** (AWS's orchestrator), **Amazon EKS** (managed Kubernetes), images in **Amazon ECR**.
> - **Serverless**: **AWS Lambda** runs functions on events, billed per request and duration (max 30 minutes per on-demand invocation; 15 before November 2026); **AWS Fargate** runs containers without managing servers.
> - **EC2 Auto Scaling** adds and removes instances to follow demand (elasticity); **Elastic Load Balancing** spreads traffic across healthy targets in several AZs.

Load balancer types: **Application** (HTTP/HTTPS, path and host routing), **Network** (TCP/UDP, very high performance, static IPs), **Gateway** (third-party virtual appliances). **AWS Batch** runs batch jobs at any scale.

## Databases
tags: aws-cp.database
> - **Amazon RDS**: managed relational databases (MySQL, PostgreSQL, MariaDB, Oracle, SQL Server, Db2); AWS handles patching, backups and Multi-AZ failover.
> - **Amazon Aurora**: AWS-built MySQL- and PostgreSQL-compatible relational engine with higher performance and storage replicated across three AZs.
> - **Amazon DynamoDB**: serverless **NoSQL key-value** database with single-digit-millisecond latency at any scale.
> - **Amazon ElastiCache**: **in-memory** cache (Valkey, Redis OSS, Memcached) to cut database load and latency.
> - Others: **Amazon Neptune** (graph), **Amazon DocumentDB** (MongoDB-compatible documents), **Amazon Redshift** (data warehouse).

**EC2-hosted vs managed**: run the database yourself on EC2 when you need OS-level access or an unsupported engine; choose RDS or Aurora to hand patching, backups and high availability to AWS. **Migration**: **AWS DMS** moves data with minimal downtime (same or different engines); **AWS SCT** converts the schema and code when the engine changes.

## Networking
tags: aws-cp.network
> - **Amazon VPC**: your isolated network. **Public subnets** route to an **internet gateway**; **private subnets** reach the internet through a **NAT gateway**.
> - **Security groups**: **stateful** firewalls at the **instance (ENI) level**, allow rules only. **Network ACLs**: **stateless**, at the **subnet** level, allow and deny rules.
> - **Amazon Route 53**: DNS, domain registration, health checks and routing policies (latency, failover, geolocation, weighted).
> - Connectivity: **AWS Site-to-Site VPN** (encrypted tunnel over the internet, fast to set up), **AWS Direct Connect** (dedicated private connection, consistent performance), **AWS Client VPN** (individual users).

Also on the exam: **Amazon CloudFront** (CDN that caches at edge locations), **AWS Global Accelerator** (anycast IPs over the AWS network), **AWS Transit Gateway** (hub that connects many VPCs and on-premises networks), **AWS PrivateLink** (private access to services without the internet), **Amazon API Gateway** (create and manage APIs). **Amazon Inspector** also reports unintended network reachability.

## Storage
tags: aws-cp.storage, aws.storage
> - **Amazon S3**: object storage, 11 nines durability. Classes: **Standard**, **Intelligent-Tiering** (unknown access patterns), **Standard-IA** and **One Zone-IA** (infrequent access), **Glacier Instant Retrieval**, **Glacier Flexible Retrieval**, **Glacier Deep Archive** (cheapest, hours to restore).
> - **Lifecycle policies** move objects to cheaper classes or delete them after a set time.
> - **Block storage**: **Amazon EBS** volumes persist independently, live in **one AZ** and attach to EC2; **instance store** is temporary disk lost when the instance stops.
> - **File storage**: **Amazon EFS** (managed NFS for Linux, many instances, multi-AZ), **Amazon FSx** (Windows File Server, Lustre, NetApp ONTAP, OpenZFS).

**AWS Storage Gateway** gives on-premises applications access to cloud storage with a local cache (hybrid). **AWS Backup** centralises backup policies across services and accounts. **AWS Elastic Disaster Recovery** replicates servers for fast recovery into AWS.

## AI, machine learning and analytics
tags: aws-cp.ai, aws-cp.analytics
> - **Amazon SageMaker AI**: build, train and deploy your own ML models.
> - Pre-trained AI services: **Lex** (chatbots), **Polly** (text to speech), **Transcribe** (speech to text), **Translate** (language translation), **Comprehend** (sentiment and entities in text), **Rekognition** (image and video analysis), **Textract** (extract text and tables from documents).
> - Analytics: **Athena** (SQL on S3, serverless), **Kinesis** (real-time streaming data), **AWS Glue** (serverless ETL and Data Catalog), **AWS Quick Sight** (BI dashboards, formerly Amazon QuickSight, now a feature of AWS Quick; the exam guide lists it as Amazon Quick), **Redshift** (data warehouse), **EMR** (managed Spark and Hadoop), **OpenSearch Service** (search and log analytics).

Pairs to keep apart: Polly speaks, Transcribe listens; Comprehend understands text, Textract reads scanned documents; Athena queries files in place, Redshift loads data into a warehouse. Several 2026 changes: Amazon Kendra and Amazon Q Business are closed to new customers, and Amazon Bedrock is the service for building generative AI apps on foundation models.

## Other service families
tags: aws-cp.services
> - Application integration: **SNS** (publish/subscribe notifications to many subscribers: email, SMS, Lambda), **SQS** (message queue that decouples producers and consumers), **EventBridge** (event bus and schedules that route events to targets), **Step Functions** (workflow orchestration).
> - Business apps: **Amazon Connect Customer** (cloud contact center, formerly Amazon Connect, the name the exam guide still uses), **Amazon SES** (send bulk and transactional email).
> - Developer tools: **CodeBuild** (compile and test), **CodePipeline** (CI/CD release pipeline), **X-Ray** (trace requests across distributed apps).
> - End-user computing: **Amazon WorkSpaces** (virtual desktops), **Amazon WorkSpaces Applications** (stream apps, formerly AppStream 2.0, the name the exam guide still uses). Web and mobile: **AWS Amplify**. IoT: **AWS IoT Core** connects devices.

Management tools that show up: **AWS Systems Manager** (operate and patch fleets, Session Manager, Parameter Store), **AWS Health Dashboard** (events affecting your resources), **Service Quotas**, **AWS License Manager**, **AWS Compute Optimizer**, **AWS Service Catalog**.
