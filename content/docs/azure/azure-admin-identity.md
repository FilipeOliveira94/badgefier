---
id: azure-admin-identity
title: Microsoft Entra users, groups and Azure RBAC (Azure Administrator)
platform: azure
summary: Users and groups in Microsoft Entra ID, dynamic membership, group-based licensing, guest (B2B) users, self-service password reset, and Azure role-based access control - roles, scopes, inheritance and reading assignments.
verified: 2026-12
---
AZ-104 starts with identity. Two separate systems are involved: **Microsoft Entra ID** holds users, groups, licenses and directory roles; **Azure RBAC** decides what those identities can do to Azure resources. Many questions hinge on knowing which of the two a task belongs to.

## Users and groups
tags: azure.admin-entra
> - User types: **Member** (your organization) and **Guest** (external, invited through B2B collaboration). Users can be cloud-only or synchronized from on-premises AD DS.
> - Group types: **Security** (access to resources, licenses) and **Microsoft 365** (shared mailbox, Teams, SharePoint).
> - Membership types: **Assigned** (added by hand), **Dynamic user** and **Dynamic device** (rule-based). A dynamic group can't contain both users and devices, and you can't add members to it by hand.
> - Dynamic membership needs **Microsoft Entra ID P1** for every unique user in such groups; device members don't need a license.
> - Bulk operations: the portal's **Bulk create** takes a CSV template; PowerShell (Microsoft Graph) and the CLI script the same.

Rule syntax is `object.property -operator value`, for example `user.department -eq "Sales"` or `(user.department -eq "Sales") -or (user.country -eq "Brazil")`. Property names are case sensitive. A tenant can have up to 15,000 dynamic membership groups. Groups that can be assigned Entra roles must use assigned (not dynamic) membership.

Useful user properties: job title, department, manager, **usage location** (required before a license can be assigned) and **block sign-in**. Deleted users stay in a soft-deleted state for 30 days and can be restored.

## Licenses
tags: azure.admin-entra
> - Assign licenses per user or per **group** (group-based licensing): members of the group get the license automatically, and lose it when removed.
> - A user needs a **usage location** before a license can be assigned; with group-based licensing, users without one inherit the tenant's location.
> - Group-based licensing doesn't follow **nested groups**: only direct members of the licensed group get licenses.
> - Conflicting service plans, too few licenses or an unsupported usage location show as errors on the group; fix the cause and **Reprocess**.

To move a user from one licensed group to another without losing service, add them to the new group first, confirm the license, then remove them from the old group. Groups Administrator, License Administrator or User Administrator can manage group licenses.

## External users (B2B collaboration)
tags: azure.admin-entra
> - **Invite** an external user: a Guest account is created and an invitation email is sent; the guest redeems it and signs in with their own identity.
> - Guest UPNs look like `name_domain.com#EXT#@yourtenant.onmicrosoft.com`; the user type is **Guest**.
> - **External collaboration settings** control who can invite guests and which domains are allowed or blocked.
> - Give guests access the same way as members: groups, Azure roles, app assignments.

By default all users and admins can invite guests; organizations usually restrict this to admins and the **Guest Inviter** role. You can also create a guest from the create-user page by setting the user type to Guest.

## Self-service password reset (SSPR)
tags: azure.admin-entra
> - SSPR lets users reset a forgotten password with registered methods (mobile app notification or code, email, SMS, security questions).
> - Enable it for **None**, **Selected** (one group) or **All** users; set the **number of methods** required (1 or 2) and which methods are allowed.
> - Licensing: password *change* is in Entra ID Free; *reset* for cloud users needs **Entra ID P1/P2** or Microsoft 365 Business Standard/Premium; reset with **on-premises writeback** needs **P1/P2** or Microsoft 365 Business Premium.
> - **Password writeback** (Microsoft Entra Connect or cloud sync) is required so a reset reaches on-premises AD DS for synchronized users.

Administrator accounts follow a stricter built-in policy (two methods, no security questions) regardless of the user setting. Users must **register** methods before they can reset; you can require registration at sign-in.

## Azure RBAC: roles and scopes
tags: azure.admin-rbac
> - A **role assignment** = security principal (user, group, service principal, managed identity) + **role definition** + **scope**.
> - Scopes, top to bottom: **management group > subscription > resource group > resource**. Assignments are **inherited** by every child scope.
> - Key built-in roles: **Owner** (everything, including access), **Contributor** (everything except granting access), **Reader** (view only), **User Access Administrator** (manage access only), **Role Based Access Control Administrator** (manage role assignments, can be limited with conditions).
> - RBAC is **additive**: effective permissions are the union of all assignments. Only **deny assignments** (created by Azure, for example by deployment stacks or managed apps) block an allowed action.

Many services have their own data-plane roles, for example **Storage Blob Data Reader/Contributor/Owner**, **Virtual Machine Contributor** (manage VMs but not the network or storage they connect to), **Network Contributor**, **Virtual Machine Administrator Login/User Login** (sign in to Entra-joined VMs). Reading or changing blob data needs a data role; Owner or Contributor at the account alone works only through the account keys.

A role definition lists `Actions`, `NotActions`, `DataActions`, `NotDataActions` and `AssignableScopes`. Custom roles can be created when no built-in role fits, and are limited to the assignable scopes you list.

## Azure roles vs Microsoft Entra roles
tags: azure.admin-rbac, azure.admin-entra
> - **Azure roles** (Owner, Contributor...) control Azure **resources** and are assigned at management group, subscription, resource group or resource scope.
> - **Microsoft Entra roles** (Global Administrator, User Administrator, Groups Administrator...) control the **directory**: users, groups, licenses, app registrations.
> - The two are independent: a Global Administrator has no access to subscriptions until they **elevate access**, which grants User Access Administrator at root scope (`/`).

Classic subscription administrator roles (Account Administrator, Service Administrator, Co-Administrator) are retired; use Azure RBAC instead.

## Interpreting access
tags: azure.admin-rbac
> - **Access control (IAM) > Check access** shows a principal's effective assignments on a scope, including inherited ones and those through groups.
> - **Role assignments** tab lists assignments at this scope and inherited from above (the *Scope* column says "This resource" or "Inherited").
> - A user with Reader on a subscription and Contributor on one resource group can change resources only in that resource group.
> - Removing an inherited assignment must be done at the scope where it was made.

When a user can't do something, check: the scope of each assignment, group memberships, deny assignments, resource locks (they block even Owners) and Azure Policy deny effects.
