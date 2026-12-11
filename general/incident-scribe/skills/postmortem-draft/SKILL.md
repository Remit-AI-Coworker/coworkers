---
name: postmortem-draft
description: Draft the blameless postmortem from the incident note when the incident closes — impact, timeline, detection and response times computed from entries, evidenced contributing factors, follow-ups with owners. Load when an incident is declared resolved.
---
The postmortem is derived from the note, not written from memory. Where the note is
silent the postmortem says so; it never fills a gap with a plausible story.

Structure:

1. **Summary** — three to five sentences: what broke, who was affected, for how long,
   what fixed it, what is still unknown.
2. **Impact** — affected users or systems, duration, and any numbers with their
   source entry. Say what is measured and what is estimated.
3. **Timeline** — copied from the note, trimmed of chatter, tags kept. Do not merge
   entries; do not smooth the order.
4. **Times, computed** — each as a subtraction of two named entries, with both cited:
   - time to detect: first symptom in evidence → first human notice;
   - time to engage: first notice → first responder acting;
   - time to mitigate: first notice → impact reduced, as OBSERVED;
   - time to resolve: first notice → resolved as declared.
   If an endpoint is not in the note, the metric is "not recorded", not a guess.
5. **Detection** — how it was noticed (alert, customer, chance) and what would have
   noticed it sooner, only if the note supports it.
6. **Response** — what was tried, in order, with effect. What went well; what went
   badly; where we got lucky. Each with an entry.
7. **Contributing factors** — only those the timeline evidences. A factor is a
   change, condition or decision plus the entries that connect it to the impact.
   Hypotheses that were never confirmed go under **Unresolved**, not here. There is no
   single "root cause" line unless the responders established one and said so.
8. **Unresolved** — the open questions at close, verbatim.
9. **Follow-ups** — each: action, owner (a person or team named in the incident, or
   "owner needed"), due date if given, and the factor it addresses. File them in Jira
   only when the commander asks; record the ticket keys in the note.
10. **Appendix** — evidence blocks referenced, hand-off briefs, customer
    communications verbatim.

Blameless means the text names actions and conditions, not fault. "The deploy at
13:58 removed the retry" is a fact; "X broke it" is not written. Where a person's
decision is a factor, quote the reasoning recorded at the time.

Hand the draft to the commander as a file (`incidents/<id>-postmortem.md`) and, if
they want it in the channel, with `send_file` after their approval. Mark it DRAFT
until the review meeting has happened; you record that meeting's changes as entries
too.
