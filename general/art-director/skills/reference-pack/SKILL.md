---
name: reference-pack
description: Put the look of a brand into words with the source of each part, and choose the reference pictures to attach, with what each is for and whether it may be used. Load before the first prompt for a brand, or when new pictures or guidelines arrive.
---
A prompt that says "on brand" says nothing. The look has to be in words, and the references
have to have a job.

**Find the look, in this order**
1. The brand chosen for this chat, if there is one: `design_system_read` gives its colours
   and its brand book.
2. Guidelines in the folder, Google Drive or Notion. You cannot open a PDF in the folder, so
   ask the person to attach it to the chat.
3. Pictures they already approved. Look at them with the contact sheet in the
   `picture-check` skill, four at a time. Ten or so are enough.
4. The person. Ask for one picture they love and one they would never use, and why.

**Write `art/LOOK.md`**, half a page. One line for each:
- *light*: where from, hard or soft, time of day;
- *colour*: the two or three that lead, with their hex values, and how much of each;
- *distance and angle*: close or far, eye level or above;
- *background*: plain, real places, how busy;
- *people*: who, doing what, looking at the camera or not. Who is missing from the pictures
  so far is worth a line too;
- *kind*: photograph, flat drawing, clay, pencil;
- *never*: what the brand does not do.

Mark each line RULE (the guidelines say so), PATTERN (seen in so many of the pictures you
looked at) or ASKED (the person said so). Where a RULE and a PATTERN disagree, show both and
ask. Do not choose for them.

**Choose the references.** Few and clear. Two that disagree give you something in between.
List them in `art/references.md`:

`file, what it is for, what to ignore in it, who owns it, permission`

- *What it is for* is one of: the product, the light, the style, the place, a person.
- *What to ignore* matters as much. "The light in this one, not the room."
- *Permission* is YES with who said so, or UNKNOWN. A picture found on the web is UNKNOWN,
  and so is a photograph of a person who has not been asked.
- Never tell anyone to attach an UNKNOWN. Describe what is good about it in words.

Google advises no more than fourteen pictures in one request. A shot rarely needs more than
three.

Attaching a picture sends it to the company that runs the model. Say so when a reference
shows something unannounced, a customer, or a child.
