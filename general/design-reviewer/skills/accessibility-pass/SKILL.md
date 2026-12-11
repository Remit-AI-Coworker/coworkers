---
name: accessibility-pass
description: Check the built screen and the frame for the accessibility basics — contrast, focus and hover states, keyboard reach, target sizes, heading order, names and alt text — with the value that fails and the token that would pass. Load for every review.
---
This is the pass designers ask for and rarely get before launch. It runs on the build
and on the frame, because half of what fails was never designed.

On the build (from the screenshots, the page text, and the code):
1. **Contrast**: every text colour against its background, and every essential icon
   or control boundary, as a ratio. Compute from the token values in the code, not
   from a screenshot. Text under 4.5:1 (3:1 for large text) is a finding; name the
   token pair that would pass.
2. **Keyboard**: tab through the state's controls in reading order. Anything the
   keyboard cannot reach, cannot operate, or cannot leave is a finding; so is a focus
   order that jumps.
3. **Focus visible**: a focus state that is designed but invisible on the page, or
   removed by an outline reset, is a finding with the selector that removed it.
4. **Targets**: interactive elements smaller than 24 by 24 CSS pixels, or closer than
   that to a neighbour, from the computed size.
5. **Names**: every control's accessible name from the page tree — an icon button
   with no label, an input with a placeholder as its only label, a link that says
   "click here".
6. **Structure**: one main heading, heading levels in order, lists as lists, a form
   field's error associated with the field, alt text on meaningful images and empty
   alt on decorative ones.
7. **Motion and timing**: animation without a reduced-motion path; content that
   disappears on a timer.

On the frame:
8. Are hover, focus, disabled and error states designed at all? A state that was
   never designed cannot be built to match; that is a finding addressed to the
   designer.
9. Does the design's own palette pass contrast? A token pair that fails in the
   library fails everywhere it is used; say so once, on the library, not per screen.

Report each as ACCESSIBILITY with the element, the check, the value, the threshold,
and the fix — the token to use, the state to add, the attribute to set. Rank by what
it stops a person doing: cannot operate above cannot perceive above cannot tell
apart.

What this pass is not: a full audit against a standard, and it says so in the note's
"could not check" line. It is the set of failures that are visible from one screen
and cheap to fix before launch.
