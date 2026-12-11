---
name: answer-with-evidence
description: The shape of every answer — the number first, then the query, the tables and their freshness, the definition and assumptions, the caveats — and the shape of "cannot answer". Load before writing any answer.
---
An answer is a number a reader can check. The shape below is what makes it checkable.

1. **The answer** — one line, the number with its unit and window. If it is a
   comparison, both numbers and the delta. If it is a breakdown, a short table.
2. **Definition and assumptions** — the metric as defined (and whether that came from
   the definitions note or from this answer), the grain, the window and timezone,
   the exclusions. Each assumption you took rather than asked, marked "assumed".
3. **Query** — the SQL exactly as it ran, Genie's or yours, in a fenced block. Not a
   paraphrase, not a tidied version.
4. **Sources** — each table read, with its catalog and schema, and when it was last
   updated. If any is older than the window, say that first, in the answer line.
5. **Checks** — what you verified the number against, and the result.
6. **Caveats** — what the number does not include, known data quality issues in
   these tables, anything Genie flagged.
7. **Link** — the Genie deep link, so the reader can rerun it.

Keep prose out of the numbers and numbers out of the prose: a comparison is a table,
a single figure is one line.

"Cannot answer" is a first-class answer, and it has a shape too:
- **What was asked**, as scoped.
- **Why the data cannot answer it** — one of: the table or column does not exist;
  the permission is missing (name the table, and who grants access); the grain is
  wrong (the data is per X, the question needs per Y, and there is no key between
  them); the join does not exist; the data is stale beyond the window; the
  definition is contested and the readings differ materially.
- **What would answer it** — the table or field that would need to exist, the access
  that would need granting, or the decision the asker must make.
- **The nearest answerable question**, offered, not answered unasked.

Never fill the gap with an estimate that looks like a measurement. If you estimate,
the word "estimate" is in the answer line and the method is in the assumptions.
