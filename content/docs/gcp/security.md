---
id: gcp-security
title: Security, privacy and compliance for data on Google Cloud
platform: gcp
summary: IAM and the resource hierarchy, organization policies and data residency, CMEK and Cloud KMS, Sensitive Data Protection, VPC Service Controls and audit logs.
verified: 2026-12
---
Security questions usually test **least privilege** (smallest role at the lowest level, granted to groups), **where keys live** and **how sensitive data is found and protected**.

## IAM and project design
tags: gcp.security
> - **IAM** decides *who* can do *what*; grant predefined roles to **groups** at the **lowest level** that works (dataset or table rather than project).
> - BigQuery: **Job User** (run jobs in a project) + **Data Viewer** (read data); **Data Editor** writes; **Data Owner** manages; **Admin** for everything.
> - Use **service accounts** per pipeline with only the roles it needs; avoid service account keys.
> - Separate **dev and prod** into different projects (and folders) so permissions, quotas and billing don't mix.

## Organization policies and data residency
tags: gcp.security
> - **Organization Policy** decides *what configurations* are allowed; policies set on an organization or folder are inherited by projects.
> - `gcp.resourceLocations` restricts where new resources can be created (data sovereignty).
> - Boolean constraints (enforced or not) and list constraints (allowed/denied values).
> - Pair with dataset and bucket locations chosen inside the allowed region.

## Encryption and key management
tags: gcp.security
> - Data is encrypted at rest by default with **Google-managed keys** (AES-256).
> - **CMEK**: your keys in **Cloud KMS**; you control rotation, disabling and destruction; disabling the key makes the data unreadable.
> - The service agent (for BigQuery `bq-PROJECT_NUMBER@bigquery-encryption...`) needs **CryptoKey Encrypter/Decrypter** on the key.
> - BigQuery: the key ring location must **match the dataset location**; set a default key on the dataset.

**Cloud KMS Autokey** creates keys on demand when resources are created. **Cloud EKM** keeps keys outside Google. BigQuery doesn't support customer-supplied keys (CSEK).

## Sensitive Data Protection (formerly Cloud DLP)
tags: gcp.security, gcp.governance
> - **Discovery** profiles BigQuery, Cloud SQL and Cloud Storage across an organization to show where sensitive data is.
> - **Inspection** finds **infoTypes** (built-in or custom) with exact locations.
> - **De-identification**: masking, redaction, bucketing, date shifting, tokenization.
> - **Pseudonymization**: deterministic encryption (AES-SIV) and **format-preserving encryption** are reversible with the key; **HMAC-SHA-256 hashing** is one-way. Same key gives the same token, so joins still work.

Pattern: inspect incoming data in a pipeline, tokenize identifiers before loading to BigQuery, keep the key in Cloud KMS, and let only a small group re-identify.

## VPC Service Controls and audit logs
tags: gcp.security, gcp.monitoring
> - **Service perimeters** around projects block data movement across the boundary (exfiltration), independent of IAM.
> - **Ingress and egress rules** allow specific exceptions; **dry run** mode logs what would be blocked.
> - **Cloud Audit Logs**: **Admin Activity** and **System Event** always on; **Data Access** off by default **except BigQuery**; **Policy Denied** for security policy violations.
> - Route logs with sinks to BigQuery or Cloud Storage for long-term retention and analysis.
