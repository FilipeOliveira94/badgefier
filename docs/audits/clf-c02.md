# Question audit: CLF-C02 (clf-c02)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report clf-c02` after editing `clf-c02.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 19 | 31 | 0 | 0 | 1.62 | 1.70 | 19 | 19 |
| 2 | 50 | 19 | 29 | 2 | 0 | 1.66 | 1.74 | 18 | 19 |
| 3 | 50 | 21 | 29 | 0 | 0 | 1.58 | 1.64 | 23 | 23 |
| 4 | 50 | 27 | 22 | 1 | 0 | 1.48 | 1.58 | 24 | 29 |
| 5 | 50 | 24 | 26 | 0 | 0 | 1.52 | 1.52 | 26 | 36 |
| 6 | 50 | 24 | 25 | 1 | 0 | 1.54 | 1.56 | 25 | 41 |
| 7 | 50 | 32 | 18 | 0 | 0 | 1.36 | 1.38 | 32 | 44 |
| 8 | 50 | 26 | 24 | 0 | 0 | 1.48 | 1.48 | 27 | 44 |
| All | 400 | 192 | 204 | 4 | 0 | 1.53 | 1.57 | 194 | 255 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Cloud Concepts | 96 | 1.52 | 1.96 | 0% |
| 2 Security and Compliance | 120 | 1.43 | 2.64 | 0% |
| 3 Cloud Technology and Services | 136 | 1.60 | 2.48 | 1% |
| 4 Billing, Pricing, and Support | 48 | 1.62 | 1.96 | 6% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (118)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E2 #41 (e2q37) | Which feature acts as a stateless firewall at the subnet level and supports both allow and | No scenario. Same distinction as E1 #45 (e1q36): stateless subnet-level network ACL versus stateful instance-level security group. |
| E3 #7 (e3q29) | Which statement about Availability Zones is correct? | No scenario. Same fact as E1 #16 (e1q29): Availability Zones are isolated, separate facilities within a Region. |
| E3 #50 (e3q4) | Which cost is typically fixed when you run your own data center, but becomes variable on A | No scenario. A, B and C (office rent, owned licenses, salaries) are unrelated to hosting. Same decision as E1 #24 (e1q4): fixed capital cost becomes variable. |
| E4 #5 (e4q4) | A company's data center was sized for peak demand that happens only two days a year. What  | A, B and C are not on-premises costs and fall without product knowledge. Same decision as E1 #7 (e1q1): sizing for peak wastes capacity, which the cloud avoids. |
| E4 #10 (e4q47) | Which two are benefits of consolidated billing in AWS Organizations? Each correct answer i | No scenario. A, B and C (encryption, free Enterprise Support, unlimited quotas) are not billing benefits. Same facts as E2 #20 (e2q48): one bill and pooled usage for volume pricing. |
| E4 #14 (e4q5) | Which of these is an example of a variable cost in the AWS Cloud? | No scenario. Same concept as E1 #24 (e1q4): fixed capital cost versus variable pay-per-use cost. |
| E4 #19 (e4q16) | Which of these is an inherited control that a customer fully inherits from AWS? | No scenario. Same fact as E2 #44 (e2q13): physical and environmental controls belong fully to AWS. |
| E4 #26 (e4q31) | Which is a key characteristic of AWS Lambda? | No scenario. Same fact as E1 #48 (e1q32): Lambda bills only while code runs. |
| E4 #31 (e4q39) | Which statement about EC2 instance store is correct? | No scenario. Same fact as E2 #3 (e2q39): instance store is temporary and lost when the instance stops, unlike EBS. |
| E4 #34 (e4q13) | For Amazon S3, which task is the customer's responsibility? | No scenario. Same fact as E3 #3 (e3q13): access control to data is always the customer's. |
| E4 #35 (e4q6) | Which statement about economies of scale on AWS is correct? | No scenario. A, B and C are implausible and fall without product knowledge. Same fact as E2 #25 (e2q3): scale lowers AWS prices. |
| E4 #36 (e4q2) | A company can test a new product idea on AWS for a week and shut everything down if it fai | A, C and D (guaranteed success, permanent ownership, fixed pricing) fall without product knowledge. Same benefit as E2 #46 (e2q2): cheap, fast experiments. |
| E4 #44 (e4q27) | What is the main purpose of AWS CloudTrail? | No scenario. Same fact as E1 #32 (e1q25): CloudTrail records account activity and API calls. |
| E5 #4 (e5q5) | Which practice is an example of rightsizing? | No scenario. A, B and C describe overprovisioning and fall without product knowledge. Same decision as E1 #3 (e1q5): downsize a lightly used instance. |
| E5 #8 (e5q47) | Which tool should a company use to see which service caused last month's cost increase? | Same decision as E2 #13 (e2q47): Cost Explorer for analysing past costs. |
| E5 #14 (e5q4) | A company calculates the total cost of ownership of its on-premises servers. Which item is | B, C and D are AWS charges, not on-premises costs, and fall without product knowledge. Same fact as E2 #16 (e2q4): power and cooling are on-premises costs. |
| E5 #16 (e5q3) | A company's website must stay available even if an entire data center loses power. Which b | Same decision as E1 #27 (e1q30): spread across Availability Zones to survive a data center failure. |
| E5 #17 (e5q23) | Which service detects unusual API activity, such as calls from a known malicious IP addres | Same decision as E1 #5 (e1q21): GuardDuty detects threats from account activity. |
| E5 #21 (e5q26) | Which two can AWS Organizations do? Each correct answer is a complete solution. | No scenario. C, D and E (Inspector, CloudFront, Translate) are unrelated to Organizations. Both correct picks repeat E1 #22 (e1q26) and E2 #20 (e2q48). |
| E5 #24 (e5q16) | For each task on Amazon EC2, select Yes if AWS is responsible. | Statements about EC2 responsibility; no situation. Statement 2 repeats E1 #10 (e1q13): guest OS patching is the customer's. |
| E5 #27 (e5q13) | Which statement about the shared responsibility model for Amazon RDS is correct? | No scenario. Same decision as E1 #29 (e1q14): with RDS, AWS patches the engine and the customer keeps users and data. |
| E5 #28 (e5q25) | Which service provides a single place to monitor the performance of applications and resou | No scenario. Same decision as E2 #2 (e2q26): CloudWatch for monitoring, dashboards and alarms. |
| E5 #29 (e5q22) | A security team wants to find third-party intrusion detection software that runs on AWS. W | Same decision as E4 #37 (e4q50): AWS Marketplace for third-party software. |
| E5 #30 (e5q29) | A company needs a repeatable deployment of the same network and servers in five AWS Region | Same decision as E1 #9 (e1q28): infrastructure as code for repeatable environments. |
| E5 #31 (e5q18) | Which task requires signing in as the AWS account root user? | No scenario. Same decision as E1 #49 (e1q18): which tasks only the root user can perform. |
| E5 #33 (e5q21) | Which service helps identify unintended network access to EC2 instances as well as softwar | No scenario. Same decision as E2 #22 (e2q21): Inspector for vulnerability scanning. |
| E5 #36 (e5q6) | Why can automation reduce costs in the cloud? | No scenario. B, C and D are implausible. Same decision as E2 #39 (e2q5): automation cuts idle resources and cost. |
| E5 #37 (e5q7) | Which pillar of the Well-Architected Framework would recommend using managed services and  | No scenario. Same decision as E1 #46 (e1q8): Sustainability pillar. |
| E5 #38 (e5q27) | Which statement about AWS CloudTrail and AWS Config is correct? | No scenario. Same split as E1 #32 (e1q25): CloudTrail records API calls, Config records resource state. |
| E5 #40 (e5q34) | An application migrating to AWS needs a relational database without the team managing back | C and D fall without product knowledge (the stem says relational). Same decision as E4 #1 (e4q34): RDS as the managed relational database. |
| E5 #41 (e5q15) | A company stores credit card numbers in DynamoDB. Who is responsible for classifying this  | Same fact as E3 #3 (e3q13): data classification and access decisions are always the customer's. |
| E5 #48 (e5q1) | Which benefit lets a company deliver its application with low latency to customers on seve | A, C and D (fixed capacity, one site, one server) fall without product knowledge. Same benefit as E2 #28 (e2q1): go global in minutes. |
| E5 #49 (e5q17) | Which practice helps protect the AWS account root user? | No scenario. A, B and D (disable MFA, daily use, sharing) are bad practice anyone would reject. Same topic as E1 #19 (e1q17): protecting the root user. |
| E6 #1 (e6q29) | Which are reasons to use multiple AWS Regions? Choose the best answer. | No scenario. A, C and D are implausible and fall without product knowledge. Same decision as E2 #7 (e2q29): reasons to use more than one Region. |
| E6 #2 (e6q22) | A company wants AWS to automatically renew the TLS certificate on its CloudFront distribut | Same decision as E2 #31 (e2q24): AWS Certificate Manager for auto-renewed certificates. |
| E6 #3 (e6q47) | Which tool helps compare the estimated cost of running a workload on EC2 versus Lambda bef | Same decision as E1 #50 (e1q48): Pricing Calculator to estimate cost before building. |
| E6 #5 (e6q34) | A leaderboard needs microsecond reads and must reduce load on a backend database. Which se | Same decision as E2 #23 (e2q35): ElastiCache to cache results and offload a database. |
| E6 #6 (e6q16) | A company enables server-side encryption on its S3 objects. Under the shared model, what d | Same decision as E3 #45 (e3q16) statement 1: choosing to encrypt S3 data is the customer's responsibility. |
| E6 #8 (e6q23) | Which statement about AWS Shield Standard is correct? | No scenario. Same fact as E1 #23 (e1q23): Shield Standard is automatic and free. |
| E6 #9 (e6q26) | Which service automatically sets up a multi-account environment with logging, identity and | No scenario. A, C and D (CloudFront, Beanstalk, Lambda) fall without product knowledge. Same decision as E2 #19 (e2q25): Control Tower for a governed multi-account setup. |
| E6 #10 (e6q5) | A company stops paying for unused weekend capacity by scheduling development environments  | Same scenario and answer as E2 #39 (e2q5): shutting down unused development resources to cut cost. |
| E6 #11 (e6q49) | Which AWS Support plan includes AWS Security Incident Response at no additional cost and a | Same answer as E1 #20 (e1q49): Enterprise Support has the designated TAM. rationale: D's why line says Developer Support is discontinued, but support-plans-eos.html says it ends on 2027-01-01. |
| E6 #15 (e6q11) | A company moves its application from on-premises virtual machines to EC2 and switches its  | Same decision as E3 #48 (e3q10): moving a database to RDS without code changes is Replatform. |
| E6 #16 (e6q6) | Which AWS feature helps a company with BYOL Windows Server licenses that are tied to physi | B and C (S3 Express One Zone, Lambda SnapStart) fall without product knowledge. Same decision as E2 #33 (e2q6): Dedicated Hosts for per-core licenses. |
| E6 #17 (e6q46) | Which data transfer generally incurs a charge? | No scenario. Same fact as E1 #34 (e1q46): inbound transfer is free and outbound is charged. |
| E6 #18 (e6q25) | Which service records API calls made in an AWS account and delivers log files to an S3 buc | No scenario. Same fact as E1 #32 (e1q25): CloudTrail records API calls. |
| E6 #20 (e6q7) | A team wants to choose the best compute option for each part of a workload and review that | Same practice and pillar as E3 #41 (e3q7): right resource types, reviewed over time, is Performance Efficiency. |
| E6 #21 (e6q35) | Which statement about AWS DMS is correct? | No scenario. Same fact as E2 #36 (e2q12): DMS keeps the source database running. |
| E6 #23 (e6q14) | Which item is the customer's responsibility in every service model? | No scenario. Same fact as E3 #3 (e3q13): access management is always the customer's. |
| E6 #24 (e6q1) | A ticketing site sells out concerts in minutes. Its servers are idle the rest of the week. | Same scenario and answer as E1 #31 (e1q2): spiky load handled by elasticity. |
| E6 #27 (e6q4) | Which of these is a fixed cost in a traditional data center? | No scenario. The key is the only fixed cost of the four. Same concept as E1 #24 (e1q4): fixed capital cost versus variable cost. |
| E6 #28 (e6q2) | Which statement describes the speed and agility benefit of the AWS Cloud? | No scenario. A, B and C are implausible and fall without product knowledge. Same benefit as E2 #46 (e2q2): agility. |
| E6 #29 (e6q38) | Which service registers domain names and manages DNS records? | No scenario. Same fact as E1 #44 (e1q38): Route 53 is the DNS service. |
| E6 #30 (e6q30) | Which AWS service provisions resources from a template written in JSON or YAML? | No scenario. Same fact as E1 #9 (e1q28): CloudFormation provisions from templates. |
| E6 #33 (e6q15) | Who is responsible for configuration management of the guest operating system on EC2? | No scenario. Same fact as E1 #10 (e1q13): the customer manages the guest OS on EC2. |
| E6 #34 (e6q21) | Which service protects against common web exploits by letting you block requests from spec | No scenario. Same decision as E2 #15 (e2q22): AWS WAF filters web requests. |
| E6 #37 (e6q3) | A manufacturing company keeps its factory control systems on premises and connects them to | Same decision as E1 #37 (e1q3): on-premises systems connected to AWS are a hybrid deployment. |
| E6 #38 (e6q27) | Which AWS tool reports when IAM permissions were last used so that unused ones can be remo | No scenario. Same decision as E3 #38 (e3q26): IAM last accessed information for unused permissions. |
| E6 #41 (e6q45) | What is the main trade-off of Spot Instances? | No scenario. A, B and C are implausible. Same fact as E1 #4 (e1q45): Spot is cheap but can be interrupted. |
| E6 #43 (e6q31) | A web app's EC2 fleet should add instances when demand rises and remove them at night. Wha | Same decision as E2 #12 (e2q33): EC2 Auto Scaling adds and removes instances with demand. |
| E6 #45 (e6q37) | Which connectivity option is fastest to set up when a branch office needs an encrypted lin | Same decision as E2 #1 (e2q38): Site-to-Site VPN is the quick encrypted link. |
| E6 #46 (e6q33) | Which service runs containers on ECS without the team choosing instance types or patching  | Same decision as E2 #35 (e2q31): Fargate for containers without managing instances. |
| E7 #2 (e7q45) | A company wants a discount on Lambda and Fargate usage in exchange for a commitment. Which | Same decision as E2 #38 (e2q45): Compute Savings Plans cover Lambda and Fargate. |
| E7 #5 (e7q6) | Which statement about the license-included model on EC2 is correct? | No scenario. Same fact as E3 #24 (e3q6): license-included pricing bundles the license. |
| E7 #7 (e7q29) | A team wants to deploy a web app by uploading code, while AWS provisions EC2, load balanci | A, B and C (Direct Connect, Glacier, Neptune) fall without product knowledge. Same decision as E3 #11 (e3q28): Elastic Beanstalk for uploaded code. |
| E7 #8 (e7q11) | A company migrates hundreds of servers quickly with no changes, planning to optimise later | Same decision as E1 #30 (e1q11): unchanged quick move is Rehost. |
| E7 #9 (e7q16) | Why does the customer's responsibility differ between EC2 and RDS? | No scenario. Same point as E3 #22 (e3q14): managed services shift more responsibility to AWS. |
| E7 #12 (e7q17) | Which IAM entity should a Lambda function use to write to a DynamoDB table? | Foundational fact (a function uses its execution role); A, B and D (root, group, user) are practices nobody would pick. Same decision as E1 #36 (e1q19): a role instead of long-term keys. |
| E7 #16 (e7q12) | Which AWS resource helps teams plan migrations with detailed guides and patterns, such as  | No scenario. A, B and D (Trusted Advisor, Shield, Budgets) are unrelated to migration guides. Same fact as E4 #40 (e4q49): Prescriptive Guidance. |
| E7 #17 (e7q13) | Which task does AWS handle for Amazon S3 under the shared responsibility model? | No scenario. Same split as E4 #34 (e4q13): AWS runs S3 infrastructure, the customer controls access and encryption. |
| E7 #18 (e7q37) | Which statement about network ACLs is correct? | No scenario. Same fact as E2 #41 (e2q37): network ACLs are stateless. |
| E7 #21 (e7q24) | Which two services help protect web applications from attacks? Each correct answer is a co | No scenario. A, C and E are unrelated to web protection. Both picks repeat E2 #15 (e2q22) for WAF and E1 #23 (e1q23) for Shield. |
| E7 #23 (e7q15) | For each statement about AWS Lambda, select Yes if it is the customer's responsibility. | Statements about Lambda responsibility; no situation. Same split as E2 #29 (e2q14): code and IAM are the customer's, the environment is AWS's. |
| E7 #24 (e7q21) | Which AWS service makes it easy to discover and protect sensitive data in Amazon S3 at sca | No scenario. Same fact as E2 #26 (e2q23): Macie discovers sensitive data in S3. |
| E7 #25 (e7q9) | Which two design principles belong to the Sustainability pillar? Each correct answer is a  | No scenario. Same principles as E5 #37 (e5q7): maximise utilisation and use managed services under Sustainability. |
| E7 #27 (e7q38) | A company wants consistent, high-bandwidth connectivity to AWS for daily transfers of larg | Same decision as E1 #17 (e1q37): Direct Connect for dedicated, consistent connectivity. |
| E7 #28 (e7q28) | Which statement about AWS edge locations is correct? | No scenario. Same fact as E2 #42 (e2q30): edge locations serve content close to users. |
| E7 #29 (e7q4) | Which statement best compares on-premises and cloud costs? | No scenario. Same concept as E1 #24 (e1q4): capital expense becomes operating expense. |
| E7 #31 (e7q25) | Which service can show which resources in an account are noncompliant with a rule such as  | Same decision as E4 #32 (e4q26): AWS Config rules evaluate resource compliance. |
| E7 #32 (e7q18) | Which action is a root-user-only task? | No scenario. Same decision as E1 #49 (e1q18): tasks only the root user can perform. |
| E7 #33 (e7q5) | A company runs a development database 24 hours a day but uses it only during office hours. | A, B and D raise cost and fall without product knowledge. Same decision as E2 #39 (e2q5): stop idle resources outside use hours. |
| E7 #40 (e7q34) | Which database is best for storing user session data as key-value items with predictable s | Same decision as E1 #14 (e1q34): DynamoDB for key-value, low-latency workloads. |
| E7 #42 (e7q1) | A company used to wait six weeks for new servers. On AWS it launches them in minutes. Whic | Same benefit as E2 #46 (e2q2): agility, resources in minutes. |
| E7 #44 (e7q30) | Which is a benefit of using multiple Availability Zones? | No scenario. B, A and D are unrelated to AZs. Same decision as E1 #27 (e1q30): multiple AZs survive one AZ failing. |
| E7 #45 (e7q35) | Which statement about Amazon Aurora is correct? | No scenario. Same fact as E2 #11 (e2q34): Aurora is MySQL and PostgreSQL compatible. |
| E7 #47 (e7q22) | A company's key management policy requires automatic yearly rotation of its encryption key | Same service decision as E1 #13 (e1q24): AWS KMS manages encryption keys. |
| E7 #50 (e7q2) | What does it mean that AWS lets you "stop guessing capacity"? | No scenario. B, C and D are implausible. Same benefit as E1 #7 (e1q1): stop guessing capacity. |
| E8 #1 (e8q6) | A company with existing SQL Server licenses with Software Assurance wants to reduce cost o | Same decision as E1 #21 (e1q6): bring your own license to reuse owned licenses. |
| E8 #2 (e8q24) | Which statement about compliance on AWS is correct? | No scenario. Same fact as E5 #10 (e5q24): compliance scope differs by service and programs list the services in scope. |
| E8 #4 (e8q36) | Which statement correctly compares security groups and network ACLs? | No scenario. Same distinction as E1 #45 (e1q36): security groups are stateful, network ACLs stateless. |
| E8 #5 (e8q31) | A company wants to run containers using Kubernetes tools and APIs without managing the con | Same decision as E2 #10 (e2q32): EKS for managed Kubernetes. |
| E8 #8 (e8q35) | Which service is purpose-built for fraud detection queries that follow links between accou | Same decision as E3 #36 (e3q35): Neptune for relationship-heavy graph queries. |
| E8 #10 (e8q37) | Which service caches dynamic and static content at the edge and integrates with AWS WAF an | No scenario. Same fact as E3 #34 (e3q38): CloudFront caches content at the edge. |
| E8 #14 (e8q2) | A company's analytics platform automatically adds compute nodes during month-end processin | Same scenario and answer as E1 #31 (e1q2): automatic scale up and down is elasticity. |
| E8 #15 (e8q41) | Which service lets analysts query data in place in Amazon S3 using standard SQL and pay on | Same decision as E1 #39 (e1q42): Athena for SQL on S3 without servers. |
| E8 #18 (e8q33) | Which service runs code in response to an S3 upload without any servers to manage? | Same decision as E1 #48 (e1q32): Lambda for event-driven code without servers. |
| E8 #20 (e8q45) | Which purchasing option offers the deepest discount for flexible, interruptible workloads  | Same decision as E1 #4 (e1q45): Spot for interruptible workloads. |
| E8 #22 (e8q4) | Which of these costs does a company avoid by running on AWS instead of buying its own serv | No scenario. A, B and C are costs that remain, so D is the only item of its kind. Same concept as E2 #16 (e2q4): hardware and facility costs are not paid directly on AWS. |
| E8 #23 (e8q22) | Which service encrypts data with keys stored in hardware security modules managed by AWS,  | No scenario. Same decision as E1 #13 (e1q24): AWS KMS manages encryption keys. |
| E8 #25 (e8q32) | Which statement about Elastic Load Balancing and Auto Scaling is correct? | No scenario. Same split as E2 #12 (e2q33): Auto Scaling changes capacity, ELB spreads traffic. |
| E8 #26 (e8q30) | Which option should a company choose for a task it will run once to check a resource setti | Same scenario and answer as E3 #27 (e3q30): a one-off task suits the console or a single command. |
| E8 #30 (e8q15) | Who trains AWS employees on security, and who trains the customer's employees? | No scenario. Same fact as statement 3 of E1 #43 (e1q16): awareness and training is a shared control. |
| E8 #32 (e8q34) | A company wants to run a relational database itself on EC2. What does it gain compared wit | Same decision as E3 #39 (e3q34): choose EC2 over RDS for OS-level control. |
| E8 #33 (e8q27) | Which two services provide governance controls across multiple accounts? Each correct answ | No scenario. A, C and D (Amplify, Lex, Polly) are unrelated to governance. Same decision as E2 #19 (e2q25) and E1 #22 (e1q26): Control Tower and Organizations. |
| E8 #34 (e8q13) | Which responsibility always stays with AWS, for every service? | No scenario. Same fact as E1 #41 (e1q15): the infrastructure is AWS's side of the shared responsibility model. |
| E8 #35 (e8q3) | For each statement about the benefits of the AWS Cloud, select Yes if it is true. | Statements about cloud benefits; no situation. Statements 1 and 3 repeat E1 #24 (e1q4) and E2 #28 (e2q1). |
| E8 #36 (e8q26) | Which feature of CloudWatch notifies an operator through SNS when a metric crosses a thres | Same decision as E2 #2 (e2q26): CloudWatch alarms on metric thresholds. |
| E8 #37 (e8q16) | Under the shared responsibility model, which task is the customer's for an EC2-hosted data | Same split as E1 #10 (e1q13): the customer handles guest-level tasks for an EC2-hosted workload. |
| E8 #38 (e8q21) | A company wants threat detection that also covers malware on EBS volumes and suspicious S3 | B, C and D (Polly, Budgets, Artifact) fall without product knowledge. Same decision as E1 #5 (e1q21): GuardDuty for threat detection. |
| E8 #39 (e8q43) | Which service is a fully managed message queue with standard and FIFO queues? | No scenario. Same decision as E1 #1 (e1q43): SQS as the message queue. |
| E8 #40 (e8q14) | A company uses AWS Elastic Beanstalk for a web app. Which is still the company's responsib | A is the only customer-owned item among four AWS-side options. Same point as E2 #29 (e2q14): code and permissions stay with the customer on managed platforms. |
| E8 #41 (e8q25) | Which service tracks configuration changes to resources and lets you see what a resource l | No scenario. Same fact as E2 #40 (e2q27): Config records configuration history. |
| E8 #42 (e8q28) | Which statement about Infrastructure as Code is correct? | No scenario. Same fact as E1 #9 (e1q28): infrastructure as code makes environments repeatable. |
| E8 #43 (e8q39) | Which service offers NFS file storage that grows and shrinks automatically and is shared b | No scenario. Same fact as E1 #2 (e1q40): EFS is the shared NFS file system. |
| E8 #44 (e8q47) | Which statement about AWS Cost Explorer is correct? | No scenario. Same fact as E2 #13 (e2q47): Cost Explorer analyses past spend and forecasts. |
| E8 #45 (e8q9) | How many pillars does the AWS Well-Architected Framework have? | No scenario. Same fact as E5 #23 (e5q9): the six Well-Architected pillars. |
| E8 #47 (e8q23) | Where can a customer read AWS's latest security announcements and best-practice posts? | No scenario. B, C and D are unrelated to security announcements. Same fact as E3 #1 (e3q24): the AWS Security Blog. |
| E8 #48 (e8q42) | A company wants to identify inappropriate content in user-uploaded videos. Which service f | Same decision as E3 #23 (e3q41): Rekognition for image and video analysis. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (10)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #19 (e1q17) | What is the recommended first step to protect the AWS account root user? | No scenario. B, C and A (root access keys, sharing the password, daily use) are practices nobody would pick, and MFA is widely known as the first protection. |
| E2 #8 (e2q17) | Which practice follows the principle of least privilege? | No scenario. B, C and D (admin for all, full access, one shared login) are bad practice anyone would reject, and the key restates the principle's name. |
| E3 #15 (e3q20) | Who creates and maintains AWS managed policies? | No scenario. A, B and C (the attached user, Marketplace sellers, root) are implausible, and the key echoes the phrase AWS managed policy. |
| E4 #21 (e4q1) | Which statement describes pay-as-you-go pricing in the AWS Cloud? | No scenario. A, C and D (flat fee, per employee, five-year prepay) are implausible, and the key restates the term pay-as-you-go. |
| E5 #35 (e5q30) | How far apart are Availability Zones in the same Region? | No scenario. The distance between Availability Zones drives no decision, and A, B and C (different continents, one building, exactly 1 km) fall without product knowledge. |
| E5 #39 (e5q48) | Which type of cost allocation tag is created by AWS, such as one recording who created a r | No scenario. The key repeats the stem's created by AWS wording, and the fact drives no decision. |
| E5 #49 (e5q17) | Which practice helps protect the AWS account root user? | No scenario. A, B and D (disable MFA, daily use, sharing) are bad practice anyone would reject. Same topic as E1 #19 (e1q17): protecting the root user. |
| E7 #12 (e7q17) | Which IAM entity should a Lambda function use to write to a DynamoDB table? | Foundational fact (a function uses its execution role); A, B and D (root, group, user) are practices nobody would pick. Same decision as E1 #36 (e1q19): a role instead of long-term keys. |
| E8 #3 (e8q20) | What should a company do with access keys that an IAM user no longer needs? | Foundational practice (remove unused keys). A, C and D (public repo, sharing, attaching to root) are practices nobody would pick. |
| E8 #12 (e8q17) | Which is an example of multi-factor authentication? | No scenario. A, C and D (two passwords, reused password, key in a file) fall without product knowledge, and a password plus a code is widely known as MFA. |

