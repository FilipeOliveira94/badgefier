---
id: aws-cp-security
title: Security and compliance for the AWS Cloud Practitioner
platform: aws
summary: Shared responsibility, IAM and the root user, Identity Center, security services, encryption, compliance resources and governance tools.
verified: 2026-12
---
AWS secures the cloud; you secure what you put in it. Most questions name a need (detect threats, find vulnerabilities, download a compliance report, block a web attack) and ask for the matching service.

## The shared responsibility model
tags: aws-cp.shared
> - **AWS: security OF the cloud**: physical data centers, hardware, the global network, and the virtualisation layer.
> - **Customer: security IN the cloud**: data, identity and access, encryption choices, network and firewall configuration, and the guest OS on EC2.
> - The line **moves with the service**: on EC2 you patch the OS; on RDS AWS patches the database engine; on Lambda AWS runs the whole runtime environment.
> - **Shared controls**: patch management, configuration management, awareness and training apply to both sides in their own layer.

| Service | AWS manages | Customer manages |
| --- | --- | --- |
| Amazon EC2 (IaaS) | Hardware, hypervisor, facilities | Guest OS patches, apps, security groups, data |
| Amazon RDS (managed) | OS and database engine patching, backups infrastructure | Database users and permissions, data, network access |
| AWS Lambda (serverless) | Servers, OS, runtime patching, scaling | Function code, IAM permissions, data |
| Amazon S3 | Storage infrastructure and durability | Bucket policies, access, encryption settings, data |

**Inherited controls** are fully AWS's (physical and environmental). **Customer-specific controls** are fully yours, for example routing data within specific Regions.

## IAM, the root user and least privilege
tags: aws-cp.iam, aws.security
> - **Root user**: the email identity that created the account. Protect it with **MFA**, don't create access keys for it, and don't use it for daily work.
> - Root-only tasks include **changing the account's root email or password (standalone account)**, **closing the account**, **enabling MFA Delete on an S3 bucket**, **registering as a seller in the Reserved Instance Marketplace** and restoring IAM permissions after an admin locks everyone out.
> - IAM **users** (long-term credentials), **groups** (attach permissions to many users), **roles** (temporary credentials assumed by people, services or other accounts) and **policies** (JSON documents that allow or deny actions).
> - **Least privilege**: grant only the permissions a task needs; refine with **last accessed information** and **IAM Access Analyzer**.

- **AWS managed policies** are created and maintained by AWS; **customer managed policies** are yours and reusable; **inline policies** are embedded in one identity.
- An explicit **Deny** in any policy overrides any Allow.
- **Access keys** (access key ID + secret) are for the CLI, SDKs and APIs; prefer roles and temporary credentials. **Password policies** set length and complexity rules for IAM users. The **credential report** lists users and the state of their credentials.
- Store database passwords and API keys in **AWS Secrets Manager** (automatic rotation) or **Systems Manager Parameter Store**, never in code.

## Identity Center, federation and cross-account access
tags: aws-cp.iam
> - **AWS IAM Identity Center** is the recommended way to give workforce users single sign-on to **multiple AWS accounts** and applications, using its own directory or an external identity provider.
> - **Identity federation**: users sign in with an existing identity provider (SAML 2.0 or OpenID Connect) and receive temporary AWS credentials.
> - **Cross-account roles**: a user in account A assumes a role in account B; no second set of long-term credentials.
> - **Amazon Cognito** handles sign-up and sign-in for **customers of your app** (web and mobile), not your employees.

**AWS Directory Service** runs managed Microsoft Active Directory in AWS. **AWS Resource Access Manager (RAM)** shares resources such as subnets or Transit Gateways with other accounts.

## Security services
tags: aws-cp.security
> - **Amazon GuardDuty**: threat detection from CloudTrail events, VPC Flow Logs and DNS logs (compromised instances, crypto mining, unusual API calls).
> - **Amazon Inspector**: automated **vulnerability scanning** of EC2 instances, container images and Lambda functions for software flaws and network exposure.
> - **AWS Shield**: DDoS protection. **Standard** is automatic and free (layers 3 and 4); **Advanced** is paid, adds layer 7 detection, the Shield Response Team and cost protection.
> - **AWS WAF**: web application firewall rules (SQL injection, cross-site scripting, IP and rate rules) on CloudFront, Application Load Balancer and API Gateway.
> - **AWS Firewall Manager**: central management of WAF, Shield Advanced, security group and Network Firewall rules **across accounts** in an organization.

| Need | Service |
| --- | --- |
| Find sensitive data (PII) in S3 | Amazon Macie |
| Investigate the root cause of a finding | Amazon Detective |
| One prioritised view of security findings | AWS Security Hub |
| Check posture against best-practice standards | AWS Security Hub CSPM |
| Third-party security software | AWS Marketplace |
| Best-practice checks incl. open security groups and root MFA | AWS Trusted Advisor |

Security information lives in the **AWS Security Center**, the **AWS Security Blog**, the **AWS Knowledge Center** and **AWS re:Post**.

## Encryption and keys
tags: aws-cp.security, aws.security
> - **Encryption at rest**: data stored on disk (S3, EBS, RDS); **encryption in transit**: data moving over the network (TLS).
> - **AWS KMS**: create and control encryption keys, integrated with most services; key use is logged in CloudTrail.
> - **AWS CloudHSM**: dedicated, single-tenant hardware security modules you control (FIPS-validated), for strict key custody requirements.
> - **AWS Certificate Manager (ACM)**: provisions and renews public and private SSL/TLS certificates for load balancers and CloudFront at no extra cost for public certificates.

Many services encrypt at rest by default (for example new S3 objects); choosing a customer managed KMS key gives you control of the key policy and rotation.

## Compliance resources
tags: aws-cp.compliance
> - **AWS Artifact**: self-service download of AWS **compliance reports** (SOC, ISO, PCI) and acceptance of **agreements** such as the HIPAA Business Associate Addendum.
> - **AWS Compliance programs** pages list certifications and attestations by country and industry.
> - Compliance **differs by service and Region**: check that each service you use is in scope for the program you need.
> - The customer stays responsible for configuring workloads in a compliant way; AWS certifications cover the infrastructure.

**AWS Audit Manager** is closed to new customers (2026); use Artifact for AWS reports and Config or Security Hub for your own evidence.

## Governance, logging and monitoring
tags: aws-cp.governance, aws.governance
> - **AWS CloudTrail**: records **API calls** (who did what, when, from where) for auditing.
> - **AWS Config**: records **resource configuration history** and evaluates resources against **rules** (compliance over time).
> - **Amazon CloudWatch**: **metrics, logs, alarms** and dashboards for performance and operational health.
> - **AWS Organizations**: group accounts into OUs, **service control policies (SCPs)** set the maximum permissions for member accounts, consolidated billing.
> - **AWS Control Tower**: sets up a governed multi-account **landing zone** with guardrails (controls) on top of Organizations.

| Question cue | Service |
| --- | --- |
| "Who deleted this bucket?" | CloudTrail |
| "Was this security group open last Tuesday?" | Config |
| "Alert when CPU is above 80%" | CloudWatch alarm |
| "Prevent any account from leaving approved Regions" | SCP in Organizations |
| "Show which services a user has used" | IAM access reports (last accessed) |
| "Approved products catalog for teams" | AWS Service Catalog |
