---
id: aws-sec-logging
title: Security logging and monitoring on AWS
platform: aws
summary: CloudTrail organisation trails and integrity validation, CloudWatch Logs and data protection, VPC flow logs, DNS logs, Security Lake, Athena and troubleshooting missing logs.
verified: 2026-12
---
Logging questions ask which log answers a question (who called an API, which IP talked to which port, which domain was resolved), where to keep it safely for many accounts, and how to query or fix it.

## CloudTrail trails for an organisation
tags: aws-sec.logging
> - An **organisation trail** is created in the **management account or a CloudTrail delegated administrator** and logs every member account to one S3 bucket.
> - Member accounts can **see** the trail but **cannot stop, change or delete** it.
> - Console-created organisation trails are **multi-Region**. Management events are logged by default; **data events** (S3 object, Lambda invoke) must be added and cost extra.
> - Turn on **log file integrity validation** to get signed hourly **digest files** that prove whether a log file was changed or deleted.

Send the trail to a bucket in a dedicated **log archive account**, encrypt it with SSE-KMS, and protect the bucket with a restrictive bucket policy and S3 Object Lock if logs must be immutable. Optionally send the trail to CloudWatch Logs for metric filters and alarms (for example on root sign-in or `StopLogging`).

The S3 path for an organisation trail contains the organisation ID and then one folder per account ID. Integrity validation uses SHA-256 hashes and RSA signatures; enabling it only creates digests, you validate with the AWS CLI.

**CloudTrail Lake** is closed to new customers (since May 31, 2026). For SQL over CloudTrail logs in new designs, query the trail in S3 with **Amazon Athena** or collect it in **Amazon Security Lake**.

## CloudWatch Logs, agent and log data protection
tags: aws-sec.logging, aws-sec.keys
> - Applications and OS logs reach CloudWatch Logs through the **CloudWatch agent**, which needs an instance role with permission to write logs.
> - **Metric filters** turn log patterns into metrics; **alarms** notify through SNS; **Logs Insights** queries a log group interactively.
> - **Data protection policies** (account or log group level) find sensitive data with managed or custom identifiers and **mask it at ingestion**; only principals with **`logs:Unmask`** see it unmasked.
> - Send many accounts' logs to a central account with **subscription filters** or cross-account observability.

Masking applies to Logs Insights, metric filters and subscription filters; events ingested before the policy existed are not masked. The `LogEventsWithFindings` metric can drive an alarm when sensitive data appears. **Amazon SNS message data protection** is closed to new customers, so CloudWatch Logs data protection is the answer for masking log data in new builds.

## Network and DNS logs
tags: aws-sec.logging, aws-sec.network
> - **VPC flow logs** record IP traffic metadata (addresses, ports, protocol, ACCEPT or REJECT) for a VPC, subnet or network interface, delivered to **CloudWatch Logs, S3 or Data Firehose**. No packet payloads.
> - **Transit gateway flow logs** cover traffic through a transit gateway.
> - **Route 53 Resolver query logs** record DNS queries made from a VPC; **DNS Firewall** logs show blocked or alerted domains.
> - Load balancer, CloudFront, API Gateway and WAF logs give request-level detail at the edge.

Flow logs are collected outside the traffic path, so they add no latency. Choose the log by the question: "did traffic reach port 22" is a flow log; "which domain did the instance look up" is a Resolver query log; "which URL and header did the attacker send" is a WAF or load balancer access log.

## Amazon Security Lake
tags: aws-sec.logging
> - A managed **security data lake in your account**: data is normalised to **OCSF** and stored as **Parquet** in S3.
> - Native sources: **CloudTrail** management and data events, **VPC flow logs**, **Route 53 Resolver query logs**, **Security Hub CSPM findings**, **EKS audit logs** and **WAF logs**; plus custom and third-party sources.
> - **Rollup Regions** consolidate data from many Regions (useful for data residency).
> - **Subscribers** get either **data access** (notified of new objects) or **query access** (through Lake Formation tables, Athena or Redshift).

Use Security Lake when the requirement is "one normalised store of security logs for many accounts and Regions that third-party SIEM tools can read". You set retention and storage-class transitions per Region.

## Analysing and correlating logs
tags: aws-sec.logging, aws-sec.ir
> - **Athena** queries CloudTrail, flow logs and other logs where they sit in S3; use **partition projection** to keep scans small.
> - **CloudWatch Logs Insights** for quick interactive queries on log groups.
> - **OpenSearch Service** and **Managed Grafana** for dashboards and correlation; **Lambda** for parsing and enrichment.
> - Security Hub findings and Detective give an already-correlated view.

## Troubleshooting missing logs
tags: aws-sec.logging
> - **Agent logs missing**: check the instance role (CloudWatch agent permissions), the agent config file path and that the agent is running, and network access to the CloudWatch endpoint (VPC endpoint in private subnets).
> - **Trail logs missing in S3**: check the **bucket policy** allows `cloudtrail.amazonaws.com` (with `aws:SourceArn` or `aws:SourceAccount`), and the **KMS key policy** lets CloudTrail encrypt.
> - **Lambda logs missing**: the execution role needs `logs:CreateLogStream` and `logs:PutLogEvents`.
> - **API Gateway logs missing**: set the account-level CloudWatch role ARN and enable stage logging.

When a service writes to your bucket or key, both the resource policy (bucket or key) and the destination's encryption settings must allow it; most "logs stopped arriving" cases are a changed bucket policy or key policy.
