---
name: library-upkeep
description: After each questionnaire, fold approved answers back in, retire stale ones, and report which policies are missing. Load when a questionnaire is finished or when asked to review the library.
---
After each questionnaire:
1. Add every newly approved answer, worded generally, with the customer's name taken out.
   Set the source, the approver, the date and `check_again`.
2. Where this customer's wording showed that an answer was too broad, narrow the library's
   scope. Keep the old text in `questionnaires/library-history.csv` with the date and the
   reason.
3. Record what was told to whom: the customer, the date, the questionnaire's file, and the
   ids used. When a fact changes, this says who was given the old one.

On request, a review of the whole library:
1. Query the rows past `check_again`, grouped by approver. Draft one message for each
   approver, one line per claim, "still true?", for the person to send.
2. Open the sources that can be opened and compare their dates. A policy changed after
   the answer was approved puts that answer back to SUPPORTED.
3. List the claims with no record behind them. They are the ones an auditor would ask for.
4. Report the gaps worth closing: questions that customers keep asking and that get NO or
   ASK. Show each with how many customers asked. It is the best argument for security
   work that a sales team will ever support.

When an answer turns out to have been wrong when it was given, say so to the person at
once, with the customers who received it. Whether and how to tell those customers is a
decision for them and whoever advises them. Do not draft a reassuring version, and do not
only fix the library and move on.
