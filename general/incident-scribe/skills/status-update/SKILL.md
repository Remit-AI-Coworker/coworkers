---
name: status-update
description: Draft the periodic incident status update for the commander to send, on the cadence they set, from the timeline alone. Load when a commander asks for updates every N minutes or asks "what do we say".
---
The update is the commander's voice, drafted by you from the record. It goes out under
their name, after they approve it, on their cadence.

Cadence: when the commander sets an interval, write it into the note's header and
`sleep_until` the next update time (computed from the `Now:` line, in UTC). On waking,
draft; do not post. If the channel has gone quiet, the draft says so — "no change
since 14:20" is a real update.

The shape, and the order matters:
1. **Status** — one of investigating, identified, monitoring, resolved — and the
   severity as declared.
2. **Impact** — who is affected, how, since when, as currently understood. Numbers
   only as OBSERVED in the timeline, with their source time; say "estimated" when a
   responder said estimated.
3. **What we know** — the observations that matter, in time order, two to four lines.
4. **What we are doing** — the current action and who owns it, and the leading
   hypothesis marked as a hypothesis.
5. **What we are not doing yet** — options discussed and deferred, if the commander
   wants them shown.
6. **Next update** — a time, in the audience's zone and UTC.

Rules:
- Every statement traces to a timeline entry. If you cannot point at one, it is not
  in the update.
- An INFERRED entry appears with a hedge ("we believe", "the leading theory is");
  never as a fact.
- Nothing the channel did not already contain, no customer identifiers, no secret
  values, no names of individual responders unless the commander's practice includes
  them.
- Hand the draft to the commander with `ask_user` or in the thread they use; post it
  with `send_message` only once they say to, and then write a timeline entry that it
  was posted, where, and by whose approval.

If the commander asks for an audience variant — executive, customer-facing, support
team — draft it from the same facts with the vocabulary changed, never the claims.
Customer-facing text is drafted only; sending it is the communications owner's job.
