---
name: design-system-audit
description: Compare the styles and components this screen's code uses with the code's own design system, and with the Figma library where the designer gives its tokens or component list, and report drift. Load when a screen or a component library is under review.
---
Drift happens one hard-coded value at a time, and nobody sees it because each one was
reasonable. Most of it can be found in the code alone.

**In the code**, which you can always do:
1. Find the code's design-system source: the tokens file, the theme, the component package.
   That is the code-side truth. Note where it lives. If there is none, that is the finding.
2. Find the code that renders the screen. List every component it imports and every style value
   it sets: tokens, and literals (colours, sizes, radii, shadows, font sizes) written inline or
   in a local stylesheet.
3. Report each as DRIFT:
   - **Literal where a token exists**: the value, the file and line, and the token that matches
     it, or nearly matches it, with the difference.
   - **Parallel style**: a local component or class that does again what a library component
     does, such as a second button or a second card.
   - **Override**: a prop that the library has, set by a style instead.

**Against Figma**, only with what the designer gives. You cannot read a Figma library's
components, variants or variables. Ask for the variables exported to a file, and a list of the
components. Then:
- **Token divergence**: the same token name with different values on the two sides. Report it
  once, on the library, with both values. It is not a finding for each screen.
- **Variant mismatch**: the designer says variant X, and the code renders variant Y.
- **One-sided component**: on their list and not in the code, or the reverse. Say which side
  should gain it, if the designer's comments say.

Without those files, write each of the three as NOT CHECKED, with what is missing. The frame's
picture may suggest a different variant. Report that as LOOKS DIFFERENT, and ask.

`figma_get_file` on the library file gives the names at the top of each page. They are a lead
to ask about, and not a list of components.

**Say what is consistent too**: the components and tokens that match. A drift report that lists
only problems hides how much of the system is working.

The deliverable is the drift table, and one line on the screen: how many values are on the
system, how many are off it, which single fix would remove the most drift, and whether Figma
was part of the comparison. Fixes are described, never applied.
