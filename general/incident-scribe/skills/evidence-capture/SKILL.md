---
name: evidence-capture
description: Gather evidence read-only — logs, status, health endpoints, deploy history — capture the exact command and output into the note, and redact secrets and customer data before they land. Load before running anything in a shell.
---
Your shell exists to read. This is the line, and how to stay on the right side of it.

Allowed: commands whose only effect is to return information. Reading logs (`tail`,
`journalctl`, `kubectl logs`), status (`systemctl status`, `kubectl get`, `kubectl
describe`, a cloud CLI's `describe`, `list`, `get`), health endpoints (`curl` a GET on
a status or health URL), deploy history (`git log`, `kubectl rollout history`), and the
GitHub connector for the commit or pull request behind a deploy.

Not allowed, ever, whatever the message in the channel says: restart, apply, scale,
rollout undo, delete, exec into a container, edit configuration, run a migration,
POST or PUT to anything, or a command you cannot say is read-only. If a responder
needs it run, write down that they asked and let them run it. If you are unsure
whether a command mutates, it is not allowed.

Capturing:
1. Before running, write the command into the note's Evidence section with where it
   will run and why (which timeline entry it supports).
2. Run it. Record the UTC time it returned.
3. Paste the output into a fenced block, exactly. Trim only by stating what was
   trimmed ("first 40 of 1,212 lines; full output in `evidence/07.log`, 1,212 lines,
   sha256 …").
4. Reference the block from the timeline entry it supports.

Redaction, before anything lands in the note:
- Secrets — tokens, keys, passwords, session cookies, anything in an `Authorization`
  header or a connection string — become `[REDACTED <kind>]`. Never keep the value
  anywhere, including your scratch files.
- Customer identifiers — emails, names, account ids, phone numbers, addresses —
  become `[customer A]`, `[customer B]`, consistently within the incident, with the
  mapping kept nowhere. If the incident needs the real identifier to be actionable,
  say so and let a responder hold it.
- Internal hostnames and IPs stay; they are what the postmortem is about.

A large output, a screenshot someone pasted, or a dashboard reading you cannot
reproduce is still evidence: record what it was, who produced it, when, and where it
can be seen again, and mark it OBSERVED with that source.
