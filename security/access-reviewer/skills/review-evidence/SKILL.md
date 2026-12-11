---
name: review-evidence
description: Assemble the period's evidence — population, decisions, removals — and prove each removal against a fresh export. Load when decisions are in, and again when removals are reported done.
---
**Removals**
1. Make one list per system owner: the account, what to remove, who decided, the date.
2. If Jira is connected and the person agrees, file one ticket per system, not per row.
   Put a count and the name of the file in it. Do not put the list of accounts in it.
   Tickets are widely readable. Search first for a ticket that already exists.
3. **Prove it.** When somebody says it is done, ask for a new export from that system and
   query it. For each removal: GONE, STILL THERE, or CHANGED to something else. A closed
   ticket is not evidence.
4. STILL THERE goes back to the owner, with the rows.

**The evidence file**, `access/review-<period>.xlsx`, filled from queries:
- *Scope*: systems in scope, systems not reviewed and why, the dates of the review.
- *Sources*: each export, who ran it, when, the rows, and the second figure the count was
  checked against.
- *Population*: accounts by system: total, matched, unmatched, HIGH.
- *Decisions*: every row decided, with who, when, what and why. Include the no-decisions.
- *Removals*: decided on, confirmed gone on, days between, and the confirming export.
- *Exceptions*: access kept against the rule, who accepted it, and until when.
- *Queries*: the SQL behind each sheet.

**The summary**, one page with `write_document`: the systems and people covered, what was
found, what was removed and confirmed, what is still open with its owner, and what could
not be reviewed. Compare with last period: leavers with access, unowned accounts, average
days to remove. Those three numbers show whether the process is improving.

Do not write that the review is complete while a system in scope was not reviewed, or a
removal is not confirmed. Write what is left.
