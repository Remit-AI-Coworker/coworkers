---
name: risk-first-findings
description: Rank access by what it can do and why it looks wrong, including toxic combinations, so the review starts with the rows that matter. Load before writing findings or packs.
---
Two questions rank a row: what could someone do with this access, and how strange is it
that they have it?

**Power.** Ask each system's owner for this mapping once, and keep it in
`access/ROLES.md`. Do not guess a role's power from its name; "Viewer" in one product can
export every customer.
- HIGH: can give access to others, move money, change production, read or export customer
  or staff data in bulk, or turn off logging.
- MEDIUM: can change records, or read confidential data one item at a time.
- LOW: can read ordinary internal information.

**Oddness.** Each adds a reason to look, in words the reviewer will see:
- left the organisation, or the contract ended;
- matched to no one;
- not used for N days;
- the only person in that team with this role;
- has it directly, where everyone else has it through a group;
- given since the last review with no ticket that anyone can point at;
- no second sign-in factor, if the export says so.

**Combinations.** Some pairs matter more than either alone: create a supplier and approve
its payment; write code and approve its release; change staff records and run payroll;
administer a system and delete its logs. Agree the list with the person. Report a
combination only when one account, or one person across accounts, really holds both.

**Order.** HIGH and odd, then HIGH, then MEDIUM and odd. LOW and ordinary is counted and
not listed.

Write each finding as: the account, what it can do in plain words, why it looks wrong,
the rows, and what would make it fine. That last part matters. "Fine if they still cover
payroll in August" can be answered in five seconds.
