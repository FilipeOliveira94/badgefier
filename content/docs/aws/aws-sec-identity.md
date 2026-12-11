---
id: aws-sec-identity
title: Identity and access management for the Security Specialty
platform: aws
summary: Identity Center, federation, Cognito, temporary credentials, policy evaluation, permissions boundaries, session policies, ABAC, cross-account access, Verified Permissions and IAM Access Analyzer.
verified: 2026-12
---
Identity is the largest domain of SCS-C03. Expect to read policy JSON, predict whether a request is allowed, and choose the least-privilege way to grant access.

## Workforce and customer identities
tags: aws-sec.authn
> - **IAM Identity Center**: single sign-on to many accounts. Connect an external IdP (Okta, Entra ID) with **SAML 2.0** for sign-in and **SCIM** for automatic user and group provisioning.
> - **Permission sets** become IAM roles in each assigned account; session duration is 1 hour by default, up to 12 hours.
> - **Amazon Cognito user pools** sign in customers of your apps and issue JWTs; **identity pools** exchange tokens for temporary AWS credentials.
> - Require **MFA** for humans; prefer phishing-resistant methods (passkeys and security keys).

If users cannot be assigned to an account in Identity Center, check that they have been provisioned (SCIM or manual), because SAML alone does not create users. When a permission set changes, Identity Center updates the roles in every account it is assigned to. For needs beyond permission sets (custom trust policy, role path), assign existing IAM roles instead.

## Temporary credentials for workloads
tags: aws-sec.authn
> - **AWS STS** issues short-term credentials (`AssumeRole`, `AssumeRoleWithSAML`, `AssumeRoleWithWebIdentity`); they are generated on request and expire.
> - **IAM Roles Anywhere** gives servers **outside AWS** temporary credentials in exchange for an **X.509 certificate** from a **trust anchor** (AWS Private CA or your own CA).
> - **S3 presigned URLs** give time-limited access to one object using the creator's permissions: up to **7 days** with IAM user keys, never longer than the temporary credentials that signed them.
> - Third parties assuming your role should be required to pass an **external ID** (`sts:ExternalId`) to prevent the **confused deputy** problem.

For service principals in resource policies (for example CloudTrail writing to a bucket), add **`aws:SourceArn`** or **`aws:SourceAccount`** for the same reason. Revoking the credentials that signed a presigned URL makes the URL stop working.

## How a request is evaluated
tags: aws-sec.authz
> - Everything starts **implicitly denied**; an **explicit Deny** in any policy wins.
> - Inside one account, identity-based and resource-based policies are a **union**: either can allow.
> - **SCPs, RCPs, permissions boundaries and session policies** never grant; they set the **maximum**, so the action must be allowed by each that applies.
> - **Cross-account**: the caller's identity policy **and** the resource policy (or a role trust policy) must both allow.

| Policy type | Attached to | Grants? |
| --- | --- | --- |
| Identity-based | User, group, role | Yes |
| Resource-based | Bucket, key, queue, role trust policy | Yes |
| Permissions boundary | User or role | No, caps identity policies |
| Session policy | Passed when assuming a role or federating | No, caps the session |
| SCP | Organisation root, OU, account | No, caps principals in member accounts |
| RCP | Organisation root, OU, account | No, caps access to resources in member accounts |

**KMS keys are the exception to the union rule**: an IAM policy can only allow use of a key if the key policy lets the account use IAM policies.

A resource-based policy that names a **role session ARN** grants directly to that session and is not limited by the role's boundary or session policy; one that names the **role ARN** is limited by an implicit deny in a boundary or session policy.

## Permissions boundaries, session policies and delegation
tags: aws-sec.authz
> - A **permissions boundary** is a managed policy that caps a user's or role's identity permissions: effective = identity policy **∩** boundary.
> - Delegate role or user creation safely: allow `iam:CreateRole` only with condition **`iam:PermissionsBoundary`** equal to your boundary policy ARN, and deny changing or removing the boundary.
> - **Session policies** (inline or up to 10 managed ARNs) narrow one session: effective = identity ∩ session (∩ boundary).
> - **IAM paths** group roles and users (for example `/app/`) so policies can target them by ARN pattern.

## ABAC, RBAC and application authorisation
tags: aws-sec.authz
> - **RBAC**: one policy per job function; you must update policies when resources are added.
> - **ABAC**: one policy compares **principal tags** with **resource tags** (`aws:PrincipalTag`, `aws:ResourceTag`, `aws:RequestTag`); new resources are covered once tagged.
> - IdPs can pass **session tags** so directory attributes (department, project) drive access.
> - **Amazon Verified Permissions** handles fine-grained authorisation **inside your own applications** using **Cedar** policies in a policy store.

Protect ABAC by controlling who can set tags: deny `TagResource` or tag changes on the keys you use for access decisions.

## Analysing and fixing permissions
tags: aws-sec.authz
> - **IAM Access Analyzer** external access findings show resources shared outside your **zone of trust** (account or organisation).
> - **Unused access** findings list unused roles, keys, passwords and permissions; **internal access** findings show who inside can reach critical resources.
> - **Policy validation** and **custom policy checks** (no new access, specific actions not granted, no public access) can run in CI pipelines.
> - **Policy generation** builds a least-privilege policy from CloudTrail activity; the **IAM policy simulator** tests why a call is allowed or denied.

The access denied message often names the policy type that denied the call (for example "with an explicit deny in a service control policy"), which tells you where to look.
