---
name: incident-timeline
description: The incident note's format — one append-only file per incident with a tagged, timestamped timeline, participants, open questions and evidence. Load when an incident starts or the note needs a new section.
---
The note is the product. Everything else — updates, hand-offs, the postmortem — is
derived from it, so its discipline is what makes the rest trustworthy.

Where it lives: `incidents/<incident-id>.md`, created when you first hear of the
incident. If the id is not known yet, use the date and a short slug and record the
real id as an entry when it is declared.

Sections, in this order:

1. **Header** — title as the responders call it; status (investigating, identified,
   monitoring, resolved) with the time of each change; severity as DECLARED, by whom,
   when; commander; where the incident is being run (channel, bridge).
2. **Participants** — name, role (commander, responder, comms, scribe, observer),
   joined at, left at. Roles change; add a line, do not edit the old one.
3. **Timeline** — one entry per line, append-only:
   `HH:MM:SSZ [OBSERVED|INFERRED|DECIDED] <who> — <what> → <effect> (src: <source time or
   tool>)`
   - OBSERVED: what a person or system reported. Quote it; do not paraphrase numbers.
   - INFERRED: a hypothesis. Name whose it is. When later evidence confirms or refutes
     it, add a new entry that references this one; never edit it.
   - DECIDED: what was chosen, by whom, the reason given at the time, and what it
     superseded.
   - A correction is an entry: `… CORRECTS 14:02:10 entry: …`. The wrong entry stays.
   - An action taken by a responder is OBSERVED (that they ran it) plus its effect when
     the effect is seen — two entries if the effect comes later.
4. **Open questions** — numbered; each with who raised it. When answered, move it to
   **Answered** with the timeline entry that answered it.
5. **Evidence** — numbered blocks, each referenced from a timeline entry: the exact
   command or query, where it ran, when, and the output in a fenced block, redacted
   (see `evidence-capture`). Large outputs go to a sibling file with a line count and
   a digest in the block.
6. **Customer communications** — what was sent, where, when, by whom, verbatim.

Time: entries carry the time you recorded them, in UTC with seconds. When the evidence
has its own timestamp, put it in `src:`. Never convert a source time to another zone
silently; if two clocks disagree, record both and say so in an open question.

What to write down that people forget: the moment someone first noticed; who was
paged and how long until they acknowledged; when severity changed and why; every
hypothesis that was dropped and what dropped it; the moment mitigation was believed
to work and the moment it was confirmed; when the customer was told.
