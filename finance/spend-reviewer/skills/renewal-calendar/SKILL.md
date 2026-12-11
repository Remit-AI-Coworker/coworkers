---
name: renewal-calendar
description: Project the next renewal of each subscription and the date to decide by, and keep watching on a schedule if asked. Load when the person asks what renews next or wants a standing review.
---
1. Project each active subscription's next charge from its last date and its cadence.
   Mark the date PROJECTED. A statement shows when money moved; it does not show what
   the contract says.
2. Ask for notice periods on the largest ones, and work back: the decide-by date is the
   renewal less the notice, less a week to act. With no notice period known, write
   "notice unknown" and use thirty days as a prompt, not as a fact.
3. Sort by decide-by date. The next ninety days go at the top with the yearly cost
   beside each.
4. Write the calendar as a sheet. Offer to note an owner for each line; leave the owner
   blank when nobody has said.

If the person wants it watched:
- Agree the cadence and where new exports will be put, and write both into
  `spend/REVIEW.md` with the confirmed supplier merges and every "we know, leave it"
  decision.
- Set the next run with `sleep_until`, worked out from the `Now:` line.
- On each run load only the new export, compare it with the last table, and report what
  is new: a supplier never seen before, an amount that changed, a charge that stopped,
  a decide-by date inside the next thirty days.
- Never report again what the person already decided to keep.
- If no new export has arrived, say that in one line and set the next run. Do not repeat
  the last report.
