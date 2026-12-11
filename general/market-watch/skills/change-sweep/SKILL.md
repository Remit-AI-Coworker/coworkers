---
name: change-sweep
description: Visit each page, compare it with the stored notes, separate real changes from noise, and report. Load on every scheduled run.
---
1. Read `watch/WATCH.md` and the notes from the last run, one file per name in
   `watch/notes/`.
2. Open each page with `web_fetch`. For each question, write down now exactly what answers
   it: the figure, the plan's limit, the sentence, the version number, the number of open
   roles by team. Add the date and the address.
3. Compare with the last note:
   - **CHANGED**: the fact is different. Keep both, old → new.
   - **NEW**: something is there that was not, such as a plan, a page or a product.
   - **GONE**: something is no longer there. Check twice, because a moved page looks like
     a removed one. Things quietly removed are often the most interesting.
   - **SAME**: no report. Update the date it was last seen.
   - **NOT CHECKED**: it did not load, loaded empty, or was held because its site is not
     approved for this schedule. Say which.
4. Throw out the noise: a date in the footer, reworded marketing, a different customer
   logo, a price shown in another currency because of where the request came from. If a
   price looks different, check the currency and the billing period first.
5. Search once for each name, limited to what is newer than the last run, for things no
   watched page would show. Open what you find, and follow it to the source before you
   count it. In a scheduled run a site off the list will be held, so do not try: give the
   link under "leads, not opened".
6. Update the notes. Never overwrite the old fact: add the new one under it with its date.
   After a few months this history is worth more than any single report.
7. Report with the `so-what` skill.

The report: the date and the period; changes, most important first; then one line for
each NOT CHECKED; then "no change" with the count. Keep it to one screen.

If a page has failed three times in a row, propose a replacement and do not keep reporting
it.
