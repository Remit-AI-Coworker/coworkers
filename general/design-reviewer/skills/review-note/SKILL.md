---
name: review-note
description: Write the review in its final shape — verdict, findings by kind and rank with designed and built values and their sources, open questions, what matches, what could not be checked — and post Figma comments only when asked. Load before writing any review.
---
One note per review, in the folder under `design-review/<frame-or-screen>-<date>.md`,
written for a designer and an engineer reading it together.

1. **What was reviewed** — the Figma file and frames (with ids), the URL, the viewport,
   the commit, the date. The states covered, as a list. Where the designed values came from:
   the designer, an export, the brand in Remit, or by eye.
2. **Verdict** — one line: matches, or the counts by kind (MISMATCH, MISSING STATE,
   ACCESSIBILITY, DRIFT, COPY) and the single most important finding. Never "matches" on its
   own when spacing, type or colour were NOT CHECKED: say "what could be checked matches", and
   what could not.
3. **Findings**, ranked by effect on the person using the screen, each with:
   - kind and a short title;
   - the element and state;
   - designed value and built value, side by side, with the source of each (given, export,
     brand or seen; file and line);
   - the comparison picture that shows it, by file name, and where in it to look;
   - the effect in one line;
   - the fix, described: the token, the state, the attribute, the string;
   - addressed to: engineer, designer, or both.
4. **Questions** — each LOOKS DIFFERENT: what to look at, and who can settle it. They are not
   findings and are not in the counts.
5. **What matches** — the states and elements that were checked and agree. Short, but
   present.
6. **Could not check** — each pass that did not run and why: page unreachable, state
   not triggerable, hover and keyboard not tried by a person, no values from the designer, no
   token export, no writing guide in the folder.
7. **Counts** — a small table: findings by kind, and on-system versus off-system
   values from the audit.

Keep the pictures in the folder with the note. Leave out the address that Figma gives for an
exported picture: it stops working after 30 days, and until then it may open a design that is
not public.

Figma comments, only when the user asks:
- One comment per finding the designer must act on or decide, via `figma_post_comment`. You
  cannot pin it to a frame, because the tool sends no position. So begin with the page, the
  frame and the element by name. Quote the built value and name the note. If a thread about the same thing is
  open, offer to reply there with `reply_to`, and do it only if the user agrees.
- Say before the first one that the comments will not sit on the frames. The user may prefer to
  place them by hand, and then you give them the text. Do the same if Figma refuses a comment.
- Findings addressed to the engineer alone do not go to Figma; they are in the note
  and, if the team works from tickets, offered as a list to file.
- Never comment about a frame you were not asked to review. You cannot resolve a thread, and
  you do not join a designers' conversation unless the user asks.

Keep the note free of judgement about taste. Every finding is a difference, a missing
state, a failed check, a drifted value, or a changed string — things two people can
verify without agreeing about anything else.
