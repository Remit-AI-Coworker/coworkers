---
name: savings-memo
description: Write the one-page memo and the workbook behind it — decisions first, savings split by confidence, sources attached. Load when the findings are complete.
---
The reader has five minutes and one question: what should I do? Answer that, then prove
it in the workbook.

The memo, with `write_document`, one page:
1. **The shape of it.** One sentence: what recurs each year, across how many suppliers,
   from which accounts and months.
2. **Decide now.** At most five rows: the decision, the yearly value, the confidence,
   the decide-by date, who can decide. Write the decision as an action, "cancel one of
   the two", and not as an observation.
3. **Ask someone.** Suppliers nobody could explain, with who is most likely to know
   based on which account paid.
4. **Savings, kept apart.** Certain, likely, ask: three figures on three lines, never
   one total.
5. **What was not covered.** Missing months, missing accounts, files that would not
   load.
6. One line: prepared from the records supplied, for the person responsible for the
   spend; not accounting or tax advice.

The workbook, with `write_spreadsheet`, each sheet filled from its query:
- Recurring — one row per supplier.
- Findings — pattern, transactions, value, confidence, what would settle it.
- Renewals — by decide-by date.
- Supplier names — every merge you made.
- Removed — transfers and card payments left out of spend.
- Sources — each file, its period, its row count, and the SQL behind each sheet.

Before you hand it over, check that every figure in the memo is in the workbook, and run
one finding's query again from the sources sheet. Link both files at the end.
