---
id: aws-sec-infrastructure
title: Infrastructure security on AWS
platform: aws
summary: Edge protection with WAF, Shield Advanced and CloudFront; compute hardening, patching and access; security groups, network ACLs, Network Firewall, DNS Firewall, Firewall Manager and private access.
verified: 2026-12
---
Infrastructure questions give a threat (web attack, DDoS, exposed SSH, lateral movement, exfiltration) and ask for the control at the right layer: edge, network or host.

## AWS WAF rules
tags: aws-sec.edge
> - A **web ACL** on CloudFront, Application Load Balancer, API Gateway, AppSync, Cognito user pools and others; rules **Allow, Block, Count, CAPTCHA or Challenge**.
> - **AWS managed rule groups** cover common OWASP Top 10 risks (SQL injection, cross-site scripting, known bad inputs); **Marketplace** rule groups come from third-party sellers.
> - **Rate-based rules** count requests per key (IP, forwarded IP, header, cookie, query and other custom keys) over a time window and act above a limit; a **scope-down statement** limits which requests are counted.
> - **Geo match** blocks or labels by country; region-level rules use the labels it adds.

Use **Count** first to test a new rule against real traffic. Geo match can read a forwarded-IP header when a proxy sits in front. CloudFront's own geo restriction blocks before WAF sees the request, so combine criteria in WAF instead. **Bot Control** is an extra-cost managed rule group for bots and fine-grained rate limiting.

## Shield Advanced and CloudFront
tags: aws-sec.edge
> - **Shield Standard** is automatic and free for layer 3 and 4 attacks. **Shield Advanced** adds protection for CloudFront, Route 53, Global Accelerator, ELB and Elastic IPs, the **Shield Response Team**, **cost protection** and **automatic application layer DDoS mitigation**.
> - Shield Advanced pays for standard **AWS WAF** charges on protected resources.
> - Add **Route 53 health checks** to protected resources for faster, more accurate detection; enable **proactive engagement** so the SRT contacts you.
> - **CloudFront with origin access control (OAC)** keeps S3 origins private: the bucket policy allows only `cloudfront.amazonaws.com` with `AWS:SourceArn` of the distribution.

OAC replaces the legacy origin access identity and supports SSE-KMS (the key policy must also allow the CloudFront service principal). For S3 used from browsers on another domain, configure a narrow **CORS** rule rather than opening the bucket.

## Hardening and patching compute
tags: aws-sec.compute
> - Build **hardened AMIs and container images** with **EC2 Image Builder** pipelines (including test and security components) and deploy only approved images.
> - **Patch Manager**: patch baselines decide which patches are approved; **patch policies** in Quick Setup cover an organisation; operations are **Scan** or **Scan and install**.
> - **Inspector** scans EC2, ECR images and Lambda continuously; **GuardDuty Runtime Monitoring** watches running workloads.
> - Give workloads permissions through **instance profiles**, **ECS task roles** and **Lambda execution roles**, never stored keys.

Use **IMDSv2** (session tokens) on instances to reduce SSRF credential theft. For code in pipelines, scan for vulnerabilities and secrets before deployment (for example with Amazon Q Developer security scanning or Inspector code scanning). Note that Amazon CodeGuru Reviewer is closed to new customers.

## Secure administrative access
tags: aws-sec.compute
> - **Session Manager** gives shell and port-forwarding access with **no inbound ports, no bastion host and no SSH keys**, controlled by IAM.
> - Sessions can be logged to S3 or CloudWatch Logs and encrypted with a KMS key; API calls appear in CloudTrail.
> - Private-subnet instances need **VPC endpoints** for Systems Manager (no internet path required).
> - **EC2 Instance Connect** pushes a short-lived SSH key through IAM; the endpoint variant reaches private instances.

## Generative AI guardrails
tags: aws-sec.compute
> - **Amazon Bedrock Guardrails**: content filters (including **prompt attack** detection), denied topics, word filters, **sensitive information filters** (block or mask PII), contextual grounding checks and Automated Reasoning checks.
> - The **ApplyGuardrail** API checks text without calling a model, so it works with any model.
> - Map controls to the **OWASP Top 10 for LLM applications**: prompt injection, sensitive information disclosure, excessive agency and others.

Least-privilege roles for agents and tools limit damage if a prompt injection succeeds.

## Security groups, network ACLs and segmentation
tags: aws-sec.network
> - **Security groups**: instance level, **allow rules only**, **stateful**, all rules evaluated.
> - **Network ACLs**: subnet level, **allow and deny**, **stateless** (return traffic and ephemeral ports must be allowed), rules evaluated **in number order**.
> - Reference other security groups instead of IP ranges for tiers; put databases in **private or isolated subnets**.
> - Separate environments with separate VPCs and accounts; inspect **north-south** (internet) and **east-west** (VPC to VPC) traffic.

To block one malicious IP range quickly, use a network ACL deny (security groups cannot deny). Changing a security group does not drop tracked connections that are already open; a NACL change does.

## Network Firewall, DNS Firewall and Firewall Manager
tags: aws-sec.network, aws-sec.deploy
> - **AWS Network Firewall**: managed stateful firewall and IPS with **Suricata-compatible** rules, domain filtering and TLS inspection; endpoints live in dedicated **firewall subnets** and you route traffic through them.
> - **Route 53 Resolver DNS Firewall** blocks DNS lookups of bad or unapproved domains, a defence against **DNS exfiltration**.
> - **AWS Firewall Manager** applies WAF, Shield Advanced, security group, network ACL, Network Firewall and DNS Firewall policies **across an organisation**, including new accounts and resources.
> - Centralised inspection: a hub inspection VPC with Network Firewall behind a **transit gateway**.

Firewall Manager needs AWS Organizations, a Firewall Manager administrator account and AWS Config in the accounts it manages.

## Private connectivity and finding unintended access
tags: aws-sec.network, aws-sec.transit
> - **VPC endpoints** reach AWS services without internet: **gateway endpoints** for S3 and DynamoDB, **interface endpoints** (PrivateLink) for most others.
> - **Endpoint policies** limit what can be done through an endpoint; bucket policies can require **`aws:SourceVpce`** or **`aws:SourceVpc`**.
> - **AWS Verified Access** gives VPN-less, per-request access to internal applications based on user identity and device posture.
> - **Network Access Analyzer** finds network paths that break your rules (for example, any path from an internet gateway to a database subnet); **Inspector** reports network reachability.
> - Hybrid links: **Site-to-Site VPN** (IPsec), **Direct Connect** (add **MACsec** or a VPN over it for encryption), **Client VPN** for users.

An endpoint policy never grants access on its own; the IAM and resource policies must still allow the request.
