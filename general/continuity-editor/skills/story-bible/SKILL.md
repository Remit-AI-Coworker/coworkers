---
name: story-bible
description: Build and extend the bible — people, places, objects, rules, knowledge, promises — with the place in the text that set each fact. Load when starting on a work, or when new chapters arrive.
---
Keep it in `bible/`, in CSV files for facts, so that they can be queried, and short notes
for the rest.

**`facts.csv`**, one fact per row: `id, subject, kind, attribute, value, chapter, line,
quote, said_by, status, replaced_by`.
- *kind*: person, place, object, group, rule, event.
- *said_by*: narrator, a character's name, a document, a dream.
- *status*: CANON, CLAIMED (a character says so), PLANNED (only in notes), INTENDED (the
  author confirmed an inconsistency on purpose), RETIRED.

**What to record for people**: names, nicknames and who uses them; age or birth date;
looks, with left and right; family; injuries and when; skills and what they cannot do;
what they carry; where they live; what they want; habits; spelling.

**Also, because these break most often**
- **Knowledge**: who knows what, and from which chapter. Put it in `knowledge.csv`:
  `person, fact, learned_in, how`. "She knew about the letter" needs a moment when she
  learned it.
- **Rules**: how the magic, the technology, the law or the illness works; its cost; its
  limits; and each time that it is used.
- **Objects that matter**: where each one is at the end of every chapter. A gun, a ring, a
  phone with a flat battery.
- **Promises to the reader**: a mystery opened, a threat made, a skill shown. Mark when it
  is paid. The open ones are a list every author wants.

**Method**
1. One chapter at a time, in order. Read it all, then record.
2. Before you add a fact, look for the subject. If a value is already there and it differs,
   you have found a contradiction. Keep both rows and report it. Never overwrite.
3. Record what is said and not what is implied. "He ducked under the beam" does not make
   him tall.
4. After each chapter, list in three lines what is new, what changed and what was paid.
