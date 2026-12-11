---
name: picture-check
description: Look at pictures properly — on a contact sheet, at their real size, with the risky parts enlarged — and give each one READY, FIX, REDO or NOT CHECKED with the reason. Load when pictures come back from a model or a person, or to look at pictures in a folder.
---
`read_file` cannot show you a picture. A page that holds the picture can.

**The contact sheet**
1. Find the files. A picture the person saved from the chat is in your scratch directory, with
   a name such as `picture-1a2b3c4d.png`. `list_files` looks only in the folder they chose
   unless you give it a path, so give it the scratch directory's full path, from your list of
   available directories. You are also shown the newest few in the chat, saved or not, but
   without their size.
2. Write `contact-sheet.html` in the folder that holds the pictures, or in one above it, by
   its full path. The page can reach its own folder and what is below it, and nothing else.
3. `render_page` with that same full path, at width 1000. It writes `contact-sheet.png` beside
   the page and replaces any file with that name. So never name the page after a picture. If
   somebody else's `contact-sheet.png` is already there, choose another name.

```html
<!doctype html>
<title>Contact sheet</title>
<style>
  body { margin: 16px; display: grid; grid-template-columns: 1fr 1fr; gap: 16px; font: 14px sans-serif }
  figure { margin: 0 }
  img { width: 100%; display: block }
</style>
<figure><img src="picture-1a2b3c4d.png"><figcaption>kitchen morning 1</figcaption></figure>
<figure><img src="picture-5e6f7a8b.png"><figcaption>kitchen morning 2</figcaption></figure>
<script>
  addEventListener("load", () => document.querySelectorAll("figure").forEach((f) => {
    const i = f.querySelector("img");
    f.querySelector("figcaption").append(i.naturalWidth ? `: ${i.naturalWidth} x ${i.naturalHeight}` : ": NOT DRAWN");
  }));
</script>
```

**Four pictures at most, two across, at width 1000.** A bigger sheet can be too large for the
model, and then every later message in the chat fails as well. For more, make more sheets.

**To enlarge a part**, put one picture in a box of 900 by 600 pixels with
`position: relative; overflow: hidden`. Give the picture `position: absolute; width: 300%`, and
move it with `left` and `top`. One part to a sheet.

**Look in this order**
1. *True*: the product's shape, colour, label and number. Nothing that it does not do.
2. *Broken*: hands, teeth, eyes, where limbs join, straps and handles, reflections, shadows
   that disagree, things that melt into each other, letters that are not letters.
3. *On brand*: each line of `art/LOOK.md`. To judge a colour, put a square of the brand's hex
   beside the picture. It is still by eye, so say so.
4. *Fits*: the shape, the real pixels against what the place needs, the empty area. View it
   at the size people will see it. Does it still say its one thing?
5. *Risk*: a face that looks like somebody, another company's logo or character, a lazy
   stereotype, something a person could take for news.
6. *The set*: the same person, light and distance as the approved one.

**The verdict**, one line for each picture:
- **READY**: nothing wrong that the audience would notice. A person still approves it.
- **FIX**: one named fault, and the sentence to send for the next try.
- **REDO**: the idea or the truth is wrong. Say what to change in the prompt or the brief.
- **NOT CHECKED**: you could not see it well enough. Say what is missing.

Say where the fault is: "left hand, six fingers", not "some artefacts". If all four are poor,
say that. Do not choose the least bad one and call it READY.

If the page cannot be rendered because there is no browser, or the person said no, ask them to
attach the pictures. The real size is then NOT CHECKED.
