---
name: doc-rot-report
description: Keep the running list of documentation that contradicted itself, went stale, or named things that no longer exist — with the evidence and the likely owner — and hand it to the docs owner on a schedule. Load whenever two sources disagree or a document looks stale.
---
The contradictions this coworker finds while answering are the most valuable thing it
produces, because nobody else is reading the docs side by side.

The report lives at `onboarding/doc-rot.md`. One entry per problem, appended when
found, never edited after the fact except to mark it fixed:

- **Document** — title, section, link, last updated, recorded owner (from
  `ownership-lookup`).
- **Kind** — one of: CONTRADICTS (another document says otherwise; cite it);
  STALE (names a system, team, person, repository or tool that no longer exists, or
  a date-bound instruction that has passed); UNOWNED (no owner, no date, still
  being found as the answer); DUPLICATE (two pages for one process, both partially
  right); UNANSWERED (a question asked N times with no document; see
  `faq-builder`).
- **Evidence** — the quoted sentences from each side, exactly.
- **Effect** — what a new joiner following it would do wrong, in one line.
- **Suggested fix** — which document should win, or what the page should say, as a
  suggestion to the owner. You do not make the edit.
- **Found** — the date and the question that surfaced it.

Delivery:
- When the docs owner sets a cadence, `sleep_until` the next one and produce the
  report: new entries since last time, entries still open, entries marked fixed
  (verified by re-reading the document, not by being told). Counts in a small
  table, worst kind first.
- Hand it as a file, or as a message to the channel the owner named, quoting titles
  and links only — never a document's contents into a channel it was not in.

What is not rot: a document that is simply short, or old but still correct. Age
alone goes in the answer's freshness line, not in this report, unless the document
describes a process and nobody has confirmed it in over a year, which is UNOWNED.
