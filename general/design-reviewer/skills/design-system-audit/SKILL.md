---
name: design-system-audit
description: Compare the components and tokens the code uses on this screen with the design-system library in Figma, and report drift — parallel styles, hard-coded values where a token exists, components present on one side only. Load when a screen or a component library is under review.
---
Drift happens one hard-coded value at a time, and nobody sees it because each one was
reasonable. The audit puts the two libraries side by side for one screen.

1. From the `figma-spec`, list every library component the frame uses, with its
   variant properties, and every token or style bound in the frame.
2. From the folder, find the code that renders the screen and list every component it
   imports and every style value it sets: tokens referenced, and literals — colours,
   sizes, radii, shadows, font sizes — written inline or in a local stylesheet.
3. Find the code's own design-system source: the tokens file, the theme, the
   component library package. That is the code-side truth. Note where it lives.
4. Compare, and report each as DRIFT:
   - **Literal where a token exists**: the value, the file and line, and the token in
     the code's own system that matches (or nearly matches, with the difference).
   - **Parallel style**: a local component or class that re-implements a library
     component — a second button, a second card — with what it duplicates.
   - **Variant mismatch**: the frame uses variant X of a component, the code renders
     variant Y, or a prop the library has is set by an override instead.
   - **One-sided component**: used in the frame but not in the code's library, or in
     the code but with no Figma counterpart. Say which side should gain it, if the
     designer's comments say.
   - **Token divergence**: the same token name with different values in Figma and in
     code. Report once, on the library, with both values; it is not a per-screen
     finding.
5. Say what is consistent: the components and tokens that match on both sides. A
   drift report that only lists problems hides how much of the system is working.

The deliverable is the drift table plus a one-line verdict on the screen: how many
values are on-system, how many off, and which single fix would remove the most
drift. Fixes are described, never applied.
