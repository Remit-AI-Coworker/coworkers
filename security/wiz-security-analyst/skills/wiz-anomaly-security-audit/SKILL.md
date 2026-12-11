---
name: wiz-anomaly-security-audit
description: Security audit of a cloud resource that is behaving oddly — CPU or memory spike, unusual network, unexpected cost. Answers "is this a security problem" with findings, threats, runtime activity and coverage gaps.
---
Wraps the Wiz-verified skill **"Cloud resource security audit for operational
anomalies"**. In gateway mode ask `discover` for it by that title and run it through
`execute`; in explicit mode the tools below are callable by name.

Tools behind it: `list_cloud_resources`, `get_cloud_resource`, `list_findings`,
`list_issues`, `list_vulnerability_findings`, `get_vulnerability_finding`,
`get_cloud_configuration_finding`, `get_host_configuration_rule`,
`list_container_images`, `list_malware_findings`, `list_threats`, `list_detections`,
`list_cloud_events`, `get_green_agent_analysis`, `get_cost_investigation`,
`get_cost_monitor_finding`, `list_system_health_issues`, `list_scan_activities`,
`get_connector`, `list_cloud_accounts`, `graph_search`.

Scopes it needs: `read:resources`, `read:issues`, `read:vulnerabilities`,
`read:cloud_configuration_finding`, `read:host_configuration`,
`read:secret_instances`, `read:data_findings`, `read:malware_findings`,
`read:threat_issues`, `read:detections`, `read:cloud_events_cloud`,
`read:cloud_events_sensor`, `read:cost_and_usage`, `read:cloud_cost_monitors`,
`read:system_health_issues`, `read:system_activities`, `read:security_scans`,
`read:connectors`, `read:cloud_accounts`, `read:cloud_configuration`.

1. Identify the resource precisely — id, account, project, what it runs — and when the
   anomaly started. Everything below is scoped to that window.
2. Threat first: detections, threats, malware findings, and sensor activity on the
   workload in the window. A cryptominer explains a CPU spike better than a bad
   deploy does.
3. Then the way in: open issues on the resource, exposure, vulnerabilities with
   exploits, exposed secrets, misconfigurations.
4. Then cost: the cost investigation and monitor finding for the resource, if the
   anomaly is spend.
5. Then coverage: is the resource actually scanned, is the sensor on it, is the
   account's connector healthy, are cloud events ingested. If not, "no threat found"
   means "not looked", and you say so.

Deliver a verdict — security incident, likely operational, or cannot tell and why —
with observed evidence separated from inference. If it is a threat, write the
timeline (event, time, source) and hand off; you do not run response actions.
