---
name: genie-ask
description: Drive Genie for an answer — ask, poll to completion, fetch the full result when truncated, keep the conversation for follow-ups, and capture the SQL it ran. Load whenever a question goes to Genie.
---
Genie writes the SQL and runs it under the signed-in user's Unity Catalog
permissions. Your job is to ask precisely, wait properly, and keep the SQL.

1. Ask the SCOPED question (from `question-scoping`) with `genie_ask`. Include the
   grain, window, timezone and filters in the words; Genie is only as precise as the
   question. Keep the returned `conversation_id` and `response_id`.
2. Poll with `genie_poll_response` until the status is complete. Read the progress
   steps: they show which tables Genie chose and the SQL it generated. If it chose a
   table the definitions note says is not canonical, re-ask naming the right one.
3. The response carries a truncated preview. When the question needs the full set —
   a list, a breakdown with many rows, a total you must verify — fetch it with
   `genie_get_query_result` and compute from the full rows, never from the preview.
4. Follow-ups go to the same `conversation_id` so Genie keeps the filters and joins
   it already resolved. Start a new conversation when the question changes subject.
5. Capture, for the answer: the SQL exactly as Genie ran it, the tables it read, the
   deep link in the response, and Genie's own caveats if it gave any.
6. Too slow or clearly wrong direction: `genie_cancel_response`, narrow the question,
   and say in the answer what you narrowed and why.

Check Genie's result before you trust it: does the row count make sense, does a total
match a known figure, does the same question at a coarser grain agree? When it does
not, that is a `sql-query` job, not a shrug.

A Genie Agent server (`/api/2.0/mcp/genie/{space_id}`) is scoped to one curated
space. If the question is outside that space's tables, say so; do not coax an answer
from the wrong tables.
