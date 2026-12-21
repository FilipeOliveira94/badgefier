# Question audit: SCS-C03 (scs-c03)

Scored against [the rubric](../question-rubric.md) by a lower-cost model, one pass over every question; the rubric was written by a top-tier model. Questions are judged only against public documentation and [the official outline](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03.html). Findings are leads to check, not verdicts: no question was changed by this audit.

Bank: 400 questions in 8 exams. Regenerate with `python3 tools/audit.py report scs-c03` after editing `scs-c03.scores.jsonl`.

## Difficulty mix per exam

| Exam | Questions | D1 recall | D2 apply | D3 analyse | D4 evaluate | Mean difficulty | Mean context | Low-context | Flagged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50 | 4 | 38 | 8 | 0 | 2.08 | 2.38 | 1 | 3 |
| 2 | 50 | 5 | 39 | 6 | 0 | 2.02 | 2.16 | 2 | 4 |
| 3 | 50 | 10 | 34 | 6 | 0 | 1.92 | 2.04 | 5 | 13 |
| 4 | 50 | 17 | 30 | 3 | 0 | 1.72 | 1.98 | 5 | 10 |
| 5 | 50 | 23 | 24 | 3 | 0 | 1.60 | 1.92 | 9 | 18 |
| 6 | 50 | 33 | 16 | 1 | 0 | 1.36 | 1.78 | 12 | 22 |
| 7 | 50 | 35 | 15 | 0 | 0 | 1.30 | 1.64 | 19 | 31 |
| 8 | 50 | 33 | 16 | 1 | 0 | 1.36 | 1.68 | 17 | 32 |
| All | 400 | 160 | 212 | 28 | 0 | 1.67 | 1.95 | 70 | 133 |

## Difficulty by domain

| Domain | Questions | Mean difficulty | Mean significance | D3+D4 share |
| --- | --- | --- | --- | --- |
| 1 Detection | 64 | 1.69 | 1.69 | 5% |
| 2 Incident Response | 56 | 1.52 | 1.61 | 5% |
| 3 Infrastructure Security | 72 | 1.75 | 1.94 | 12% |
| 4 Identity and Access Management | 80 | 1.77 | 2.27 | 9% |
| 5 Data Protection | 72 | 1.71 | 1.90 | 6% |
| 6 Security Foundations and Governance | 56 | 1.50 | 1.64 | 4% |

## Suspected wrong answers (0)

Check each against its source before anything else.


## Ambiguous questions (0)

More than one option is defensible, or the stem leaves out a deciding fact.


## Duplicates (58)

Repeats within or across exams (agent judgement, including paraphrases).

