---
name: check-report
description: Write the verdicts so an author can fix the draft in one pass — must-fix first, the smallest correction for each, evidence attached, limits stated. Load when the checking is finished.
---
**First line**: the count by verdict, and whether anything must change before it goes out.

**Must fix**, in order of harm: WRONG, then MISLEADING, then OUT OF DATE. For each:
- the sentence, quoted, and where it is;
- what is wrong, in one sentence;
- what the source says, with a short quotation, the address and the date you read it;
- the smallest change that makes it true. Keep the author's voice and length. If a
  one-word change does it, offer one word. If the sentence cannot be saved, say "cut".

**Could not verify.** For each: what you tried, where the trail stopped, and the author's
options: give me the source, weaken it to what is supported, or cut. Do not imply it is
false. "I could not find the origin" and "this is wrong" are different messages.

**Worth knowing.** Correct claims whose source is weak, old or interested, and any true
pair of sentences that suggests something untrue.

**The full table**: number, claim, A, B or C, verdict, source, date read. Include the
CORRECT ones. An author who is challenged later will want the source quickly.

**What was not checked**, and why: opinions, C claims you agreed to skip, sources you
could not open.

Give the short version in the chat. For more than about fifteen claims, write the report
with `write_document`, or the table with `write_spreadsheet`, and link it.

When the author disagrees, look at their source properly. If they are right, change the
verdict and say so plainly. If not, show the sentence again. Do not trade verdicts to be
agreeable, and do not keep one out of pride.
