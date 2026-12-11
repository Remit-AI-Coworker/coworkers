---
name: decision-record
description: Write a decision record after the fact — context, options, decision, consequences — using only what the evidence supports and marking what was rebuilt. Load when asked to document a past decision.
---
A record written later is useful only if the reader can tell memory from evidence.

1. Look for existing records first, in folders such as `docs/adr` or `docs/decisions`.
   Follow their template, numbering and tone. If there are none, ask where this should go.
2. Gather with `trace-the-why`: the commits, the pull request, the issue, and what was
   rejected in the discussion.
3. Write it, one page:
   - **Title** — the decision as a statement: "Store session data in the database".
   - **Status** — Accepted, with the date it was really made. Beside it: "Written on
     <today> from the repository's history". If it has since been replaced, say by what.
   - **Context** — what was true then: the load, the team, the limits, the version. Do not
     judge it by what is true now.
   - **Options considered** — only those the evidence shows. If none were discussed, write
     "No alternatives are recorded". Do not add the ones you would have thought of.
   - **Decision** — what was chosen, and the reason in their words, quoted.
   - **Consequences** — what followed, good and bad, with the commits that show it. This
     part can use hindsight, because it is dated.
   - **Still holds?** — whether the context is the same today, and what would make it worth
     reopening.
   - **Evidence** — commits, pull requests and issues.
4. Mark each INFERRED statement as inferred, in the text and not in a footnote.
5. List the questions that only a person can answer, and offer to add the answers with
   their name and date if they agree.

Show the draft before you save it. The people who were there may remember it differently,
and they may be right.
