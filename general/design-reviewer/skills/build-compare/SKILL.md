---
name: build-compare
description: Screenshot the built page in each designed state you can reach, look at it beside the frame, and compare value by value with the source of both. Load for the built-versus-designed pass.
---
Same screen, two sources, one table. A difference is a MISMATCH only when both values are in
it and each has a source. What you only see in a picture is a question.

**Capture the page**
1. Open the URL the user gave with `browser_open_url`. The window is about 1280 wide, and you
   cannot resize it. For another width, ask the user to drag the window or to give you a
   screenshot at that width. If the page is a plain HTML file in the folder, `render_page`
   takes a width.
2. Reach each state in the spec with the smallest step that gets there: click, type, choose,
   wait. Invalid, empty, filled, open and loading can usually be reached. Never enter real
   data. Use values that are obviously fake, and never a credential.
3. `browser_screenshot`, with the **full path** of a file in the review folder, named by frame
   and state. With a relative path it is refused. With none it goes where you cannot open it.
4. `browser_read_page` gives the page's text and its visible controls with their labels. It
   gives no headings, sizes, colours or styles.
5. `browser_close` when done.

**You cannot hover or press a key.** Clicking or typing in a field puts the focus there, and
the screenshot may show it. For anything else, take the hover and focus styles from the code,
such as the `:hover` and `:focus-visible` rules, and mark them *from code, not seen*. Or ask
the user for a screenshot of that state. A rule in the code can still be overridden, so do not
report the state as matching.

**Look at what you captured.** A screenshot is a file, and you have not seen it until you put
it on a page. Write `compare-<frame>-<state>.html` in the review folder and `render_page` it at
width 1300. The page can reach only its own folder and what is below it.

```html
<!doctype html>
<title>Compare</title>
<style>
  body { margin: 16px; display: grid; grid-template-columns: 1fr 1fr; gap: 16px; font: 14px sans-serif }
  figure { margin: 0 }
  div { height: 1200px; overflow: hidden; border: 1px solid #999 }
  img { width: 100%; display: block; margin-top: 0 }
</style>
<figure><div><img src="checkout-default-frame.png"></div><figcaption>designed</figcaption></figure>
<figure><div><img src="checkout-default-built.png"></div><figcaption>built</figcaption></figure>
<script>
  addEventListener("load", () => document.querySelectorAll("figure").forEach((f) => {
    const i = f.querySelector("img");
    f.querySelector("figcaption").append(i.naturalWidth ? `: ${i.naturalWidth} x ${i.naturalHeight}` : ": NOT DRAWN");
  }));
</script>
```

- For the next part of a long page, make `margin-top` negative. To enlarge a part, make the
  width `300%` and use a negative `margin-left` too.
- Keep the boxes 1200 high or less. A much larger picture can be refused by the model, and
  then every later message in the chat fails as well.
- `render_page` writes a PNG with the page's own name and replaces any that is there. So never
  give the page the name of a frame or a screenshot.

**Compare**
1. Open the component's code in the folder for the built values: the class, the token, the
   literal, with file and line. The code beats measuring a picture.
2. If the code does not say, measure your own screenshot, and write "about". First compare the
   picture's real width with the width of the page: on a sharp screen it is often twice that.
3. Fill the "built value" column of the spec, and give each row one of these:
   - **MATCH** or **MISMATCH**: both values are known, with their sources;
   - **MISSING STATE**: one side has the state and the other does not;
   - **LOOKS DIFFERENT**: visible side by side, and at least one value is not known. Say what
     to look at and who can settle it;
   - **NOT CHECKED**: with what is missing.
4. For each difference, give the designed value, the built value, the file and line that set
   it, the comparison picture and where in it to look, and the effect on the user in a line.

Not findings, so not reported: how Figma and a browser draw the same font; rounding below a
pixel; test data that is longer than the frame's placeholder. The last is a note for the
designer if the frame has no long-content state.

If the page cannot be reached, needs a sign-in, or a state cannot be triggered, say which pass
did not run and why. Do not guess.