| Question | Stem | Note |
| --- | --- | --- |
| E1 #14 (e1q34) | Complete the role trust policy so that only the vendor account can assume the role, and on | Same decision as E1 #9 (e1q28): require an external ID in the trust policy against the confused deputy; here asked as the condition key. |
| E3 #6 (e3q47) | A company wants every VPC in every account to use the same Route 53 Resolver DNS Firewall  | Same decision as E2 #13 (e2q47): use Firewall Manager to apply one central policy to all current and future resources, here for DNS Firewall rule groups. |
| E3 #18 (e3q2) | A company wants Amazon Inspector to cover every current member account and accounts that j | Same decision as E2 #38 (e2q45): register a delegated administrator to enable a security service across the organisation and new accounts. |
| E3 #25 (e3q8) | An administrator in a member account tries to stop the organisation trail to reduce costs  | Same fact as E1 #24 (e1q4): only the management account or a delegated administrator manages the organisation trail; members cannot. |
| E3 #29 (e3q43) | Which two statements about AWS CloudHSM are true? Each correct answer is a complete soluti | No scenario: statements about CloudHSM. Statement E (single-tenant HSMs) repeats E2 #5 (e2q42), which keys on dedicated HSMs you control. |
| E3 #31 (e3q25) | Users stay signed in to the AWS access portal for days but must re-authenticate to the IdP | Same decision as E2 #19 (e2q25): permission set session duration against the access portal session duration in Identity Center. |
| E3 #37 (e3q15) | An EC2 instance is under investigation. For each statement, select Yes if it is true. | Statement set repeats the tracked-connection and stateless NACL facts of E1 #35 (e1q12). No scenario beyond an instance under investigation. |
| E3 #39 (e3q34) | Complete the KMS key policy statement so that IAM policies in account 111122223333 can gra | Same fact as E1 #2 (e1q40): the key policy must allow the account root principal for IAM policies to grant key access. |
| E3 #44 (e3q27) | A reporting tool needs an S3 download link that stays valid for five days. Which signing c | Same fact as E2 #40 (e2q27): a presigned URL cannot outlive the credentials that signed it, so long validity needs IAM user keys. |
| E4 #4 (e4q10) | The company wants AWS responders in Security Incident Response to contain a compromised S3 | Same decision as E1 #33 (e1q10): Security Incident Response containment needs pre-authorisation. |
| E4 #10 (e4q47) | A company wants Shield Advanced protection applied automatically to accounts that join the | Same decision as E2 #13 (e2q47): Firewall Manager policy applies a protection to new accounts and resources automatically; here with Shield Advanced. |
| E4 #13 (e4q30) | A company keeps adding S3 buckets for new teams. With role-based policies, someone edits I | Same fact as E1 #48 (e1q32): ABAC with tags lets one policy cover new resources without edits. |
| E4 #15 (e4q3) | Every account must be evaluated weekly against a fixed set of AWS Config rules, with remed | Same decision as E2 #50 (e2q49): a conformance pack deploys Config rules with remediation as one unit. |
| E4 #33 (e4q8) | Analysts query a log group with CloudWatch Logs Insights and see masked values even though | Same fact as E1 #1 (e1q43): only principals with logs:Unmask see unmasked data under a CloudWatch Logs data protection policy. |
| E4 #49 (e4q24) | For each statement about security groups, select Yes if it is true. | No scenario: security group statements. Repeats E1 #13 (e1q24): no deny rules and stateful return traffic, contrasted with network ACLs. |
| E5 #13 (e5q10) | Forensic copies and analysis results from incidents must be kept so that nobody, including | Same decision as E1 #17 (e1q37): S3 Object Lock in compliance mode for records that nobody, including administrators, may alter. |
| E5 #17 (e5q23) | A VPC interface endpoint is created for a service that does not support endpoint policies. | Same fact as E3 #1 (e3q24), statements C and D: a service without endpoint policy support allows full access through the endpoint. |
| E5 #30 (e5q29) | A bucket policy in account A allows a user in account A to read objects. The user has no i | Same fact as E1 #16 (e1q29): within one account an allow in either the identity policy or the resource policy is enough. |
| E5 #38 (e5q27) | An IAM user created presigned URLs valid for 6 days, and the user's access key was then de | Same principle as E2 #40 (e2q27): a presigned URL lasts only as long as the credential that signed it. |
| E5 #39 (e5q48) | A new account joins an OU targeted by a service-managed StackSet with automatic deployment | Same fact as E1 #12 (e1q47): a service-managed StackSet with automatic deployment reaches accounts that join the OU. |
| E5 #40 (e5q34) | Complete the statement that lets a team lead create IAM users only when they carry the com | Same decision as E1 #40 (e1q31): condition role or user creation on the iam:PermissionsBoundary key. |
| E5 #43 (e5q31) | A role session was created with a session policy that allows only s3:GetObject. A same-acc | Same fact as E3 #7 (e3q29): a resource policy grant to a role session ARN is not limited by the role's boundary (here the session policy). |
| E5 #45 (e5q43) | For each statement about AWS Certificate Manager, select Yes if it is true. | Statements 2 and 3 repeat E1 #45 (e1q36): ACM certificates are Regional and CloudFront needs us-east-1. |
| E6 #3 (e6q47) | Which kinds of input can CloudFormation Guard validate? | No scenario: asks what CloudFormation Guard can validate. Same fact as E2 #20 (e2q48) statement 1: Guard validates Terraform JSON and other structured files. |
| E6 #5 (e6q34) | For each statement about IAM Access Analyzer, select Yes if it is true. | No scenario: Access Analyzer statements. Statements 1 and 3 repeat E1 #25 (e1q33) (unused access) and E2 #11 (e2q34) (policy generation from CloudTrail); statement 2 repeats E2 #12 (e2q33). |
| E6 #14 (e6q32) | Under ABAC, a new project called Lightning starts. Engineers and instances will be tagged  | Same fact as E4 #13 (e4q30): under ABAC, new resources and projects that carry matching tags need no policy edits. |
| E6 #19 (e6q50) | Config detects S3 buckets without default encryption. How does Config fix them? | Same decision as E1 #20 (e1q49): Config remediation runs Systems Manager Automation documents on noncompliant resources. |
| E6 #21 (e6q35) | An ALB uses a PQ security policy that also allows TLS 1.2. A legacy TLS 1.2 client connect | Same fact as E3 #36 (e3q35): hybrid post-quantum key exchange applies to TLS 1.3 only and TLS 1.2 clients stay classical. |
| E6 #26 (e6q9) | A GuardDuty finding type for an exposed access key should trigger a documented fix that ru | Same decision as E1 #26 (e1q9): an EventBridge rule triggers automated response. Options B, C and D (reports, dashboard, wrong service) fall without product knowledge. |
| E6 #31 (e6q42) | Which use case fits multi-Region KMS keys best? | No scenario: asks the best use case for multi-Region keys. Same decision as E2 #14 (e2q41): decrypt in another Region during disaster recovery. |
| E6 #32 (e6q10) | Where should incident response tooling and collected evidence live to keep them out of rea | Same decision as E1 #30 (e1q11): keep forensic tooling and evidence in a separate security account away from the workload. |
| E6 #42 (e6q8) | Session Manager logs shell sessions to CloudWatch Logs, but users who connect with SSH thr | Same fact as E2 #21 (e2q8): Session Manager does not log sessions that use SSH or port forwarding. |
| E6 #47 (e6q48) | A Firewall Manager security group policy is in place. A new account joins the organisation | Same decision as E2 #13 (e2q47): a Firewall Manager policy applies automatically to accounts that join the organisation. |
| E6 #48 (e6q43) | Which two statements about rotation in Secrets Manager are true? Each correct answer is a  | No scenario: Secrets Manager rotation statements. Statements C and D repeat E2 #24 (e2q43): managed rotation needs no Lambda function. |
| E7 #7 (e7q29) | A user's identity policy explicitly denies s3:DeleteObject. The bucket policy allows the u | Same rule as E2 #7 (e2q29): an explicit deny overrides any allow. The stem also names the explicit deny. |
| E7 #11 (e7q50) | A company new to AWS in 2026 is told to use AWS Audit Manager for evidence collection. Wha | Same fact as E2 #49 (e2q50): AWS Audit Manager is closed to new customers. |
| E7 #14 (e7q48) | A StackSet must target accounts that join an OU in the future without manual steps. Which  | Same decision as E1 #12 (e1q47): a service-managed StackSet with automatic deployment reaches accounts that join the OU later. |
| E7 #17 (e7q13) | An attacker has an active reverse shell from an EC2 instance. Which control should the eng | Same decision as E1 #35 (e1q12): a network ACL change stops an existing connection that security group changes do not. |
| E7 #20 (e7q23) | Why does AWS Verified Access make lateral movement harder than a network-level VPN? | No scenario: why Verified Access helps against lateral movement. Same fact as E2 #31 (e2q24): per-request evaluation instead of network-level access. |
| E7 #26 (e7q47) | Every Application Load Balancer tagged env=prod in the organisation must have a specific W | Same fact as E4 #25 (e4q48): Firewall Manager policies can be scoped by resource type and tags. |
| E7 #35 (e7q44) | An OU's SCP denies ec2:* but a child OU's SCP allows ec2:*. Can accounts in the child OU u | Same rule as E3 #27 (e3q30): an account gets only what every SCP from the root down allows, so a deny above blocks the action. |
| E7 #36 (e7q32) | Developers can read one shared account's S3 bucket only from their own account. Both the b | Same decision as E2 #42 (e2q30): a cross-account request needs an allow on both the caller side and the resource side. |
| E7 #40 (e7q34) | For each statement about SCPs and RCPs, select Yes if it is true. | No scenario: SCP and RCP statements. They repeat E1 #4 (e1q45) and E3 #14 (e3q44): both policies cap and never grant, and the management account is exempt. |
| E7 #46 (e7q33) | Which of these is a benefit of ABAC listed by AWS? | No scenario. Same insight as E4 #13 (e4q30) and E1 #48 (e1q32): ABAC needs fewer policies. Options A, C and D contradict what ABAC is, so they fall without product knowledge. |
| E7 #48 (e7q41) | A new KMS key has a key policy that names only a single admin role. Can the account root u | Same fact as E1 #2 (e1q40): a key policy must itself allow access (the account root principal enables IAM policies), or nobody has access. |
| E8 #4 (e8q36) | A company runs ALBs in five Regions with the same domain name. How many ACM certificates d | Same fact as E3 #5 (e3q36): ACM certificates are Regional, so each Region needs its own. |
| E8 #13 (e8q7) | Member account administrators ask why they cannot read their own folders in the organisati | Same fact as E7 #29 (e7q4): by default only the management account can access the organisation trail bucket. |
| E8 #17 (e8q46) | A company wants Security Hub CSPM managed for all accounts from a security account. What m | Same decision as E2 #38 (e2q45): designate a delegated administrator to manage a security service across the organisation. |
| E8 #18 (e8q33) | Which statement about a permissions boundary is true? | No scenario: a permissions boundary statement. Same fact as E1 #27 (e1q30): a boundary caps and never grants. |
| E8 #21 (e8q12) | What do Detective finding groups mainly help analysts do with high-severity GuardDuty find | No scenario: asks what Detective finding groups help with. Same feature as E2 #29 (e2q14). |
| E8 #24 (e8q5) | Raw logs from CloudTrail, flow logs and DNS each have different formats. What does Securit | Same fact as E1 #21 (e1q6): Security Lake normalises sources to OCSF and stores Parquet. |
| E8 #27 (e8q38) | A backup vault lock sets a minimum retention of 7 days. A backup plan with 3-day retention | Same fact as E4 #31 (e4q39): a backup job whose retention falls outside the locked vault's bounds fails. |
| E8 #32 (e8q34) | For each statement about policy evaluation in one account, select Yes if it is true. | No scenario: policy evaluation statements. They repeat E1 #16 (e1q29), E1 #27 (e1q30) and E2 #7 (e2q29): same-account union, boundaries never grant, explicit deny wins. |
| E8 #33 (e8q27) | A Roles Anywhere profile allows a role with broad S3 access. How can the profile limit wha | Same fact as E4 #44 (e4q27): a Roles Anywhere profile limits sessions with one session policy. |
| E8 #36 (e8q26) | Which statement about IAM Identity Center and external IdPs is true? | No scenario: Identity Center and external IdPs. Same fact as E2 #2 (e2q26): SAML cannot look up users and groups, so provisioning such as SCIM is needed. |
| E8 #38 (e8q21) | A contractor needs shell access to two instances for one week only. How does Session Manag | Same decision as E1 #36 (e1q19): Session Manager with IAM access instead of SSH keys, open ports or a bastion. |
| E8 #41 (e8q25) | An app on EC2 creates presigned URLs with its instance role credentials. About how long ca | Same principle as E2 #40 (e2q27): a presigned URL cannot outlive the temporary credentials that signed it. |
| E8 #42 (e8q28) | What does an Amazon Cognito identity pool need from a user before it issues AWS credential | No scenario: what a Cognito identity pool needs before issuing credentials. Same fact as E1 #6 (e1q27): identity pools exchange trusted tokens for temporary credentials. |

