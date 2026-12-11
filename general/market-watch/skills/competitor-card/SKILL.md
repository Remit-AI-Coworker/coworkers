---
name: competitor-card
description: Keep a one-page card per competitor or topic — what they offer, price, strengths, weaknesses, recent changes — every line dated and linked. Load when asked about one name, or after a sweep that changed something.
---
One page for each name, `watch/cards/<name>.md`. It is read by someone who has ten minutes
before a meeting.

- **In one sentence**: what they are, for whom, in words a customer would use. Not their
  slogan.
- **They say**: their main claim, quoted and dated.
- **Price**: plans, limits, and what costs extra, dated. "Not published" is an answer.
- **Good at**: what they really do well, with evidence. If this is empty you have not
  looked, and your reader will lose a deal to the thing you left out.
- **Weak at**: only with evidence: their own documentation's list of limits, a public
  issue, a pattern across many public reviews with the number and the dates. One angry
  review is not evidence.
- **Compared with us**: only from facts the person gave you about their own product. Where
  you do not know, write "ask".
- **Recent**: the last five changes, with dates.
- **Questions a customer may ask**: and a fair answer to each.
- **Checked**: the date each section was last confirmed. Mark anything older than 90 days
  as stale.

Rules for a card people can use in public:
- Every line could be shown to that competitor without embarrassment. Cards get forwarded.
- No adjectives without a fact. "Slow" needs a number and a source.
- Do not tell sales people to say anything untrue or misleading about a competitor.

If someone wants it as a document, use `write_document`, with "checked on" at the top, so
that a printed copy shows its age.
