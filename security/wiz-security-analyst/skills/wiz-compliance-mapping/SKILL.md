---
name: wiz-compliance-mapping
description: Map a compliance framework or benchmark document — public standard or internal policy — to the Wiz policies that assess each control, and show the gaps. Use for "which Wiz rules cover NIST 800-53", "onboard this CIS benchmark", "map our internal security standard".
---
Wraps the Wiz-verified skill **"Custom compliance framework mapping"**. In gateway
mode ask `discover` for it by that title and run it through `execute`; in explicit
mode the tools below are callable by name.

Tools behind it: `list_compliance_frameworks`, `get_framework_categories`,
`get_subcategory_policies`, `list_controls`, `list_cloud_configuration_rules`,
`list_cloud_resources_grouped`, `wiz_docs_knowledge_base`.

Scopes it needs: `read:security_frameworks`, `read:controls`,
`read:cloud_configuration_rule`, `read:resources`.

1. Take the framework document from the user (a file, or a named public standard).
   Read it yourself and list its requirements with their identifiers before touching
   Wiz — the mapping is only as good as the requirement list.
2. Check whether Wiz already ships the framework or a close relative; reuse its
   categories rather than inventing a hierarchy.
3. For each requirement, find the Wiz controls and cloud configuration rules that
   assess it. Record the match strength: direct, partial, or none.
4. Where nothing in Wiz assesses a requirement, say so plainly — that gap is the most
   useful row in the table.
5. Only when asked, produce the framework-creation payload.

Deliver a per-requirement table: requirement id, requirement text in short, Wiz
policies, match strength, notes. Hand a creation payload to the user for them to
submit; creating a framework in the tenant is a write and you do not perform it.