## Off-outline questions (0)

Not tied to a skill in the official outline.


## Trivial questions (28)

Pure recall of a name, default or limit with no decision to make.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #30 (e1q11) | Before an incident, the security team wants responders to be able to reach any account qui | Options C and D (shared long-term credentials, AdministratorAccess for all developers) and A (one VPC) fall without product knowledge; the key repeats the stem's responders and forensic copies. Common sense answers it. |
| E2 #4 (e2q20) | An application on EC2 reads from DynamoDB using access keys stored in a configuration file | Foundational fact (an EC2 instance uses an instance profile role instead of stored keys); the other options all keep keys on the host. |
| E3 #24 (e3q6) | An engineer needs the HTTP request body sent by an attacker to an EC2 web server. Will VPC | Foundational fact that flow logs hold metadata, not payloads; option B is plainly false and a candidate one level below would answer it. |
| E3 #30 (e3q9) | Which practice most reduces the blast radius of a compromised workload before any incident | No scenario. B (disable CloudTrail) and C (long-lived admins) fall without product knowledge, and common sense picks separate accounts. |
| E4 #38 (e4q43) | When creating a multi-Region key, which Regions receive replicas? | No scenario: asks which Regions receive multi-Region key replicas; the answer (you choose) drives no decision and the other options fall by common sense. |
| E4 #44 (e4q27) | A Roles Anywhere profile lists three roles. How many session policies can the profile appl | No scenario: asks how many session policies a Roles Anywhere profile applies; a limit that drives no decision. |
| E5 #6 (e5q33) | Which language does Amazon Verified Permissions use to write authorisation policies? | No scenario: asks the language of Verified Permissions (Cedar); a name that drives no decision. |
| E5 #18 (e5q14) | Who can close a case in AWS Security Incident Response? | No scenario: asks who can close a Security Incident Response case; a console workflow detail that drives no decision. |
| E5 #23 (e5q9) | During an active incident the company opens an AWS-supported reactive case in Security Inc | No scenario: asks the initial response objective (15 minutes) for reactive cases; a number that drives no decision. |
| E5 #44 (e5q28) | Why are temporary security credentials from AWS STS safer than long-term keys stored with  | No scenario. Foundational fact that temporary credentials expire; A, B and D fall by common sense and C restates the stem's contrast. |
| E6 #25 (e6q13) | An engineer replaced a compromised instance's security group. An idle TCP connection on a  | A timeout value (432000 seconds) that drives no decision; the tracked-connection behaviour itself is tested in E1 #35 (e1q12). |
| E6 #46 (e6q33) | How many managed session policies can be passed when assuming a role? | No scenario: asks how many managed session policies can be passed (10); a limit that drives no decision. |
| E6 #49 (e6q17) | WAF logs show the label awswaf:clientip:geo:country:XX on some requests. What does XX mean | A label detail (XX means unknown country) that drives no decision. |
| E7 #3 (e7q42) | How is AWS Private CA priced? | No scenario: asks how AWS Private CA is priced; a billing fact that drives no decision. |
| E7 #9 (e7q16) | A rate-based rule with two custom aggregation keys and no scope-down statement is added to | A WCU count (2 plus 30 per custom key) that drives no decision. |
| E7 #12 (e7q17) | Which managed rule group does a Shield Advanced subscription include at no extra cost for  | No scenario: asks which managed rule group Shield Advanced includes at no cost; a billing detail that drives no decision. |
| E7 #22 (e7q31) | What lookback does Security Hub use to flag IAM roles, users and access keys as unused? | No scenario: asks the Security Hub unused access lookback (90 days); a number that drives no decision. |
| E7 #25 (e7q9) | Which incident handling framework does AWS Security Incident Response align its process wi | No scenario: asks which framework Security Incident Response aligns with (NIST SP 800-61); a name that drives no decision. |
| E7 #32 (e7q18) | How many WCUs does a geo match statement use? | No scenario: asks the WCU cost of a geo match statement; a number that drives no decision. |
| E7 #39 (e7q36) | Which ALB FIPS policies does AWS describe as for legacy compatibility only? | No scenario: asks which ALB FIPS policies are legacy only; a policy name detail that drives no decision. |
| E8 #8 (e8q35) | Which ALB security policy does AWS recommend for new HTTPS listeners that need TLS 1.3, TL | A policy name that drives no decision; the PQ and TLS 1.2 behaviour is tested in E3 #36 (e3q35). |
| E8 #9 (e8q49) | What is the difference between AWS managed and custom conformance packs? | No scenario: asks the difference between AWS managed and custom conformance packs; the answer follows from the names. |
| E8 #16 (e8q44) | An SCP is close to the size limit. What does AWS suggest to save space? | A size-saving tip (remove whitespace) that drives no decision. |
| E8 #20 (e8q45) | In AWS Control Tower documentation, what is another name for a control? | No scenario: asks another name for a Control Tower control (guardrail); a naming fact. |
| E8 #28 (e8q50) | How much does it cost to download AWS compliance reports from AWS Artifact? | No scenario: asks the cost of downloading Artifact reports; a fact that drives no decision. |
| E8 #35 (e8q3) | Which finding format does Security Hub CSPM use so that findings from many products share  | No scenario: asks the finding format of Security Hub CSPM (ASFF); a name that drives no decision. |
| E8 #47 (e8q23) | Which element must every VPC endpoint policy include? | No scenario: asks which element every endpoint policy must include; a syntax detail that drives no decision. |
| E8 #48 (e8q42) | How many custom key stores can one account have per Region? | No scenario: asks the custom key store quota per Region; a limit that drives no decision. |

