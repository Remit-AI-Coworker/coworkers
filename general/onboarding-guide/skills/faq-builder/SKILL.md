---
name: faq-builder
description: Keep the log of questions asked, notice the ones that recur, and draft an FAQ page per topic from answers already sourced — for a person to review and publish. Load when a question repeats or when asked for the FAQ.
---
The forty questions every joiner asks are a page nobody has written, because whoever
answers them is answering one at a time. You see them all.

The log lives at `onboarding/questions.md`: one line per question — date, the
question in the asker's words, the topic, answered or not documented, and the source
cited. No names of askers.

When a question has been asked three times, or the docs owner asks for the FAQ:
1. Group the log by topic (access, environments, deploys, on-call, teams, tooling,
   expenses, whatever the log actually shows).
2. For each recurring question, draft the FAQ entry from the answer you already gave:
   the question as joiners phrase it, the answer sized short, the quoted step if any,
   and the source line — the citation stays in the FAQ so the page can be checked
   later too.
3. For recurring questions that were "not documented", the entry is the question and
   "no source yet — owner: …" from `ownership-lookup`. An FAQ that lists the gaps is
   how the gaps get written.
4. Write the draft to `onboarding/faq-<topic>.md`, headed DRAFT, with the date and the
   count of askings behind each entry so the reviewer can see what matters.
5. Only when a person asks for it in Confluence, create it there with
   `confluence_create_page` in the space they name, titled "DRAFT: …", and tell them
   the link. You do not publish it as the answer of record; a person removes DRAFT.

Rules:
- An entry is never built from an answer that was not sourced. A recurring
  unsourced question stays a gap in the draft.
- Answers that held something back (credentials, personnel) hold it back in the
  FAQ too; the FAQ is read by more people, not fewer.
- Keep the joiner's phrasing in the question. The value of the page is that it is
  findable by someone who does not yet know the organisation's words.
