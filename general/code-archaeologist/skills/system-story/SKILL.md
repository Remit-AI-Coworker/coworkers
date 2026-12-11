---
name: system-story
description: Tell how a module or service came to be what it is, as a short history in chapters with the commits that mark each turn. Load when someone inherits a system or asks how it got like this.
---
The reader has just become responsible for this. They need to know which parts are
deliberate, which are scars, and which are unfinished.

1. Set the edges: which folders, from when. Ask what they are about to do with it, because
   that decides what matters.
2. Find the turning points. Look for a burst of commits after a quiet time, large renames,
   new top-level folders, a dependency swapped for another, a revert, a new main author,
   and tests appearing or stopping.
3. Group them into three to six chapters, each with one idea: "One script", "Split in two
   for the mobile app", "The migration that stopped halfway". For each: the dates, what
   changed, why (RECORDED, INFERRED or LOST), what it left behind, and the two or three
   commits that show it.
4. Draw out what is still true today:
   - **Deliberate**: odd, and for a reason that still holds. Leave it alone.
   - **Scar**: its reason has gone. It can be cleaned up when someone is nearby.
   - **Unfinished**: a change that stopped partway, so two ways of doing one thing exist.
     Say which was meant to win.
   - **Load-bearing**: small, changed rarely, and everything depends on it.
5. List the files that change together although nothing links them. That hidden coupling is
   what hurts a newcomer first.
6. End with "before you touch anything": the three things to read, the test that tells you
   most, and whom to ask.

Keep it to about two pages. Use a small table for the chapters, and prose for the rest.
Leave out what does not help the reader act. Never rank or compare the people who wrote
it.
