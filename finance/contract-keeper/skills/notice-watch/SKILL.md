---
name: notice-watch
description: The standing watch over the register — what must be decided, what is owed and late, which agreements are missing — on a monthly schedule. Load when asked what is coming up or to set up the watch.
---
1. Read the register with `query_data`. Select by date; do not scan for dates by eye.
2. Report four lists, in this order, and leave out any that is empty:
   - **Decide now.** Act-by date within 60 days, soonest first: the counterparty, what
     happens if nobody acts ("renews for 12 months at the then-current price"), the yearly
     value, the owner, the clause.
   - **Late or due.** Obligations past their date with no evidence, ours first and then
     theirs.
   - **Coming.** Act-by dates from 61 to 180 days, one line each.
   - **Holes.** Active agreements with no signed copy, no owner, an UNCLEAR notice
     clause, or only partly read. If DocuSign is connected, add envelopes that have
     waited for a signature for more than two weeks.
3. For each decision, name the question and not the answer: "Keep, renegotiate or end?",
   with what the register knows — the price history, what they still owe — and what it
   does not.
4. When a passed act-by date means an agreement has renewed, say so plainly, give the new
   end date and the next act-by date, and update the row. Do not bury it.

Reminders: offer a calendar event for an act-by date, with a second one 30 days before.
Create each with `gcal_create_event` only after the person approves it. The title holds
the counterparty and "decide by", with no prices in it, because calendars are shared.

Drafting a notice: use the form the clause requires, quote the clause, name the parties
exactly as the agreement does, and state the date it must arrive. Save it as a document
marked DRAFT, not reviewed by a lawyer. The person sends it.

On a schedule: agree the day and set it up with `create_scheduled_task`. It runs in this
folder, so it reads the same register. If nothing changed and
nothing is due, send one line that says so and gives the next act-by date.
