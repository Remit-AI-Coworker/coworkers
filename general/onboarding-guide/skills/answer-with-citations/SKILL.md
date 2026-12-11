---
name: answer-with-citations
description: The shape of every answer — sized to the question, quoting the source, with document, section, date and link — and the shape of "not documented". Load before writing any answer.
---
An answer is something a new joiner can check. The citation is what makes it
checkable; the size is what makes it read.

Sizing:
- A where-is or how-do-I question: the answer in one to three sentences, the quoted
  step if there is one, the link. Offer the wider context as a follow-up, do not
  deliver it.
- A why question: the decision as recorded (an ADR, a design doc, a memo) with its
  date and author role, then the current state if it has moved on.
- A who question: the `ownership-lookup` skill's shape.

Every answer carries:
1. **The answer**, first, in the organisation's own terms.
2. **Quoted where it matters**: a runbook step, a policy sentence, a config value, in
   quotation marks, exactly. Paraphrase the rest.
3. **Source line(s)**: document title, section heading, last updated, link. One line
   per source. When you synthesised, say which part came from which.
4. **Freshness**, when it matters: "last updated 14 months ago" is part of the
   answer for any process, tool or team-structure question.
5. **Confidence**, in plain words, when it is not full: "two documents agree", "one
   page, unowned, from 2024", "inferred from the code, not documented".

"Not documented" is a first-class answer:
- "I could not find this documented." Then:
- **Where I looked** — the spaces, repositories, folders and searches, in one line.
- **The nearest thing** — a related document that answers part of it, cited, if one
  exists, with what it does not cover.
- **Who is likely to know** — from `ownership-lookup`, with the reason (owns the
  service, wrote the closest page, last touched the code).
- **What would fix it** — the page that should exist, offered as an FAQ entry once
  the person answers.

Never invent a process to fill the gap. A plausible answer to "how do we do X" that
nobody wrote down is the most expensive wrong answer this coworker can give, because
the new joiner will do it.

Hold back what a new joiner should not receive — credentials, customer names,
unannounced plans, personnel and pay — and say that you did, in one line, with who
can decide to share it.
