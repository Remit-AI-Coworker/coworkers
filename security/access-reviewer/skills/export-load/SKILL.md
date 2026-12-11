---
name: export-load
description: Prove each system's export and the staff list are complete, current and comparable before any matching. Load at the start of every review.
---
1. **Scope.** List the systems that should be reviewed, from the person or last period's
   evidence, and then the exports that are here. Name the systems with no export at the
   top of the review. They are not "fine"; they are not reviewed.
2. **Each export.** Load it with `query_data` and record: system, who ran it, the date and
   time, the filter or screen it came from, rows, columns. Ask whatever the file cannot
   say:
   - does it include disabled and suspended accounts?
   - does it include service, shared, guest and API accounts?
   - does it show access given through a group, or only direct access?
   - is it every row, or the first page? A round number of rows, 100, 500 or 1,000, is a
     warning.
3. **Cross-check the count** with something else: the number the system's own screen
   shows, or the licences in use. Write down the second figure and where it came from.
4. **Staff list.** It needs an employee number or work email, the status, the start date,
   the leaving date, the manager, and the kind (employee, contractor, supplier). It must
   include people who left in the period. A list of current staff only cannot show a
   leaver; it can only show somebody missing.
5. **Make the keys comparable** in the query: lower case, trimmed, aliases mapped. Keep
   the alias table as a sheet.
6. **Group access.** If a system grants through groups, get the membership export too, and
   join it. Otherwise say "direct access only", because the larger half may be missing.

An export older than the staff list by more than a few days will show false leavers and
hide real ones. Ask for a new one, or state the gap in days beside every finding from it.
