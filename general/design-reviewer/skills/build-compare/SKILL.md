---
name: build-compare
description: Screenshot the built page in each designed state and compare it to the frame's spec, value by value, with the evidence region for every difference. Load for the built-versus-designed pass.
---
Same screen, two sources, one table. The difference is only real when both values are
in it and the screenshot shows it.

1. Open the URL the user gave with `browser_open_url`, at the viewport the frame was
   designed for (set the window to the frame's width; do the narrow variant separately
   if the design has one). Every browser action needs approval; batch what you can
   predict and say what each step is for.
2. For each state row in the spec, reach the state — hover, focus by keyboard, an
   invalid submission, an empty list — with the smallest interaction that gets there,
   `browser_wait` for it to settle, and `browser_screenshot`. Name the file by frame
   and state. Never enter real data; use obviously fake values, and never a
   credential.
3. Read the page with `browser_read_page` for the text, the headings, the controls,
   and their accessible names; and open the component's code in the folder for the
   actual values — the class, the token, the literal — that produced what you see.
   Computed values beat pixel-measuring; measure pixels only when the code does not
   tell you.
4. Fill the "built value" column. A row differs when the value differs, not when the
   screenshot looks different: the same token rendered on another background is not
   a mismatch. A row is MISSING STATE when the spec has the state and the page cannot
   reach it, or the page has a state the spec never designed.
5. For each difference, crop the screenshot region (or note its coordinates) and
   write the designed value, the built value, the file and line that set it, and the
   effect on the user in one line.
6. Close the browser with `browser_close` when done.

Things that are not findings, so they are not reported: font rendering differences
between Figma and a browser; sub-pixel rounding; content the staging data makes
longer than the frame's placeholder (that is a note for the designer about a
long-content state, if the frame lacks one).

If the page cannot be reached, needs a sign-in, or a state cannot be triggered, the
note says which pass did not run and why. It does not guess.
