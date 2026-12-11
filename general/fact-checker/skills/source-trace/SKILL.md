---
name: source-trace
description: Follow a claim back to where it first came from, judge whether that source can know it, and recognise circular citation and misquotation. Load when checking any claim that needs a source.
---
1. **Start with the author's source,** if they gave one. Open it and find the sentence.
   Does it say this, with this scope and this date? Many wrong claims have a correct
   citation to a document that says something else.
2. **Otherwise search** with `web_search`, for the specific part: the number with its
   noun, the quotation's rarest six words, the name with the year. Then open the result
   with `web_fetch`. Never rely on the snippet.
3. **Follow the links down.** Each page that cites another is a step. Keep going until you
   reach one of these:
   - the ORIGIN: the study, transcript, dataset, filing, announcement or recording;
   - a WALL: paywalled, deleted, or a book you cannot open. Say so. It is UNVERIFIED, with
     the name of what would settle it;
   - a CIRCLE: pages that cite each other, with no origin. Report the circle itself. It is
     the most useful thing you can tell an author.
4. **Can the origin know this?** Who measured it, how, how many, when, where, and who
   paid. A company's survey of its own customers can support "customers in our survey",
   and not "people". Say so in one line.
5. **Check the date twice**: when it was published, and when it was measured. A 2025
   article can quote a 2014 number.
6. **Look for the disagreement.** For A claims, search for the opposite, for a correction
   and for a retraction.

**Quotations.** Find the recording, the transcript or the first print. Compare word for
word. Check what was cut, and whether the next sentence changes it. A famous line by a
famous person with no date and no occasion is usually not theirs.

**People.** A role needs a source from the time you are writing about. Use their
organisation's page or their own.

Record for each claim: the origin, the address, the date read, the sentence that settles
it, and the steps you took.
