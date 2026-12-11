---
name: account-brief
description: Add what a customer or prospect meeting needs — the account, the deal, the history, recent public news, risks — from the CRM and public sources. Load when a meeting is with a customer, a prospect or a partner.
---
Start with `meeting-brief`, and add:

1. **The record.** Find the company in the CRM that is connected: `hubspot_search` then
   `hubspot_get_object`, `close_search_leads` then `close_get_lead`, or
   `attio_query_records` then `attio_get_record`. Take the owner, the stage, the value, the
   next step, the date of the last activity and the renewal date. HubSpot returns custom
   properties only when you name them, so ask which ones matter here.
2. **Is the record true?** Compare it with the mail. A deal "closing this month" with no
   message for five weeks is the most useful line in the brief. Say it as two facts and not
   as a verdict.
3. **The history in four lines.** How it began, what they bought or want, what went wrong if
   anything did, what was last agreed.
4. **The company now.** Its own site and newsroom first, with `web_search` and `web_fetch`:
   in the last 90 days, results, products, leadership, places, layoffs. At most three, each
   with a link, a date, and why it matters to *this* meeting. If it does not matter, leave
   it out. In a scheduled run, searching works, and opening a site the person has not
   allowed is held. Then give the link as "not opened", and do not report a search
   snippet as a fact.
5. **Who is in the room**, for buying: who decides, who uses it, who pays. Only where the
   record or their title says so. Otherwise "unknown — ask".
6. **What could go wrong.** An open complaint, an unpaid invoice someone mentioned, a
   competitor they named. From records only.
7. **Questions**: one about their business, one about the decision, one about the next
   step.

Afterwards, offer to log a note in the CRM: what was said, what was agreed, the next step
with its date. Show the exact text, and log it only when the person approves.

Do not compute a score or a chance of winning. Do not write anything about a person at the
customer that you would not want them to read. CRM notes can be requested by the people
they describe, and are forwarded by accident.
