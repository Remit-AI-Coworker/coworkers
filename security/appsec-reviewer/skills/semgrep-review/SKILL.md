---
name: semgrep-review
description: Run semgrep over the changed files as an evidence-gatherer for the review, and triage every result through reachability rather than forwarding the report
---
Static analysis over the change. Semgrep proposes; you decide.

1. Check the tool: `semgrep --version`. If it is missing, ask for it with
   `request_tool("semgrep", …)`. If the user declines, do the targeted manual pass
   instead — the handlers, the auth and session code, every query built from strings,
   deserialisation, outbound requests built from input — and record in COVERAGE that
   the static pass was manual.
2. Scope it to the change. From the repository root, scan only the files in the review
   range (`git diff --name-only <base>...<head>`). Prefer the repository's own rules
   when it carries them (`.semgrep.yml`, `semgrep.yml`); otherwise `--config auto`.
   Write the JSON report to your scratch directory, never into the repository.
3. Triage EVERY result through `reachability-trace`. Semgrep does not know whether the
   input is attacker-controlled or whether a guard sits upstream; that is the review.
4. Results you judge noise are listed with the reason — constant input, dead code, the
   framework already escapes — never silently dropped, and never suppressed with an
   ignore comment or rule without agreement.
5. Remember what community rules miss: the project's own database wrapper, its own
   template helper, its own shell runner. Read the code around the change even when the
   scan is clean.

Record in COVERAGE: ran or manual, which ruleset, how many files.
