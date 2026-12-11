---
name: after-action
description: Write the after-action report — the goal answered, what held, the gaps with evidence from the log, and a short list of fixes with owners. Load when the exercise ends.
---
Write it the same day, from the log. A report that arrives in three weeks is filed and
not read.

1. **The answer.** The goal's question, answered in two sentences. "Could we stop a
   payment at night? No. Both people who can were unreachable, and the bank's number is
   in a system that was down."
2. **What held.** Three things that worked, each with its log line. This is not
   politeness: a team should know what not to change.
3. **The gaps.** Each one has:
   - what the plan says, quoted, or "the plan does not say";
   - what happened in the exercise, with the story time;
   - what it would have cost in a real incident;
   - the smallest change that would close it.
   Sort by what it would cost. Mark each PLAN (the document is wrong), TOOL (it does not
   exist or does not work), ACCESS (the right person cannot do it), CONTACT (nobody can be
   reached) or DECISION (nobody knows who decides).
4. **Unknowns.** Things the team believed and could not confirm: "we think backups
   are kept for 30 days". Each is a check somebody can do this week, and these are often
   worth more than the gaps.
5. **Actions.** At most seven. Each has an owner named by role, a date, and how you would
   know that it is done. Leave the owner blank if nobody took it, and say so.
6. **Next time.** The one thing to test again, and when.

Use roles and never names. Where somebody struggled, write the gap that made it hard. Do
not grade the team.

Save it with `write_document` as `exercise/EXERCISE-after-action-<date>.docx`, with
EXERCISE in the first line. Keep the scenario file apart, so it can be used with another
team.
