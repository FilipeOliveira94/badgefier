---
id: azure-fund-identity-security
title: Azure identity, access and security (Azure Fundamentals)
platform: azure
summary: Microsoft Entra ID and Entra Domain Services, SSO, MFA and passwordless sign-in, external identities, Conditional Access, Azure RBAC, Zero Trust, defense in depth, Key Vault and Microsoft Defender for Cloud.
verified: 2026-12
---
Identity is the main security boundary in the cloud: who signs in, how they prove it, and what they may do once inside.

## Microsoft Entra ID and Entra Domain Services
tags: azure.identity
> - **Microsoft Entra ID** is Microsoft's **cloud identity and access management** service: authentication (with MFA, self-service password reset, smart lockout), **single sign-on**, application management and device management.
> - **Microsoft Entra Connect** synchronises users from on-premises **Active Directory** to Entra ID so people have one identity.
> - **Microsoft Entra Domain Services** provides a **managed domain**: **domain join, group policy, LDAP and Kerberos/NTLM** without running domain controllers yourself.
> - Domain Services suits **legacy apps** that can't use modern authentication; it syncs **one way** from Entra ID.

## Authentication methods
tags: azure.identity
> - **Single sign-on (SSO)**: sign in once to reach many applications; fewer passwords, but only as secure as the first sign-in.
> - **Multifactor authentication (MFA)**: two or more of **something you know** (password), **something you have** (phone), **something you are** (fingerprint, face).
> - **Passwordless**: remove the password and use a trusted device plus a PIN or biometric. Options: **Windows Hello for Business**, **Microsoft Authenticator** app, **FIDO2 security keys**.
> - Passwordless is both **more secure and more convenient** than passwords.

## External identities
tags: azure.identity
> - **Microsoft Entra External ID** lets people outside your organisation sign in with **their own credentials**; you control what they can reach.
> - **B2B collaboration**: partners appear in your directory as **guest users**.
> - **B2B direct connect**: a two-way trust with another Entra tenant; today used for **Teams shared channels**; users are not added to your directory.
> - **External ID for customers** (formerly Azure AD B2C): sign-in for consumers of apps you publish.
> - **Access reviews** let owners or guests recertify guest access and remove it when no longer needed.

## Conditional Access
tags: azure.identity
> - **Conditional Access** decides access from **signals**: who the user is, their **location**, the **device**, the **application**, and **sign-in risk**.
> - Decisions: **allow**, **require MFA** (or another control), or **block**.
> - Typical policies: MFA for admins, MFA from outside trusted networks, only managed devices for sensitive apps, block risky locations.

## Azure role-based access control
tags: azure.identity
> - **Azure RBAC** grants access by assigning a **role** to a user, group or identity at a **scope**: management group, subscription, resource group or resource.
> - Built-in roles include **Owner**, **Contributor** and **Reader**; you can create custom roles.
> - Assignments **inherit** to child scopes; the model is **additive** (permissions from several roles combine).
> - Enforced on actions through **Azure Resource Manager** (portal, CLI, PowerShell); it doesn't control access inside your application.
> - Follow **least privilege**.

## Zero Trust and defense in depth
tags: azure.security-posture
> - **Zero Trust**: never assume a request is safe because it is on the internal network. Principles: **verify explicitly**, **use least privilege access** (just-in-time, just-enough), **assume breach**.
> - **Defense in depth**: layers so that if one fails the next still protects the data.
> - Layers from outside in: **physical security → identity and access → perimeter → network → compute → application → data**.
> - Examples: DDoS protection at the perimeter; network security groups and deny-by-default at the network; patching at compute; secrets in Key Vault at application; encryption at data.

## Encryption and Azure Key Vault
tags: azure.security-posture
> - Encrypt data **at rest** (disks, databases, storage) and **in transit** (between services and users).
> - **Azure Key Vault** stores and controls access to **secrets** (connection strings, passwords), **keys** and **certificates**, so they stay out of code and config files.

## Microsoft Defender for Cloud
tags: azure.security-posture
> - **Microsoft Defender for Cloud** is a **security posture management and threat protection** tool for Azure, **on-premises** and **other clouds** (AWS, GCP).
> - Three needs: **continuously assess**, **secure** (harden with the Microsoft cloud security benchmark), **defend** (detect threats and raise alerts).
> - Shows prioritised **recommendations** and a **secure score**; finds vulnerabilities in VMs, container registries and SQL servers.
> - On-premises and other-cloud servers are protected by connecting them through **Azure Arc**.
