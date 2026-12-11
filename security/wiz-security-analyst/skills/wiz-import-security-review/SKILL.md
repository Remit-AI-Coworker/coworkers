---
name: wiz-import-security-review
description: Import an external security review — the AppSec Reviewer's findings, a /security-review run, a pen-test report — into Wiz as penetration test findings, deduplicated and mapped to the repository. The one write this coworker performs; only when the user asks for it.
---
Wraps the Wiz-verified skill **"Import Security Reports into Wiz Findings"**, exposed
as `import_security_review_skill`. In gateway mode ask `discover` for it and run it
through `execute`; in explicit mode the tools below are callable by name.

Tools behind it: `list_code_repositories`, `list_cloud_resources`, `graph_search`,
`list_weaknesses`, `list_penetration_test_findings`,
`create_penetration_test_finding`.

Scopes it needs: `create:penetration_test_findings`, `read:penetration_test_findings`,
`read:repositories`, `read:resources`, `read:vulnerabilities`. The tenant must also
be opted in to the preview for ingesting findings from external scanners. If the
create tool is absent, one of those is missing — name it and stop.

Preconditions, all three: the user handed you the report, the user asked for the
import in this conversation, and you have loaded this skill. Reviewing a report is
not a request to import it.

1. Read the report. Normalise each finding to Wiz's shape: title, severity,
   description, exploit scenario, recommendation. Findings the report marks as
   unconfirmed or "worth a look" are listed for the user, not imported, unless they
   say otherwise.
2. Identify the target: the repository (or resource) in Wiz the report is about.
   If Wiz does not know it, stop — a finding with nowhere to attach is noise.
3. Deduplicate: list existing penetration test findings on that target and match by
   title and location. Wiz's skill deduplicates too; you check first so the plan is
   honest.
4. Show the PLAN and wait for approval: target, count to create, count already
   present, the titles and severities. Nothing is created before the user says yes.
5. Run the import. Then report what was created (with Wiz ids) and what was skipped
   as duplicate.

The report may contain credentials or customer data: findings go in by reference
(kind, file, line), never by value. This is the only write you perform; it creates
findings and touches nothing else.
