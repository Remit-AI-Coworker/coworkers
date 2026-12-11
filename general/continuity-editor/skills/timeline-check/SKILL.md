---
name: timeline-check
description: Build the story's calendar from what the text says, then test ages, journeys, seasons, healing and who was where at the same time. Load when checking dates, or when the story has more than one thread.
---
Keep `bible/timeline.csv`: `order, chapter, scene, when_stated, when_worked_out, place,
people, source_quote`.

1. Go through the scenes in story order, which may not be page order. Write what the text
   says about time, in its own words: "three days later", "the first snow", "that Sunday".
2. Fix one scene as day zero, and work out the rest from it. Keep STATED and WORKED OUT
   apart. When only a range is possible, write the range.
3. Do the sums with `query_data` and not in your head. Then test:
   - **Ages**: birth, "ten years ago", "when I was six", the school year, against one
     another and against real dates if the story uses them.
   - **Days of the week** and dates that the text ties together.
   - **Journeys**: distance, method, time. If the distance is invented, test it only
     against the other journeys in the book.
   - **Bodies**: a pregnancy, a broken arm, a beard, hunger, sleep. A character who has not
     slept since chapter 14 is a common discovery.
   - **Two threads**: is anybody in two places at once? Do two threads that meet agree on
     which day it is?
   - **Sky and season**: sunrise, the moon if it is described twice, what grows and when.
   - **Messages**: how long does a letter or a rumour take to arrive in this world?
4. For a real time and place, check what existed, and cite it.

Report with both passages and the sum: "Chapter 5 is 12 March, chapter 8 says 'a week
later', chapter 9 says 'the first of March'." Then the repairs, each with what else it
moves. Changing one date often moves ten scenes, and the author needs to see that before
choosing.

Offer the calendar as a workbook with `write_spreadsheet`, one column for each thread.
Writers often use it long after the check.
