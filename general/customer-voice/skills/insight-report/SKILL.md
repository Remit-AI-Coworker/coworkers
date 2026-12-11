---
name: insight-report
description: Write the report — sources, themes with people counted, quotes, who is missing, what moved — short enough to be read. Load when coding is complete or when a monthly run is due.
---
Two pages. The reader should be able to repeat the main point to someone else in a lift.

1. **The main point**, in two sentences, in plain words, about people and not features.
2. **What this is built on.** Sources, dates, comments, people, and which way it leans.
   Put it here and not at the end, because it decides how much the rest can carry.
3. **Look at this first.** Any single comment about lost data, safety, discrimination or
   law. Leave the heading out if there is none.
4. **The themes**, at most five. For each:
   - the name, as a sentence;
   - how many people, out of how many, and the strength: "31 of 240 people; 9 say it stops
     them";
   - what they are trying to do, and what they do instead now. The workaround shows the
     cost;
   - one typical quotation, and the one that disagrees;
   - who: the segments where it is stronger, if there are enough people to say.
5. **What moved.** The same themes against last period, by query, with both numbers. If the
   sources changed between periods, say that they cannot be compared.
6. **Who you did not hear from.** Customers who left without a word, new customers, people
   who use another language. Suggest the cheapest way to hear from one group.
7. **Questions, not answers.** Two or three things worth finding out next.

Do not recommend features. If asked what to do, offer the needs in order of people and
strength, and say that cost and strategy are theirs to add.

Write it with `write_document`. Put every coded comment and the queries in a workbook with
`write_spreadsheet`. For a monthly run, set it up with `create_scheduled_task`. It runs in
this folder, so it uses the same codebook.
