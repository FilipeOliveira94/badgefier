---
id: azure-fund-storage
title: Azure Storage services, redundancy and migration (Azure Fundamentals)
platform: azure
summary: Storage account types, the five storage services, blob access tiers, redundancy options from LRS to RA-GZRS, and tools for moving and migrating data (AzCopy, Storage Explorer, Azure File Sync, Azure Migrate, Azure Data Box).
verified: 2026-12
---
An Azure storage account is a uniquely named namespace for your data, reachable over HTTP or HTTPS. The account type decides which services and redundancy options you get.

## Storage account types
tags: azure.storage
> - **Standard general-purpose v2**: blobs (including Data Lake Storage), queues, tables and Azure Files; every redundancy option. Recommended for most scenarios.
> - **Premium block blobs**: low latency and high transaction rates; LRS or ZRS.
> - **Premium file shares**: high-performance Azure Files, SMB and NFS; LRS or ZRS.
> - **Premium page blobs**: page blobs only; LRS.
> - Account names are **3 to 24 lowercase letters and numbers** and **unique across Azure**; endpoints look like `https://<account>.blob.core.windows.net`.

## Azure Storage services
tags: azure.storage
> - **Blobs**: object storage for text and binary data; Data Lake Storage for analytics.
> - **Files**: managed file shares over **SMB** or **NFS**, for the cloud or on-premises.
> - **Queues**: messages up to **64 KB** between application components; often paired with Azure Functions.
> - **Disks**: block-level volumes for Azure VMs.
> - **Tables**: NoSQL store for structured, non-relational data.
> - All data written to a storage account is **encrypted** by the service; Azure handles hardware and updates.

## Blob access tiers
tags: azure.storage
> - **Hot**: frequently accessed data (website images).
> - **Cool**: infrequent access, kept **at least 30 days** (customer invoices).
> - **Cold**: infrequent access, kept **at least 90 days**.
> - **Archive**: rarely accessed, kept **at least 180 days**, offline with hours of rehydration (long-term backups).
> - Hot, cool and cold can be the **account default**; archive is set **per blob** only.
> - Cooler tiers cost less to store and more to read.

## Redundancy options
tags: azure.storage-redundancy
> - Data is always stored **three times in the primary region**.
> - **LRS**: three copies in **one datacenter**; cheapest; at least 11 nines durability; lost if the datacenter is lost.
> - **ZRS**: three copies across **three availability zones**; stays readable and writable if a zone fails; at least 12 nines.
> - **GRS**: LRS in the primary plus an **asynchronous** copy (LRS) in the **paired secondary region**; at least 16 nines.
> - **GZRS**: ZRS in the primary plus LRS in the secondary; the most resilient.
> - **RA-GRS** and **RA-GZRS** add **read access to the secondary** before any failover; otherwise the secondary is readable only after failover.

Replication to the secondary region is asynchronous, so a failover can lose the most recent writes (recovery point objective is typically under 15 minutes, with no SLA). The secondary region is chosen for you from the region pair.

## Moving files: AzCopy, Storage Explorer and Azure File Sync
tags: azure.migration
> - **AzCopy**: **command-line** tool to upload, download and copy blobs or files, including between accounts; its sync is **one direction** only.
> - **Azure Storage Explorer**: **graphical** app on Windows, macOS and Linux for managing blobs and files; uses AzCopy underneath.
> - **Azure File Sync**: keeps Windows file servers **bi-directionally** synced with Azure Files; **cloud tiering** keeps hot files local and the rest in Azure; replace a failed server by installing File Sync on a new one.

## Migration: Azure Migrate and Azure Data Box
tags: azure.migration
> - **Azure Migrate**: a hub to **discover, assess and migrate** on-premises servers, databases, web apps and data to Azure over the network; integrates with partner tools.
> - **Azure Data Box**: a **physical device** (up to **80 TB** usable) shipped to you for **offline** transfer when bandwidth is limited, for one-time bulk migration, periodic uploads, or **exporting** data out of Azure.
> - After an import, Data Box disks are wiped to NIST 800-88r1 standards.
