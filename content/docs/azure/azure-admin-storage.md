---
id: azure-admin-storage
title: Storage accounts, Blob Storage and Azure Files (Azure Administrator)
platform: azure
summary: Storage account types and redundancy, network rules, keys, SAS and stored access policies, identity-based access to Azure Files, encryption, object replication, AzCopy and Storage Explorer, access tiers, lifecycle rules, soft delete, versioning and file share snapshots.
verified: 2026-12
---
Storage questions mix three layers: **who can reach the account** (network rules, private endpoints), **who can authorize** (keys, SAS, Microsoft Entra roles) and **how data is protected and priced** (redundancy, tiers, soft delete, versioning). Read each scenario for the layer it is really about.

## Storage accounts and redundancy
tags: azure.admin-storage
> - **Standard general-purpose v2** is the default account for blobs, files, queues and tables; **premium** accounts are **BlockBlobStorage** (block blobs) and **FileStorage** (SSD file shares).
> - **LRS**: three copies in one datacenter. **ZRS**: across availability zones in one region. **GRS**: LRS plus an async copy in the paired region. **GZRS**: ZRS plus the async secondary copy.
> - **RA-GRS / RA-GZRS** add **read access** to the secondary at `account-secondary.blob.core.windows.net`; without RA the secondary is readable only after a failover.
> - Premium block blob and file share accounts support **LRS and ZRS** only.

Durability: LRS 11 nines, ZRS 12 nines, GRS and GZRS 16 nines. Pick ZRS to survive a zone outage with no data loss and no failover; pick geo-redundancy to survive a regional outage. You can change redundancy later (some changes are a conversion request, some need a manual migration). Account names are globally unique, 3 to 24 lowercase letters and digits.

## Network access to a storage account
tags: azure.admin-storage-access
> - By default the public endpoint accepts traffic from **all networks**. Switch to **selected virtual networks and IP addresses** (or disable public access) to restrict it.
> - **Virtual network rules** need a **Microsoft.Storage service endpoint** on the subnet; **IP rules** allow public IPv4 ranges (not private ranges).
> - **Resource instance rules** and the **trusted Azure services** exception let specific Azure resources reach a locked-down account.
> - A **private endpoint** gives the account a private IP in your VNet (one per sub-resource: blob, file, dfs...); combine it with a **privatelink** DNS zone.

Network rules apply to all protocols, including the portal: if your browser IP is not allowed, the portal can show the account but not list its data. Up to 400 IP rules and 400 virtual network rules per account.

## Access keys, SAS and stored access policies
tags: azure.admin-storage-access
> - Each account has **two access keys** with full access; rotate them one at a time (move apps to key2, regenerate key1) or store them in **Key Vault** with rotation reminders.
> - **SAS types**: **user delegation SAS** (signed with Microsoft Entra credentials; recommended), **service SAS** (one service, signed with an account key), **account SAS** (one or more services, signed with a key).
> - A **stored access policy** on a container, share, queue or table holds start, expiry and permissions for **service SAS** tokens; change or delete it to **revoke** them without rotating keys. Up to **five** per container.
> - Regenerating the key that signed a SAS invalidates every SAS signed with it.

You can **disallow Shared Key** authorization so only Microsoft Entra ID (and user delegation SAS) works. A SAS can restrict IP range and protocol (HTTPS only). To create a user delegation SAS a principal needs a role with `generateUserDelegationKey`, such as Storage Blob Delegator or a Storage Blob Data role.

## Identity-based access for Azure Files
tags: azure.admin-storage-access
> - SMB shares can authenticate with **on-premises AD DS**, **Microsoft Entra Domain Services** or **Microsoft Entra Kerberos**; only **one** source per storage account.
> - **Share-level** permissions are Azure roles: **Storage File Data SMB Share Reader**, **Contributor**, **Elevated Contributor** (adds modify ACLs); **SMB Admin** acts like the account key.
> - **Directory and file** permissions are Windows ACLs (NTFS), set with File Explorer or `icacls`. Both levels must allow the action.
> - A **default share-level permission** applies one role to all authenticated identities; it starts as **None**.

