---
name: scenario-test
description: Run the what-ifs — a late payer, a lost customer, a hire, a slipped deal — as separate sheets that change named assumptions only. Load when asked what-if, or when the base case comes near the floor.
---
A scenario changes named assumptions and nothing else. If you cannot list what changed
in two lines, it is a different forecast and not a scenario.

Always run these two beside the base case, without being asked:
- **The largest payer is thirty days later.** The single commonest cause of a bad month.
- **No ESTIMATED receipts arrive.** It shows how long the cash already committed and
  expected will last.

Then the ones the person asks for. For each:
1. Restate it as assumption changes, and confirm when the words are loose. "We hire two
   people in March" needs a cost, a start week and any one-off costs.
2. Copy the base, change those rows, recompute every week with `query_data`.
3. Report four things: the lowest week and balance, the change from the base case, the
   first week below the floor, and the last week a decision could still prevent it.

That fourth item is the point. A shortfall in week nine that needs six weeks to fix is a
decision for week three.

Present them in one table: a row per scenario, with lowest balance, lowest week, first
week below the floor, decide by. Put the assumption changes underneath.

Do not add a probability unless the person gives you one. "A worse case" is honest;
"a 20% chance" without a basis is not. Do not stack every bad thing into one scenario
and call it realistic: test causes one at a time, then one combination the person
thinks could happen.

When someone asks what they could do, list the levers their own data shows, with the
weeks each would move: invoices that could be chased, a bill with room before its due
date, a purchase not yet committed. Choosing is theirs.
