---
name: wiz-vuln-triage
description: Triage a CVE, advisory or vulnerability finding across the tenant — count, exposed subset, runtime validation, owner, fix. Use for "are we affected by X" and "what vulnerabilities do we fix first".
---
Wraps the Wiz-verified skill **"Vulnerability triage and impact assessment"**. In
gateway mode ask `discover` for it by that title and run it through `execute`; in
explicit mode the tools below are callable by name.

Tools behind it: `get_vulnerability_catalog`, `list_threat_advisory_items`,
`get_threat_center_item`, `list_vulnerability_findings`,
`list_vulnerability_findings_grouped`, `list_issues`, `list_posture_issues`,
`list_threats`, `list_endpoint_attack_surfaces`, `list_data_findings`,
`list_hosted_technologies`, `list_source_mappings`, `get_code_owner`,
`get_issue_assignee_suggestions`, `get_issue_remediation_options`,
`get_green_agent_analysis`.

Scopes it needs: `read:vulnerabilities`, `read:threats`, `read:threat_issues`,
`read:issues`, `read:posture_issues`, `read:resources`, `read:inventory`,
`read:endpoint_attack_surfaces`, `read:data_findings`. A tool that does not appear
means the signed-in identity lacks one of these — name it and stop.

1. Pin the input. A CVE or GHSA id, a finding id, a technology, or "what is worst" —
   the last starts from open issues, not findings.
2. What is known about it: the Wiz catalog entry (NVD versus vendor severity), the
   threat advisory, exploited in the wild or not, time to exploit.
3. How much of it we have: findings grouped per CVE and per container image, then by
   project and account. Counts go in a table.
4. How much of it is reachable: the subset on exposed endpoints, the subset an open
   issue combines with exposure or data, the subset runtime validation saw. This is
   the number that matters; the total is context.
5. Who owns the reachable subset: source mappings to the repository, the code owner,
   Wiz's assignee suggestions. Name people only when Wiz does.
6. The fix: remediation options, the fix version, the Green Agent analysis when one
   exists.

Deliver the "are we affected" shape first — count, exposed subset, runtime
validation, fix version — then the ranked list, each entry with its Wiz id, resource,
account and project, one line on why it matters, owner, fix and link. Do not change
anything in Wiz.