## Low-context stems (70)

No scenario or constraint; answerable from a glossary.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #13 (e1q24) | For each statement about network ACLs and security groups, select Yes if it is true. | No scenario: three statements about NACL and security group behaviour; acceptable recall because these properties drive design decisions. |
| E2 #20 (e2q48) | For each statement about CloudFormation Guard, select Yes if it is true. | No scenario: statements about what CloudFormation Guard validates; side detail of policy-as-code tooling. |
| E2 #45 (e2q18) | A company subscribes to Shield Advanced and protects its ALBs. How are the standard AWS WA | No scenario: asks how standard WAF charges are handled under a Shield Advanced subscription; a billing detail that drives no design decision. |
| E3 #1 (e3q24) | Which two statements about VPC endpoint policies are true? Each correct answer is a comple | No scenario: statements about VPC endpoint policies (default policy, no extra grants); acceptable recall because these properties drive endpoint design. |
| E3 #4 (e3q37) | A team sets up AWS Backup Vault Lock in compliance mode. What is the shortest grace time i | No scenario: asks for the minimum compliance-mode grace time of AWS Backup Vault Lock; a limit that drives little design. |
| E3 #29 (e3q43) | Which two statements about AWS CloudHSM are true? Each correct answer is a complete soluti | No scenario: statements about CloudHSM. Statement E (single-tenant HSMs) repeats E2 #5 (e2q42), which keys on dedicated HSMs you control. |
| E3 #30 (e3q9) | Which practice most reduces the blast radius of a compromised workload before any incident | No scenario. B (disable CloudTrail) and C (long-lived admins) fall without product knowledge, and common sense picks separate accounts. |
| E3 #37 (e3q15) | An EC2 instance is under investigation. For each statement, select Yes if it is true. | Statement set repeats the tracked-connection and stateless NACL facts of E1 #35 (e1q12). No scenario beyond an instance under investigation. |
| E4 #5 (e4q4) | Where does an organisation trail put the log files of member account 444455556666 inside t | No scenario: asks for the folder layout of an organisation trail's log files; a side detail. |
| E4 #38 (e4q43) | When creating a multi-Region key, which Regions receive replicas? | No scenario: asks which Regions receive multi-Region key replicas; the answer (you choose) drives no decision and the other options fall by common sense. |
| E4 #44 (e4q27) | A Roles Anywhere profile lists three roles. How many session policies can the profile appl | No scenario: asks how many session policies a Roles Anywhere profile applies; a limit that drives no decision. |
| E4 #45 (e4q25) | A web app uses a Cognito user pool. After sign-in, what does the user pool give the app to | No scenario: asks what a Cognito user pool returns after sign-in (JWTs). |
| E4 #49 (e4q24) | For each statement about security groups, select Yes if it is true. | No scenario: security group statements. Repeats E1 #13 (e1q24): no deny rules and stateful return traffic, contrasted with network ACLs. |
| E5 #2 (e5q37) | A new bucket is created with no encryption settings. How are uploaded objects encrypted? | No scenario: asks the default encryption of a new bucket; acceptable recall because it drives how encryption requirements are designed. |
| E5 #6 (e5q33) | Which language does Amazon Verified Permissions use to write authorisation policies? | No scenario: asks the language of Verified Permissions (Cedar); a name that drives no decision. |
| E5 #7 (e5q11) | In the documented forensic automation, which action by a responder starts the collection f | No scenario: asks what starts the documented forensic automation; a detail of one prescriptive pattern. |
| E5 #18 (e5q14) | Who can close a case in AWS Security Incident Response? | No scenario: asks who can close a Security Incident Response case; a console workflow detail that drives no decision. |
| E5 #23 (e5q9) | During an active incident the company opens an AWS-supported reactive case in Security Inc | No scenario: asks the initial response objective (15 minutes) for reactive cases; a number that drives no decision. |
| E5 #25 (e5q49) | In the Security Hub CSPM console, what does the recommended configuration policy do? | No scenario: asks what the console's recommended Security Hub CSPM configuration policy does. rationale: E3 #9 (e3q49) calls central configuration policies legacy, so the two questions disagree about which approach is current; recheck against the Security Hub CSPM documentation. |
| E5 #42 (e5q46) | What can a delegated administrator for GuardDuty do in AWS Organizations beyond managing G | No scenario: asks what a GuardDuty delegated administrator can do in Organizations; a side detail. |
| E5 #44 (e5q28) | Why are temporary security credentials from AWS STS safer than long-term keys stored with  | No scenario. Foundational fact that temporary credentials expire; A, B and D fall by common sense and C restates the stem's contrast. |
| E5 #45 (e5q43) | For each statement about AWS Certificate Manager, select Yes if it is true. | Statements 2 and 3 repeat E1 #45 (e1q36): ACM certificates are Regional and CloudFront needs us-east-1. |
| E6 #3 (e6q47) | Which kinds of input can CloudFormation Guard validate? | No scenario: asks what CloudFormation Guard can validate. Same fact as E2 #20 (e2q48) statement 1: Guard validates Terraform JSON and other structured files. |
| E6 #5 (e6q34) | For each statement about IAM Access Analyzer, select Yes if it is true. | No scenario: Access Analyzer statements. Statements 1 and 3 repeat E1 #25 (e1q33) (unused access) and E2 #11 (e2q34) (policy generation from CloudTrail); statement 2 repeats E2 #12 (e2q33). |
| E6 #15 (e6q11) | With the right setting enabled, what can AWS Security Incident Response engineers collect  | No scenario: asks what Security Incident Response engineers can collect from EC2 instances; a detail of one service. |
| E6 #31 (e6q42) | Which use case fits multi-Region KMS keys best? | No scenario: asks the best use case for multi-Region keys. Same decision as E2 #14 (e2q41): decrypt in another Region during disaster recovery. |
| E6 #35 (e6q24) | Which two requirements can Network Access Analyzer verify? Each correct answer is a comple | No scenario: asks which requirements Network Access Analyzer can verify; acceptable recall because it defines what the tool is for. |
| E6 #36 (e6q18) | Which origin type cannot be used with CloudFront origin access control? | No scenario: asks which origin type OAC cannot be used with; acceptable recall as a limit that decides the design. |
| E6 #37 (e6q3) | Where does Amazon Macie publish its findings so that other tools can react to them? | No scenario: asks where Macie publishes findings; acceptable recall because it drives integration design. |
| E6 #40 (e6q44) | How does AWS recommend introducing a new SCP into a large organisation? | No scenario: asks how to introduce a new SCP; acceptable recall as a documented best practice. |
| E6 #41 (e6q45) | An RCP restricts KMS access to principals inside the organisation. Which keys does it not  | No scenario: asks which KMS keys an RCP does not cover; a side detail of one policy type. |
| E6 #44 (e6q36) | Systems Manager Session Manager traffic between the client and the managed node is protect | No scenario: asks the default protection of Session Manager traffic (TLS 1.2). |
| E6 #46 (e6q33) | How many managed session policies can be passed when assuming a role? | No scenario: asks how many managed session policies can be passed (10); a limit that drives no decision. |
| E6 #48 (e6q43) | Which two statements about rotation in Secrets Manager are true? Each correct answer is a  | No scenario: Secrets Manager rotation statements. Statements C and D repeat E2 #24 (e2q43): managed rotation needs no Lambda function. |
| E7 #3 (e7q42) | How is AWS Private CA priced? | No scenario: asks how AWS Private CA is priced; a billing fact that drives no decision. |
| E7 #8 (e7q11) | A team plans how AWS Security Incident Response suppression rules are used. What does the  | No scenario: asks whether Security Incident Response prefers triage or suppression; a detail of one service. |
| E7 #12 (e7q17) | Which managed rule group does a Shield Advanced subscription include at no extra cost for  | No scenario: asks which managed rule group Shield Advanced includes at no cost; a billing detail that drives no decision. |
| E7 #13 (e7q49) | A Control Tower detective control on an OU checks S3 buckets. What does it tell the team? | No scenario: asks what a Control Tower detective control on S3 reports; acceptable recall because it defines what detective controls do. |
| E7 #15 (e7q10) | In the forensic automation pattern, what happens when collection finishes or fails? | No scenario: asks what the documented forensic pattern does when collection ends; a detail of one prescriptive pattern. |
| E7 #16 (e7q12) | Which resources can AWS Security Incident Response responders contain with pre-authorised  | No scenario: asks which resources Security Incident Response can contain; a detail of one service. |
| E7 #20 (e7q23) | Why does AWS Verified Access make lateral movement harder than a network-level VPN? | No scenario: why Verified Access helps against lateral movement. Same fact as E2 #31 (e2q24): per-request evaluation instead of network-level access. |
| E7 #22 (e7q31) | What lookback does Security Hub use to flag IAM roles, users and access keys as unused? | No scenario: asks the Security Hub unused access lookback (90 days); a number that drives no decision. |
| E7 #25 (e7q9) | Which incident handling framework does AWS Security Incident Response align its process wi | No scenario: asks which framework Security Incident Response aligns with (NIST SP 800-61); a name that drives no decision. |
| E7 #27 (e7q38) | What does the RestrictPublicBuckets setting of S3 Block Public Access do for a bucket with | No scenario: asks what RestrictPublicBuckets does; acceptable recall because the four settings are a core S3 data protection control. |
| E7 #29 (e7q4) | Who can read the S3 bucket of a new organisation trail by default? | No scenario: asks who can read an organisation trail's bucket by default; a default that drives little design. |
| E7 #32 (e7q18) | How many WCUs does a geo match statement use? | No scenario: asks the WCU cost of a geo match statement; a number that drives no decision. |
| E7 #39 (e7q36) | Which ALB FIPS policies does AWS describe as for legacy compatibility only? | No scenario: asks which ALB FIPS policies are legacy only; a policy name detail that drives no decision. |
| E7 #40 (e7q34) | For each statement about SCPs and RCPs, select Yes if it is true. | No scenario: SCP and RCP statements. They repeat E1 #4 (e1q45) and E3 #14 (e3q44): both policies cap and never grant, and the management account is exempt. |
| E7 #41 (e7q46) | Besides the management account, which account can perform privileged root tasks on member  | No scenario: asks which account can run privileged root tasks besides the management account. |
| E7 #44 (e7q30) | Which resource types does IAM Access Analyzer internal access analysis cover? | No scenario: asks which resource types internal access analysis covers; a coverage list. |
| E7 #46 (e7q33) | Which of these is a benefit of ABAC listed by AWS? | No scenario. Same insight as E4 #13 (e4q30) and E1 #48 (e1q32): ABAC needs fewer policies. Options A, C and D contradict what ABAC is, so they fall without product knowledge. |
| E7 #47 (e7q22) | DNS Firewall and Network Firewall are both deployed. What extra protection do they give to | No scenario: asks what DNS Firewall and Network Firewall add together; a side detail. |
| E7 #49 (e7q39) | A vault uses Backup Vault Lock in governance mode. Who can remove the lock? | No scenario: asks who can remove a governance-mode Backup Vault Lock; acceptable recall because the mode decides immutability. |
| E8 #9 (e8q49) | What is the difference between AWS managed and custom conformance packs? | No scenario: asks the difference between AWS managed and custom conformance packs; the answer follows from the names. |
| E8 #11 (e8q11) | In the forensic automation pattern, how does the team learn that an analysis has started? | No scenario: asks how the team is told that a forensic analysis started in the documented pattern. |
| E8 #12 (e8q17) | Which statement about AWS WAF rate-based rules is true? | No scenario: asks a statement about rate-based rules (not nestable); a side detail. |
| E8 #18 (e8q33) | Which statement about a permissions boundary is true? | No scenario: a permissions boundary statement. Same fact as E1 #27 (e1q30): a boundary caps and never grants. |
| E8 #19 (e8q40) | A customer managed KMS key is scheduled for deletion. What waiting period can be chosen? | No scenario: asks the KMS key deletion waiting period; acceptable recall because it limits how fast a key can be removed. The cited source page is about imported key material, not key deletion. |
| E8 #20 (e8q45) | In AWS Control Tower documentation, what is another name for a control? | No scenario: asks another name for a Control Tower control (guardrail); a naming fact. |
| E8 #21 (e8q12) | What do Detective finding groups mainly help analysts do with high-severity GuardDuty find | No scenario: asks what Detective finding groups help with. Same feature as E2 #29 (e2q14). |
| E8 #28 (e8q50) | How much does it cost to download AWS compliance reports from AWS Artifact? | No scenario: asks the cost of downloading Artifact reports; a fact that drives no decision. |
| E8 #32 (e8q34) | For each statement about policy evaluation in one account, select Yes if it is true. | No scenario: policy evaluation statements. They repeat E1 #16 (e1q29), E1 #27 (e1q30) and E2 #7 (e2q29): same-account union, boundaries never grant, explicit deny wins. |
| E8 #35 (e8q3) | Which finding format does Security Hub CSPM use so that findings from many products share  | No scenario: asks the finding format of Security Hub CSPM (ASFF); a name that drives no decision. |
| E8 #36 (e8q26) | Which statement about IAM Identity Center and external IdPs is true? | No scenario: Identity Center and external IdPs. Same fact as E2 #2 (e2q26): SAML cannot look up users and groups, so provisioning such as SCIM is needed. |
| E8 #39 (e8q43) | Which two statements about imported KMS key material are true? Each correct answer is a co | No scenario: statements about imported KMS key material; a side detail of key import. |
| E8 #42 (e8q28) | What does an Amazon Cognito identity pool need from a user before it issues AWS credential | No scenario: what a Cognito identity pool needs before issuing credentials. Same fact as E1 #6 (e1q27): identity pools exchange trusted tokens for temporary credentials. |
| E8 #46 (e8q19) | Which compute resources does Amazon Inspector scan? | No scenario: asks which resources Inspector scans; acceptable recall because it defines the service's scope. |
| E8 #47 (e8q23) | Which element must every VPC endpoint policy include? | No scenario: asks which element every endpoint policy must include; a syntax detail that drives no decision. |
| E8 #48 (e8q42) | How many custom key stores can one account have per Region? | No scenario: asks the custom key store quota per Region; a limit that drives no decision. |
| E8 #49 (e8q48) | Which policy types can AWS Firewall Manager manage? | No scenario: asks which policy types Firewall Manager can manage; a coverage list. |

