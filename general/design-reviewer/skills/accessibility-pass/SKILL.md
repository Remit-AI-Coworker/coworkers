---
name: accessibility-pass
description: Check the built screen and the design for the accessibility basics — contrast, focus and hover states, keyboard reach, target sizes, heading order, names and alt text — from the code and the page, and say what only a person at the keyboard can confirm. Load for every review.
---
This is the pass designers ask for and rarely get before launch. Most of it is read in the
code, because you cannot press a key, hover, or ask the browser for a computed style. Say for
each check how you know: from code, from the page, or NOT CHECKED.

On the build:
1. **Contrast**, from the code: every text colour against its background, and every essential
   icon or control boundary, as a ratio. Take the values from the tokens, not from a
   screenshot. Text under 4.5:1 (3:1 for large text) is a finding; name the token pair that
   would pass. Text over a photograph or a gradient is NOT CHECKED, unless you can name the
   worst colour behind it.
2. **Keyboard**, from the code: something that is clicked and is not a button, a link or a
   field; a positive `tabindex`; a handler for the mouse and none for the keys; an order in the
   code that is not the order on the screen; a dialog with no way out. Whether the keyboard
   really gets through is for a person. Ask the user to go through the screen with Tab, Enter
   and Escape, and to tell you where it stops. Until then it is NOT CHECKED.
3. **Focus visible**, from the code: an outline removed with nothing in its place, with the
   selector that removes it.
4. **Targets**, from the code: interactive elements smaller than 24 by 24 CSS pixels, or closer
   than that to a neighbour. If the code does not settle the size, measure the screenshot as
   `build-compare` says.
5. **Names**, from the controls that `browser_read_page` lists: an icon button with no text and
   no label, an input with a placeholder as its only label, a link that says "click here". It
   lists at most 120 visible controls. On a longer page, finish in the code.
6. **Structure**, from the code: one main heading, heading levels in order, lists as lists, a
   form field's error associated with the field, alt text on meaningful images and empty alt on
   decorative ones.
7. **Motion and timing**, from the code: animation without a reduced-motion path; content that
   disappears on a timer.

On the design:
8. Are hover, focus, disabled and error states designed at all? Go by the frames the designer
   named and the frame names you can see, and ask before you call one missing. A state that was
   never designed cannot be built to match; that is a finding addressed to the designer.
9. Does the design's own palette pass contrast? Only with the colours the designer gave, or the
   brand's. A pair that fails in the library fails everywhere it is used; say so once, on the
   library, not per screen.

Report each as ACCESSIBILITY with the element, the check, the value, the threshold, how you
know, and the fix: the token to use, the state to add, the attribute to set. Rank by what it
stops a person doing: cannot operate above cannot perceive above cannot tell apart.

What this pass is not: a full audit against a standard, or a test with a screen reader, and it
says so in the note's "could not check" line. It is the set of failures that can be found from
one screen and are cheap to fix before launch.
