---
id: aws-cp-billing
title: Billing, pricing and support for the AWS Cloud Practitioner
platform: aws
summary: EC2 purchasing options, storage and data transfer pricing, cost tools, Organizations billing, cost allocation tags, support plans and AWS resources.
verified: 2026-12
---
AWS charges for compute, storage and data transfer out. Questions pair a usage pattern with a purchasing option, or a cost question with the right tool.

## Compute purchasing options
tags: aws-cp.pricing
> - **On-Demand**: pay per second or hour, no commitment; short, spiky or unpredictable work.
> - **Savings Plans**: commit to a **dollar amount per hour** for 1 or 3 years; Compute Savings Plans apply across instance families, Regions, Fargate and Lambda.
> - **Reserved Instances**: commit to an instance configuration for 1 or 3 years; **Standard** gives the biggest discount, **Convertible** lets you change instance family. In AWS Organizations, RI and Savings Plans discounts are **shared across accounts** under consolidated billing.
> - **Spot Instances**: spare capacity at a large discount, can be **interrupted** with two minutes' notice; flexible, fault-tolerant jobs.

| Need | Option |
| --- | --- |
| Steady 24/7 workload, 3 years | Savings Plan or Reserved Instance |
| Batch job that can stop and restart | Spot |
| Unknown new workload, test for a week | On-Demand |
| Per-socket licenses or host-level compliance | Dedicated Host |
| Single-tenant hardware, no host visibility needed | Dedicated Instance |
| Guaranteed capacity in one AZ, no term | On-Demand Capacity Reservation |

## Storage and data transfer pricing
tags: aws-cp.pricing
> - S3 charges for **storage per GB-month**, **requests** and **retrieval** (IA and Glacier classes); colder classes cost less to store and more to read.
> - EBS charges for **provisioned** GB, not used GB (true of most volume types; the newer adaptive types, gp3a and io2a, charge for data stored).
> - **Data transfer into AWS from the internet is free**; data transfer **out to the internet** is charged; transfer **between Regions** is charged; traffic between AZs is usually charged, traffic within one AZ over private IPs is not.

## Cost management tools
tags: aws-cp.billing
> - **AWS Pricing Calculator**: estimate cost **before** you build.
> - **AWS Cost Explorer**: visualise and analyse **past** costs and usage, forecast, and get rightsizing and Savings Plans recommendations.
> - **AWS Budgets**: set cost, usage or reservation **thresholds** and get **alerts** (or actions) when actual or forecast spend crosses them.
> - **AWS Cost and Usage Report** (CUR 2.0 through **AWS Data Exports**): the most detailed line-item billing data, delivered to S3 for analysis.

**Cost allocation tags** (AWS-generated, such as `aws:createdBy`, and **user-defined**, such as `project`) must be **activated** in the Billing console before they appear in Cost Explorer and the Cost and Usage Report.

## AWS Organizations and consolidated billing
tags: aws-cp.billing
> - The **management account** pays one bill for all **member accounts**.
> - Usage is combined, so **volume pricing tiers** are reached sooner and **RI and Savings Plans discounts are shared**.
> - Separate accounts still keep their own resources and can be grouped into OUs for SCPs.
> - Cost allocation tags and Cost Explorer filters split the combined bill by team or project.

## AWS Support plans
tags: aws-cp.support
> - **Basic** (all customers, free): account and billing help, documentation, re:Post, **core Trusted Advisor checks**, AWS Health Dashboard.
> - **Business Support+** (from about $29 per month per account): 24/7 access to cloud support engineers by phone, web and chat, AI-assisted help, **full Trusted Advisor** checks, Support API; under 30 minutes for a business-critical system down, under 1 hour for production down.
> - **Enterprise Support**: adds a designated **Technical Account Manager (TAM)**, under 15 minutes for business-critical system down, AWS Security Incident Response included; minimum $5,000 per month.
> - **AWS Unified Operations**: adds designated domain specialist engineers, infrastructure event management and under 5 minutes for critical incidents.

Developer Support, Business Support and Enterprise On-Ramp are discontinued on **January 1, 2027** (Developer and Business move to Business Support+; Enterprise On-Ramp customers are upgraded to Enterprise Support). They remain in AWS GovCloud (US).

## AWS resources, partners and Marketplace
tags: aws-cp.support
> - **AWS re:Post**: community Q&A; **AWS Knowledge Center**: articles for common questions; **AWS Prescriptive Guidance**: tested strategies, guides and patterns; whitepapers and the **AWS Blogs** on aws.amazon.com.
> - **AWS Trust & Safety**: report **abuse** coming from AWS resources (spam, port scanning, DDoS, malware).
> - **AWS Partner Network (APN)**: **ISVs** sell software, **system integrators (SIs)** and consulting partners deliver projects; partners get training, certification, events and volume benefits.
> - **AWS Marketplace**: catalog of third-party software, data and services, billed on your AWS bill, with private offers and license (entitlement) management.

**AWS Professional Services** and **AWS Solutions Architects** help with larger engagements and designs. **AWS Health Dashboard** shows events that affect your resources; the **AWS Health API** (Business Support+ and above) lets you automate on them. **Trusted Advisor** checks cost optimization, performance, security, fault tolerance, service limits and operational excellence.
