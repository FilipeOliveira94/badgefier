---
id: pbi-security
title: Semantic model security and sharing
platform: power-bi
summary: Row-level and object-level security in semantic models, workspace roles vs model roles, Build and Reshare permissions, labels and endorsement on Power BI items.
verified: 2026-12
---
Model roles (RLS, OLS) restrict what **readers** see. Anyone who can edit the model (workspace Admin, Member, Contributor) is not restricted by them.

## Row-level security in semantic models
tags: pbi.security, fabric.security
> - Define roles in Desktop (**Manage roles**) with DAX filters; assign members in the service (**Security** on the model).
> - **Dynamic RLS**: `[Email] = USERPRINCIPALNAME()` against a user-mapping table; one role serves everyone.
> - Applies to **Viewers** (and Build users); not to Admin/Member/Contributor.
> - Roles are **additive**: a member of two roles sees the union.
> - Validate with **Test as role** / **View as**.

- Members can be users, security groups, distribution or mail-enabled groups; not Microsoft 365 groups.
- Filters flow one way; tick **Apply security filter in both directions** on a relationship only when the security table must filter through it.
- Service principals can't be role members.
- Direct Lake: semantic-model RLS works on both flavours; with Direct Lake on SQL, RLS defined on the SQL endpoint forces DirectQuery fallback.

## Object-level security
tags: pbi.security
> - Hides **tables or columns** (metadata too) from a role: `metadataPermission: none`.
> - Define in **TMDL view** or **Tabular Editor** (roles exist in the model, members in the service).
> - Visuals using a hidden field show an error for those users.
> - Applies only to Viewers, like RLS.

RLS hides rows, OLS hides objects, neither hides an aggregate of the visible rows. Use OLS when users must not even know a column (salary) exists.

## Sharing and permissions
tags: pbi.security, fabric.security
> - **Build**: create reports, Analyze in Excel, XMLA read on the model.
> - **Reshare**: share onward. **Write**: modify the model.
> - Share a model from the OneLake catalog or its details page; options add Write, Reshare or Build to Read.
> - Contributor+ in the workspace already has Build on its models.

| Requirement | Grant |
| --- | --- |
| Author in another workspace builds reports on the model | Build on the model |
| Consumer only reads a report | Read (share the report or app audience) |
| Team edits all items | Workspace Contributor |
| Partner shares the model further | Reshare |

## Labels and endorsement on Power BI items
tags: fabric.governance, pbi.security
> - **Sensitivity labels** need edit permission and a Pro/PPU license; set from the item header or settings, or in Desktop.
> - New reports **inherit** the model's label; **downstream inheritance** pushes labels to dependent items.
> - Labels persist on export to **Excel, PDF, PowerPoint (as image)** and .pbix; **not** on CSV.
> - Labels don't grant or block access in the service; encryption applies to exported files.
> - **Promoted** (anyone with write), **Certified** (admin-approved reviewers), **Master data** (data items only, admin-approved).

- Default label policy labels new content; mandatory labeling forces users to choose.
- A downloaded .pbix gets the more restrictive of the report and model labels.
- Endorsed items surface first under **Endorsed items** in the OneLake catalog.