## Low-context stems (194)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #5 (e1q21) | Which service continuously analyses CloudTrail events, VPC Flow Logs and DNS logs to detec | Asks which service does a described job; no scenario. Acceptable recall: identifying a security service by function is the outline skill. |
| E1 #6 (e1q27) | Which two services help a company audit and assess compliance of its AWS resources over ti | No scenario. A, C and E (Amplify, Polly, Lightsail) are unrelated to auditing and fall without product knowledge. |
| E1 #10 (e1q13) | Under the shared responsibility model, which task is the customer's responsibility for an  | Asks which EC2 task is the customer's; no scenario. Acceptable recall: shared responsibility is a named outline skill. |
| E1 #13 (e1q24) | Which service creates and controls the encryption keys used to encrypt data in S3, EBS and | Asks which service manages encryption keys; no scenario. Acceptable recall: identifying security services is an outline skill. |
| E1 #16 (e1q29) | How is an AWS Region made up? | Asks what a Region consists of; no scenario. Acceptable recall: global infrastructure is a named outline skill. |
| E1 #19 (e1q17) | What is the recommended first step to protect the AWS account root user? | No scenario. B, C and A (root access keys, sharing the password, daily use) are practices nobody would pick, and MFA is widely known as the first protection. |
| E1 #20 (e1q49) | Which AWS Support plan includes a designated Technical Account Manager? | Asks which plan has a TAM; no scenario. Acceptable recall: support plan features are an outline skill. rationale: A's why line says Developer Support is discontinued, but support-plans-eos.html says it ends on 2027-01-01. |
| E1 #25 (e1q33) | Which service distributes incoming application traffic across EC2 instances in several Ava | Asks which service balances traffic across AZs; no scenario. Acceptable recall: core service positioning. |
| E1 #26 (e1q9) | Which AWS service reviews a workload against the Well-Architected pillars and tracks the i | Asks which service runs Well-Architected reviews; no scenario. Acceptable recall: the outline names the tool. |
| E1 #28 (e1q44) | Which service delivers managed virtual desktops that employees can use from their own lapt | Asks which service provides virtual desktops; no scenario. Acceptable recall: service identification. |
| E1 #33 (e1q10) | Which AWS Cloud Adoption Framework perspective focuses on culture, skills and organisation | Asks which CAF perspective covers culture and skills; no scenario. Acceptable recall: CAF perspectives are named in the outline. |
| E1 #34 (e1q46) | Which type of data transfer is generally free of charge? | Asks which data transfer is free; no scenario. Acceptable recall: the fact drives cost decisions. |
| E1 #35 (e1q12) | Which two outcomes does the AWS Cloud Adoption Framework name as business outcomes of clou | No scenario. B, C and E (fixed prices, no IT staff, zero downtime) are implausible and fall without product knowledge. |
| E1 #41 (e1q15) | Which statement best describes AWS's side of the shared responsibility model? | Asks which statement describes AWS's side; no scenario. Acceptable recall: the model's core split is an outline skill. |
| E1 #43 (e1q16) | For each statement about the shared responsibility model, select Yes if it is true. | Statements about the shared responsibility model; no situation. |
| E1 #44 (e1q38) | Which service provides DNS and can route users to the Region with the lowest latency? | Asks which service provides DNS with latency routing; no scenario. Acceptable recall: core service positioning. |
| E1 #45 (e1q36) | Which statement about security groups is correct? | Asks which statement about security groups is correct; no scenario. Acceptable recall: security group versus NACL is an outline concept. |
| E1 #47 (e1q7) | Which pillar of the AWS Well-Architected Framework focuses on a workload recovering from f | Asks which pillar covers recovery; no scenario. Acceptable recall: the pillars are named in the outline. |
| E1 #49 (e1q18) | Which task can only be performed by the AWS account root user? | Asks which task only root can do; no scenario. Acceptable recall: root user tasks are an outline skill. |
| E2 #4 (e2q20) | Which two are valid ways to authenticate to AWS? Each correct answer is a complete solutio | No scenario. A, B and E (an agreement, a report, an email) are not credentials and fall without product knowledge. |
| E2 #6 (e2q11) | Which AWS CAF perspective helps make sure cloud investments speed up the company's digital | Asks which CAF perspective aligns investment with business goals; no scenario. Acceptable recall: CAF perspectives are in the outline. |
| E2 #7 (e2q29) | Which is a valid reason to deploy an application in more than one AWS Region? | No scenario. A, B and D (free support plan, no IAM, no transfer charges) are implausible and fall without product knowledge. |
| E2 #8 (e2q17) | Which practice follows the principle of least privilege? | No scenario. B, C and D (admin for all, full access, one shared login) are bad practice anyone would reject, and the key restates the principle's name. |
| E2 #12 (e2q33) | What does Amazon EC2 Auto Scaling provide? | Asks what EC2 Auto Scaling provides; no scenario. Acceptable recall: core service function. |
| E2 #13 (e2q47) | Which service visualises the last 12 months of AWS spending and forecasts future costs? | Asks which service shows 12 months of spend and forecasts; no scenario. Acceptable recall: billing tool positioning. |
| E2 #16 (e2q4) | Which cost is part of running an on-premises data center but is not paid directly by an AW | Asks which on-premises cost AWS customers do not pay; no scenario. Acceptable recall: a cloud economics concept. |
| E2 #17 (e2q15) | Which control is described as shared, with AWS and the customer each handling it in their  | Asks which control is shared; no scenario. Acceptable recall: shared responsibility is a named outline skill. |
| E2 #19 (e2q25) | Which service sets up a governed multi-account environment with preconfigured guardrails,  | Asks which service builds a governed multi-account environment; no scenario. Acceptable recall: service identification. |
| E2 #26 (e2q23) | Which service uses machine learning to discover personally identifiable information stored | Asks which service discovers PII in S3; no scenario. Acceptable recall: identifying a security service by function. |
| E2 #30 (e2q44) | Which two services help developers build, deploy and troubleshoot applications? Each corre | No scenario. B, C and E (Artifact, WorkSpaces, Connect) are unrelated to development and fall without product knowledge. |
| E2 #37 (e2q16) | On Amazon EC2, who is responsible for configuring the instance's firewall rules in its sec | Asks who configures security group rules; no scenario. Acceptable recall: shared responsibility is a named outline skill. |
| E2 #41 (e2q37) | Which feature acts as a stateless firewall at the subnet level and supports both allow and | No scenario. Same distinction as E1 #45 (e1q36): stateless subnet-level network ACL versus stateful instance-level security group. |
| E2 #42 (e2q30) | What do AWS edge locations primarily do? | Asks what edge locations do; no scenario. Acceptable recall: global infrastructure terms are in the outline. |
| E2 #44 (e2q13) | Which of the following is AWS responsible for under the shared responsibility model? | Asks what AWS is responsible for; no scenario. Acceptable recall: shared responsibility is a named outline skill. |
| E2 #47 (e2q9) | For each statement about the AWS Well-Architected Framework, select Yes if it is true. | Statements about the Well-Architected Framework; no situation. |
| E2 #48 (e2q7) | Which Well-Architected pillar includes the practices "perform operations as code" and "mak | Asks which pillar owns two named principles; no scenario. Acceptable recall: pillars are in the outline. |
| E2 #50 (e2q49) | Which AWS Support plan is included for every AWS customer at no cost? | Asks which support plan is free; no scenario. Acceptable recall: support plans are an outline skill. |
| E3 #1 (e3q24) | Where can a customer find AWS security guidance and best practices? Each correct answer is | No scenario. A, B and D (Snowball, Budgets reports, Polly) are unrelated to security guidance and fall without product knowledge. |
| E3 #3 (e3q13) | Which task is a customer responsibility no matter which AWS service is used? | Asks which task is always the customer's; no scenario. Acceptable recall: shared responsibility is a named outline skill. |
| E3 #5 (e3q36) | Which VPC component allows resources in a public subnet to communicate with the internet? | Asks which VPC component gives internet access; no scenario. Acceptable recall: core VPC components. |
| E3 #6 (e3q47) | Which billing data source provides the most detailed, line-item record of AWS costs and us | Asks which billing data source is most detailed; no scenario. Acceptable recall: billing tool positioning. |
| E3 #7 (e3q29) | Which statement about Availability Zones is correct? | No scenario. Same fact as E1 #16 (e1q29): Availability Zones are isolated, separate facilities within a Region. |
| E3 #13 (e3q32) | Which load balancer type routes HTTP requests to different targets based on the URL path? | Asks which load balancer type routes by URL path; no scenario. Acceptable recall: load balancer types are a service detail. |
| E3 #14 (e3q44) | Which service helps developers build web and mobile apps, provisioning the backend and aut | Asks which service builds web and mobile apps; no scenario. Acceptable recall: service identification. |
| E3 #15 (e3q20) | Who creates and maintains AWS managed policies? | No scenario. A, B and C (the attached user, Marketplace sellers, root) are implausible, and the key echoes the phrase AWS managed policy. |
| E3 #20 (e3q50) | Which service checks an account against best practices in cost optimization, security, fau | Asks which service checks best-practice categories; no scenario. Acceptable recall: Trusted Advisor is a named outline tool. |
| E3 #22 (e3q14) | How does the customer's share of responsibility change when moving from EC2 to a managed o | Asks how customer responsibility changes with managed services; no scenario. Acceptable recall: shared responsibility is a named outline skill. |
| E3 #24 (e3q6) | Which licensing model includes the software license cost in the EC2 hourly price? | Asks which licensing model includes the license in the price; no scenario. Acceptable recall: licensing options are in the outline. |
| E3 #28 (e3q19) | Which IAM report lists every user and the status of their passwords, access keys and MFA d | Asks which IAM report lists credential status; no scenario. Acceptable recall: a named IAM tool. |
| E3 #30 (e3q9) | Which design principle belongs to the Reliability pillar? | Asks which principle belongs to Reliability; no scenario. Acceptable recall: pillars and principles are in the outline. |
| E3 #32 (e3q17) | What is an IAM role? | Asks what an IAM role is; no scenario. Acceptable recall: a core IAM concept. |
| E3 #33 (e3q11) | Which AWS CAF perspective covers program management, risk and cloud financial management? | Asks which CAF perspective covers risk and cost; no scenario. Acceptable recall: CAF perspectives are in the outline. |
| E3 #35 (e3q46) | Which two factors affect the monthly cost of storing data in Amazon S3? Each correct answe | No scenario. A, B and E (support plan, VPC count, IAM users) do not affect S3 storage price and fall without product knowledge. |
| E3 #37 (e3q15) | Which is an example of a customer-specific control, which the customer alone owns? | Asks which control is customer-specific; no scenario. Acceptable recall: control types are named in the shared responsibility model. |
| E3 #39 (e3q34) | When should a company run its database on EC2 instead of Amazon RDS? | Asks when to choose EC2 over RDS; no scenario, and the three RDS-benefit options mark the key by contrast. |
| E3 #41 (e3q7) | Which Well-Architected pillar focuses on using the right resource types and sizes as deman | Asks which pillar matches a description; no scenario. Acceptable recall: pillars are in the outline. |
| E3 #44 (e3q27) | Which statement about service control policies is correct? | Asks which statement about SCPs is correct; no scenario. Acceptable recall: SCP behaviour is a governance concept. |
| E3 #45 (e3q16) | For each statement, select Yes if it is the customer's responsibility. | Statements about the customer's share of responsibility; no situation. |
| E3 #46 (e3q42) | Which service collects and processes real-time streaming data such as clickstreams and IoT | Asks which service processes real-time streams; no scenario. Acceptable recall: service identification. |
| E3 #50 (e3q4) | Which cost is typically fixed when you run your own data center, but becomes variable on A | No scenario. A, B and C (office rent, owned licenses, salaries) are unrelated to hosting. Same decision as E1 #24 (e1q4): fixed capital cost becomes variable. |
| E4 #1 (e4q34) | Which service is a fully managed relational database that supports engines such as Postgre | Asks which service is a managed relational database; no scenario. Acceptable recall: core service positioning. |
| E4 #2 (e4q36) | What is Amazon VPC? | Asks what Amazon VPC is; no scenario. Acceptable recall: a core networking concept. |
| E4 #3 (e4q9) | In the Well-Architected Framework, what is a "workload"? | No scenario. B and C (invoice, support case) are unrelated to architecture and fall without product knowledge. |
| E4 #4 (e4q10) | Which AWS CAF perspective focuses on building a scalable hybrid cloud platform and moderni | Asks which CAF perspective covers platform and modernisation; no scenario. Acceptable recall: CAF perspectives are in the outline. |
| E4 #10 (e4q47) | Which two are benefits of consolidated billing in AWS Organizations? Each correct answer i | No scenario. A, B and C (encryption, free Enterprise Support, unlimited quotas) are not billing benefits. Same facts as E2 #20 (e2q48): one bill and pooled usage for volume pricing. |
| E4 #11 (e4q44) | Which two services connect and manage Internet of Things devices or end-user desktops? Eac | Asks which services connect IoT devices or provide desktops; no scenario. Acceptable recall: service identification. |
| E4 #12 (e4q28) | Which statement about the AWS CLI is correct? | Asks what the AWS CLI is; no scenario. Acceptable recall: ways to access AWS are in the outline. |
| E4 #14 (e4q5) | Which of these is an example of a variable cost in the AWS Cloud? | No scenario. Same concept as E1 #24 (e1q4): fixed capital cost versus variable pay-per-use cost. |
| E4 #15 (e4q3) | Which deployment model runs every part of an application in the cloud, with nothing on pre | Asks which deployment model is fully in the cloud; no scenario. Acceptable recall: deployment models are in the outline. |
| E4 #19 (e4q16) | Which of these is an inherited control that a customer fully inherits from AWS? | No scenario. Same fact as E2 #44 (e2q13): physical and environmental controls belong fully to AWS. |
| E4 #21 (e4q1) | Which statement describes pay-as-you-go pricing in the AWS Cloud? | No scenario. A, C and D (flat fee, per employee, five-year prepay) are implausible, and the key restates the term pay-as-you-go. |
| E4 #22 (e4q17) | What does an IAM policy define? | Asks what an IAM policy defines; no scenario. Acceptable recall: a core IAM concept. |
| E4 #26 (e4q31) | Which is a key characteristic of AWS Lambda? | No scenario. Same fact as E1 #48 (e1q32): Lambda bills only while code runs. |
| E4 #27 (e4q14) | Which statement about compliance on AWS is correct? | Asks which compliance statement is correct; no scenario. Acceptable recall: shared responsibility for compliance is an outline skill. |
| E4 #28 (e4q38) | Which service lets developers create, publish and secure REST APIs that front Lambda funct | Asks which service creates and secures REST APIs; no scenario. Acceptable recall: service identification. |
| E4 #29 (e4q7) | A team wants to understand the Well-Architected pillar that covers identity management, de | Asks which pillar covers identity and data protection; no scenario. Acceptable recall: pillars are in the outline. |
| E4 #31 (e4q39) | Which statement about EC2 instance store is correct? | No scenario. Same fact as E2 #3 (e2q39): instance store is temporary and lost when the instance stops, unlike EBS. |
| E4 #33 (e4q8) | "Scale horizontally to increase aggregate workload availability" is a design principle of  | Asks which pillar holds a named principle; no scenario. Acceptable recall: pillars and principles are in the outline. |
| E4 #34 (e4q13) | For Amazon S3, which task is the customer's responsibility? | No scenario. Same fact as E3 #3 (e3q13): access control to data is always the customer's. |
| E4 #35 (e4q6) | Which statement about economies of scale on AWS is correct? | No scenario. A, B and C are implausible and fall without product knowledge. Same fact as E2 #25 (e2q3): scale lowers AWS prices. |
| E4 #39 (e4q12) | For each statement about migrating to AWS, select Yes if it is true. | Statements about migration; no situation. |
| E4 #40 (e4q49) | Which resource provides prescriptive strategies, guides and patterns from AWS experts for  | Asks which resource offers migration patterns and guides; no scenario. Acceptable recall: AWS resources are named in the outline. |
| E4 #44 (e4q27) | What is the main purpose of AWS CloudTrail? | No scenario. Same fact as E1 #32 (e1q25): CloudTrail records account activity and API calls. |
| E4 #49 (e4q24) | Which two describe encryption options on AWS? Each correct answer is a complete solution. | No scenario. C, D and E are implausible claims that fall without product knowledge. |
| E5 #2 (e5q37) | Which service improves availability and performance of global applications using static an | Asks which service gives static anycast IPs over the AWS backbone; no scenario. Acceptable recall: service identification. |
| E5 #4 (e5q5) | Which practice is an example of rightsizing? | No scenario. A, B and C describe overprovisioning and fall without product knowledge. Same decision as E1 #3 (e1q5): downsize a lightly used instance. |
| E5 #5 (e5q2) | What is the difference between scalability and elasticity? | Asks the difference between scalability and elasticity; no scenario. Acceptable recall: a cloud concept in the outline. |
| E5 #6 (e5q33) | Where are container images stored so ECS and EKS can pull them? | No scenario. The key echoes the stem's container images, and A, B and C (Artifact, Glacier, EBS) fall without product knowledge. |
| E5 #13 (e5q10) | Which AWS CAF perspective focuses on making sure cloud services are delivered at the level | Asks which CAF perspective covers service levels; no scenario. Acceptable recall: CAF perspectives are in the outline. |
| E5 #18 (e5q14) | Which party is responsible for the global network that connects AWS Regions? | Asks who is responsible for the global network; no scenario. Acceptable recall: shared responsibility is a named outline skill. |
| E5 #21 (e5q26) | Which two can AWS Organizations do? Each correct answer is a complete solution. | No scenario. C, D and E (Inspector, CloudFront, Translate) are unrelated to Organizations. Both correct picks repeat E1 #22 (e1q26) and E2 #20 (e2q48). |
| E5 #22 (e5q38) | What is a subnet in Amazon VPC? | Asks what a subnet is; no scenario. Acceptable recall: a core VPC concept. |
| E5 #23 (e5q9) | Which two are pillars of the AWS Well-Architected Framework? Each correct answer is a comp | Asks which are Well-Architected pillars; no scenario. Acceptable recall: the pillars are named in the outline. |
| E5 #24 (e5q16) | For each task on Amazon EC2, select Yes if AWS is responsible. | Statements about EC2 responsibility; no situation. Statement 2 repeats E1 #10 (e1q13): guest OS patching is the customer's. |
| E5 #25 (e5q49) | What happens to the Developer Support and Business Support plans on January 1, 2027? | Asks what happens to two support plans on a date; no scenario. Acceptable recall: support plans are an outline skill. The source states both plans end on 2027-01-01. |
| E5 #27 (e5q13) | Which statement about the shared responsibility model for Amazon RDS is correct? | No scenario. Same decision as E1 #29 (e1q14): with RDS, AWS patches the engine and the customer keeps users and data. |
| E5 #28 (e5q25) | Which service provides a single place to monitor the performance of applications and resou | No scenario. Same decision as E2 #2 (e2q26): CloudWatch for monitoring, dashboards and alarms. |
| E5 #31 (e5q18) | Which task requires signing in as the AWS account root user? | No scenario. Same decision as E1 #49 (e1q18): which tasks only the root user can perform. |
| E5 #32 (e5q12) | Which statement describes the Relocate strategy? | Asks which statement describes Relocate; no scenario. Acceptable recall: migration strategies are in the outline. |
| E5 #33 (e5q21) | Which service helps identify unintended network access to EC2 instances as well as softwar | No scenario. Same decision as E2 #22 (e2q21): Inspector for vulnerability scanning. |
| E5 #34 (e5q42) | Which service is a fully managed data warehouse for running complex SQL analytics on large | Asks which service is a data warehouse; no scenario. Acceptable recall: service identification. |
| E5 #35 (e5q30) | How far apart are Availability Zones in the same Region? | No scenario. The distance between Availability Zones drives no decision, and A, B and C (different continents, one building, exactly 1 km) fall without product knowledge. |
| E5 #36 (e5q6) | Why can automation reduce costs in the cloud? | No scenario. B, C and D are implausible. Same decision as E2 #39 (e2q5): automation cuts idle resources and cost. |
| E5 #37 (e5q7) | Which pillar of the Well-Architected Framework would recommend using managed services and  | No scenario. Same decision as E1 #46 (e1q8): Sustainability pillar. |
| E5 #38 (e5q27) | Which statement about AWS CloudTrail and AWS Config is correct? | No scenario. Same split as E1 #32 (e1q25): CloudTrail records API calls, Config records resource state. |
| E5 #39 (e5q48) | Which type of cost allocation tag is created by AWS, such as one recording who created a r | No scenario. The key repeats the stem's created by AWS wording, and the fact drives no decision. |
| E5 #42 (e5q46) | How are standard Amazon EBS volume types, such as gp3, billed? | No scenario. C and D (IAM users, files written) are unrelated to EBS pricing and fall without product knowledge. |
| E5 #44 (e5q28) | Which describes AWS Outposts? | Asks what AWS Outposts is; no scenario. Acceptable recall: service identification. |
| E5 #46 (e5q20) | Which credential type is temporary and expires automatically? | Asks which credential type is temporary; no scenario. Acceptable recall: a core IAM concept. |
| E5 #49 (e5q17) | Which practice helps protect the AWS account root user? | No scenario. A, B and D (disable MFA, daily use, sharing) are bad practice anyone would reject. Same topic as E1 #19 (e1q17): protecting the root user. |
| E6 #1 (e6q29) | Which are reasons to use multiple AWS Regions? Choose the best answer. | No scenario. A, C and D are implausible and fall without product knowledge. Same decision as E2 #7 (e2q29): reasons to use more than one Region. |
| E6 #4 (e6q19) | Which service can store configuration values and secrets as parameters, encrypted with KMS | No scenario. The key repeats the stem's parameters, and A, B and C (Logs, Artifact, Service Catalog) fall without product knowledge. |
| E6 #7 (e6q20) | Which two actions follow IAM best practices? Each correct answer is a complete solution. | No scenario. B, C and E (admin for everyone, daily root use, keys in code) are bad practice anyone would reject. |
| E6 #8 (e6q23) | Which statement about AWS Shield Standard is correct? | No scenario. Same fact as E1 #23 (e1q23): Shield Standard is automatic and free. |
| E6 #9 (e6q26) | Which service automatically sets up a multi-account environment with logging, identity and | No scenario. A, C and D (CloudFront, Beanstalk, Lambda) fall without product knowledge. Same decision as E2 #19 (e2q25): Control Tower for a governed multi-account setup. |
| E6 #13 (e6q28) | Which statement about AWS Regions is correct? | Asks which statement about Regions is correct; no scenario. Acceptable recall: global infrastructure is a named outline skill. |
| E6 #17 (e6q46) | Which data transfer generally incurs a charge? | No scenario. Same fact as E1 #34 (e1q46): inbound transfer is free and outbound is charged. |
| E6 #18 (e6q25) | Which service records API calls made in an AWS account and delivers log files to an S3 buc | No scenario. Same fact as E1 #32 (e1q25): CloudTrail records API calls. |
| E6 #21 (e6q35) | Which statement about AWS DMS is correct? | No scenario. Same fact as E2 #36 (e2q12): DMS keeps the source database running. |
| E6 #22 (e6q12) | For each statement about the AWS Cloud Adoption Framework, select Yes if it is true. | Statements about the CAF; no situation. |
| E6 #23 (e6q14) | Which item is the customer's responsibility in every service model? | No scenario. Same fact as E3 #3 (e3q13): access management is always the customer's. |
| E6 #27 (e6q4) | Which of these is a fixed cost in a traditional data center? | No scenario. The key is the only fixed cost of the four. Same concept as E1 #24 (e1q4): fixed capital cost versus variable cost. |
| E6 #28 (e6q2) | Which statement describes the speed and agility benefit of the AWS Cloud? | No scenario. A, B and C are implausible and fall without product knowledge. Same benefit as E2 #46 (e2q2): agility. |
| E6 #29 (e6q38) | Which service registers domain names and manages DNS records? | No scenario. Same fact as E1 #44 (e1q38): Route 53 is the DNS service. |
| E6 #30 (e6q30) | Which AWS service provisions resources from a template written in JSON or YAML? | No scenario. Same fact as E1 #9 (e1q28): CloudFormation provisions from templates. |
| E6 #31 (e6q42) | Which two services are used for data analytics? Each correct answer is a complete solution | No scenario. A, C and E (Lex, Polly, Connect) are not analytics services and fall without product knowledge. |
| E6 #32 (e6q10) | Which phase of cloud transformation in the AWS CAF identifies and prioritises opportunitie | Asks which CAF transformation phase identifies opportunities; no scenario. Acceptable recall: CAF terms are in the outline; the phase name is a side detail. |
| E6 #33 (e6q15) | Who is responsible for configuration management of the guest operating system on EC2? | No scenario. Same fact as E1 #10 (e1q13): the customer manages the guest OS on EC2. |
| E6 #34 (e6q21) | Which service protects against common web exploits by letting you block requests from spec | No scenario. Same decision as E2 #15 (e2q22): AWS WAF filters web requests. |
| E6 #35 (e6q24) | Which AWS service runs continuous checks of an account against security standards such as  | No scenario. A, B and C (Lightsail, Cost Explorer, DataSync) fall without product knowledge. |
| E6 #36 (e6q18) | Which statement about IAM users is correct? | Asks which statement about IAM users is correct; no scenario. Acceptable recall: a core IAM concept. |
| E6 #38 (e6q27) | Which AWS tool reports when IAM permissions were last used so that unused ones can be remo | No scenario. Same decision as E3 #38 (e3q26): IAM last accessed information for unused permissions. |
| E6 #41 (e6q45) | What is the main trade-off of Spot Instances? | No scenario. A, B and C are implausible. Same fact as E1 #4 (e1q45): Spot is cheap but can be interrupted. |
| E6 #42 (e6q8) | "Apply security at all layers" and "protect data in transit and at rest" are principles of | Asks which pillar holds two named principles; no scenario. Acceptable recall: pillars and principles are in the outline. |
| E6 #49 (e6q17) | Which is the best practice for giving a human administrator access to AWS? | No scenario. A, B and D (long-term keys, shared root, MFA off) are bad practice anyone would reject. |
| E7 #3 (e7q42) | Which service runs open-source big data frameworks such as Apache Spark and Hive at scale? | Asks which service runs Spark and Hive; no scenario. Acceptable recall: service identification. |
| E7 #4 (e7q26) | Which service groups AWS accounts into organizational units to apply policies to many acco | Asks which service groups accounts into OUs; no scenario. Acceptable recall: core governance service. |
| E7 #5 (e7q6) | Which statement about the license-included model on EC2 is correct? | No scenario. Same fact as E3 #24 (e3q6): license-included pricing bundles the license. |
| E7 #6 (e7q19) | What is the difference between a customer managed policy and an inline policy? | Asks the difference between customer managed and inline policies; no scenario. Acceptable recall: an IAM concept. |
| E7 #9 (e7q16) | Why does the customer's responsibility differ between EC2 and RDS? | No scenario. Same point as E3 #22 (e3q14): managed services shift more responsibility to AWS. |
| E7 #10 (e7q7) | Which pillar includes understanding workload health through observability and learning fro | Asks which pillar covers observability and learning; no scenario. Acceptable recall: pillars are in the outline. |
| E7 #11 (e7q50) | What is the role of AWS Partner Network systems integrators? | No scenario. B, C and D (abuse reports, setting prices, publishing compliance reports) are unrelated to integrators and fall without product knowledge. |
| E7 #13 (e7q49) | Which support plan provides the fastest response target for critical incidents, under 5 mi | Asks which plan has the fastest critical response target; no scenario. Acceptable recall: the compare-plans page confirms under 5 minutes for Unified Operations, 15 for Enterprise, 30 for Business Support+. |
| E7 #14 (e7q48) | Which account in AWS Organizations is responsible for paying the consolidated bill? | Asks which account pays the consolidated bill; no scenario. Acceptable recall: a billing concept. |
| E7 #15 (e7q10) | Which AWS CAF perspective's stakeholders typically include the CISO and security engineers | Asks which CAF perspective's stakeholders include the CISO; no scenario. Acceptable recall: CAF perspective detail. |
| E7 #16 (e7q12) | Which AWS resource helps teams plan migrations with detailed guides and patterns, such as  | No scenario. A, B and D (Trusted Advisor, Shield, Budgets) are unrelated to migration guides. Same fact as E4 #40 (e4q49): Prescriptive Guidance. |
| E7 #17 (e7q13) | Which task does AWS handle for Amazon S3 under the shared responsibility model? | No scenario. Same split as E4 #34 (e4q13): AWS runs S3 infrastructure, the customer controls access and encryption. |
| E7 #18 (e7q37) | Which statement about network ACLs is correct? | No scenario. Same fact as E2 #41 (e2q37): network ACLs are stateless. |
| E7 #19 (e7q27) | Which service centrally views and manages service quotas, such as the maximum number of VP | Asks which service manages quotas; no scenario. Acceptable recall: service identification. |
| E7 #21 (e7q24) | Which two services help protect web applications from attacks? Each correct answer is a co | No scenario. A, C and E are unrelated to web protection. Both picks repeat E2 #15 (e2q22) for WAF and E1 #23 (e1q23) for Shield. |
| E7 #22 (e7q31) | Which EC2 family provides a balance of compute, memory and networking for web servers and  | Asks which EC2 family balances compute, memory and networking; no scenario. Acceptable recall: instance families are in the outline. |
| E7 #23 (e7q15) | For each statement about AWS Lambda, select Yes if it is the customer's responsibility. | Statements about Lambda responsibility; no situation. Same split as E2 #29 (e2q14): code and IAM are the customer's, the environment is AWS's. |
| E7 #24 (e7q21) | Which AWS service makes it easy to discover and protect sensitive data in Amazon S3 at sca | No scenario. Same fact as E2 #26 (e2q23): Macie discovers sensitive data in S3. |
| E7 #25 (e7q9) | Which two design principles belong to the Sustainability pillar? Each correct answer is a  | No scenario. Same principles as E5 #37 (e5q7): maximise utilisation and use managed services under Sustainability. |
| E7 #28 (e7q28) | Which statement about AWS edge locations is correct? | No scenario. Same fact as E2 #42 (e2q30): edge locations serve content close to users. |
| E7 #29 (e7q4) | Which statement best compares on-premises and cloud costs? | No scenario. Same concept as E1 #24 (e1q4): capital expense becomes operating expense. |
| E7 #32 (e7q18) | Which action is a root-user-only task? | No scenario. Same decision as E1 #49 (e1q18): tasks only the root user can perform. |
| E7 #34 (e7q3) | Which property allows a system to handle growing load by adding more resources, such as mo | Asks which property allows growth by adding resources; no scenario. Acceptable recall: a cloud concept in the outline. |
| E7 #35 (e7q44) | Which service automates the build, test and deploy stages of a release every time code cha | Asks which service automates release stages; no scenario. Acceptable recall: service identification. |
| E7 #36 (e7q32) | What is the maximum run time of a single AWS Lambda invocation? | Asks the maximum Lambda run time; no scenario. Acceptable recall: the limit decides whether Lambda fits a task. |
| E7 #39 (e7q36) | Which service privately connects a VPC to supported AWS services without using the interne | Asks which service gives private access to AWS services; no scenario. Acceptable recall: service identification. |
| E7 #41 (e7q46) | Which statement about Convertible Reserved Instances is correct? | Asks which statement about Convertible RIs is correct; no scenario. Acceptable recall: purchase option features. |
| E7 #43 (e7q43) | Which service traces requests through a distributed application to find performance bottle | Asks which service traces requests; no scenario. Acceptable recall: service identification. |
| E7 #44 (e7q30) | Which is a benefit of using multiple Availability Zones? | No scenario. B, A and D are unrelated to AZs. Same decision as E1 #27 (e1q30): multiple AZs survive one AZ failing. |
| E7 #45 (e7q35) | Which statement about Amazon Aurora is correct? | No scenario. Same fact as E2 #11 (e2q34): Aurora is MySQL and PostgreSQL compatible. |
| E7 #49 (e7q39) | Which statement about Amazon S3 is correct? | Asks which statement about S3 is correct; no scenario. Acceptable recall: a core service concept. |
| E7 #50 (e7q2) | What does it mean that AWS lets you "stop guessing capacity"? | No scenario. B, C and D are implausible. Same benefit as E1 #7 (e1q1): stop guessing capacity. |
| E8 #2 (e8q24) | Which statement about compliance on AWS is correct? | No scenario. Same fact as E5 #10 (e5q24): compliance scope differs by service and programs list the services in scope. |
| E8 #4 (e8q36) | Which statement correctly compares security groups and network ACLs? | No scenario. Same distinction as E1 #45 (e1q36): security groups are stateful, network ACLs stateless. |
| E8 #10 (e8q37) | Which service caches dynamic and static content at the edge and integrates with AWS WAF an | No scenario. Same fact as E3 #34 (e3q38): CloudFront caches content at the edge. |
| E8 #11 (e8q11) | Which AWS CAF transformation phase demonstrates value through pilot projects in production | Asks which CAF phase runs production pilots; no scenario. Acceptable recall: CAF terms are in the outline; the phase name is a side detail. |
| E8 #12 (e8q17) | Which is an example of multi-factor authentication? | No scenario. A, C and D (two passwords, reused password, key in a file) fall without product knowledge, and a password plus a code is widely known as MFA. |
| E8 #16 (e8q44) | Which service securely connects millions of IoT devices and routes their messages to AWS s | Asks which service connects IoT devices; no scenario. Acceptable recall: service identification. |
| E8 #17 (e8q46) | How do storage costs typically change as data moves from S3 Standard to S3 Glacier classes | No scenario. A, B and C (no change, more expensive, free) are implausible and fall without product knowledge. |
| E8 #21 (e8q12) | Which two are among the seven common migration strategies? Each correct answer is a comple | No scenario. B, D and E (Reprice, Reinforce, Rebrand) are not migration strategies and fall without product knowledge. |
| E8 #22 (e8q4) | Which of these costs does a company avoid by running on AWS instead of buying its own serv | No scenario. A, B and C are costs that remain, so D is the only item of its kind. Same concept as E2 #16 (e2q4): hardware and facility costs are not paid directly on AWS. |
| E8 #23 (e8q22) | Which service encrypts data with keys stored in hardware security modules managed by AWS,  | No scenario. Same decision as E1 #13 (e1q24): AWS KMS manages encryption keys. |
| E8 #24 (e8q5) | Which AWS tool gives rightsizing recommendations alongside cost and usage history? | No scenario. A, C and D (Artifact, IoT Core, Route 53) are unrelated to cost analysis and fall without product knowledge. |
| E8 #25 (e8q32) | Which statement about Elastic Load Balancing and Auto Scaling is correct? | No scenario. Same split as E2 #12 (e2q33): Auto Scaling changes capacity, ELB spreads traffic. |
| E8 #28 (e8q50) | Which AWS Marketplace capability helps companies manage what software they are entitled to | No scenario. B, C and D (Shield, Transcribe, VPC peering) are unrelated to Marketplace and fall without product knowledge. |
| E8 #30 (e8q15) | Who trains AWS employees on security, and who trains the customer's employees? | No scenario. Same fact as statement 3 of E1 #43 (e1q16): awareness and training is a shared control. |
| E8 #31 (e8q29) | Where is AWS Global Accelerator traffic first received from users? | Asks where Global Accelerator traffic enters AWS; no scenario. Acceptable recall: how the service works. |
| E8 #33 (e8q27) | Which two services provide governance controls across multiple accounts? Each correct answ | No scenario. A, C and D (Amplify, Lex, Polly) are unrelated to governance. Same decision as E2 #19 (e2q25) and E1 #22 (e1q26): Control Tower and Organizations. |
| E8 #34 (e8q13) | Which responsibility always stays with AWS, for every service? | No scenario. Same fact as E1 #41 (e1q15): the infrastructure is AWS's side of the shared responsibility model. |
| E8 #35 (e8q3) | For each statement about the benefits of the AWS Cloud, select Yes if it is true. | Statements about cloud benefits; no situation. Statements 1 and 3 repeat E1 #24 (e1q4) and E2 #28 (e2q1). |
| E8 #39 (e8q43) | Which service is a fully managed message queue with standard and FIFO queues? | No scenario. Same decision as E1 #1 (e1q43): SQS as the message queue. |
| E8 #41 (e8q25) | Which service tracks configuration changes to resources and lets you see what a resource l | No scenario. Same fact as E2 #40 (e2q27): Config records configuration history. |
| E8 #42 (e8q28) | Which statement about Infrastructure as Code is correct? | No scenario. Same fact as E1 #9 (e1q28): infrastructure as code makes environments repeatable. |
| E8 #43 (e8q39) | Which service offers NFS file storage that grows and shrinks automatically and is shared b | No scenario. Same fact as E1 #2 (e1q40): EFS is the shared NFS file system. |
| E8 #44 (e8q47) | Which statement about AWS Cost Explorer is correct? | No scenario. Same fact as E2 #13 (e2q47): Cost Explorer analyses past spend and forecasts. |
| E8 #45 (e8q9) | How many pillars does the AWS Well-Architected Framework have? | No scenario. Same fact as E5 #23 (e5q9): the six Well-Architected pillars. |
| E8 #46 (e8q19) | Which service provides managed Microsoft Active Directory in AWS? | Asks which service is managed Active Directory; no scenario. Acceptable recall: service identification. |
| E8 #47 (e8q23) | Where can a customer read AWS's latest security announcements and best-practice posts? | No scenario. B, C and D are unrelated to security announcements. Same fact as E3 #1 (e3q24): the AWS Security Blog. |
| E8 #50 (e8q8) | "Use serverless architectures" and "democratize advanced technologies" are principles of w | Asks which pillar owns two named principles; no scenario. Acceptable recall: pillars and principles are in the outline. |

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (70)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #6 (e1q27) | Which two services help a company audit and assess compliance of its AWS resources over ti | No scenario. A, C and E (Amplify, Polly, Lightsail) are unrelated to auditing and fall without product knowledge. |
| E1 #19 (e1q17) | What is the recommended first step to protect the AWS account root user? | No scenario. B, C and A (root access keys, sharing the password, daily use) are practices nobody would pick, and MFA is widely known as the first protection. |
| E1 #35 (e1q12) | Which two outcomes does the AWS Cloud Adoption Framework name as business outcomes of clou | No scenario. B, C and E (fixed prices, no IT staff, zero downtime) are implausible and fall without product knowledge. |
| E2 #4 (e2q20) | Which two are valid ways to authenticate to AWS? Each correct answer is a complete solutio | No scenario. A, B and E (an agreement, a report, an email) are not credentials and fall without product knowledge. |
| E2 #7 (e2q29) | Which is a valid reason to deploy an application in more than one AWS Region? | No scenario. A, B and D (free support plan, no IAM, no transfer charges) are implausible and fall without product knowledge. |
| E2 #8 (e2q17) | Which practice follows the principle of least privilege? | No scenario. B, C and D (admin for all, full access, one shared login) are bad practice anyone would reject, and the key restates the principle's name. |
| E2 #30 (e2q44) | Which two services help developers build, deploy and troubleshoot applications? Each corre | No scenario. B, C and E (Artifact, WorkSpaces, Connect) are unrelated to development and fall without product knowledge. |
| E2 #43 (e2q19) | Where should an application store a database password so that it can be rotated automatica | A, C and D (secret in the repo, public bucket, instance tag) fall without product knowledge. |
| E3 #1 (e3q24) | Where can a customer find AWS security guidance and best practices? Each correct answer is | No scenario. A, B and D (Snowball, Budgets reports, Polly) are unrelated to security guidance and fall without product knowledge. |
| E3 #15 (e3q20) | Who creates and maintains AWS managed policies? | No scenario. A, B and C (the attached user, Marketplace sellers, root) are implausible, and the key echoes the phrase AWS managed policy. |
| E3 #35 (e3q46) | Which two factors affect the monthly cost of storing data in Amazon S3? Each correct answe | No scenario. A, B and E (support plan, VPC count, IAM users) do not affect S3 storage price and fall without product knowledge. |
| E3 #50 (e3q4) | Which cost is typically fixed when you run your own data center, but becomes variable on A | No scenario. A, B and C (office rent, owned licenses, salaries) are unrelated to hosting. Same decision as E1 #24 (e1q4): fixed capital cost becomes variable. |
| E4 #3 (e4q9) | In the Well-Architected Framework, what is a "workload"? | No scenario. B and C (invoice, support case) are unrelated to architecture and fall without product knowledge. |
| E4 #5 (e4q4) | A company's data center was sized for peak demand that happens only two days a year. What  | A, B and C are not on-premises costs and fall without product knowledge. Same decision as E1 #7 (e1q1): sizing for peak wastes capacity, which the cloud avoids. |
| E4 #10 (e4q47) | Which two are benefits of consolidated billing in AWS Organizations? Each correct answer i | No scenario. A, B and C (encryption, free Enterprise Support, unlimited quotas) are not billing benefits. Same facts as E2 #20 (e2q48): one bill and pooled usage for volume pricing. |
| E4 #13 (e4q30) | A media company needs single-digit-millisecond latency for users in one large city far fro | A, B and D (Artifact, Glacier, Organizations) have nothing to do with latency and fall without product knowledge. |
| E4 #21 (e4q1) | Which statement describes pay-as-you-go pricing in the AWS Cloud? | No scenario. A, C and D (flat fee, per employee, five-year prepay) are implausible, and the key restates the term pay-as-you-go. |
| E4 #30 (e4q33) | A research team needs to run thousands of batch computing jobs and wants AWS to provision  | The key repeats the stem's word batch, and A, C and D (Amplify, Lightsail, Connect) are unrelated to batch jobs. |
| E4 #35 (e4q6) | Which statement about economies of scale on AWS is correct? | No scenario. A, B and C are implausible and fall without product knowledge. Same fact as E2 #25 (e2q3): scale lowers AWS prices. |
| E4 #36 (e4q2) | A company can test a new product idea on AWS for a week and shut everything down if it fai | A, C and D (guaranteed success, permanent ownership, fixed pricing) fall without product knowledge. Same benefit as E2 #46 (e2q2): cheap, fast experiments. |
| E4 #41 (e4q29) | A company in Germany must keep customer data inside the EU for legal reasons. What should  | The key restates the stem's legal and EU requirement, and A, B and C (edge locations, VPC size, support plan) fall without product knowledge. |
| E4 #49 (e4q24) | Which two describe encryption options on AWS? Each correct answer is a complete solution. | No scenario. C, D and E are implausible claims that fall without product knowledge. |
| E5 #4 (e5q5) | Which practice is an example of rightsizing? | No scenario. A, B and C describe overprovisioning and fall without product knowledge. Same decision as E1 #3 (e1q5): downsize a lightly used instance. |
| E5 #6 (e5q33) | Where are container images stored so ECS and EKS can pull them? | No scenario. The key echoes the stem's container images, and A, B and C (Artifact, Glacier, EBS) fall without product knowledge. |
| E5 #10 (e5q24) | A company must show regulators which AWS services are covered by a specific compliance pro | The key echoes the stem's compliance program, and A, C and D (CloudFront, Cost Explorer, Beanstalk) fall without product knowledge. |
| E5 #14 (e5q4) | A company calculates the total cost of ownership of its on-premises servers. Which item is | B, C and D are AWS charges, not on-premises costs, and fall without product knowledge. Same fact as E2 #16 (e2q4): power and cooling are on-premises costs. |
| E5 #21 (e5q26) | Which two can AWS Organizations do? Each correct answer is a complete solution. | No scenario. C, D and E (Inspector, CloudFront, Translate) are unrelated to Organizations. Both correct picks repeat E1 #22 (e1q26) and E2 #20 (e2q48). |
| E5 #35 (e5q30) | How far apart are Availability Zones in the same Region? | No scenario. The distance between Availability Zones drives no decision, and A, B and C (different continents, one building, exactly 1 km) fall without product knowledge. |
| E5 #36 (e5q6) | Why can automation reduce costs in the cloud? | No scenario. B, C and D are implausible. Same decision as E2 #39 (e2q5): automation cuts idle resources and cost. |
| E5 #39 (e5q48) | Which type of cost allocation tag is created by AWS, such as one recording who created a r | No scenario. The key repeats the stem's created by AWS wording, and the fact drives no decision. |
| E5 #40 (e5q34) | An application migrating to AWS needs a relational database without the team managing back | C and D fall without product knowledge (the stem says relational). Same decision as E4 #1 (e4q34): RDS as the managed relational database. |
| E5 #42 (e5q46) | How are standard Amazon EBS volume types, such as gp3, billed? | No scenario. C and D (IAM users, files written) are unrelated to EBS pricing and fall without product knowledge. |
| E5 #48 (e5q1) | Which benefit lets a company deliver its application with low latency to customers on seve | A, C and D (fixed capacity, one site, one server) fall without product knowledge. Same benefit as E2 #28 (e2q1): go global in minutes. |
| E5 #49 (e5q17) | Which practice helps protect the AWS account root user? | No scenario. A, B and D (disable MFA, daily use, sharing) are bad practice anyone would reject. Same topic as E1 #19 (e1q17): protecting the root user. |
| E6 #1 (e6q29) | Which are reasons to use multiple AWS Regions? Choose the best answer. | No scenario. A, C and D are implausible and fall without product knowledge. Same decision as E2 #7 (e2q29): reasons to use more than one Region. |
| E6 #4 (e6q19) | Which service can store configuration values and secrets as parameters, encrypted with KMS | No scenario. The key repeats the stem's parameters, and A, B and C (Logs, Artifact, Service Catalog) fall without product knowledge. |
| E6 #7 (e6q20) | Which two actions follow IAM best practices? Each correct answer is a complete solution. | No scenario. B, C and E (admin for everyone, daily root use, keys in code) are bad practice anyone would reject. |
| E6 #9 (e6q26) | Which service automatically sets up a multi-account environment with logging, identity and | No scenario. A, C and D (CloudFront, Beanstalk, Lambda) fall without product knowledge. Same decision as E2 #19 (e2q25): Control Tower for a governed multi-account setup. |
| E6 #16 (e6q6) | Which AWS feature helps a company with BYOL Windows Server licenses that are tied to physi | B and C (S3 Express One Zone, Lambda SnapStart) fall without product knowledge. Same decision as E2 #33 (e2q6): Dedicated Hosts for per-core licenses. |
| E6 #25 (e6q13) | A company uses Amazon DynamoDB. Which task does AWS perform? | A, B and C all describe customer tasks, so the one AWS task, D, is the only option in the category asked for. |
| E6 #27 (e6q4) | Which of these is a fixed cost in a traditional data center? | No scenario. The key is the only fixed cost of the four. Same concept as E1 #24 (e1q4): fixed capital cost versus variable cost. |
| E6 #28 (e6q2) | Which statement describes the speed and agility benefit of the AWS Cloud? | No scenario. A, B and C are implausible and fall without product knowledge. Same benefit as E2 #46 (e2q2): agility. |
| E6 #31 (e6q42) | Which two services are used for data analytics? Each correct answer is a complete solution | No scenario. A, C and E (Lex, Polly, Connect) are not analytics services and fall without product knowledge. |
| E6 #35 (e6q24) | Which AWS service runs continuous checks of an account against security standards such as  | No scenario. A, B and C (Lightsail, Cost Explorer, DataSync) fall without product knowledge. |
| E6 #41 (e6q45) | What is the main trade-off of Spot Instances? | No scenario. A, B and C are implausible. Same fact as E1 #4 (e1q45): Spot is cheap but can be interrupted. |
| E6 #44 (e6q36) | An instance can reach the internet but a web server in it doesn't receive inbound HTTP tra | A, B and D (password policy, bucket policy, DNS zone) cannot admit inbound port traffic and fall without product knowledge. |
| E6 #49 (e6q17) | Which is the best practice for giving a human administrator access to AWS? | No scenario. A, B and D (long-term keys, shared root, MFA off) are bad practice anyone would reject. |
| E7 #7 (e7q29) | A team wants to deploy a web app by uploading code, while AWS provisions EC2, load balanci | A, B and C (Direct Connect, Glacier, Neptune) fall without product knowledge. Same decision as E3 #11 (e3q28): Elastic Beanstalk for uploaded code. |
| E7 #11 (e7q50) | What is the role of AWS Partner Network systems integrators? | No scenario. B, C and D (abuse reports, setting prices, publishing compliance reports) are unrelated to integrators and fall without product knowledge. |
| E7 #12 (e7q17) | Which IAM entity should a Lambda function use to write to a DynamoDB table? | Foundational fact (a function uses its execution role); A, B and D (root, group, user) are practices nobody would pick. Same decision as E1 #36 (e1q19): a role instead of long-term keys. |
| E7 #16 (e7q12) | Which AWS resource helps teams plan migrations with detailed guides and patterns, such as  | No scenario. A, B and D (Trusted Advisor, Shield, Budgets) are unrelated to migration guides. Same fact as E4 #40 (e4q49): Prescriptive Guidance. |
| E7 #20 (e7q23) | Which service checks whether root MFA is enabled and whether security groups allow unrestr | B, C and D (Polly, Batch, Pricing Calculator) cannot check security settings and fall without product knowledge. |
| E7 #21 (e7q24) | Which two services help protect web applications from attacks? Each correct answer is a co | No scenario. A, C and E are unrelated to web protection. Both picks repeat E2 #15 (e2q22) for WAF and E1 #23 (e1q23) for Shield. |
| E7 #26 (e7q47) | Which feature allows the cost of shared resources to be tracked by department in billing r | B, C and D (security groups, subnets, IAM roles) cannot track cost and fall without product knowledge. |
| E7 #33 (e7q5) | A company runs a development database 24 hours a day but uses it only during office hours. | A, B and D raise cost and fall without product knowledge. Same decision as E2 #39 (e2q5): stop idle resources outside use hours. |
| E7 #44 (e7q30) | Which is a benefit of using multiple Availability Zones? | No scenario. B, A and D are unrelated to AZs. Same decision as E1 #27 (e1q30): multiple AZs survive one AZ failing. |
| E7 #50 (e7q2) | What does it mean that AWS lets you "stop guessing capacity"? | No scenario. B, C and D are implausible. Same benefit as E1 #7 (e1q1): stop guessing capacity. |
| E8 #3 (e8q20) | What should a company do with access keys that an IAM user no longer needs? | Foundational practice (remove unused keys). A, C and D (public repo, sharing, attaching to root) are practices nobody would pick. |
| E8 #7 (e8q1) | Which AWS Cloud benefit lets a two-person startup use the same infrastructure quality as a | A, B and C (free usage, guaranteed lowest prices, dedicated hardware for all) are implausible and fall without product knowledge. |
| E8 #12 (e8q17) | Which is an example of multi-factor authentication? | No scenario. A, C and D (two passwords, reused password, key in a file) fall without product knowledge, and a password plus a code is widely known as MFA. |
| E8 #17 (e8q46) | How do storage costs typically change as data moves from S3 Standard to S3 Glacier classes | No scenario. A, B and C (no change, more expensive, free) are implausible and fall without product knowledge. |
| E8 #21 (e8q12) | Which two are among the seven common migration strategies? Each correct answer is a comple | No scenario. B, D and E (Reprice, Reinforce, Rebrand) are not migration strategies and fall without product knowledge. |
| E8 #22 (e8q4) | Which of these costs does a company avoid by running on AWS instead of buying its own serv | No scenario. A, B and C are costs that remain, so D is the only item of its kind. Same concept as E2 #16 (e2q4): hardware and facility costs are not paid directly on AWS. |
| E8 #24 (e8q5) | Which AWS tool gives rightsizing recommendations alongside cost and usage history? | No scenario. A, C and D (Artifact, IoT Core, Route 53) are unrelated to cost analysis and fall without product knowledge. |
| E8 #28 (e8q50) | Which AWS Marketplace capability helps companies manage what software they are entitled to | No scenario. B, C and D (Shield, Transcribe, VPC peering) are unrelated to Marketplace and fall without product knowledge. |
| E8 #33 (e8q27) | Which two services provide governance controls across multiple accounts? Each correct answ | No scenario. A, C and D (Amplify, Lex, Polly) are unrelated to governance. Same decision as E2 #19 (e2q25) and E1 #22 (e1q26): Control Tower and Organizations. |
| E8 #38 (e8q21) | A company wants threat detection that also covers malware on EBS volumes and suspicious S3 | B, C and D (Polly, Budgets, Artifact) fall without product knowledge. Same decision as E1 #5 (e1q21): GuardDuty for threat detection. |
| E8 #40 (e8q14) | A company uses AWS Elastic Beanstalk for a web app. Which is still the company's responsib | A is the only customer-owned item among four AWS-side options. Same point as E2 #29 (e2q14): code and permissions stay with the customer on managed platforms. |
| E8 #47 (e8q23) | Where can a customer read AWS's latest security announcements and best-practice posts? | No scenario. B, C and D are unrelated to security announcements. Same fact as E3 #1 (e3q24): the AWS Security Blog. |
| E8 #49 (e8q48) | Where should a company look for official prices for each AWS service before estimating cos | A, C and D (Health Dashboard, CloudTrail, community threads) do not list prices and fall without product knowledge. |

