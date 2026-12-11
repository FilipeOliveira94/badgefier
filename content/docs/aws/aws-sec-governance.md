---
id: aws-sec-governance
title: Security foundations and governance on AWS
platform: aws
summary: Organizations, SCPs, RCPs and declarative policies, Control Tower, delegated administrators, root access, infrastructure as code, Config rules and conformance packs, and audit evidence.
verified: 2026-12
---
Governance questions are about doing security once, centrally, for many accounts: guardrails that cannot be removed by member accounts, services run from a security account, and evidence of compliance.

## AWS Organizations and organisation policies
tags: aws-sec.org
> - **SCPs** cap what IAM principals in **member accounts** can do (including their root user). They never grant and **do not affect the management account** or service-linked roles.
> - **RCPs** cap what can be done **to resources** in member accounts, for example "no principal outside my organisation may read these S3 buckets or KMS keys".
> - **Declarative policies** set a service's **configuration baseline** (for example EC2 and VPC settings such as blocking public access) enforced by the service itself, even for new APIs, with custom error messages.
> - Other types: **AI services opt-out policies**, tag policies, backup policies.

An account gets only what every SCP from the root down allows. Keep `FullAWSAccess` attached when you use deny-list SCPs. Test new SCPs and RCPs on a test OU before attaching them to the root. Typical SCP guardrails: deny leaving the organisation, deny disabling CloudTrail, GuardDuty or Config, deny Regions you do not use (with exceptions for global services).

## Root user and break-glass access
tags: aws-sec.org
> - **Centralised root access** lets the management account (or IAM delegated administrator) **remove root credentials** from member accounts and run **privileged root tasks** on them.
> - Privileged tasks include deleting a bucket policy or SQS queue policy that **denies all principals**, and allowing root password recovery.
> - New accounts created in Organizations can have **no root credentials** at all.
> - Keep **break-glass** roles or users with MFA, monitored by alarms, for emergencies when federation is down.

## AWS Control Tower
tags: aws-sec.org, aws-sec.comply
> - Sets up a **landing zone**: management, **log archive** and **audit** accounts, organisation CloudTrail and Config, and Account Factory for new accounts.
> - **Controls** (guardrails) apply to an **OU**: **preventive** (organisation policies), **detective** (Config rules) and **proactive** (CloudFormation hooks that check resources before they are created).
> - Optional and custom controls can be added; **existing accounts and OUs** can be enrolled.

## Delegated administrators and central security services
tags: aws-sec.org, aws-sec.detect
> - Use the management account only when you must; register a **security tooling account** as **delegated administrator** for GuardDuty, Security Hub, Inspector, Macie, Detective, Config, Firewall Manager and others.
> - Delegated administrators can enable the service for all **current and future member accounts**.
> - They also get read-only access to the organisation structure, not the right to change it.

## Consistent deployment with infrastructure as code
tags: aws-sec.deploy
> - **CloudFormation StackSets** with **service-managed permissions** deploy stacks into every account of an OU and **automatically** into accounts that join later.
> - **CloudFormation Guard** checks templates (and other JSON or YAML) against policy-as-code rules before deployment; **cfn-lint** checks syntax and property values.
> - **CloudFormation Hooks** enforce Guard rules at create and update time on the server side.
> - Share approved products with **Service Catalog** and share resources (subnets, transit gateways, Private CA) with **AWS RAM** instead of copying them.

**Tags** group resources by owner, environment and cost centre; tag policies standardise them, and ABAC and Firewall Manager policies can scope by tag.

## Evaluating compliance with AWS Config
tags: aws-sec.comply
> - **Config rules** (managed or custom) evaluate resource configurations; **remediation** runs a **Systems Manager Automation** document, manually or automatically.
> - **Conformance packs** bundle rules and remediation in one YAML template, deployable to an organisation; AWS provides sample packs (for example operational best practices for a framework).
> - An **aggregator** gives one view of compliance across accounts and Regions.
> - Send compliance changes through **EventBridge** to SNS or ticketing for notification.

## Audit evidence and architecture reviews
tags: aws-sec.comply
> - **AWS Artifact**: download AWS compliance reports (SOC, PCI, ISO) and accept agreements for an account or organisation.
> - Evidence of **your** controls comes from Config, Security Hub CSPM standards, CloudTrail and Backup reports.
> - **AWS Well-Architected Tool** reviews workloads against the security pillar and records improvement plans.

**AWS Audit Manager is closed to new customers** (March 2026); do not choose it for a new compliance programme. Use Security Hub CSPM standards, Config conformance packs and Artifact instead.
