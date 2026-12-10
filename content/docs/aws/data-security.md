---
id: aws-data-security
title: Data security and governance on AWS
platform: aws
summary: IAM roles and policies, Secrets Manager, Lake Formation permissions, KMS encryption, CloudTrail, Macie and PII handling.
verified: 2026-12
---
Least privilege everywhere: services assume **roles**, people get access through groups or identity center, and table-level access goes through **Lake Formation**.

## Authentication and secrets
tags: aws.security
> - Services use **IAM roles** (temporary credentials), never long-lived access keys in code.
> - **Secrets Manager** stores and rotates database credentials; **Parameter Store** for configuration.
> - Cross-account access: role assumption with a trust policy.

Glue connections, Lambda and Redshift can read secrets from Secrets Manager at run time. Automatic rotation uses a Lambda rotation function.

## Authorization and Lake Formation
tags: aws.governance, aws.security
> - IAM policies grant API actions on resources; explicit **Deny** wins.
> - **Lake Formation**: grant SELECT on databases, tables, **columns**, and rows (data filters) in the Data Catalog; tag-based access control (LF-TBAC) scales grants.
> - Redshift: GRANTs, row-level security, dynamic data masking.

Lake Formation permissions apply to Athena, Redshift Spectrum, Glue and EMR reading catalog tables. Column-level grants hide sensitive columns; data cell filters implement row and cell security. LF-Tags let you grant by tag (for example, `classification=public`).

## Encryption
tags: aws.security
> - At rest: **SSE-S3**, **SSE-KMS** (audit via CloudTrail, key policies, rotation), client-side.
> - In transit: TLS; enforce with a bucket policy condition `aws:SecureTransport`.
> - Redshift, Glue, Kinesis, DynamoDB support KMS keys.

SSE-KMS with a customer managed key gives control over who can decrypt (key policy) and an audit trail of key use.

## Audit, PII and compliance
tags: aws.governance
> - **CloudTrail**: audit API calls; enable S3 data events for object reads/writes.
> - **Macie**: discovers PII in S3.
> - **AWS Config**: tracks configuration changes and compliance rules.
> - Data sovereignty: keep data in required Regions; mask or tokenize PII before sharing.

Glue DataBrew and Glue Studio offer PII detection transforms to mask or hash sensitive fields.

## Network access, credentials and logging controls
tags: aws.security, aws.governance
> - **Interface VPC endpoints (PrivateLink)** reach AWS services privately; S3/DynamoDB also have gateway endpoints.
> - **Parameter Store SecureString** stores encrypted config cheaply (no rotation); **Secrets Manager** rotates.
> - Redshift **RBAC**: grant to roles, grant roles to users; users also need **USAGE** on the schema.
> - **Glue security configuration** encrypts S3 output, CloudWatch logs and job bookmarks; CloudWatch Logs **data protection policies** mask sensitive data.

Cross-account Redshift data sharing: the producer grants usage to the consumer account, the producer admin **authorizes**, the consumer admin **associates**, then the consumer creates a database from the share. AWS managed KMS keys can't be shared across accounts; use a customer managed key. Organization trails log every account; AWS Config aggregators show configuration across accounts and Regions, and Config remediation can fix noncompliant resources with Systems Manager Automation.