SMB uses TCP **445**, which many ISPs block; connect over VPN, ExpressRoute or a private endpoint when that is the case. NFS shares use network rules rather than identity-based auth.

## Encryption
tags: azure.admin-storage
> - All data is encrypted at rest with 256-bit AES and this **can't be disabled**.
> - Keys: **Microsoft-managed** (default), **customer-managed keys** in **Key Vault or Managed HSM** (you control rotation and can revoke), or customer-provided keys on each blob request.
> - **Encryption scopes** let one container or blob use a different key from the rest of the account.
> - **Infrastructure encryption** adds a second layer with a separate key; enable it when you create the account.

Customer-managed keys need the storage account's managed identity to have get, wrapKey and unwrapKey access on the key vault, and the vault needs soft delete and purge protection.

## Object replication, AzCopy and Storage Explorer
tags: azure.admin-storage
> - **Object replication** copies block blobs **asynchronously** from a source container to a destination container in another account (any region, subscription or, if allowed, tenant).
> - Requires **blob versioning** on both accounts and **change feed** on the source; not supported with **hierarchical namespace**; snapshots and archived blobs are not replicated.
> - **AzCopy** is a command-line tool: `azcopy copy` (upload, download, account to account) and `azcopy sync` (only changed files, optional `--delete-destination`). Authorize with `azcopy login` (Entra ID) or a **SAS**.
> - **Storage Explorer** is a desktop app to browse and manage blobs, files, queues and tables, sign in with Entra ID or attach with a SAS or key.

Account-to-account copies with AzCopy run server to server. A source account can replicate to at most two destination accounts.

## Containers, access tiers and lifecycle management
tags: azure.admin-blob-files, azure.storage
> - Container **public access level**: Private (default), Blob (anonymous read of blobs) or Container (anonymous read and list); it only works if the account allows anonymous access.
> - Tiers: **Hot**, **Cool** (min **30** days), **Cold** (min **90** days), **Archive** (offline, min **180** days). Early deletion or tier change before the minimum is charged pro rata.
> - The account **default tier** must be an online tier (Hot, Cool or Cold, or **Smart** on zone-redundant general-purpose v2 accounts), never Archive. Smart moves blobs between Hot, Cool and Cold by last access. Archive needs LRS, GRS or RA-GRS.
> - An archived blob must be **rehydrated** (Set Blob Tier or Copy Blob, **Standard** or **High** priority) before it can be read; this can take up to 15 hours at Standard priority.

**Lifecycle management** policies are JSON rules with filters (`blobTypes`, `prefixMatch`, blob index tags) and actions on base blobs, versions and snapshots: `tierToCool`, `tierToCold`, `tierToArchive`, `delete`, with conditions such as `daysAfterModificationGreaterThan`, `daysAfterCreationGreaterThan` or `daysAfterLastAccessTimeGreaterThan` (needs **last access time tracking**). An active policy runs periodically; a new or changed policy can take up to 24 hours to act. Lifecycle rules can't rehydrate from Archive.

## Soft delete, versioning and snapshots
tags: azure.admin-blob-files
> - **Blob soft delete** keeps deleted or overwritten blobs for **1 to 365 days**; restore with **Undelete**. It doesn't protect a deleted **container**, so enable **container soft delete** too.
> - **Blob versioning** keeps the previous version automatically on every write or delete; restore by promoting or copying a previous version.
> - **Azure Files**: **share snapshots** are incremental, read-only copies of a whole share (up to **200** per share); **share soft delete** (default **on**, **7 days**, 1 to 365) lets you undelete a deleted share.
> - Nothing here protects against deleting the **storage account**: use a delete lock and Azure Backup.

Point-in-time restore for block blobs builds on versioning, change feed and soft delete. Users can open previous versions of files from share snapshots in Windows (Previous Versions tab). Azure Backup for Azure Files schedules snapshots and keeps them by policy.
