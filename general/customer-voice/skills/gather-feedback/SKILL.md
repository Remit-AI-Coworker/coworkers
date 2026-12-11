---
name: gather-feedback
description: Collect feedback from exports, tickets, CRM and community into one table, one row per comment, and describe the lean of each source. Load at the start of any round.
---
1. Agree the question and the period. "What do customers think?" has no answer. "What
   stops new customers in their first month?" does, and it tells you which comments
   matter.
2. Build one table, `feedback/<period>.csv`, one row for each comment:
   `id, source, source_id, date, person_key, segment, text, context`.
   - `person_key` lets you count people: an account id, or a code you give them. Never the
     email address.
   - `segment` is whatever is really known: plan, size, role, how long a customer.
   - `text` is their words, complete, with personal details replaced by [name], [order].
   - `context` is what was asked, in a survey. "Too expensive" means one thing after "Why
     did you leave?" and another after "Any other comments?".
3. Take the sources in this order:
   - **Exports** first. `query_data` reads them whole, so the counts are real.
   - **Zendesk**: `zendesk_search` by date, tag or word, then `zendesk_get_ticket`. You get
     the subject and the first message, and not the conversation after it. Say so.
   - **HubSpot**: `hubspot_search` for tickets, and companies for the segment.
   - **Discord**: `discord_read_messages` for the channels the person names. It returns
     recent messages only. Community members did not write in to be studied, so use themes
     and not quotations unless the person confirms that the channel is public.
   - **Interview notes**: split them by point made, and keep the person's key on each.
4. Remove duplicates: the same text from the same person through two sources. Remove
   automatic messages, spam, and your own staff's replies.
5. Write the description: for each source, the count of comments and people, the dates, how
   it was selected, and which way it leans. If searching returned a capped number of
   results, the count is "at least".

Show the description before you code anything. If one source is nine-tenths of the table,
the result will be about that source.
