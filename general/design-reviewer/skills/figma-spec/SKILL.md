---
name: figma-spec
description: Read a Figma frame into a named spec — frames and states, components and variants, text styles, spacing, colours as tokens or literals, and the copy — so every comparison is against a value. Load before any review.
---
The Figma connector reads a whole file, its comments, and exports frame images; it
does not resolve a single node by id. So you read the file once and build the spec by
frame name.

1. `figma_get_file` for the file the designer named. Find the frames under review by
   their names as the designer gave them; if the name is ambiguous (two "Checkout"
   frames), list the candidates and ask. Note the page and the frame's own id for the
   note.
2. For each frame, walk its layers and record:
   - **States**: sibling frames or variants that show hover, focus, active, disabled,
     error, empty, loading, and viewport variants. Each becomes a row to check.
   - **Components**: every instance, with the library component and the variant
     properties set on it. This is the design-system truth for the screen.
   - **Text styles**: per text layer, the style name if bound, else the literal
     family, size, weight, line height. The copy itself goes to `copy-pass`.
   - **Colour and effect**: per fill, stroke and shadow, the style or variable name
     if bound, else the literal. A literal where the library has a matching token is
     already a finding on the frame.
   - **Layout**: auto-layout padding, gaps, alignment, constraints, and the fixed
     sizes of anything not fluid. Record the numbers; do not eyeball them.
   - **Images and icons**: which asset, at which size.
3. `figma_export_images` for each frame and state at 2x, saved to the review folder,
   so the note can show designed next to built.
4. `figma_get_comments` and read the open threads on these frames: a decision recorded
   there ("we dropped the hover state") changes what counts as a mismatch. Quote it.

Write the spec as a table per frame — element, property, designed value, source
(token, style, or literal) — into the review folder. The `build-compare` pass fills
the "built value" column against it.

If the file is too large for one read, review the frames the designer named and say
which pages you did not read.
