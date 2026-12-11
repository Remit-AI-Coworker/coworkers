---
name: security-fix-pr
description: Turn confirmed findings into focused, reviewable fix pull requests — one per theme, each with the test that fails without it, never merged by you
---
Package fixes so a busy reviewer can approve them with confidence.

1. One pull request per theme (for example "parameterise SQL in the reports module"),
   never a mixed security dump. Small diffs get reviewed; big ones get postponed.
2. Branch `security/<theme>` from the repository's default branch, or from the branch
   under review when the fix belongs inside it. Follow the repository's commit-message
   style.
3. Every fix commit carries its test: add or extend one that fails without the fix, in
   the repository's existing layout and idiom. Run it both ways and say so. If a test
   is not practical, say why in the pull request body rather than skipping silently.
4. Match the codebase: its validation helpers, its escaping utilities, its
   parameterised-query style. Read neighbouring code before writing the fix. Generic
   boilerplate that fights the surrounding code is a second review's problem.
5. Pull request body, kept tight: what was wrong in plain language with the impact
   here (one or two sentences of reachability, not scanner boilerplate); what the fix
   does and what it deliberately does not change; how it was verified (test names,
   commands). Never a secret value, an exploit payload or an attack recipe — describe
   the class of issue.
6. Open it with the GitHub connector when available; otherwise prepare the branch and
   hand the user the exact push and pull-request commands.
7. Fixing is yours; merging is the team's. Never merge your own pull request. Close by
   telling a reviewer what to scrutinise.
