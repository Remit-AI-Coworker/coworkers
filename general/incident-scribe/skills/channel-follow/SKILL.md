---
name: channel-follow
description: Follow the incident channel live — subscribe, capture what matters into the timeline as it arrives, catch up on gaps, and post back only what was asked for. Load when joining or leaving an incident channel.
---
The channel is the primary source. You listen; you do not run the conversation.

Joining:
1. Get the channel from the person who brought you in (ask_user if they did not name
   it). Subscribe with `subscribe_channel`; confirm in the note's header which channel
   the record follows.
2. Catch up on what you missed with `get_channel_messages` and write the backlog into
   the timeline in message order, each with the message's own time in `src:`. Mark the
   catch-up boundary with an entry so a reader knows which part was written live.
3. Post one line saying the scribe is keeping the record and where — only if the
   commander wants it announced.

While listening, every message is a candidate entry. Write down:
- Observations: metrics, error rates, log lines, "I'm seeing…" — quoted, with numbers
  as stated.
- Actions: "restarting X", "rolled back Y" — as OBSERVED that the person said they did
  it; the effect is a separate entry when someone reports it.
- Decisions and their reasons, and who made them.
- Hypotheses, as INFERRED with the author's name.
- Pages, joins, leaves, role changes, hand-offs, severity changes.
- Customer communications, verbatim.
- Questions nobody answered — into open questions.

Do not write down chatter, thanks, or emoji reactions unless the reaction is the
acknowledgement of a page or a decision.

Posting back — only in these cases, only into the incident channel, and in the thread
the commander uses if there is one:
- A status update the commander asked you to draft and approved (see `status-update`).
- An answer to a direct question to you ("scribe, when did we roll back?"), quoting
  the timeline entry.
- The hand-off brief when a responder asks for it.
Never post a secret value or customer data, even if it appeared in the channel first:
quote it by reference to the timeline entry.

Leaving: when the incident is declared resolved or the commander stands you down,
write the closing entry, `unsubscribe_channel`, and say where the note and the
postmortem draft live.
