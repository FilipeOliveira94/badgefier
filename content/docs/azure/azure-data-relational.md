---
id: azure-data-relational
title: Relational data on Azure (Azure Data Fundamentals)
platform: azure
summary: Tables, keys and normalization, SQL statement types (DDL, DML, DCL), views, stored procedures and indexes, the Azure SQL family (SQL Database, SQL Managed Instance, SQL Server on VMs) and Azure Database for PostgreSQL and MySQL.
verified: 2026-12
---
Relational questions on DP-900 test concepts (keys, normalization, statement types) and choosing the right Azure SQL or open-source service.

## Relational concepts and normalization
tags: azure.relational
> - Data lives in **tables** of rows and columns; each column has a data type and each row has the same columns.
> - A **primary key** uniquely identifies a row; a **foreign key** references the primary key of another table.
> - **Normalization** splits data into separate tables per entity so each fact is stored once: less **duplication**, fewer **update anomalies**, better integrity.
> - The cost: queries **join** tables back together. Analytical models deliberately denormalize.

Simple rules of thumb: separate each entity into its own table, separate each discrete attribute into its own column, identify each row with a primary key, and link related entities with foreign keys.

## SQL statement types
tags: azure.relational, sql
> - **DDL** (definition): `CREATE`, `ALTER`, `DROP`, `RENAME` objects such as tables and views.
> - **DML** (manipulation): `SELECT`, `INSERT`, `UPDATE`, `DELETE` rows.
> - **DCL** (control): `GRANT`, `DENY`, `REVOKE` permissions.
> - `UPDATE` or `DELETE` without `WHERE` affects **every row**.
> - Dialects: **T-SQL** (SQL Server, Azure SQL), **PL/pgSQL** (PostgreSQL), **PL/SQL** (Oracle).

## Database objects
tags: azure.relational, sql
> - **View**: a virtual table defined by a `SELECT`; stores no data of its own and is queried like a table.
> - **Stored procedure**: saved SQL statements run on demand (`EXEC`), can take **parameters**; encapsulates application logic.
> - **Index**: a sorted copy of key column values with pointers to rows; speeds up queries that filter on those columns but adds storage and slows inserts, updates and deletes.
> - Other objects: functions, triggers, constraints.

## The Azure SQL family
tags: azure.sql-family
> - **Azure SQL Database** (PaaS): a fully managed **database**; patching, backups and high availability handled by Azure; single database or **elastic pool**; tiers General Purpose, Business Critical, **Hyperscale**; **serverless** compute auto-scales and pauses billing per second.
> - **Azure SQL Managed Instance** (PaaS): a managed **instance** with near 100% SQL Server compatibility (SQL Server Agent, cross-database queries, CLR, linked servers) in your **virtual network**; best for lift-and-shift migrations.
> - **SQL Server on Azure VMs** (IaaS): full control of the **operating system** and SQL Server instance; you patch and manage; use when you need OS access or a specific version.
> - Less management effort: SQL Database < Managed Instance < SQL Server on VM. More control: the reverse.

| Requirement | Choice |
| --- | --- |
| New cloud app, minimal admin, one database | Azure SQL Database |
| Many small databases with variable load (SaaS tenants) | SQL Database elastic pool |
| Migrate an on-premises instance that uses SQL Agent jobs and cross-database queries | Azure SQL Managed Instance |
| Need OS-level access or third-party software on the server | SQL Server on Azure VM |
| Transactional database inside Microsoft Fabric | SQL database in Fabric |

## Open-source databases on Azure
tags: azure.oss-db
> - **Azure Database for PostgreSQL** (flexible server) and **Azure Database for MySQL** (flexible server): fully managed community editions.
> - Managed for you: patching, automatic backups with point-in-time restore, high availability (zone-redundant option), scaling.
> - Use them to move existing PostgreSQL or MySQL apps without changing engine; T-SQL code needs Azure SQL instead.
> - Azure Database for MariaDB was **retired** in September 2025; Microsoft's migration path is Azure Database for MySQL.

Both offer Burstable, General Purpose and Memory Optimized compute tiers and can be stopped to pause compute billing.
