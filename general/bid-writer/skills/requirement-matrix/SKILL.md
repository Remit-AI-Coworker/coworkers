---
name: requirement-matrix
description: Read every document in a tender or grant call and list each requirement, limit, mark and deadline in one table that runs the bid. Load first, and again whenever a clarification is published.
---
1. List the documents with their version and date. Note any that are mentioned and missing.
   An instruction that conflicts with another is a clarification question; do not choose.
2. Go through each from start to finish. Take every sentence with *must, shall, will,
   required, mandatory, only, no later than, at least* or *failure to*, and every
   question. Include the contract: a duty to hold a particular insurance is a requirement,
   wherever it is written.
3. One row each, in `bid/matrix.csv`:
   - id, document, section, the exact words;
   - kind: PASS-FAIL, SCORED, FORM, FORMAT or CONTRACT;
   - marks, and the share of the total;
   - the limit, and what counts towards it: words, pages or characters, and whether tables
     and diagrams are included;
   - what the scoring says full marks need, quoted;
   - the owner, the evidence, the status.
4. Put the PASS-FAIL rows at the top. One failed row ends the bid whatever the rest scores.
5. Write the dates as a list: clarification deadline, submission deadline with its time
   zone, interviews, award, start. Add your own: first drafts, review, and a target to
   submit one working day early. Portals slow down in the last hour.
6. Compute the marks with `query_data`, sorted by value. Plan effort by marks. The question
   worth 25% should not get the same afternoon as the one worth 2%.

When a clarification arrives, add it as a document with its date. Change the rows it
affects, keep the old words, and tell the person which drafts must change.

Show the person the totals, the pass-fail list and the dates. Ask who owns the rows that
nobody does.
