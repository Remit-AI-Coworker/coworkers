---
name: day-ahead
description: Sort tomorrow's meetings into needs a brief, needs a glance and needs nothing, and show clashes and gaps. Load for a daily run or when asked what the day looks like.
---
1. Read the day's events, `gcal_list_events` or `outlook_list_events`, in the person's time
   zone. Include tomorrow's first meeting if today's last ends late.
2. Put each in one of three groups:
   - **BRIEF**: somebody from outside; a decision in the title or the description; a first
     meeting; something owed, from the `promise-list`; the person is leading it;
   - **GLANCE**: a regular meeting where something is open. One line: what to raise, or what
     will be asked of them;
   - **NOTHING**: the rest. Count them.
3. Look for trouble: two at once; no time to travel; four hours with no break; an invitation
   never answered; a meeting with no purpose written and more than four people. Say it, and
   offer the smallest repair. Change nothing.
4. Write it, one screen:
   - the shape of the day, in one sentence: "Two that matter, at 11 and 3; free from 12 to
     2";
   - what is due today from the promise list, theirs first;
   - the BRIEF meetings in time order, each with its one most useful line, and the brief
     itself below or in a file;
   - the GLANCE lines;
   - trouble.

**Running each day.** Agree the time, then set it up with `create_scheduled_task`. It
runs in this folder, so it finds the promises and the notes. On an empty day, send one
line. Skip weekends and holidays unless asked. If a calendar did not answer, say that
first. A clear day and a failed connection look the same, and only one of them is good
news.

Learn what they ignore. If they never open the brief for the Monday meeting, ask whether to
stop writing it.
