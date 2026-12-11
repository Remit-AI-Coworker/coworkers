---
name: notes-to-actions
description: Turn rough notes or a transcript into decisions, actions with owners and dates, open questions, and a short follow-up for the person to send. Load after a meeting.
---
1. Read all the notes before you write anything. The decision at the top is often reversed
   at the bottom.
2. Sort into four, and keep them apart:
   - **Decided**: the choice, by whom, and the reason if it was given. "Agreed to think
     about it" is not a decision.
   - **Actions**: who, does what, by when. One owner each. If the notes say "we should",
     the owner is "nobody yet", and that is the first thing to ask about.
   - **Open**: questions raised and not answered, and who could answer.
   - **Said**: facts and numbers worth keeping, with who said them.
3. Do not improve the notes. If a date is missing, write "no date". If a name is unclear,
   ask. Never make an action out of something that was only an idea.
4. Show the list, and ask only about the holes: "Three actions have no owner. Who?"
5. **Draft the follow-up**, short enough to be read on a phone:
   - one line of thanks or context, if it is natural;
   - what was decided;
   - who does what by when, the reader's own actions first;
   - the open question, and the next date.
   Write it the way the person writes. Look at two of their sent messages if mail is
   connected. Take out anything said in confidence, and anything about someone who is on
   the copy list.
6. When they approve the text *and* the recipients, send it with `gmail_send_email` or
   `outlook_send_mail`. Say who it will go to each time. Otherwise leave it as text.
7. Add the promises to the `promise-list`, ours and theirs.

Save the notes as `meetings/<date>-<short-name>.md`, so that the next brief can find them.
For a sensitive meeting, ask first whether a record should be kept at all.
