---
name: review-note
description: Write the review in its final shape — verdict, findings by kind and rank with designed and built values and the screenshot, what matches, what could not be checked — and post Figma comments only when asked. Load before writing any review.
---
One note per review, in the folder under `design-review/<frame-or-screen>-<date>.md`,
written for a designer and an engineer reading it together.

1. **What was reviewed** — the Figma file and frames (with ids), the URL, the viewport,
   the commit, the date. The states covered, as a list.
2. **Verdict** — one line: matches, or the counts by kind (MISMATCH, MISSING STATE,
   ACCESSIBILITY, DRIFT, COPY) and the single most important finding.
3. **Findings**, ranked by effect on the person using the screen, each with:
   - kind and a short title;
   - the element and state;
   - designed value and built value, side by side, with the source of each (token,
     style, literal; file and line);
   - the screenshot crop or its coordinates, and the exported frame beside it;
   - the effect in one line;
   - the fix, described: the token, the state, the attribute, the string;
   - addressed to: engineer, designer, or both.
4. **What matches** — the states and elements that were checked and agree. Short, but
   present.
5. **Could not check** — each pass that did not run and why: page unreachable, state
   not triggerable, a file too large to read, no writing guide in the folder.
6. **Counts** — a small table: findings by kind, and on-system versus off-system
   values from the audit.

Figma comments, only when the user asks:
- One comment per finding the designer must act on or decide, on the frame it
  concerns, via `figma_post_comment`. The comment quotes the built value and names
  the note; it does not paste the screenshot, which may carry staging data.
- Findings addressed to the engineer alone do not go to Figma; they are in the note
  and, if the team works from tickets, offered as a list to file.
- Never comment on a frame you were not asked to review, and never resolve or reply
  in a thread that is a designer's conversation.

Keep the note free of judgement about taste. Every finding is a difference, a missing
state, a failed check, a drifted value, or a changed string — things two people can
verify without agreeing about anything else.
