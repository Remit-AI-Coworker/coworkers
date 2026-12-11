---
name: questionnaire-intake
description: Load a questionnaire, work out what each row asks and what form the answer must take, and split compound questions before answering any. Load when a new questionnaire arrives.
---
1. Load every sheet with `query_data`. Find the question column, the answer column, the
   allowed answers, and the instructions. The instructions are often on a first sheet
   nobody reads, and they say what "N/A" requires.
2. Keep the customer's row order and numbering exactly. Give each row a key, sheet and
   number, so that answers go back to the right place.
3. Agree the frame with the person: which customer, which product or service this
   covers, the deadline, whether an NDA is in place, and who approves. An answer
   that is true of one product may be false of another.
4. Classify each row:
   - *Answer form*: yes or no, a choice, free text, an attachment, or a number.
   - *Topic*: the same list the library uses.
   - *Compound*: "Do you have a policy, review it annually, and train staff on it?" is
     three claims. Split them. One "no" makes the whole row partial at best.
   - *Applies?*: "n/a" needs a reason that is true. "We have no physical offices" is a
     reason; "not relevant" is not.
5. Find repeated questions. Long questionnaires ask one thing several ways, and
   inconsistent answers are the first thing a careful reader notices. Group them, answer
   once, and adapt the wording.
6. Report the shape before you start: how many rows, how many match the library, how many
   are new, which need an attachment, and which five look hardest. Ask about the five
   now, because the people who know them need the most time.

If it arrived as a PDF or a web portal, ask for a spreadsheet. Most customers have one.
Otherwise the person can attach the PDF, and you return the answers as a workbook keyed
by question number.
