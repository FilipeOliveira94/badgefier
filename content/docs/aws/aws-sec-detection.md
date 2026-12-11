---
id: aws-sec-detection
title: Threat detection and incident response on AWS
platform: aws
summary: GuardDuty, Security Hub and Security Hub CSPM, Detective, Macie, Inspector findings, AWS Security Incident Response, containment and forensics.
verified: 2026-12
---
The Security Specialty exam expects you to know which service produces a finding, which one collects and prioritises findings, which one helps you investigate, and how to contain a compromised resource without destroying evidence.

## Amazon GuardDuty
tags: aws-sec.detect
> - Threat detection that reads **CloudTrail management events, VPC flow logs and DNS logs** on its own: you do not turn those logs on for it.
> - Optional **protection plans** add S3 data events, EKS audit logs, **Runtime Monitoring** (OS-level events on EC2, EKS and ECS), RDS login activity, Lambda network activity and **Malware Protection** for EBS volumes and S3 uploads.
> - **Extended Threat Detection** is on by default at no extra cost and reports multi-stage attacks as **attack sequence** findings.
> - Manage it for many accounts through **AWS Organizations** with a delegated administrator account.

**Foundational sources** are ingested from AWS's own copies of the logs, so GuardDuty works even if you have no trail or flow log configured. Runtime Monitoring is the only plan that is not on by default for a new account; it uses an agent (managed or self-managed) to see process, file and network events inside the workload.

**Malware Protection for S3** scans new objects (and new versions) in the buckets you choose. It can tag each object with the scan result, so a bucket policy can deny reads of objects that are not tagged as clean. It can run without enabling GuardDuty itself; then you get EventBridge results but no GuardDuty findings.

Findings go to **Amazon EventBridge** (for automation) and to Security Hub. GuardDuty is a Regional service: enable it in every Region you use, including Regions you do not expect to use, so that activity there is not missed.

## Security Hub and Security Hub CSPM
tags: aws-sec.detect, aws-sec.comply
> - **Security Hub CSPM** (the former Security Hub) runs **control checks** against standards such as **AWS Foundational Security Best Practices**, CIS, PCI DSS and NIST, and aggregates findings in the **ASFF** format.
> - The new **Security Hub** correlates signals from Security Hub CSPM, GuardDuty, Inspector, Macie and IAM Access Analyzer into **exposure findings** and **attack path** views, in **OCSF** format.
> - **Automation rules** update or suppress findings by criteria; **EventBridge** rules start custom responses.
> - Organisation-wide setup: a **delegated administrator**, a home (aggregation) Region and linked Regions.

| Need | Feature |
| --- | --- |
| Is my account configured to best practice? | Security Hub CSPM standards and controls |
| Which issues matter most together (vulnerable, exposed, over-permissive)? | Security Hub exposure findings |
| Change severity or workflow status automatically | Automation rules |
| Run a Lambda function or Step Functions workflow on a finding | EventBridge rule |
| One Region that sees findings from all Regions | Cross-Region aggregation (home Region) |

For organisation-wide configuration of standards and controls, AWS now recommends **declarative policies** of the Security Hub CSPM type in AWS Organizations; the older **central configuration** (configuration policies from the delegated administrator) still works but the two cannot be used together.

## Amazon Detective
tags: aws-sec.ir, aws-sec.detect
> - Builds a **behavior graph** from CloudTrail, VPC flow logs and GuardDuty findings (optionally EKS audit logs and Security Lake data) for **root cause analysis**.
> - Keeps up to **one year** of event history, so you can see what was normal before the alert.
> - **Finding groups** connect related findings and entities that belong to one security event.
> - Pivot to Detective directly from a GuardDuty or Security Hub finding.

Detective answers questions such as "which IP addresses did this role call from in the last month", "which other resources did this instance talk to" and "is this volume of API calls unusual for this user". It does not block anything and does not replace log storage.

## Amazon Macie and Amazon Inspector findings
tags: aws-sec.detect, aws-sec.compute
> - **Macie** inventories S3 buckets, raises **policy findings** (for example a bucket becoming public) and **sensitive data findings** from automated discovery or **sensitive data discovery jobs**.
> - Macie uses **managed and custom data identifiers**; **allow lists** suppress known safe values.
> - **Inspector** continuously scans EC2 instances, ECR container images and Lambda functions for **software vulnerabilities** and **network exposure**, and rescans when a new CVE is published.
> - Both publish findings to EventBridge and Security Hub CSPM and support a delegated administrator.

Inspector adjusts the CVSS score for your environment: a network-exploitable flaw on an instance with no path to the internet gets a lower Inspector score. Remediated findings close on their own after the next scan.

## AWS Security Incident Response
tags: aws-sec.ir
> - A managed service that **triages GuardDuty and Security Hub CSPM threat findings** for you and escalates only those that need action.
> - **Proactive cases** are opened by the service; **reactive cases** are opened by you, with 24/7 access to AWS incident responders.
> - With pre-authorisation, responders can run **containment** runbooks for EC2 instances, IAM principals and S3 buckets.
> - Coverage is set at the organisation or OU level through a membership account.

It does not create findings of its own and does not do threat hunting, forensic disk analysis or remediation for you. Case events go to EventBridge, so they can feed ticketing tools.

## Preparing for incidents
tags: aws-sec.ir
> - Write **runbooks** in advance and automate them with **Systems Manager Automation**, **Step Functions** and **Lambda**, triggered by **EventBridge** rules on findings.
> - Pre-provision **access for responders** (break-glass roles, a dedicated security or forensics account) and pre-deploy tools.
> - Reduce the **blast radius** with many accounts, least privilege and network segmentation.
> - Test the plan with game days and fault injection (**AWS Fault Injection Service**), and check resilience with **AWS Resilience Hub**.

A common automated pattern: a finding arrives in EventBridge, a Step Functions workflow tags the instance, captures memory and **EBS snapshots** into a forensics account, then isolates the instance with a security group that has **no inbound or outbound rules** and an instance role that **denies everything**. Note that the AWS Systems Manager Incident Manager service is closed to new customers, so new designs use the services above (or AWS Security Incident Response) instead.

## Containment, evidence and recovery
tags: aws-sec.ir
> - **Collect evidence first**: memory (volatile) and EBS snapshots before you stop or terminate an instance; keep copies in a separate forensics account, ideally write-protected with **S3 Object Lock**.
> - **Security group changes do not cut tracked connections** already open; a **network ACL** deny stops them at once.
> - For a leaked role, **revoke active sessions** (an inline deny on `aws:TokenIssueTime`); for a leaked access key, **deactivate** then rotate it.
> - Detach the instance from its Auto Scaling group and load balancer so it is not replaced or still serving traffic.

| Compromised resource | First containment steps |
| --- | --- |
| EC2 instance | Snapshot and capture memory, isolate with an empty security group (and NACL if connections must drop now), remove from ASG, tag it |
| IAM user access key | Deactivate the key, check CloudTrail for what it did, rotate |
| IAM role session | Revoke active sessions, review the trust policy |
| S3 bucket made public | Turn on Block Public Access, review the bucket policy and access logs |

Recovery means rebuilding from known-good AMIs or images and **restoring backups**, not cleaning the compromised host. Afterwards, do a root cause analysis (for example with Detective) and update the runbooks.
