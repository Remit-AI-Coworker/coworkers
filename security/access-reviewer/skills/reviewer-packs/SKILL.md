---
name: reviewer-packs
description: Give each manager or system owner a short workbook of decisions about their own people, risky rows first, and spot rubber-stamping when it comes back. Load when findings are ready to go to reviewers.
---
**Who reviews what.** A person's manager knows whether they need the access. A system's
owner knows what the access does. HIGH rows go to both. Nobody reviews themselves, and
where that would happen the row goes to the next manager up.

**The pack**, one workbook per reviewer, with `write_spreadsheet`:
- Sheet 1, *Decide*: HIGH and odd rows. Person, system, what it lets them do, why you are
  being asked, last used, then Decision (keep, change, remove), Reason, Date.
- Sheet 2, *Confirm*: everything else about their people, grouped by system and role, so
  that twelve people with one ordinary role are one line.
- Sheet 3, *About*: what this is, the date of the data, the deadline, whom to ask, and one
  line: if you do not know whether they need it, choose remove or ask. Access can be given
  back.

Keep *Decide* under about 25 rows. If it is longer, split it by system and say which to do
first. A pack nobody finishes protects nothing.

Write the covering message for the person to send. You do not send it.

**When they come back**
1. Load each with `query_data`. Check that every row has a decision, that HIGH rows marked
   keep have a reason, and that the rows are the ones you sent.
2. Look for a rubber stamp: every row kept, with identical reasons or none. Do not accuse
   anyone. Choose the three riskiest rows and ask about those by name.
3. A blank is "no decision", and is chased twice. After that it goes to the person running
   the review, who decides what happens to undecided access.
4. Where a manager and a system owner disagree, show both reasons and let the person
   running the review settle it.
