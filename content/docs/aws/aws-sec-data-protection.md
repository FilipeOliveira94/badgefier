---
id: aws-sec-data-protection
title: Data protection on AWS
platform: aws
summary: TLS policies and private access, S3 encryption and integrity controls, backups, KMS key policies, imported and external key material, multi-Region keys, CloudHSM, Secrets Manager, ACM and Private CA.
verified: 2026-12
---
Data protection covers data in transit, data at rest, and the keys, secrets and certificates behind both. The usual trap is a correct-sounding control that does not meet a stated requirement (who controls the key, whether deletion is possible, whether AWS can see the key material).

## Encryption in transit
tags: aws-sec.transit
> - **Load balancer security policies** choose TLS versions and ciphers. Custom policies are not supported; pick a predefined policy such as a `TLS13-1-2` policy to refuse TLS 1.0 and 1.1, or a **FIPS** or **post-quantum (PQ)** policy when required.
> - Require HTTPS to S3 with a bucket policy that denies requests where **`aws:SecureTransport`** is false.
> - Keep traffic private with **VPC endpoints (PrivateLink)**, **Client VPN** and **Verified Access**.
> - Inter-node encryption: EMR security configurations, EKS and SageMaker AI settings; traffic between supported **Nitro** instance types is encrypted automatically.

## Server-side encryption in S3 and other services
tags: aws-sec.rest
> - **SSE-S3** is the default for every bucket. **SSE-KMS** adds key policies, CloudTrail records of key use and separation of duties; **DSSE-KMS** applies two layers; **SSE-C** uses keys you send with each request and is **disabled by default** on new buckets.
> - **Client-side encryption** (for example the AWS Encryption SDK) encrypts before data reaches AWS.
> - **S3 Bucket Keys** reduce the number of KMS requests (and their cost) for SSE-KMS.
> - Changing default encryption does not re-encrypt existing objects; use **S3 Batch Operations** copy.

Pick by requirement: "AWS must never see plaintext" points to client-side encryption; "audit every use of the key" points to SSE-KMS with a customer managed key; "no key management at all" is SSE-S3.

## Integrity, immutability and retention
tags: aws-sec.rest
> - **S3 Object Lock** (needs versioning): **compliance mode** cannot be shortened or removed by anyone, including root; **governance mode** can be bypassed with `s3:BypassGovernanceRetention`; **legal hold** has no end date.
> - **AWS Backup Vault Lock**: compliance mode becomes immutable after a **grace time of at least 3 days**; governance mode can be removed by permitted users. Min and max retention apply to new backups.
> - **S3 Lifecycle**, **EFS lifecycle** and **Data Lifecycle Manager** (EBS snapshots and AMIs) automate retention and deletion.
> - **Code signing** and file validation prove integrity; **Block Public Access** stops accidental public sharing (organisation, account, bucket and access point levels).

S3 Glacier vaults (and therefore Glacier Vault Lock) are closed to new customers; for new WORM storage use S3 Object Lock, including on Glacier storage classes. For ransomware protection, copy backups to another account and Region with AWS Backup and lock the vault.

## KMS keys and key policies
tags: aws-sec.keys
> - Every KMS key has a **key policy**. IAM policies can allow key use **only if the key policy allows the account** (the default policy's "enable IAM policies" statement).
> - **Customer managed keys** give you the key policy, rotation and deletion; **AWS managed keys** are controlled by the service.
> - **Grants** give temporary, narrow permissions, often to AWS services; **`kms:ViaService`** limits use to requests coming through a named service.
> - **Automatic rotation** (yearly by default, configurable) keeps old material so old ciphertext still decrypts; **on-demand rotation** is also available. Deletion has a **7 to 30 day** waiting period.

For cross-account use, the key policy must name the other account and that account's IAM policy must allow the key. Key policies are Regional.

## Key material: AWS generated, imported and external
tags: aws-sec.keys
> - **AWS generated** (origin `AWS_KMS`): AWS creates and protects the material; automatic rotation available.
> - **Imported** (origin `EXTERNAL`, BYOK): you supply the material, can set an **expiration** and **delete it immediately**, and keep the durable copy yourself. Rotate by importing new material on demand.
> - **External key store** (XKS, HYOK): material stays in **your key manager outside AWS** behind an XKS proxy; double encryption, and you own availability.
> - **CloudHSM key store**: material in your own **CloudHSM** cluster.

**Multi-Region keys** share key ID and material across Regions you choose, so data encrypted in one Region decrypts in another without a cross-Region call. Key policies, grants and aliases are separate per Region. For imported material you must import into each replica.

## CloudHSM
tags: aws-sec.keys
> - **Single-tenant** HSMs validated at **FIPS 140-2 or 140-3 Level 3** in a cluster you control.
> - You manage HSM users and keys; AWS cannot see or use your keys.
> - Applications use **PKCS #11, JCE, CNG or KSP** (for example TLS offload, database TDE, custom signing).
> - Choose CloudHSM when a regulation requires dedicated hardware you control; otherwise KMS is simpler.

## Secrets and credentials
tags: aws-sec.keys
> - **Secrets Manager** stores and **rotates** secrets: **managed rotation** for supported services, or a **Lambda rotation function** for others.
> - **Single user** rotation changes one password; **alternating users** keeps two users (needs a superuser secret) so credentials stay valid during rotation.
> - Rotation Lambda functions in private subnets need a route to the Secrets Manager endpoint (VPC endpoint) and to the database.
> - Encrypt secrets with a customer managed key when other accounts must read them; their access needs both the secret's resource policy and the key policy.

## Certificates: ACM and Private CA
tags: aws-sec.keys, aws-sec.transit
> - **ACM** issues and renews public and private TLS certificates for integrated services (ELB, CloudFront, API Gateway) at no extra charge for the certificates.
> - ACM certificates are **Regional**; **CloudFront requires certificates in US East (N. Virginia)**.
> - **AWS Private CA** builds private root and subordinate CA hierarchies for internal TLS, mTLS, devices and code signing; CAs are Regional.
> - Private certificates issued through ACM can be **exported** for use on your own servers.