## Other notes (0)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).


## Near-duplicate check (171 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E1Q2 (e1q40) ~ E8Q43 (e8q39) | 0.00 | 1.00 |
| E1Q30 (e1q11) ~ E7Q8 (e7q11) | 0.00 | 1.00 |
| E1Q32 (e1q25) ~ E8Q41 (e8q25) | 0.00 | 1.00 |
| E1Q33 (e1q10) ~ E3Q33 (e3q11) | 0.00 | 1.00 |
| E1Q46 (e1q8) ~ E4Q33 (e4q8) | 0.00 | 1.00 |
| E1Q46 (e1q8) ~ E5Q15 (e5q8) | 0.00 | 1.00 |
| E1Q46 (e1q8) ~ E6Q26 (e6q9) | 0.00 | 1.00 |
| E2Q38 (e2q45) ~ E7Q2 (e7q45) | 0.00 | 1.00 |
| E2Q50 (e2q49) ~ E3Q9 (e3q49) | 0.00 | 1.00 |
| E2Q50 (e2q49) ~ E8Q9 (e8q49) | 0.00 | 1.00 |
| E3Q9 (e3q49) ~ E8Q9 (e8q49) | 0.07 | 1.00 |
| E3Q26 (e3q39) ~ E5Q11 (e5q40) | 0.00 | 1.00 |
| E3Q41 (e3q7) ~ E4Q29 (e4q7) | 0.03 | 1.00 |
| E4Q27 (e4q14) ~ E8Q2 (e8q24) | 1.00 | 0.00 |
| E4Q33 (e4q8) ~ E5Q15 (e5q8) | 0.00 | 1.00 |
| E4Q33 (e4q8) ~ E6Q26 (e6q9) | 0.00 | 1.00 |
| E5Q13 (e5q10) ~ E7Q15 (e7q10) | 0.08 | 1.00 |
| E5Q15 (e5q8) ~ E6Q26 (e6q9) | 0.00 | 1.00 |
| E5Q43 (e5q31) ~ E7Q22 (e7q31) | 0.04 | 1.00 |
| E1Q1 (e1q43) ~ E5Q45 (e5q43) | 0.00 | 0.60 |
| E1Q2 (e1q40) ~ E2Q3 (e2q39) | 0.00 | 0.60 |
| E1Q4 (e1q45) ~ E8Q20 (e8q45) | 0.00 | 0.60 |
| E1Q5 (e1q21) ~ E5Q33 (e5q21) | 0.00 | 0.60 |
| E1Q5 (e1q21) ~ E7Q24 (e7q21) | 0.00 | 0.60 |
| E1Q11 (e1q22) ~ E2Q2 (e2q26) | 0.00 | 0.60 |
| E1Q12 (e1q47) ~ E1Q50 (e1q48) | 0.00 | 0.60 |
| E1Q12 (e1q47) ~ E2Q13 (e2q47) | 0.00 | 0.60 |
| E1Q12 (e1q47) ~ E4Q25 (e4q48) | 0.00 | 0.60 |
| E1Q12 (e1q47) ~ E6Q47 (e6q48) | 0.00 | 0.60 |
| E1Q14 (e1q34) ~ E4Q1 (e4q34) | 0.00 | 0.60 |
| E1Q14 (e1q34) ~ E7Q40 (e7q34) | 0.03 | 0.60 |
| E1Q14 (e1q34) ~ E8Q8 (e8q35) | 0.00 | 0.60 |
| E1Q15 (e1q41) ~ E5Q9 (e5q41) | 0.07 | 0.60 |
| E1Q17 (e1q37) ~ E2Q1 (e2q38) | 0.00 | 0.60 |
| E1Q17 (e1q37) ~ E8Q10 (e8q37) | 0.00 | 0.60 |
| E1Q20 (e1q49) ~ E6Q11 (e6q49) | 0.12 | 0.60 |
| E1Q23 (e1q23) ~ E3Q10 (e3q23) | 0.00 | 0.60 |
| E1Q28 (e1q44) ~ E3Q14 (e3q44) | 0.00 | 0.60 |
| E1Q28 (e1q44) ~ E8Q16 (e8q44) | 0.00 | 0.60 |
| E1Q30 (e1q11) ~ E3Q8 (e3q12) | 0.03 | 0.60 |
| E1Q32 (e1q25) ~ E2Q2 (e2q26) | 0.00 | 0.60 |
| E1Q32 (e1q25) ~ E7Q31 (e7q25) | 0.00 | 0.60 |
| E1Q33 (e1q10) ~ E4Q4 (e4q10) | 0.04 | 0.60 |
| E1Q38 (e1q39) ~ E3Q26 (e3q39) | 0.00 | 0.60 |
| E1Q38 (e1q39) ~ E5Q11 (e5q40) | 0.05 | 0.60 |
| E1Q40 (e1q31) ~ E3Q47 (e3q31) | 0.00 | 0.60 |
| E1Q40 (e1q31) ~ E5Q43 (e5q31) | 0.00 | 0.60 |
| E1Q40 (e1q31) ~ E6Q14 (e6q32) | 0.00 | 0.60 |
| E1Q40 (e1q31) ~ E7Q22 (e7q31) | 0.00 | 0.60 |
| E1Q46 (e1q8) ~ E2Q21 (e2q8) | 0.11 | 0.60 |
| E1Q46 (e1q8) ~ E2Q48 (e2q7) | 0.06 | 0.60 |
| E1Q46 (e1q8) ~ E3Q25 (e3q8) | 0.00 | 0.60 |
| E1Q46 (e1q8) ~ E5Q37 (e5q7) | 0.00 | 0.60 |
| E1Q46 (e1q8) ~ E6Q20 (e6q7) | 0.07 | 0.60 |
| E1Q46 (e1q8) ~ E7Q10 (e7q7) | 0.00 | 0.60 |
| E1Q46 (e1q8) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E1Q46 (e1q8) ~ E8Q50 (e8q8) | 0.00 | 0.60 |
| E1Q47 (e1q7) ~ E3Q25 (e3q8) | 0.00 | 0.60 |
| E1Q47 (e1q7) ~ E3Q41 (e3q7) | 0.00 | 0.60 |
| E1Q47 (e1q7) ~ E4Q29 (e4q7) | 0.00 | 0.60 |
| E1Q47 (e1q7) ~ E5Q37 (e5q7) | 0.09 | 0.60 |
| E1Q47 (e1q7) ~ E6Q20 (e6q7) | 0.00 | 0.60 |
| E1Q47 (e1q7) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E1Q48 (e1q32) ~ E8Q18 (e8q33) | 0.00 | 0.60 |
| E2Q1 (e2q38) ~ E8Q10 (e8q37) | 0.00 | 0.60 |
| E2Q2 (e2q26) ~ E5Q28 (e5q25) | 0.00 | 0.60 |
| E2Q2 (e2q26) ~ E7Q31 (e7q25) | 0.00 | 0.60 |
| E2Q2 (e2q26) ~ E8Q41 (e8q25) | 0.00 | 0.60 |
| E2Q3 (e2q39) ~ E8Q43 (e8q39) | 0.00 | 0.60 |
| E2Q6 (e2q11) ~ E5Q13 (e5q10) | 0.06 | 0.60 |
| E2Q6 (e2q11) ~ E7Q15 (e7q10) | 0.08 | 0.60 |
| E2Q11 (e2q34) ~ E4Q7 (e4q35) | 0.00 | 0.60 |
| E2Q14 (e2q41) ~ E4Q6 (e4q41) | 0.00 | 0.60 |
| E2Q14 (e2q41) ~ E5Q9 (e5q41) | 0.08 | 0.60 |
| E2Q14 (e2q41) ~ E7Q48 (e7q41) | 0.08 | 0.60 |
| E2Q15 (e2q22) ~ E6Q34 (e6q21) | 0.00 | 0.60 |
| E2Q21 (e2q8) ~ E3Q25 (e3q8) | 0.00 | 0.60 |
| E2Q21 (e2q8) ~ E4Q33 (e4q8) | 0.00 | 0.60 |
| E2Q21 (e2q8) ~ E5Q15 (e5q8) | 0.00 | 0.60 |
| E2Q21 (e2q8) ~ E6Q20 (e6q7) | 0.02 | 0.60 |
| E2Q21 (e2q8) ~ E6Q26 (e6q9) | 0.00 | 0.60 |
| E2Q21 (e2q8) ~ E6Q42 (e6q8) | 0.00 | 0.60 |
| E2Q21 (e2q8) ~ E7Q10 (e7q7) | 0.00 | 0.60 |
| E2Q21 (e2q8) ~ E8Q50 (e8q8) | 0.00 | 0.60 |
| E2Q24 (e2q43) ~ E6Q48 (e6q43) | 0.00 | 0.60 |
| E2Q24 (e2q43) ~ E8Q39 (e8q43) | 0.00 | 0.60 |
| E2Q25 (e2q3) ~ E3Q18 (e3q2) | 0.00 | 0.60 |
| E2Q31 (e2q24) ~ E3Q42 (e3q22) | 0.00 | 0.60 |
| E2Q34 (e2q10) ~ E3Q8 (e3q12) | 0.03 | 0.60 |
| E2Q48 (e2q7) ~ E3Q41 (e3q7) | 0.06 | 0.60 |
| E2Q48 (e2q7) ~ E4Q29 (e4q7) | 0.03 | 0.60 |
| E2Q48 (e2q7) ~ E4Q33 (e4q8) | 0.00 | 0.60 |
| E2Q48 (e2q7) ~ E5Q15 (e5q8) | 0.00 | 0.60 |
| E2Q48 (e2q7) ~ E5Q37 (e5q7) | 0.00 | 0.60 |
| E2Q48 (e2q7) ~ E6Q26 (e6q9) | 0.00 | 0.60 |
| E2Q48 (e2q7) ~ E6Q42 (e6q8) | 0.00 | 0.60 |
| E2Q48 (e2q7) ~ E7Q10 (e7q7) | 0.00 | 0.60 |
| E2Q48 (e2q7) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E2Q48 (e2q7) ~ E8Q50 (e8q8) | 0.00 | 0.60 |
| E2Q49 (e2q50) ~ E5Q50 (e5q50) | 0.00 | 0.60 |
| E2Q50 (e2q49) ~ E6Q11 (e6q49) | 0.07 | 0.60 |
| E2Q50 (e2q49) ~ E7Q13 (e7q49) | 0.00 | 0.60 |
| E3Q4 (e3q37) ~ E4Q47 (e4q37) | 0.00 | 0.60 |
| E3Q8 (e3q12) ~ E7Q8 (e7q11) | 0.00 | 0.60 |
| E3Q9 (e3q49) ~ E6Q11 (e6q49) | 0.00 | 0.60 |
| E3Q9 (e3q49) ~ E7Q13 (e7q49) | 0.00 | 0.60 |
| E3Q12 (e3q33) ~ E8Q5 (e8q31) | 0.03 | 0.60 |
| E3Q13 (e3q32) ~ E5Q20 (e5q32) | 0.00 | 0.60 |
| E3Q13 (e3q32) ~ E7Q46 (e7q33) | 0.07 | 0.60 |
| E3Q14 (e3q44) ~ E8Q16 (e8q44) | 0.00 | 0.60 |
| E3Q20 (e3q50) ~ E3Q31 (e3q25) | 0.00 | 0.60 |
| E3Q23 (e3q41) ~ E6Q12 (e6q41) | 0.12 | 0.60 |
| E3Q25 (e3q8) ~ E4Q33 (e4q8) | 0.00 | 0.60 |
| E3Q25 (e3q8) ~ E5Q15 (e5q8) | 0.06 | 0.60 |
| E3Q25 (e3q8) ~ E6Q20 (e6q7) | 0.00 | 0.60 |
| E3Q25 (e3q8) ~ E6Q26 (e6q9) | 0.00 | 0.60 |
| E3Q25 (e3q8) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E3Q25 (e3q8) ~ E8Q50 (e8q8) | 0.00 | 0.60 |
| E3Q33 (e3q11) ~ E4Q4 (e4q10) | 0.10 | 0.60 |
| E3Q34 (e3q38) ~ E4Q47 (e4q37) | 0.03 | 0.60 |
| E3Q34 (e3q38) ~ E8Q10 (e8q37) | 0.00 | 0.60 |
| E3Q36 (e3q35) ~ E8Q8 (e8q35) | 0.00 | 0.60 |
| E3Q41 (e3q7) ~ E5Q37 (e5q7) | 0.00 | 0.60 |
| E3Q41 (e3q7) ~ E6Q20 (e6q7) | 0.00 | 0.60 |
| E3Q41 (e3q7) ~ E6Q42 (e6q8) | 0.00 | 0.60 |
| E3Q41 (e3q7) ~ E8Q50 (e8q8) | 0.00 | 0.60 |
| E3Q47 (e3q31) ~ E6Q14 (e6q32) | 0.04 | 0.60 |
| E3Q48 (e3q10) ~ E4Q43 (e4q11) | 0.05 | 0.60 |
| E3Q48 (e3q10) ~ E5Q7 (e5q11) | 0.05 | 0.60 |
| E4Q25 (e4q48) ~ E6Q47 (e6q48) | 0.00 | 0.60 |
| E4Q29 (e4q7) ~ E5Q37 (e5q7) | 0.03 | 0.60 |
| E4Q29 (e4q7) ~ E6Q20 (e6q7) | 0.07 | 0.60 |
| E4Q29 (e4q7) ~ E6Q42 (e6q8) | 0.00 | 0.60 |
| E4Q29 (e4q7) ~ E8Q50 (e8q8) | 0.00 | 0.60 |
| E4Q33 (e4q8) ~ E5Q37 (e5q7) | 0.00 | 0.60 |
| E4Q33 (e4q8) ~ E6Q20 (e6q7) | 0.00 | 0.60 |
| E4Q33 (e4q8) ~ E7Q10 (e7q7) | 0.00 | 0.60 |
| E4Q33 (e4q8) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E4Q33 (e4q8) ~ E8Q50 (e8q8) | 0.05 | 0.60 |
| E4Q43 (e4q11) ~ E6Q15 (e6q11) | 0.00 | 0.60 |
| E4Q47 (e4q37) ~ E7Q27 (e7q38) | 0.00 | 0.60 |
| E5Q1 (e5q36) ~ E7Q27 (e7q38) | 0.00 | 0.60 |
| E5Q9 (e5q41) ~ E7Q48 (e7q41) | 0.14 | 0.60 |
| E5Q15 (e5q8) ~ E5Q37 (e5q7) | 0.00 | 0.60 |
| E5Q15 (e5q8) ~ E6Q20 (e6q7) | 0.00 | 0.60 |
| E5Q15 (e5q8) ~ E7Q10 (e7q7) | 0.00 | 0.60 |
| E5Q15 (e5q8) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E5Q15 (e5q8) ~ E8Q50 (e8q8) | 0.00 | 0.60 |
| E5Q17 (e5q23) ~ E7Q24 (e7q21) | 0.00 | 0.60 |
| E5Q20 (e5q32) ~ E7Q46 (e7q33) | 0.00 | 0.60 |
| E5Q29 (e5q22) ~ E5Q50 (e5q50) | 0.00 | 0.60 |
| E5Q37 (e5q7) ~ E6Q20 (e6q7) | 0.00 | 0.60 |
| E5Q37 (e5q7) ~ E6Q26 (e6q9) | 0.00 | 0.60 |
| E5Q37 (e5q7) ~ E7Q10 (e7q7) | 0.00 | 0.60 |
| E5Q37 (e5q7) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E5Q43 (e5q31) ~ E6Q14 (e6q32) | 0.04 | 0.60 |
| E6Q11 (e6q49) ~ E7Q13 (e7q49) | 0.00 | 0.60 |
| E6Q11 (e6q49) ~ E8Q9 (e8q49) | 0.00 | 0.60 |
| E6Q14 (e6q32) ~ E7Q22 (e7q31) | 0.03 | 0.60 |
| E6Q20 (e6q7) ~ E6Q26 (e6q9) | 0.00 | 0.60 |
| E6Q20 (e6q7) ~ E8Q50 (e8q8) | 0.00 | 0.60 |
| E6Q26 (e6q9) ~ E7Q10 (e7q7) | 0.00 | 0.60 |
| E6Q26 (e6q9) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E6Q26 (e6q9) ~ E8Q50 (e8q8) | 0.00 | 0.60 |
| E6Q32 (e6q10) ~ E8Q11 (e8q11) | 0.00 | 0.60 |
| E6Q42 (e6q8) ~ E7Q10 (e7q7) | 0.00 | 0.60 |
| E6Q42 (e6q8) ~ E8Q50 (e8q8) | 0.13 | 0.60 |
| E7Q10 (e7q7) ~ E8Q13 (e8q7) | 0.00 | 0.60 |
| E7Q13 (e7q49) ~ E8Q9 (e8q49) | 0.00 | 0.60 |
| E7Q31 (e7q25) ~ E8Q41 (e8q25) | 0.00 | 0.60 |
| E7Q39 (e7q36) ~ E8Q27 (e8q38) | 0.00 | 0.60 |
