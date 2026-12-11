---
name: wiz-sbom-v2-readiness
description: Check whether the tenant still depends on the legacy SBOM reports and API before the SBOM v2 cutover — which reports, which service accounts, what to move each to. Use for "are we ready for SBOM v2", "who still uses the old SBOM API".
---
Wraps the Wiz-verified skill **"SBOM v2 Migration Readiness"**. In gateway mode ask
`discover` for it by that title and run it through `execute`; in explicit mode the
tools below are callable by name.

Tools behind it: `list_reports`, `list_integrations`, `get_integration`,
`list_audit_log_entries`.

Scopes it needs: `read:reports`, `read:integrations`, `read:deployments`, and
`admin:audit` — an elevated scope; if the audit log tool is absent, say the identity
lacks it and deliver the report half without inventing the API half.

1. Reports: every report built on the legacy SBOM component type, scheduled and
   recurring ones first — those break silently at cutover.
2. Integrations and service accounts: from the audit log, which service accounts call
   the legacy SBOM artifacts endpoints, how often, and when last.
3. For each item, what it moves to: the v2 report type, or the
   `sbomArtifactsGroupedByValues` API.

Deliver a readiness table — item, owner or integration, last used, what to move it
to — and a one-line verdict. This changes no report or integration.
