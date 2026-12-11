---
name: figma-spec
description: Build the table of designed values for a frame from what the designer gives you, the frame's picture and Figma's comments, with the source of each value and what is not known. Load before any review.
---
The Figma connector gives you the names and ids of the pages and of what sits at the top of
each page, the comments, and addresses of exported pictures. It gives no layers: no colours,
text styles, spacing, components or copy. So those values come from the designer. Never fill
them in from an impression or from memory.

1. **Find the frames.** `figma_get_file`, with the key from the link. Match the names the
   designer used, and if two fit, list them and ask. A frame inside a section, or one variant
   of a component, may not be listed. Ask for its own link: select it in Figma and copy the
   link to the selection. Where the link says `node-id=12-345`, try the node `12:345`. If
   Figma finds nothing there, ask for the link again.

2. **Ask for the values, once,** in one message that says what each is for. Any of these:
   - what Dev Mode shows for the parts that matter, such as the CSS, pasted into the chat or a
     file;
   - the variables or tokens, exported to a file in the folder;
   - which library component and variant each part is;
   - the words for each state.

   If a brand is chosen for this chat, `design_system_read` gives its colours, type and
   spacing. That is what the team put in Remit, and Figma may have moved on. Say so.

3. **Get a picture of each frame and state.** The good way: the designer exports them from
   Figma as PNG files into the review folder. Otherwise `figma_export_images` with the node
   ids and `png` gives an address for each. Open it with `browser_open_url`, and save it with
   `browser_screenshot` to a full path in the review folder. The browser shrinks it to fit its
   window, so a phone screen stays readable and a long page does not. Look at such a picture,
   and never measure it. No address for a node means that Figma could not draw it.

4. **Exact colours and boxes, if the designer cannot give them.** This works for one small
   part at a time, and not always. `figma_export_images` with `svg` and scale 1, then
   `web_fetch` the address with `max_chars` 100000. The text holds the fill, stroke, position,
   size and corner radius of each shape. Words arrive as outlines: you get their colour, and
   not their font, size or text. There are no token names. If `truncated` is true, use a
   smaller part. If it does not work, the values are NOT KNOWN.

5. **Read the comments.** `figma_get_comments`. When a comment is pinned to a frame, its
   `client_meta` holds that frame's `node_id`. When it is not, quote it and ask what it is
   about. One with `resolved_at` is closed. A decision recorded there ("we dropped the hover
   state") changes what counts as a mismatch. Quote it.

**Write the spec** into the review folder, one table for each frame: element, state, property,
designed value, source. The source is one of:
- **GIVEN**: the designer, or a file they named;
- **EXPORT**: read in the SVG;
- **BRAND**: from the brand in Remit;
- **SEEN**: read by eye in the picture. Good enough for what is there, its order and its
  words. Never write a number, a hex value or a font as SEEN.

Leave the rest as NOT KNOWN, in the table, where people can see it. Each state that the
designer names is a row. A state that has no frame is a finding on the design.

If the designer can give no values, say before you start what the review can still do: what is
there and what is missing, the words, the states, the code's own drift, and accessibility. It
cannot check spacing, type or colour against Figma.
