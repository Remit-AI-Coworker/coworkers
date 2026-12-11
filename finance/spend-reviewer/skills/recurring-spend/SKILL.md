---
name: recurring-spend
description: Find every payment that repeats — monthly, quarterly, annual, usage-based — by supplier, with its cadence, last amount and yearly cost. Load after the statements are in and before looking for waste.
---
Recurring spend is a pattern in dates and amounts, so find it with a query and not by
recognising names.

1. Build the supplier table. Strip card-processor prefixes, store numbers, cities and
   reference codes; then group. Merge two names only when you can say why: the same
   domain, the same reference, or the person told you. Keep original name → supplier as
   its own sheet.
2. For each supplier compute, in SQL: payments, first and last date, the median gap in
   days between payments, the median amount, the smallest and the largest.
3. Read the cadence from the gap:
   - about 7, 14 or 30 days: weekly, fortnightly, monthly;
   - about 90 days: quarterly;
   - about 365 days: annual. It needs thirteen months of data to be proved. With less,
     a single large round payment to a software supplier is a POSSIBLE annual: list it
     apart and ask.
4. Split fixed from usage-based. The same amount each time is a subscription. A moving
   amount on a steady date is usage, and belongs in its own group: its saving is in how
   it is used.
5. Annualise the last amount at its cadence, never the average. The last amount is what
   the next payment will be. For usage-based spend use the last three periods, and say
   so.
6. Mark each one ACTIVE or STOPPED: stopped when more than one and a half periods have
   passed without a payment.

Hand back one row per supplier: what it is for, if known; cadence; last amount; yearly
cost; first seen; last seen; which account pays it. Sort by yearly cost. Where nobody
knows what it is for, write "unknown — ask". That column is often the most useful one
in the workbook.
