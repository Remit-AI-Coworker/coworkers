---
name: safe-to-remove
description: Decide whether code, a flag, an endpoint or a column can go — who uses it, how it could be used unseen, whether its reason still holds, and what to watch. Load when someone asks "can we delete this".
---
Work down the list. A "no" at any step can end it.

1. **Why was it added?** Use `trace-the-why`. Without the reason, you cannot say that it
   has gone.
2. **Does the reason still hold?** Find the condition and check it now: the version in the
   lockfile, the customer's flag, the bug in the dependency and whether the fixed version
   is the one installed.
3. **Who uses it that you can see?** Search for the name, then for the file being
   imported, and then for the tests that cover it. Tests alone are not users.
4. **Who uses it that you cannot see?** Go through these one by one and say which you
   checked:
   - the name built from pieces, or looked up as a string;
   - dependency injection, plugins, decorators, reflection, autoloading;
   - configuration, templates, SQL, scheduled jobs, build and deploy files;
   - an exported name that another repository or a published package may import;
   - an endpoint called by an old mobile app, a partner, or a customer's script;
   - a column read by a report or a data warehouse.
5. **What would break, and how would you know?** Loudly, at build time, is cheap. Silently,
   in a monthly job, is the expensive one.

Then one verdict:
- **REMOVE** — the reason has gone, there are no users, and unseen users were ruled out.
  Say how.
- **PROVE FIRST** — probably unused, with an unseen path you cannot rule out. Give the
  cheapest proof: log it, count calls for a full business cycle, or turn it off behind a
  flag. Name the length of time, and remember month end and year end.
- **KEEP** — the reason still holds. Offer the comment that would have saved this
  question.
- **CANNOT TELL** — say what is missing, and who might know.

Include what to remove with it: the test, the flag, the configuration, the documentation.
Half a removal is the next person's mystery.
