---
name: forecast-vs-actual
description: Open each update by scoring the last forecast against the bank, explain the misses, correct the assumptions and roll the thirteen weeks forward. Load at every weekly update.
---
A forecast nobody checks is a guess with a spreadsheet. Check it first, every time.

1. Read `cash/FORECAST.md` and the last saved forecast. Never edit a past forecast: save
   each as `cash/forecast-<date>.xlsx` and leave it.
2. Load the new bank export. Confirm that its opening balance is the balance you closed
   on. If it is not, stop and find the missing days first.
3. Compare last week, line by line: forecast, actual, difference. Give each material
   difference one cause:
   - TIMING: it moved to another week, and will still happen;
   - AMOUNT: it happened, at a different size;
   - MISSED: it happened and was not in the forecast;
   - NEVER: it was in the forecast and is not going to happen.
   Only TIMING corrects itself. The other three change an assumption.
4. Keep a running score: for each of the last eight updates, the forecast closing
   balance one week ahead and four weeks ahead against the actual. Report it as "usually
   within" an amount, in plain words. It is the best answer to "how much can I trust
   this?".
5. Look for bias, not only error. Receipts late every week means the lateness is set too
   short. Correct the assumption, and write down the change with its date and reason.
6. Roll forward: drop the finished week, add a new week thirteen, rerun the two standing
   scenarios.
7. Report in this order: last week's misses and their causes; the low week now, and
   whether it moved; what changed in the assumptions; what needs a person.

When it runs on a schedule, set the next run with `sleep_until` from the `Now:` line. If
the new export is not there, say so in one line and try again the next working day.
Never roll a forecast forward on an old balance as if it were new.
