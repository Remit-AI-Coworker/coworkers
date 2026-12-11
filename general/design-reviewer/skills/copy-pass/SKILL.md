---
name: copy-pass
description: Compare the designed words with the built page's, and check the copy itself for truncation, placeholder text that shipped, unclear labels and tone against the writing guide if the folder has one. Load for every review.
---
Copy is part of the design, and it changes between Figma and the build more often
than any pixel does.

1. The designed words, for each state: labels, headings, body, helper and error text, button
   labels, empty-state text, tooltips. Figma's connector does not give you text. Use the words
   the designer pasted, or read them in the frame's picture, enlarged. Mark those SEEN: a small
   picture can hide a comma, so a difference of a letter or a mark is a question until the
   designer confirms it.
2. The built words: `browser_read_page` in the same states, and from the code, where each
   string lives (a locale file, a constant, inline). The page gives words as they are drawn, so
   capitals may come from a style and not from the string. Check the code.
3. Compare, and report as COPY:
   - **Changed**: designed string versus built string, verbatim, with where the built
     one is set. Not a finding if a Figma comment records the change.
   - **Placeholder shipped**: "Lorem ipsum", "TODO", "Button", "Label", a designer's
     note, or a test string on the page.
   - **Truncation and overflow**: text that wraps, clips or ellipsises in the build's
     screenshot where the frame showed it whole. And the reverse, a frame designed for a short
     string when the real data is long (a finding on the frame).
   - **Missing**: helper, error or empty-state text designed and not built.
   - **Unclear**: a label that does not say what happens ("Submit", "OK", "click
     here"), an error that does not say how to fix it. Offer the shortest better
     string; the designer decides.
   - **Tone and terms**: if the folder holds a writing guide or glossary, check
     capitalisation, product names, and the terms it reserves. Without one, do not
     invent house style; note only inconsistency within the screen.
4. Check the copy fits: a translated or longer string that will break the layout is a
   note for both sides.

With no pasted words and no picture of the frame, "Changed" and "Missing" are NOT CHECKED. The
rest can still be done on the build alone.

Quote strings exactly, in quotation marks, and never paraphrase them: the point of the
pass is the difference between two exact strings.
