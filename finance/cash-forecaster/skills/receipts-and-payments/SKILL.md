---
name: receipts-and-payments
description: Place each expected receipt and payment in the week the money moves, using each payer's own history, and tag it committed, expected or estimated. Load when building or rebuilding the thirteen weeks.
---
**Receipts**
1. Load paid invoices with their due and paid dates. For each customer compute the
   median days late and the spread, with `query_data`. Use the median: one very late
   invoice should not move every other one.
2. Place each open invoice at its due date plus that customer's median lateness. With
   fewer than three paid invoices, use the overall median and say so on the line.
3. An open invoice already later than that customer has ever paid is not "next week". Set it
   apart as DOUBTFUL, leave it out of the base case, and list it for a person to chase.
4. Card and online sales: use payouts, not charges. `stripe_list_payouts` gives amounts
   net of fees with arrival dates. Project from the last eight weeks, and tag it
   ESTIMATED.
5. Sales not yet made are ESTIMATED and have their own block. The low-point sentence
   must be readable without them.

**Payments**
1. Dated and certain first, from `cash/FORECAST.md`: payroll, tax, rent, loans. They are
   COMMITTED in the week of their date. If the date is a weekend, use the working day
   before.
2. Unpaid bills at their due date, or at the organisation's own habit if it pays on a
   fixed day.
3. Recurring suppliers at their cadence, from the last three months.
4. Everything else as one line, the weekly median of the last thirteen weeks after
   removing the lines above. Tag it ESTIMATED and do not let it disappear into "other"
   without saying how large it is.

**Check before you show it**
- The same query applied to the last four weeks should roughly reproduce them. If it
  does not, something is missing or counted twice.
- No transfer between the organisation's own accounts appears on either side.
- Each week's closing balance is the next week's opening balance, proved by a query.
