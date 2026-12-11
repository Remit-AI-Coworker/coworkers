---
name: copy-pass
description: Compare the frame's microcopy with the built page's, and check the copy itself for truncation, placeholder text that shipped, unclear labels and tone against the writing guide if the folder has one. Load for every review.
---
Copy is part of the design, and it changes between Figma and the build more often
than any pixel does.

1. From the `figma-spec`, list every text layer per state: labels, headings, body,
   helper and error text, button labels, empty-state text, tooltips.
2. From `browser_read_page`, list the page's text in the same states, and from the
   code, find where each string lives (a locale file, a constant, inline).
3. Compare, and report as COPY:
   - **Changed**: designed string versus built string, verbatim, with where the built
     one is set. Not a finding if a Figma comment records the change.
   - **Placeholder shipped**: "Lorem ipsum", "TODO", "Button", "Label", a designer's
     note, or a test string on the page.
   - **Truncation and overflow**: text that wraps, clips or ellipsises in the build
     where the frame showed it whole — and the reverse, a frame designed for a short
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

Quote strings exactly, in quotation marks, and never paraphrase them: the point of the
pass is the difference between two exact strings.
