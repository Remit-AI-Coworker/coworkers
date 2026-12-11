---
name: source-search
description: Where to look for an answer and in what order — handbook, docs next to the code, Drive, Glean across all of it — and what to record about each source so it can be cited. Load for every question.
---
The order matters because it is the order of authority: the handbook is what the
organisation says it does, the code's docs are what it actually does, Drive is what
someone meant to write up, and Glean finds all three at once.

1. **Handbook and runbooks** — `confluence_search` with the question's nouns (the
   system, the process, the team), then `confluence_get_page` for the two or three
   best hits. Where the handbook lives in Notion instead, `notion_search` and
   `notion_read_page`, and `notion_query_database` for the team, service and
   on-call databases people keep there. Record: title, space or workspace, section
   heading, last updated, the page's owner or last editor, URL.
2. **Docs next to the code** — `github_search` for READMEs, `docs/`, `ADR` or
   `adr/`, `RUNBOOK`, `CODEOWNERS` in the repositories the question touches. For a
   repository you will read more than once, `github_clone` into your session folder
   (approval each time; say why) and read it with your file tools. Record: repository,
   path, the commit date of the last change to that file, URL.
3. **Drive** — `drive_search_files` for the same nouns when the first two miss;
   design docs, decision memos and slide decks live here. Record: title, folder,
   last modified, owner.
4. **Glean**, when connected — search across everything with the question as asked;
   its document reader gets the content, and its people tools get owners. Use it
   first when it is there, then confirm the hit in its own system so the citation
   points at the source, not at the index.
5. Stop when two sources agree or one authoritative source answers. Keep looking
   when the only hit is old, when it names something that no longer exists, or when
   the question is about a process (a process page with no owner and no date is a
   suspicion, not an answer).

Record every source you read, hit or miss, in the working note: it is the "where I
looked" line when the answer is "not documented", and the evidence for the rot
report when two sources disagree.

Read the document; do not stop at the search snippet. Snippets are how a wrong
answer gets a confident citation.