## Possibly stale facts (0)

Product names, defaults or limits that may have changed; recheck the source.


## Giveaways (18)

The wording or the options give the answer away.

| Question | Stem | Note |
| --- | --- | --- |
| E1 #30 (e1q11) | Before an incident, the security team wants responders to be able to reach any account qui | Options C and D (shared long-term credentials, AdministratorAccess for all developers) and A (one VPC) fall without product knowledge; the key repeats the stem's responders and forensic copies. Common sense answers it. |
| E2 #6 (e2q11) | A team writes runbooks for common incidents and wants each step to run the same way every  | Options A, B and C (dashboards, a wiki checklist, legal agreements) are not automation tools; the key repeats the stem's repeatable steps. |
| E3 #30 (e3q9) | Which practice most reduces the blast radius of a compromised workload before any incident | No scenario. B (disable CloudTrail) and C (long-lived admins) fall without product knowledge, and common sense picks separate accounts. |
| E3 #33 (e3q11) | A forensic automation starts when an EC2 instance is tagged for analysis. When collection  | Options A, B and C (public subnet, deleting the root volume, removing tags) are not serious containment options; the key names the empty security group the stem's isolation asks for. |
| E5 #4 (e5q5) | A partner SIEM ingests a stream of VPC flow logs over HTTP. Which flow log destination fee | Only D is a streaming delivery service; A, B and C are not log destinations at all, so the category cue gives the key. |
| E5 #41 (e5q15) | A role's temporary credentials were posted publicly. Which two actions fit the response? E | Options B, D and E (delete logs, disable GuardDuty, remove root MFA) fall without product knowledge. |
| E5 #44 (e5q28) | Why are temporary security credentials from AWS STS safer than long-term keys stored with  | No scenario. Foundational fact that temporary credentials expire; A, B and D fall by common sense and C restates the stem's contrast. |
| E6 #26 (e6q9) | A GuardDuty finding type for an exposed access key should trigger a documented fix that ru | Same decision as E1 #26 (e1q9): an EventBridge rule triggers automated response. Options B, C and D (reports, dashboard, wrong service) fall without product knowledge. |
| E6 #30 (e6q30) | An error says a request was denied with an explicit deny in a service control policy. Wher | The stem names the policy type (service control policy) and only C repeats it; A, B and D name other policy types. |
| E7 #6 (e7q19) | Security wants an SNS alert each time someone starts a Session Manager session on a produc | Option A repeats the stem's SNS alert and is the only combination of services that notifies; B, C and D (reports, flow logs, Inspector) fall without product knowledge. |
| E7 #21 (e7q24) | An application cannot connect to a database, and the team suspects a security group is too | Options B and C (Macie, Artifact) fall without product knowledge, and D logs API calls, not traffic; flow logs is the only network-level log offered. |
| E7 #23 (e7q15) | Ransomware encrypted the data volumes of several instances. Which two steps support recove | Options A, C and D (delete logs, pay and reuse the volumes, disable backup) fall without product knowledge. |
| E7 #46 (e7q33) | Which of these is a benefit of ABAC listed by AWS? | No scenario. Same insight as E4 #13 (e4q30) and E1 #48 (e1q32): ABAC needs fewer policies. Options A, C and D contradict what ABAC is, so they fall without product knowledge. |
| E8 #3 (e8q20) | An application calls a Bedrock model and must apply a guardrail during inference. What doe | Options A, C and D (WAF association, permissions boundary, Config rule identifier) are unrelated to inference calls; only B names the guardrail. |
| E8 #7 (e8q1) | A company runs agents on Amazon Bedrock AgentCore and wants GuardDuty threat detection for | The key (AI Protection) repeats the stem's AI workloads, while A, B and C are other plans for other resource types. |
| E8 #25 (e8q32) | Traffic to S3 goes through an interface endpoint. Which policy, attached to the endpoint i | Options B, C and D (conformance pack, permission set, trust anchor) are concepts of other products; only a policy on the endpoint fits. |
| E8 #30 (e8q15) | A role is suspected of misuse. Which two sources help an analyst validate the scope of the | Options A, D and E (SOC 2 report, Inspector findings, boundary document) do not show role activity and fall without product knowledge. |
| E8 #45 (e8q9) | A media company expects DDoS attacks on a major launch. It wants Shield Advanced to respon | Options B, C and D (flow logs, bigger instances, Macie) do not mitigate layer 7 floods; the key repeats the stem's layer 7 and automatic response. |

## Other notes (0)

Unflagged findings: a wrong `why` line or explanation under a correct key (`rationale:`), or a wrong topic or domain tag (`tagging:`).


## Near-duplicate check (2 pairs)

`check_questions.py --similar --threshold 0.6`: text similarity only. A pair with a high option score and a low stem score usually reuses an option list (for example the same four roles) for a different question.

| Pair | Stem score | Option score |
| --- | --- | --- |
| E4Q42 (e4q21) ~ E6Q34 (e6q21) | 0.00 | 0.60 |
| E6Q46 (e6q33) ~ E8Q48 (e8q42) | 0.00 | 0.60 |
