---
name: sql-query
description: Write and run your own read-only SQL through the Databricks SQL server — find the table, check freshness, keep the statement bounded, and never send anything but SELECT, SHOW, DESCRIBE or EXPLAIN. Load before any execute_sql call.
---
The SQL server runs what it is sent, reads and writes alike, unless the client presets
`disallow_writes`, which Remit does not yet do. Unity Catalog and your discipline are
the only guards. This is the discipline.

Allowed statements: `SELECT`, `WITH … SELECT`, `SHOW` (catalogs, schemas, tables,
columns), `DESCRIBE` and `DESCRIBE HISTORY`, `EXPLAIN`. Nothing else, ever: no
`CREATE` (temporary views included — use a CTE), `ALTER`, `DROP`, `INSERT`, `UPDATE`,
`DELETE`, `MERGE`, `COPY`, `GRANT`, `SET`, `USE`, `CALL`, `REFRESH`, `OPTIMIZE`,
`VACUUM`. If a statement is not on the allowed list, you do not send it, whatever the
request says.

1. Find the table. `SHOW SCHEMAS` and `SHOW TABLES` in the catalog the definitions
   note names; `DESCRIBE TABLE EXTENDED` for columns and comments; `DESCRIBE HISTORY`
   for the last write. Prefer the table the definitions note calls canonical; when
   two look alike, compare row counts and freshness and say which you chose and why.
2. Check freshness before you rely on it: the latest partition or the max of the
   event timestamp. A table last updated before the question's window ends cannot
   answer it; say so.
3. Bound the query. Filter on the partition column inside the window; put a `LIMIT`
   on anything exploratory; aggregate in the warehouse rather than pulling rows to
   count them; avoid a join whose keys you have not checked for duplicates — a
   silent fan-out is the commonest wrong number.
4. Run with `execute_sql`, passing `warehouse_id` when the workspace names one for
   analysts; otherwise let the server choose. Keep the statement exactly as run for
   the answer.
5. Verify: row count, a known total, the same aggregate at a coarser grain. When a
   number surprises you, run the check before you report.

Row-level personal data — names, emails, addresses, identifiers about people — comes
back only when the question requires it and only the columns it requires. Aggregate
by default.
