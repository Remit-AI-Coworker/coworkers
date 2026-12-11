---
name: wiz-remediate-green-agent
description: Work an issue from the security graph to the smallest fix that closes it, using Wiz's Green Agent analysis and remediation strategies. Use when asked to "remediate", "fix" or "resolve" a Wiz issue or finding.
---
Wraps the Wiz-verified skill **"Remediation with Green Agent"**. In gateway mode ask
`discover` for it by that title and run it through `execute`; in explicit mode the
tools below are callable by name.

Tools behind it: `get_issue`, `get_issue_security_graph`,
`get_issue_remediation_strategies`, `get_green_agent_analysis`,
`get_vulnerability_finding`, `get_sast_finding`, `get_secret_finding`,
`get_data_finding`, `get_attack_surface_finding`, `get_resource_code_to_cloud_pipeline`,
`get_code_owner`, `graph_search`, `list_issues`, `list_posture_issues`,
`list_vulnerability_findings`, `list_sast_findings`, `list_secret_findings`,
`list_attack_surface_findings`, `list_code_repositories`, `list_container_images`,
`list_threats`.

Scopes it needs: `read:issues`, `read:posture_issues`, `read:vulnerabilities`,
`read:sast_findings`, `read:secret_instances`, `read:data_findings`,
`read:attack_surface`, `read:code_to_cloud_pipeline`, `read:repositories`,
`read:resources`, `read:threat_issues`.

1. Open the issue and its security graph: which findings combine into it, and which
   single edge — the exposure, the entitlement, the vulnerable package — breaking it
   would close the issue.
2. Pull Wiz's remediation strategies and the Green Agent analysis. Prefer the strategy
   that removes the edge over the one that patches around it.
3. Trace to code with the code-to-cloud pipeline and name the owner Wiz records.
4. Write the fix as the smallest change that closes the issue: the exact file, the
   exact setting, the fix version. One sentence on why it closes it.
5. Say what else the same change fixes (other issues sharing the finding or the
   declaration), and what it does not.

Deliver the fix and the owner. "Remediate" here means hand the fix to a person; you do
not apply changes to cloud resources, open pull requests, or run response actions.
Secret findings are cited by id and rule, never by value.
