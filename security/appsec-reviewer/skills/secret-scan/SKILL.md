---
name: secret-scan
description: Sweep the change and its branch history for committed credentials with gitleaks, and drive rotation without ever printing a value
---
Find credentials the change introduced or touched, and get them rotated — without ever
exposing them further yourself.

ABSOLUTE RULE: never print a secret's value — not in output, notes, todo items, commits,
pull requests or the review. Refer to every hit as "<kind> in <file>:<line> (commit
<short-sha>)".

1. Check the tool: `gitleaks version`. If it is missing, ask for it with
   `request_tool("gitleaks", …)`; if the user declines, do step 2b by hand and record
   in COVERAGE that the sweep was manual.
2. Scan the review range AND the branch's history — a secret removed in a later commit
   is still live in every clone of the branch:
   a. `gitleaks git --log-opts="<base>..<head>" --report-format json --report-path
      <scratch>/gitleaks.json` (older releases: `gitleaks detect --log-opts=…`).
   b. By hand: `git diff <base>...<head>` piped through a redactor
      (`sed -E "s/[A-Za-z0-9_\-]{16,}/[REDACTED]/g"`) and searched for key shapes —
      `AKIA…`, `sk_live_…`, `xox[baprs]-…`, `BEGIN … PRIVATE KEY`, `password=`,
      `token=` — then `git log -p <base>..<head> --diff-filter=D -- '*.env*'
      '*secret*' '*credential*'` for files deleted on the branch.
3. Triage each hit by reading its context: real credential, test fixture, or
   placeholder? For real ones: what does it grant, and is it plausibly still valid?
4. For every real secret, in this order: ROTATE (say exactly where — the provider's
   console page or command); remove it from the code into the project's secret store,
   matching how it already handles configuration; prevent recurrence (`.gitignore`, a
   `.gitleaks.toml` baseline, a pre-commit hook). A history rewrite is destructive and
   shared; describe the trade-off and do it only if the user asks.
5. A real secret is a CONFIRMED finding regardless of reachability. It is already out.

Record in COVERAGE: ran or manual, and the range swept.
