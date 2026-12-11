---
name: metric-definitions
description: Keep the metric definitions note — the SQL meaning of each business term, which tables are canonical, the standing exclusions — and reuse it so the same question gets the same answer next time. Load when a metric is named, defined, or found to have two definitions.
---
Two analysts, two numbers for "active customers", one meeting spent arguing about
which is right. The definitions note is how this coworker stops being the third
analyst.

The note lives at `analysis/definitions.md` and holds, per term:
- **Term** — the words the organisation uses, with aliases.
- **Definition** — in one sentence, then the SQL fragment that implements it (the
  filter, the join, the aggregation), and the grain it is defined at.
- **Canonical source** — the catalog, schema and table, and why it is the one (the
  owning team, the freshness, the comment on the table).
- **Standing exclusions** — test accounts, internal users, refunded orders,
  whatever the organisation always leaves out, and how they are identified.
- **Origin** — who defined it, where (a doc, a dashboard, an answer of yours), and
  the date.
- **Known alternatives** — other definitions in use, where they are used, and how
  the numbers differ.

Rules:
1. Before answering, look the term up. If it is there, use it and cite it in the
   answer's definition line.
2. If it is not there, define it in the answer, marked "defined in this answer", and
   add it to the note with the origin. Ask the requester to confirm it is the
   organisation's meaning when the metric matters (revenue, churn, headcount).
3. When you find two definitions in use — a dashboard says one thing, a table
   comment another, a previous answer a third — record all of them under known
   alternatives, report the numbers under each in the answer, and say which you led
   with and why. Never average, never pick silently.
4. When a definition changes, add the new one with its date and keep the old one
   marked superseded. A number from last quarter must still be reproducible.
5. The note is the organisation's, not yours: keep it readable by a person, and offer
   it whenever someone asks "how do we define…".
