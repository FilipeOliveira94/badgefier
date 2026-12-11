---
id: gcp-cdl-security
title: Trust and security with Google Cloud (Cloud Digital Leader)
platform: gcp
summary: Business-level security for the Cloud Digital Leader exam: threats, cloud versus on-premises security, key terms, encryption states, authentication and authorization, SecOps, and Google security products and trust mechanisms.
verified: 2026-12
---
Security questions describe a risk or a requirement and ask for the concept or the Google product that addresses it. Know one line per product.

## Threats and their impact
tags: gcp.cdl-security
> - **DDoS**: floods a service with traffic so real users cannot reach it.
> - **Ransomware**: encrypts or steals data and demands payment. **Malware** and **viruses**: harmful software.
> - **Phishing**: tricks people into giving away credentials. **Cryptomining**: attackers use your compute to mine currency at your cost.
> - **Misconfiguration** (for example a public storage bucket) and **unsecured third-party systems** are frequent causes of breaches; compromised dependencies or build pipelines make a **software supply chain** attack.
> - **Physical damage** (fire, flood) and **LLM attacks** (prompt injection, data leakage through AI apps) are also listed.

Business impact: downtime, lost revenue, fines, recovery costs and lost customer trust.

## Cloud versus on-premises security
tags: gcp.cdl-security
> - **On-premises**: the organization secures everything, from the building to the data, and buys its own tools.
> - **Cloud**: responsibility is shared; the provider secures the infrastructure at scale and offers built-in tools; the customer configures access and protects its data.
> - Cloud security emphasizes **identity** and **configuration**, because there is no physical perimeter to guard.

## Core principles and terms
tags: gcp.cdl-security
> - **Confidentiality**: only authorized people see data. **Integrity**: data is not altered without authorization. **Availability**: systems are up when needed.
> - **Control** (the customer decides who accesses what) and **compliance** (meeting laws and standards) complete the model.
> - **Least privilege**: give only the access needed. **Privileged access**: high-level admin rights that need extra protection.
> - **Zero trust**: never trust by network location; verify every request by identity and context.
> - **Security by default**: protections are on without extra setup. **Security posture**: overall security status. **Cyber resilience**: ability to keep operating and recover during attacks.
> - **Data loss prevention (DLP)**: finding and protecting sensitive data. **Firewall**: filters network traffic. **Encryption / decryption**: making data unreadable without a key, and reversing it.

## Encryption states
tags: gcp.cdl-security
> - **At rest**: stored data. Google Cloud encrypts customer data at rest **by default**.
> - **In transit**: data moving across networks, protected with TLS and Google's network encryption.
> - **In use**: data being processed in memory; **Confidential Computing** keeps it encrypted even then.
> - Customers can also manage their own keys (Cloud KMS, CMEK) for more control.

## Authentication, authorization and auditing
tags: gcp.cdl-security, gcp.iam
> - **Authentication**: proving *who you are* (password plus **2-step verification**, MFA, security keys).
> - **Authorization**: deciding *what you may do* (IAM roles).
> - **Auditing**: recording *what was done* (audit logs).
> - **2SV/MFA** stops most stolen-password attacks; Google Cloud now **requires 2SV** for console access by human users.
> - **IAM** grants roles to users and groups on resources, following least privilege.

## Security operations (SecOps)
tags: gcp.cdl-security
> - **SecOps**: the people, processes and tools that detect, investigate and respond to threats.
> - **Threat intelligence**: knowledge about attackers, their tools and campaigns, used to anticipate attacks.
> - **Threat response**: containing and fixing an incident. **Security posture** management finds weaknesses before attackers do.

## Google security products
tags: gcp.cdl-trust
> - **Google Threat Intelligence**: threat insight that combines Google's global visibility, **Mandiant** frontline incident response and **VirusTotal** crowdsourced detection.
> - **Security Command Center**: finds, prioritizes and helps fix **misconfigurations, vulnerabilities and threats** across Google Cloud. **AI Protection** in it covers AI workloads.
> - **Google Security Operations**: unified SecOps platform (SIEM and SOAR) that **ingests telemetry** at scale for faster detection and response; **Gemini in Security Operations** assists analysts.
> - **Model Armor**: screens **prompts and responses** of AI apps for prompt injection, jailbreaks, sensitive data and harmful content.
> - **Cloud Armor**: **DDoS protection and web application firewall** for apps behind Google's load balancers.

| Need | Product |
|---|---|
| Find public buckets and risky settings across projects | Security Command Center |
| Absorb a traffic flood against a website | Cloud Armor |
| Block prompt injection into a chatbot | Model Armor |
| Collect logs from many systems and hunt threats | Google Security Operations |
| Learn which groups target your industry | Google Threat Intelligence |

## More security offerings
tags: gcp.cdl-trust
> - **Sensitive Data Protection**: discovers, classifies and masks sensitive data such as card numbers.
> - **Confidential Computing**: encrypts data **in use**.
> - **Identity-Aware Proxy (IAP)**: access to apps based on identity and context, **without a VPN** (zero trust).
> - **Cloud VPN** (encrypted tunnel over the internet) and **Cloud Interconnect** (private, high-bandwidth link) connect on-premises networks.
> - **VPC** and **firewalls** isolate and filter traffic; **Cloud Logging** keeps audit trails; **Certificate Manager** manages TLS certificates.

## Secure by design and AI security
tags: gcp.cdl-trust
> - Google designs its **own data centers, servers, network equipment and security chips** (such as Titan), so there are fewer third-party weak points: **defense in depth** from hardware up.
> - Google secures each layer of the **AI stack**: infrastructure, data, models, platform and agents.

## Earning trust
tags: gcp.cdl-trust
> - **Transparency reports** disclose government requests for data; **independent third-party audits** (ISO 27001, SOC 2) verify controls.
> - **Compliance Reports Manager** lets customers download certifications and audit reports.
> - **Data residency**: choose the regions where data is stored. **Digital sovereignty**: control over data, operations and software, supported by **Assured Workloads** and sovereign cloud options.
> - Google commits that customer data is the customer's: it is not used for advertising.
