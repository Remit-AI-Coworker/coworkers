---
name: wiz-technology-explore
description: Deep dive on one technology in the environment — where it runs, which versions, end-of-life status, risk and posture. Use for "tell me about PostgreSQL here", "how risky is Log4j", "what is running Node 16".
---
Wraps the Wiz-verified skill **"Technology Explore"**. In gateway mode ask
`discover` for it by that title and run it through `execute`; in explicit mode the
tools below are callable by name.

Tools behind it: `get_technology`, `list_technologies`, `list_hosted_technologies`,
`list_hosted_technologies_group_by_value`, `list_end_of_life_technologies_findings`,
`list_cloud_resources`, `list_cloud_resources_grouped`.

Scopes it needs: `read:inventory`, `read:resources`, `read:vulnerabilities`.

1. Resolve the name to Wiz's technology record: profile, category, whether the
   organisation marks it sanctioned, unsanctioned or requiring approval.
2. Deployment landscape: resources running it grouped by version, project, account
   and platform. Versions in a table, largest first.
3. Version health: end-of-life findings, versions past vendor support, spread between
   oldest and newest.
4. Risk: associated CVEs, Wiz's mean time to exploitation and to proof-of-concept for
   the technology, and which deployed versions carry the worst of them.
5. Posture: open issues on resources running it, and the exposed subset.

Deliver a profile a platform lead can act on: where it runs, which versions to retire
first and why, whether it should be sanctioned, and the two or three issues that
matter. Counts in tables, not prose.
