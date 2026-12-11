---
name: obligation-register
description: The register's format — one row per agreement, one per obligation, with dates worked out and the working shown. Load when writing or updating the register.
---
Keep the register in `contracts/register.csv` and `contracts/obligations.csv`, so that
`query_data` can read it back, and write the workbook from them with `write_spreadsheet`.

**Agreements**, one row each: id, counterparty, what it is for, status (DRAFT, ACTIVE,
ENDED), effective date, end date, renews (no, automatic, by agreement), notice length,
**act-by date**, yearly value and currency, owner, where the document is, read in full
(yes, or which parts not).

**Obligations**, one row each: agreement id, who owes it (us, them), what, when (a date,
a repeat, or the event that triggers it), the clause, the quotation, STATED, DERIVED or
UNCLEAR, done (date, or blank), evidence.

Working out the act-by date:
1. Take the date the current term ends. "Two years from the Effective Date" from 1 March
   ends on the last day of February, unless the contract says otherwise.
2. Subtract the notice length in the contract's own unit. Ninety days and three months
   are not the same. Use a query and keep it.
3. If notice must be *received* by then, take off delivery time. Some agreements add
   days for post, and that clause is usually near the end.
4. If the result is a weekend or holiday, use the working day before.
5. Write the working in the row: "ends 31 Mar 2028; 90 days before is 1 Jan 2028, a
   Saturday, so 31 Dec 2027; must be received, two days to deliver; act by 29 Dec 2027".

Obligations people miss, so look for each: sending usage or revenue reports; insurance
certificates; telling the other side about a change of control or a breach, with a time
limit; returning or destroying data at the end; price-review windows; credits that must
be claimed within so many days; most-favoured pricing promised to you.

What the other side owes you is worth as much as what you owe. Record both with the same
care.
