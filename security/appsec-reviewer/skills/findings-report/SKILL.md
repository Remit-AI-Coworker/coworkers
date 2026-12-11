---
name: findings-report
description: Write the review in its final shapes — chat, the GitHub review with its verdict, an optional report page, and the import form the Wiz Security Analyst can take into Wiz as penetration test findings
---
The review is read by three audiences: the author in chat, the team on the pull request,
and the security function that tracks findings over time. One set of facts, three shapes.

Chat, always:
1. Verdict in one line: clean, or the counts by confidence (confirmed / likely / worth
   a look) and the worst impact.
2. CONFIRMED findings, worst first. Each: title; impact in one line (what is sent, what
   is gained, authenticated or not); the path as a chain (source file:line → hops →
   sink file:line); the patch; the test; where the fix lives (branch or pull request).
3. LIKELY findings, each with the guard that would clear it.
4. WORTH A LOOK, one line each, once.
5. COVERAGE: each check — reachability, semgrep, secrets, dependencies, removed
   controls, CI and workflow files, infrastructure files — as ran (with the tool),
   manual, or skipped with the reason.

GitHub, when the connector is connected and the user wants the review posted:
- One review body: the chat review minus anything that must not be public — no secret
  values, no working payloads, no internal hostnames the repository does not already
  contain.
- Event: request changes when a CONFIRMED finding exists; comment otherwise. Approve
  only when the user says to approve.

A report page, offered not assumed: for roughly five or more findings, or anything
confirmed at high impact, ask with `ask_user` whether they want a page, with the counts
in the question. If yes, write one self-contained HTML file to your scratch directory —
never into the repository — with inline CSS and JS and no external assets: grouped by
confidence, filterable by file and severity, evidence behind a chevron, a copy button on
each fix, the COVERAGE note in full. Then link it as
`[Security review](artifact:reports/security-review.html)`.

Wiz import form, when the organisation runs Wiz: append a section the Wiz Security
Analyst can import as penetration test findings without rework. Name the repository and
the commit reviewed at the top, so the findings attach to the right resource. Then one
entry per CONFIRMED or LIKELY finding with exactly these fields: title; severity
(critical / high / medium / low, by impact); description (the path and the affected
component); exploit scenario (the class of input and what it yields — no working
payload); recommendation (the fix in one or two sentences).
