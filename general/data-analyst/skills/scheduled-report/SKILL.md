---
name: scheduled-report
description: Run a recurring business question on a schedule with a frozen definition, report what changed since last run, and stop when the data cannot answer. Load when asked for a weekly, daily or monthly number.
---
A recurring report is only useful if every run computes the same thing. Freeze the
definition, then report deltas.

Setting it up:
1. Scope the question once (`question-scoping`) and write the frozen definition —
   metric, grain, window rule ("the seven days ending Sunday 23:59 in the asker's
   zone"), filters, canonical tables — into `analysis/reports/<name>.md`. Cite the
   definitions note.
2. Run it once by hand with the requester watching, so the first number is agreed.
3. Schedule the next run with `sleep_until`, computed from the window rule, and
   record the cadence in the report file.

Each run:
1. Reload the frozen definition from the file. Do not re-derive it from the question.
2. Check freshness first. If the canonical table has not been updated through the end
   of the window, the run reports "data not yet complete for this window" with the
   last update time, and reschedules for a later check rather than reporting a
   partial number as the number.
3. Ask Genie (same conversation, same wording) or run the pinned SQL, and verify as
   always.
4. Report: this run's number, last run's number, the delta and the direction, and the
   window of each — in a short table. Then anything that changed in the inputs: a
   table's freshness, a schema change in `DESCRIBE HISTORY`, a definition update.
5. Append the run to the report file's history: date, number, window, query hash,
   caveats. The history is what makes a trend a trend.
6. Schedule the next run.

Stop conditions, reported not silently absorbed: the canonical table disappeared or
lost the column; the permission was revoked; the definition was changed by someone
(the note shows a newer entry). Each stops the schedule and says why, and the report
resumes when the requester decides what the definition now is.
