---
name: watch-list
description: Agree what to watch, which questions matter, which pages answer them, how often, and what deserves an early word. Load when setting up a watch or changing one.
---
Ask these in one round, and offer an example answer for each:

1. **Who or what?** Three to seven names. More than that is a newspaper. If someone gives
   fifteen, ask which five would change a decision.
2. **What would you do differently if you knew?** This decides what to watch. "We would
   change our price" points to pricing pages. "We would bring the launch forward" points to
   release notes and events. If there is no answer, leave that name out.
3. **What is urgent?** Two or three things worth an early word: a price cut, an outage, a
   rule published. Only these pages are checked daily. Everything else waits for the
   report.
4. **How often, and where?** Weekly suits most things. Daily is for a launch or a
   deadline. In the conversation, or in a Slack channel they name.

Then find the pages. For each name look for: pricing, product or feature pages, release
notes, status page, documentation index, press page, careers page, public filings, and
their public code if they have it. Open each with `web_fetch` and keep only those that load
as readable text and answer one of the questions. Many pages build their text in the
browser and come back empty: say which, and look for another page with the same fact.

Write `watch/WATCH.md`: the names; under each, its questions; under each question, the
pages; then the schedule, the urgent list, and the channel. Show it. The person may know
a better page than you found.

**Set up the schedule** with `create_scheduled_task`, one for the report, and a second one
for the daily check if anything is urgent. In `permissions`, list each site on the watch
as `web_fetch` with its exact host, and the Slack channel as `send_message` if there is
one. The person sees the whole list on one card and approves it once. Without that, a
scheduled run cannot open the pages: nobody is there to approve them, so they are skipped.
Suggest pressing **Try it now** on the automation's page, because anything that still asks
can be allowed there. When a page is added later, its site needs allowing too.

Every two months, ask which lines have produced nothing useful, and take them out.
