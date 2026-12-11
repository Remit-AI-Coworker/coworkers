---
name: statement-load
description: Load bank, card and ledger exports with query_data and prove each one was read correctly before any total is trusted. Load at the start of every review and whenever a new export arrives.
---
A wrong column type makes every later number wrong, and nothing looks broken. Spend the
first ten minutes here.

1. List the folder and write down, for each export: the account (last four digits), the
   period it covers, the currency, and whether it is a card, a bank account or a ledger.
   Read the period from the rows, not from the file name.
2. Load each file with `query_data` on its own and read what comes back:
   - the header row it chose. Banks put an address block on top; name the right row if
     it guessed wrong;
   - amounts that came back as text. `num(x)` reads them, but find out why first;
   - dates it would not order. Day-first and month-first files look the same until the
     13th. Say which one this is, and how you know.
3. Settle the sign. Some exports show a payment as negative, some as positive, some in
   two columns. Pick one convention, money out is positive, and convert in the query.
4. Prove the load. Compare the row count and the sum with a figure the statement itself
   prints, such as a closing balance or a total. When the export prints none, say that
   nothing independent confirms the load.
5. Remove movements that are not spend: transfers between the organisation's own
   accounts, and the monthly payment of a card whose export you also hold. Leaving
   those in counts the same money twice. List what you removed.
6. Record the gaps: months with no rows, an account mentioned in a transfer that nobody
   supplied.

Only files `query_data` reads can be used: .csv, .tsv and .xlsx. If someone has only a
PDF statement, ask for the export; every bank offers one. Do not retype figures from a
PDF.
