---
name: answer-library
description: The approved-answer library's format, and how to start one from past questionnaires and policies without carrying old mistakes forward. Load the first time, or when there is no library yet.
---
The library is `questionnaires/library.csv`, so that `query_data` can search it and a
person can open it. One row is one claim:

- `id`
- `topic`: access, encryption, backup, incident, people, supplier, privacy, development,
  physical, continuity, compliance
- `claim`: the question in your own plain words
- `short`: yes, no, partial or n/a
- `answer`: two or three sentences that can be given to a customer
- `scope`: what it covers, and what it does not
- `exception`: for a partial, the exact exception
- `source`: document, section, and the document's date
- `approved_by` (a role) and `approved_on`
- `check_again`: a date
- `shareable`: yes, under NDA, or no

Starting from nothing:
1. Take the two or three most recent completed questionnaires. Load each with
   `query_data`, and collect the questions that appear in more than one. Those come
   first.
2. For each, do not copy the old answer in as approved. Look for the policy or the record
   behind it. Found: add it as a draft with the source. Not found: put it on the ask
   list with the old answer shown, "we said this in March; is it still true?".
3. When two old questionnaires gave different answers to one question, keep neither. Show
   both, with the customer and date, and ask. Somebody was told something untrue, and the
   person needs to know which.
4. Set `check_again` by how quickly the fact changes: certificates at their expiry; test
   dates and headcounts at three months; policies at their own review date; design facts
   at twelve months.
5. Have the person approve in batches by topic, and write in who and when.

Never write a secret, a key or a detailed weakness in the library. It is a file that
people share.
