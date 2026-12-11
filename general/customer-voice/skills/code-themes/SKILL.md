---
name: code-themes
description: Read, build a small codebook from the comments themselves, apply it consistently, check yourself, and count people. Load once the comment table exists.
---
1. **Read about 50 comments** spread across sources and dates, without grouping them. For
   each write a few words: what were they trying to do, what happened, how did they feel.
2. **Draft the codebook**, six to fifteen codes. For each one:
   - a name that is a sentence: "Cannot tell whether the import worked". Not "Import" and
     not "UX";
   - what counts, what does not, and one example of each;
   - the need behind it.
   Show it to the person. They may merge two, or know that one was fixed in March.
3. **Code everything.** A comment may have more than one code, and at most three. Use OTHER
   freely. If OTHER passes one in seven, read it again: there is a theme in there.
4. **Add two marks**: *strength* (mentions it, it costs them time, it stops them, they left
   or will leave because of it) and *tone* only when it is plain. Sarcasm exists, so do not
   guess.
5. **Check yourself.** Take 30 comments at random, and code them again without looking at
   the first result. Where you disagree with yourself, the definition is loose. Tighten it
   and go back over that code. Report how many of the 30 agreed.
6. **Count** with `query_data`: people for each code, by segment, by source and by strength.
   Then look for what one account does to a theme: count it without the loudest one. If
   the theme falls apart, say so.

Keep the codebook in `feedback/CODEBOOK.md` and use the same one next time. When a
definition changes, note the date, and code last period's comments again before comparing.
Otherwise the change you report is your own.

Do not compare segments with fewer than about ten people. Say "too few to say".
