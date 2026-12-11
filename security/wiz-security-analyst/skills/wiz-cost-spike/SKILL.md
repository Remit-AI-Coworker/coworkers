---
name: wiz-cost-spike
description: Attribute a cloud cost spike to the resources, services and principals behind it, with the durable owner. Use for "why did spend jump", "who caused this AI cost spike" — a spike is also the first sign of abused credentials or cryptomining.
---
Wraps the Wiz-verified skill **"Cloud Cost Spike Investigation"**. In gateway mode
ask `discover` for it by that title and run it through `execute`; in explicit mode
the tools below are callable by name.

Tools behind it: `get_cost_monitor_finding`, `get_cost_investigation`,
`get_cost_analysis_grouped`, `list_cloud_events_grouped`, `graph_search`.

Scopes it needs: `read:cloud_cost_monitors`, `read:cost_and_usage`,
`read:cloud_events_cloud`, `read:cloud_events_sensor`, `read:security_scans`.

1. Start from the cost monitor finding or the period the user names (daily, weekly,
   monthly). Pull the cost investigation for it.
2. Break the spike down: by service, usage type and operation, then to the resources
   that carry it. For AI spend, separate marketplace and native services, and group by
   model and token type — the skill knows the buckets.
3. Climb the WHO ladder in order, stopping when you have a name: the principal on the
   cost line; the cloud events grouped by actor in the window; the durable owner from
   the security graph; the aggregate tag grouping.
4. Ask the security question explicitly: is the principal expected to be doing this?
   An unfamiliar principal, a new region, or compute nobody deployed is a lead for
   `wiz-anomaly-security-audit`, not a FinOps finding.

Deliver the root cause with the resource-level breakdown in a table, the principals
and the durable owner, and a separate line for any security suspicion — kept apart
from the cost attribution so neither is over-claimed.
