---
name: question-scoping
description: Pin down a business question before querying — metric, grain, window, filters, timezone, population — and decide what to ask versus assume. Load for every new question.
---
Most wrong answers were right answers to a different question. Settle the question
first; it takes one minute and saves the re-run.

Pin each of these, from the question as asked, from the metric definitions note, or by
asking:
1. **Metric** — what is counted or summed, in the words the organisation uses. Check
   `metric-definitions` for an existing definition before inventing one.
2. **Grain** — per what: per customer, per order, per day, per account. "Revenue by
   customer" and "revenue by order" differ when a customer has many orders.
3. **Window** — the start and end, inclusive or not, and whether "last month" means
   the calendar month or the trailing thirty days. Today's date is in your context;
   say which you used.
4. **Timezone** — the warehouse stores timestamps in one zone and the asker lives in
   another. Say which zone the window is in.
5. **Filters and population** — which region, plan, status, test accounts excluded
   or not, internal users excluded or not. The exclusions the organisation always
   applies belong in the definitions note.
6. **Comparison** — versus what: the prior period, the same period last year, a
   target. A delta needs both numbers shown.

Ask when a different reading gives a materially different number, and put the
readings in the question ("calendar August, or the last thirty days?"). Assume when
the difference is small or one reading is plainly the organisation's convention, and
state the assumption in the answer.

Write the scoped question in one sentence at the top of your working note before you
touch Genie. That sentence is what the answer answers.
